#!/usr/bin/env python3
'''casebook.py: neutral, read-only evidence digest of the trade archive (stdlib only, Python >= 3.8).

  casebook.py [--root ROOT] [--symbol SYM] [--side LONG|SHORT] [--type MARKET|LIMIT|STOP|STOP_MARKET]
              [--limit N] [--fee-bps BPS] [--check]

Counts and lists past folders: totals, per side, per entry type, per range position,
per HTF/LTF sign, and one symbol slice. --symbol/--side/--type are plain filters: when
any of them is given, a ROWS block after the digest lists the matching folders newest
first, capped by --limit (default 20). Writes nothing; no judgement is attached to any line.

--check verifies the per-stage file contract and exits 1 on real breakage:
  BROKEN <folder>: <reason>   unparseable trade.toml or a folder name that breaks the grammar (fails)
  MISSING <folder>: <files>   a non-legacy folder missing required files (fails)
  LEGACY  <folder>: <files>   a frozen pre-cutover folder missing files (reported, does not fail)
  IDEA    <folder>: still IDEA  a leftover IDEA folder (fails)
A folder is LEGACY when its trade.toml carries any pre-cutover key (expire_at, cancel_at,
trail, or a [checkmate] table).
'''
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from journal import (ENTRY_TYPES, FOLDER_RE, REPO_ROOT, REQUIRED_IDEA,  # noqa: E402
                     REQUIRED_LIVE, REQUIRED_TERMINAL, TERMINAL, TomlError, fmt_pct,
                     is_legacy_toml, iter_trades, parse_iso, parse_status,
                     read_pretrade_geometry, read_trade_toml, trades_root, validate_trade)

SETTLED = ('WIN', 'LOSS', 'EXPIRED_PCT', 'EXPIRED')
POS_BUCKETS = ('0.00-0.25', '0.25-0.50', '0.50-0.75', '0.75-1.00')
# 'Exit: LOSS at 96.0 (candle 2026-01-01T11:00:00Z)' as written by resolve_expired.py.
EXIT_LINE_RE = re.compile(r'^[ \t]*Exit:[ \t]*\S.*?\(candle[ \t]+([^)\s]+)[ \t]*\)', re.MULTILINE)


def agg(rows):
    filled = [r['pct'] for r in rows if r['pct'] is not None]
    return {
        'n': len(rows),
        'win': sum(1 for r in rows if r['kind'] == 'WIN'),
        'loss': sum(1 for r in rows if r['kind'] == 'LOSS'),
        'unfilled': sum(1 for r in rows if r['kind'] == 'EXPIRED'),
        'expired_pct': sum(1 for r in rows if r['kind'] == 'EXPIRED_PCT'),
        'sum': sum(filled) if filled else None,
        'mean': (sum(filled) / len(filled)) if filled else None,
    }


def full_line(label, a):
    return ('  %-6s n=%d  win=%d  loss=%d  unfilled=%d  expired_pct=%d  sum %% %s  mean %% %s' % (
        label, a['n'], a['win'], a['loss'], a['unfilled'], a['expired_pct'],
        fmt_pct(a['sum']), fmt_pct(a['mean'])))


def bucket_line(label, a):
    return '  %-9s n=%d  win=%d  loss=%d  unfilled=%d  expired_pct=%d  sum %% %s' % (
        label, a['n'], a['win'], a['loss'], a['unfilled'], a['expired_pct'], fmt_pct(a['sum']))


def pos_bucket(p):
    i = int(p / 0.25)
    if i < 0:
        i = 0
    if i > 3:
        i = 3
    return POS_BUCKETS[i]


def settlement_time(path, place_dt):
    """Settlement time = the exit candle in review.md, else the folder datetime.

    review.md (written by resolve_expired.py) carries the line
    'Exit: LOSS at 96.0 (candle 2026-01-01T11:00:00Z)'.
    The last outcome_candles.csv timestamp is the time the candle file was refreshed,
    not the moment the trade settled, so it is never used here.
    Returns (datetime or None, 'review' | 'folder' | 'none').
    """
    try:
        with open(os.path.join(path, 'review.md'), encoding='utf-8') as fh:
            m = EXIT_LINE_RE.search(fh.read())
        if m:
            try:
                return parse_iso(m.group(1)), 'review'
            except Exception:
                pass
    except (OSError, UnicodeDecodeError):
        pass
    if place_dt is not None:
        return place_dt, 'folder'
    return None, 'none'


def risk_anchor(row):
    """Entry price used as the R risk anchor, with its source.

    Priority: the simulated fill (entry.fill_price, written by the settlement
    engine) over the recorded resting-order price (entry.price) over the MARKET
    reference price (entry.ref_price). Returns (price, source) with source one of
    'fill_price', 'price', 'ref_price', or None when the folder records none.
    """
    if row.get('fill_price') is not None and row.get('fill_price') != 0:
        return row['fill_price'], 'fill_price'
    if row.get('entry') is not None and row.get('entry') != 0:
        return row['entry'], 'price'
    if row.get('ref_price') is not None and row.get('ref_price') != 0:
        return row['ref_price'], 'ref_price'
    return None


def is_ambiguous(path):
    """True when review.md carries the AMBIGUOUS data-quality marker (absent = not ambiguous)."""
    try:
        with open(os.path.join(path, 'review.md'), encoding='utf-8') as fh:
            return re.search(r'\bAMBIGUOUS\b', fh.read()) is not None
    except (OSError, UnicodeDecodeError):
        return False


def max_drawdown_r(points):
    """Max peak-to-trough drop of the cumulative R curve ordered by settlement time.

    points = (settlement_time, folder, r). None when fewer than two points.
    """
    if len(points) < 2:
        return None
    cum = peak = dd = 0.0
    for _, _, rv in sorted(points, key=lambda p: (p[0] is None, p[0], p[1])):
        cum += rv
        if cum > peak:
            peak = cum
        if peak - cum > dd:
            dd = peak - cum
    return dd


def run_check(root):
    problems = 0
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if name.startswith('.') or name.startswith('_') or not os.path.isdir(path):
            continue
        m = FOLDER_RE.match(name)
        if not m:
            print('BROKEN %s: malformed folder name' % name)
            problems += 1
            continue
        raw = None
        toml_path = os.path.join(path, 'trade.toml')
        if os.path.exists(toml_path):
            try:
                raw = read_trade_toml(toml_path)
                validate_trade(raw)
            except (TomlError, OSError, UnicodeDecodeError) as e:
                print('BROKEN %s: %s' % (name, e))
                problems += 1
                continue
        legacy = raw is not None and is_legacy_toml(raw)
        kind = parse_status(m.group('status'))[0]
        if kind == 'IDEA':
            print('IDEA %s: still IDEA' % name)
            problems += 1
            continue
        if kind in TERMINAL:
            need = REQUIRED_TERMINAL
        elif kind in ('PENDING', 'OPEN'):
            need = REQUIRED_LIVE
        else:
            need = REQUIRED_IDEA
        missing = [f for f in need if not os.path.exists(os.path.join(path, f))]
        if missing:
            if legacy:
                print('LEGACY %s: %s' % (name, ', '.join(missing)))
            else:
                print('MISSING %s: %s' % (name, ', '.join(missing)))
                problems += 1
    return 1 if problems else 0


def main():
    ap = argparse.ArgumentParser(description='Neutral evidence digest of the trade archive.')
    ap.add_argument('--root', default=REPO_ROOT,
                    help='repository root or trades directory (default: repo root inferred from scripts/)')
    ap.add_argument('--symbol', help='filter: one symbol')
    ap.add_argument('--side', type=str.upper, choices=['LONG', 'SHORT'], help='filter: one side')
    ap.add_argument('--type', dest='etype', type=str.upper, choices=list(ENTRY_TYPES), help='filter: one entry type')
    ap.add_argument('--limit', type=int, default=20, help='ROWS cap (default 20)')
    ap.add_argument('--fee-bps', type=int, default=10,
                    help='fee assumption in basis points of round trip per graded trade (default 10 = 0.10%%)')
    ap.add_argument('--check', action='store_true',
                    help='verify the per-stage file contract; exit 1 on real breakage')
    args = ap.parse_args()

    root = str(trades_root(args.root))

    rows = []
    for name, path, m in iter_trades(root):
        kind, pct = parse_status(m.group('status'))
        info = None
        fill_price = None
        toml_path = os.path.join(path, 'trade.toml')
        if os.path.exists(toml_path):
            try:
                raw = read_trade_toml(toml_path)
                info = validate_trade(raw)
            except (TomlError, OSError, UnicodeDecodeError) as e:
                print('warning: skip %s: %s' % (name, e), file=sys.stderr)
                continue
            fp = raw.get(('entry', 'fill_price'))
            if isinstance(fp, float):
                fill_price = fp
        place_at = info.get('place_at') if info else None
        dt_tok = m.group('dt')
        try:
            place_dt = parse_iso('%s:%s:00Z' % (dt_tok[:13], dt_tok[13:15]))
        except Exception:
            place_dt = None
        settle_dt, settle_src = settlement_time(path, place_dt)
        rows.append({
            'folder': name,
            'symbol': m.group('symbol'),
            'side': info['side'] if info else '-',
            'etype': info['etype'] if info else '-',
            'entry': info['price'] if info else None,
            'ref_price': info['ref_price'] if info else None,
            'fill_price': fill_price,
            'interval': info.get('interval') if info else None,
            'sl': info['sl'] if info else None,
            'place_at': place_at,
            'status': m.group('status'),
            'kind': kind,
            'pct': pct,
            'geom': read_pretrade_geometry(path, place_at),
            'settle': settle_dt,
            'settle_src': settle_src,
            'ambig': is_ambiguous(path),
        })

    if not rows:
        if args.check:
            print('CHECK')
            return run_check(root)
        print('error: no trade folders found in %s' % root, file=sys.stderr)
        return 1

    def r_rows(graded):
        out = []
        for r in graded:
            anchor = risk_anchor(r)
            if anchor is None:
                continue
            entry, src = anchor
            sl = r['sl']
            if sl is None:
                continue
            risk = abs(entry - sl) / entry * 100.0
            if risk <= 0:
                continue
            out.append((r, risk, r['pct'] / risk, src))
        return out

    def _r(v):
        return '-' if v is None else '%+.2f' % v

    fee = args.fee_bps / 100.0

    def headline_lines(group):
        settled = [r for r in group if r['kind'] in SETTLED]
        pcts = [r['pct'] for r in settled if r['pct'] is not None]
        total_sum = sum(pcts) if pcts else None
        total_mean = (sum(pcts) / len(pcts)) if pcts else None
        graded = [r for r in settled if r['pct'] is not None]
        r_vals = r_rows(graded)
        sum_r = sum(v[2] for v in r_vals) if r_vals else None
        mean_r = (sum_r / len(r_vals)) if r_vals else None
        net_sum = (total_sum - fee * len(graded)) if graded else None
        net_r_vals = [(r['pct'] - fee) / risk for r, risk, _, _ in r_vals]
        net_sum_r = sum(net_r_vals) if net_r_vals else None
        top5 = sorted((r['pct'] for r in graded), reverse=True)[:5]
        top5_sum = sum(top5) if top5 else None
        top5_share = (top5_sum / total_sum * 100.0) if (total_sum and top5_sum is not None) else None
        rvs = [v[2] for v in r_vals]
        fill_count = sum(1 for v in r_vals if v[3] == 'fill_price')
        price_count = sum(1 for v in r_vals if v[3] == 'price')
        ref_count = sum(1 for v in r_vals if v[3] == 'ref_price')
        gross_win = sum(rv for rv in rvs if rv > 0)
        gross_loss = -sum(rv for rv in rvs if rv < 0)
        pf = (gross_win / gross_loss) if gross_loss > 0 else None
        dd_points = [p for p in ((r['settle'], r['folder'], rv) for r, _, rv, _ in r_vals)
                     if p[0] is not None]
        dd = max_drawdown_r(dd_points)
        dd_excluded = len(rvs) - len(dd_points)
        lines = []
        lines.append('ARCHIVE  %d folders | %d settled | WIN %d  LOSS %d  EXPIRED %d (%s %d) | sum %% %s | mean %% %s' % (
            len(group), len(settled),
            sum(1 for r in settled if r['kind'] == 'WIN'),
            sum(1 for r in settled if r['kind'] == 'LOSS'),
            sum(1 for r in settled if r['kind'] == 'EXPIRED'),
            'EXPIRED+-%', sum(1 for r in settled if r['kind'] == 'EXPIRED_PCT'),
            fmt_pct(total_sum), fmt_pct(total_mean)))
        lines.append('R MULTIPLE  graded=%d  with risk=%d  sum R %s  mean R %s  (no entry price: %d)  (fill_price risk: %d)  (price risk: %d)  (ref_price risk: %d)' % (
            len(graded), len(r_vals), _r(sum_r), _r(mean_r),
            len(graded) - len(r_vals), fill_count, price_count, ref_count))
        lines.append('FEES  assumed %.2f%% round trip per graded trade (--fee-bps %d, n=%d) -> net %% %s  net R %s (n=%d)' % (
            fee, args.fee_bps, len(graded), fmt_pct(net_sum), _r(net_sum_r), len(net_r_vals)))
        lines.append('CONCENTRATION  top %d of %d graded = %s pts of %s pts (%s of total)' % (
            len(top5), len(graded),
            '-' if top5_sum is None else '%+.2f' % top5_sum,
            '-' if total_sum is None else '%+.2f' % total_sum,
            '-' if top5_share is None else '%.1f%%' % top5_share))
        lines.append('EXPECTANCY  mean R %s per graded trade (n=%d)' % (_r(mean_r), len(rvs)))
        lines.append('PROFIT FACTOR  %s  (gross win R %.2f / gross loss R %.2f, n=%d)' % (
            'n/a' if pf is None else '%.2f' % pf, gross_win, gross_loss, len(rvs)))
        lines.append('MAX DRAWDOWN  %s R peak-to-trough on the cumulative R curve by settlement time (n=%d)' % (
            'n/a' if dd is None else '%.2f' % dd, len(dd_points)))
        if dd_excluded:
            lines.append('  (%d of %d graded trades have no resolvable settlement time and are left out '
                         'of the curve)' % (dd_excluded, len(rvs)))
        return lines

    graded_all = [r for r in rows if r['kind'] in SETTLED and r['pct'] is not None]
    amb_graded = [r for r in graded_all if r['ambig']]
    clean_graded = [r for r in graded_all if not r['ambig']]
    n_amb = len(amb_graded)
    clean_group = [r for r in rows if not r['ambig']]

    print('CLEAN RESULTS  (excludes %d ambiguous graded trade%s)' % (
        n_amb, '' if n_amb == 1 else 's'))
    for line in headline_lines(clean_group):
        print(line)
    print()
    print('ALL RESULTS (includes %d ambiguous)' % n_amb)
    if n_amb == 0:
        print('  (no ambiguous graded outcomes in the archive; this block equals the CLEAN headline block)')
    for line in headline_lines(rows):
        print(line)

    r_vals = r_rows(graded_all)
    amb = amb_graded
    print('SAMPLE  n=%d clean graded trades; %s' % (
        len(clean_graded),
        'n is too small for statistical confidence (<30)' if len(clean_graded) < 30
        else 'at or above the 30-trade floor for weak confidence'))
    print('CAVEAT  FUNDING is not modelled; slippage and fees are, by the measured cost model '
          '(scripts/costs.py) for folders settled after 24 Dec 2026. There is no position-size '
          'field (one ticket = one full position).')

    print()
    print('BY SIDE')
    for label in ('LONG', 'SHORT'):
        sub = [r for r in rows if r['kind'] in SETTLED and r['side'] == label]
        if sub:
            print(full_line(label, agg(sub)))

    print()
    print('BY ENTRY TYPE')
    for label in ENTRY_TYPES:
        sub = [r for r in rows if r['kind'] in SETTLED and r['etype'] == label]
        if sub:
            print(full_line(label, agg(sub)))

    geo_rows = [r for r in rows if r['kind'] in SETTLED and r['geom']]
    print()
    print('BY RANGE POSITION (settled)')
    for bk in POS_BUCKETS:
        sub = [r for r in geo_rows if pos_bucket(r['geom']['pos']) == bk]
        print(bucket_line(bk, agg(sub)))
    print('  (no geometry) n=%d' % (len([r for r in rows if r['kind'] in SETTLED]) - len(geo_rows)))

    print()
    print('BY HTF SIGN')
    for label, pred in (('<0', lambda g: g['htf_ret'] < 0), ('>=0', lambda g: g['htf_ret'] >= 0)):
        sub = [r for r in geo_rows if pred(r['geom'])]
        print(bucket_line(label, agg(sub)))

    print()
    print('BY LTF SIGN')
    for label, pred in (('<0', lambda g: g['ltf_ret'] < 0), ('>=0', lambda g: g['ltf_ret'] >= 0)):
        sub = [r for r in geo_rows if pred(r['geom'])]
        print(bucket_line(label, agg(sub)))

    print()
    print('R MULTIPLE PER SETTLED TRADE (R = result% / risk%)')
    for r, risk, rv, src in sorted(r_vals, key=lambda x: x[0]['folder']):
        if src == 'fill_price':
            note = '  [risk from fill_price]'
        elif src == 'ref_price':
            note = '  [risk from entry.ref_price]'
        else:
            note = ''
        print('  %-48s %s  R %s  (risk %.2f%%, result %s)%s' % (
            r['folder'], r['side'], _r(rv), risk, fmt_pct(r['pct']), note))
    if graded_all and len(graded_all) > len(r_vals):
        print('  (%d graded trades without a fill_price, entry price or ref_price have no R)' % (
            len(graded_all) - len(r_vals)))
    print('AMBIGUITY  graded outcomes marked AMBIGUOUS in review.md: %d of %d (n=%d)' % (
        len(amb), len(graded_all), len(graded_all)))

    settled = [r for r in rows if r['kind'] in SETTLED]

    sym = args.symbol.upper() if args.symbol else None
    if sym:
        sub = [r for r in settled if r['symbol'] == sym]
        a = agg(sub)
        print()
        print('SYMBOL %s  n=%d  win=%d  loss=%d  unfilled=%d  expired_pct=%d  sum %% %s' % (
            sym, a['n'], a['win'], a['loss'], a['unfilled'], a['expired_pct'], fmt_pct(a['sum'])))

    if sym or args.side or args.etype:
        filt = []
        if sym:
            filt.append('symbol=' + sym)
        if args.side:
            filt.append('side=' + args.side)
        if args.etype:
            filt.append('type=' + args.etype)
        sub = [r for r in rows
               if (sym is None or r['symbol'] == sym)
               and (args.side is None or r['side'] == args.side)
               and (args.etype is None or r['etype'] == args.etype)]
        sub.sort(key=lambda r: r['folder'], reverse=True)
        print()
        print('ROWS (filters: %s)' % '  '.join(filt))
        keep = args.limit if args.limit > 0 else 0
        for r in sub[:keep]:
            print('%s  %s  %s' % (r['folder'], r['status'], fmt_pct(r['pct'])))

    if args.check:
        print()
        print('CHECK')
        return run_check(root)
    return 0


if __name__ == '__main__':
    sys.exit(main())
