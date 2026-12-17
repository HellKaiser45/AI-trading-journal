#!/usr/bin/env python3
'''casebook.py: neutral, read-only evidence digest of the trade archive (stdlib only, Python >= 3.8).

  casebook.py [--root ROOT] [--symbol SYM] [--side LONG|SHORT] [--type MARKET|LIMIT|STOP|STOP_MARKET]
              [--limit N] [--check]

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
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from journal import (ENTRY_TYPES, FOLDER_RE, REPO_ROOT, REQUIRED_IDEA,  # noqa: E402
                     REQUIRED_LIVE, REQUIRED_TERMINAL, TERMINAL, TomlError, fmt_pct,
                     is_legacy_toml, iter_trades, parse_status, read_pretrade_geometry,
                     read_trade_toml, trades_root, validate_trade)

SETTLED = ('WIN', 'LOSS', 'EXPIRED_PCT', 'EXPIRED')
POS_BUCKETS = ('0.00-0.25', '0.25-0.50', '0.50-0.75', '0.75-1.00')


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
    ap.add_argument('--check', action='store_true',
                    help='verify the per-stage file contract; exit 1 on real breakage')
    args = ap.parse_args()

    root = str(trades_root(args.root))

    rows = []
    for name, path, m in iter_trades(root):
        kind, pct = parse_status(m.group('status'))
        info = None
        toml_path = os.path.join(path, 'trade.toml')
        if os.path.exists(toml_path):
            try:
                info = validate_trade(read_trade_toml(toml_path))
            except (TomlError, OSError, UnicodeDecodeError) as e:
                print('warning: skip %s: %s' % (name, e), file=sys.stderr)
                continue
        place_at = info.get('place_at') if info else None
        rows.append({
            'folder': name,
            'symbol': m.group('symbol'),
            'side': info['side'] if info else '-',
            'etype': info['etype'] if info else '-',
            'entry': info['price'] if info else None,
            'sl': info['sl'] if info else None,
            'place_at': place_at,
            'status': m.group('status'),
            'kind': kind,
            'pct': pct,
            'geom': read_pretrade_geometry(path, place_at),
        })

    if not rows:
        if args.check:
            print('CHECK')
            return run_check(root)
        print('error: no trade folders found in %s' % root, file=sys.stderr)
        return 1

    settled = [r for r in rows if r['kind'] in SETTLED]
    settled_pct = [r['pct'] for r in settled if r['pct'] is not None]
    total_sum = sum(settled_pct) if settled_pct else None
    total_mean = (sum(settled_pct) / len(settled_pct)) if settled_pct else None

    print('ARCHIVE  %d folders | %d settled | WIN %d  LOSS %d  EXPIRED %d (%s %d) | sum %% %s | mean %% %s' % (
        len(rows), len(settled),
        sum(1 for r in settled if r['kind'] == 'WIN'),
        sum(1 for r in settled if r['kind'] == 'LOSS'),
        sum(1 for r in settled if r['kind'] == 'EXPIRED'),
        'EXPIRED+-%', sum(1 for r in settled if r['kind'] == 'EXPIRED_PCT'),
        fmt_pct(total_sum), fmt_pct(total_mean)))

    graded = [r for r in settled if r['pct'] is not None]
    r_vals = []
    for r in graded:
        entry, sl = r['entry'], r['sl']
        if entry is None or entry == 0:
            continue
        risk = abs(entry - sl) / entry * 100.0
        if risk <= 0:
            continue
        r_vals.append((r, risk, r['pct'] / risk))
    sum_r = sum(v[2] for v in r_vals) if r_vals else None
    mean_r = (sum_r / len(r_vals)) if r_vals else None
    fee = 0.10
    net_sum = (total_sum - fee * len(graded)) if graded else None
    net_r_vals = [(r['pct'] - fee) / risk for r, risk, _ in r_vals]
    net_sum_r = sum(net_r_vals) if net_r_vals else None
    top5 = sorted((r['pct'] for r in graded), reverse=True)[:5]
    top5_sum = sum(top5) if top5 else None
    top5_share = (top5_sum / total_sum * 100.0) if (total_sum and top5_sum is not None) else None

    def _r(v):
        return '-' if v is None else '%+.2f' % v

    print('R MULTIPLE  graded=%d  with risk=%d  sum R %s  mean R %s  (no entry price: %d)' % (
        len(graded), len(r_vals), _r(sum_r), _r(mean_r), len(graded) - len(r_vals)))
    print('FEES  assumed 0.10%% round trip per graded trade (n=%d) -> net %% %s  net R %s (n=%d)' % (
        len(graded), fmt_pct(net_sum), _r(net_sum_r), len(net_r_vals)))
    print('CONCENTRATION  top %d of %d graded = %s pts of %s pts (%s of total)' % (
        len(top5), len(graded),
        '-' if top5_sum is None else '%+.2f' % top5_sum,
        '-' if total_sum is None else '%+.2f' % total_sum,
        '-' if top5_share is None else '%.1f%%' % top5_share))

    print()
    print('BY SIDE')
    for label in ('LONG', 'SHORT'):
        sub = [r for r in settled if r['side'] == label]
        if sub:
            print(full_line(label, agg(sub)))

    print()
    print('BY ENTRY TYPE')
    for label in ENTRY_TYPES:
        sub = [r for r in settled if r['etype'] == label]
        if sub:
            print(full_line(label, agg(sub)))

    geo_rows = [r for r in settled if r['geom']]
    print()
    print('BY RANGE POSITION (settled)')
    for bk in POS_BUCKETS:
        sub = [r for r in geo_rows if pos_bucket(r['geom']['pos']) == bk]
        print(bucket_line(bk, agg(sub)))
    print('  (no geometry) n=%d' % (len(settled) - len(geo_rows)))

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
    for r, risk, rv in sorted(r_vals, key=lambda x: x[0]['folder']):
        print('  %-48s %s  R %s  (risk %.2f%%, result %s)' % (
            r['folder'], r['side'], _r(rv), risk, fmt_pct(r['pct'])))
    if graded and len(graded) > len(r_vals):
        print('  (%d graded trades without a recorded entry price have no R)' % (len(graded) - len(r_vals)))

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
