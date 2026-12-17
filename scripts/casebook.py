#!/usr/bin/env python3
'''casebook.py: neutral, read-only evidence digest of the trade archive (stdlib only, Python >= 3.8).

  casebook.py [--root ROOT] [--symbol SYM] [--side LONG|SHORT] [--type MARKET|LIMIT|STOP|STOP_MARKET]
              [--entry P] [--spot S] [--tp X] [--sl Y] [--pos F] [--htf F] [--ltf F] [--limit N]

Counts and lists past folders: totals, per side, per entry type, per range position,
per HTF/LTF sign, one symbol slice, and the archive rows nearest to a candidate feature
vector. Writes nothing; no judgement is attached to any line.
'''
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'trades'))
sys.path.insert(0, HERE)
from set_status import FOLDER_RE  # noqa: E402
from stats import ENTRY_TYPES, TomlError, parse_status, read_pretrade_geometry, read_trade_toml, validate_trade  # noqa: E402

SETTLED = ('WIN', 'LOSS', 'EXPIRED_PCT', 'EXPIRED')
POS_BUCKETS = ('0.00-0.25', '0.25-0.50', '0.50-0.75', '0.75-1.00')


def warn(msg):
    print('warning: ' + msg, file=sys.stderr)


def num(x):
    s = ('%.10f' % x).rstrip('0')
    return s + '0' if s.endswith('.') else s


def fmt_pct(v):
    return '-' if v is None else '%+.2f%%' % v


def agg(rows):
    filled = [r['pct'] for r in rows if r['pct'] is not None]
    return {
        'n': len(rows),
        'win': sum(1 for r in rows if r['kind'] == 'WIN'),
        'loss': sum(1 for r in rows if r['kind'] == 'LOSS'),
        'unfilled': sum(1 for r in rows if r['kind'] == 'EXPIRED'),
        'sum': sum(filled) if filled else None,
        'mean': (sum(filled) / len(filled)) if filled else None,
    }


def full_line(label, a):
    return '  %-6s n=%d  win=%d  loss=%d  unfilled=%d  sum %% %s  mean %% %s' % (
        label, a['n'], a['win'], a['loss'], a['unfilled'], fmt_pct(a['sum']), fmt_pct(a['mean']))


def bucket_line(label, a):
    return '  %-9s n=%d  win=%d  loss=%d  sum %% %s' % (
        label, a['n'], a['win'], a['loss'], fmt_pct(a['sum']))


def pos_bucket(p):
    i = int(p / 0.25)
    if i < 0:
        i = 0
    if i > 3:
        i = 3
    return POS_BUCKETS[i]


def main():
    ap = argparse.ArgumentParser(description='Neutral evidence digest of the trade archive.')
    ap.add_argument('--root', default=ROOT, help='journal root (default: trades/ next to scripts/)')
    ap.add_argument('--symbol')
    ap.add_argument('--side', type=str.upper, choices=['LONG', 'SHORT'])
    ap.add_argument('--type', dest='etype', type=str.upper, choices=list(ENTRY_TYPES))
    ap.add_argument('--entry', type=float)
    ap.add_argument('--spot', type=float)
    ap.add_argument('--tp', type=float)
    ap.add_argument('--sl', type=float)
    ap.add_argument('--pos', type=float)
    ap.add_argument('--htf', type=float)
    ap.add_argument('--ltf', type=float)
    ap.add_argument('--limit', type=int, default=8)
    args = ap.parse_args()

    root = args.root
    if not os.path.isdir(root):
        print('error: ROOT not found: %s' % root, file=sys.stderr)
        return 1

    rows = []
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if name.startswith('.') or name.startswith('_') or not os.path.isdir(path):
            continue
        m = FOLDER_RE.match(name)
        if not m:
            warn('skip %s: malformed folder name' % name)
            continue
        kind, pct = parse_status(m.group('status'))
        info = None
        toml_path = os.path.join(path, 'trade.toml')
        if os.path.exists(toml_path):
            try:
                info = validate_trade(read_trade_toml(toml_path))
            except (TomlError, OSError, UnicodeDecodeError) as e:
                warn('skip %s: %s' % (name, e))
                continue
        place_at = info.get('place_at') if info else None
        rows.append({
            'folder': name,
            'symbol': m.group('symbol'),
            'side': info['side'] if info else '-',
            'etype': info['etype'] if info else '-',
            'price': info.get('price') if info else None,
            'tp': info.get('tp') if info else None,
            'sl': info.get('sl') if info else None,
            'place_at': place_at,
            'status': m.group('status'),
            'kind': kind,
            'pct': pct,
            'geom': read_pretrade_geometry(path, place_at),
        })

    if not rows:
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

    if args.symbol:
        sym = args.symbol.upper()
        sub = [r for r in settled if r['symbol'] == sym]
        a = agg(sub)
        print()
        print('SYMBOL %s  n=%d  win=%d  loss=%d  unfilled=%d  sum %% %s' % (
            sym, a['n'], a['win'], a['loss'], a['unfilled'], fmt_pct(a['sum'])))

    if args.side or args.etype or args.entry is not None or args.pos is not None \
            or args.htf is not None or args.ltf is not None:
        cand_dist = None
        if args.entry is not None:
            if args.spot is not None and args.spot > 0:
                cand_dist = abs(args.entry - args.spot) / args.spot * 100.0
            else:
                warn('--entry given without --spot: using candidate distance 0.0')
                cand_dist = 0.0
        scored = []
        for r in geo_rows:
            g = r['geom']
            d = 0.0
            if args.side and args.side != r['side']:
                d += 3.0
            if args.etype and args.etype != r['etype']:
                d += 1.0
            if args.entry is not None:
                row_dist = 0.0
                if r['etype'] != 'MARKET' and r['price'] is not None and g['spot'] > 0:
                    row_dist = abs(r['price'] - g['spot']) / g['spot'] * 100.0
                d += abs(cand_dist - row_dist)
            if args.pos is not None:
                d += abs(args.pos - g['pos']) / 0.25
            if args.htf is not None:
                d += abs(args.htf - g['htf_ret']) / 3.0
            if args.ltf is not None:
                d += abs(args.ltf - g['ltf_ret']) / 1.5
            scored.append((d, r))
        scored.sort(key=lambda x: x[0])
        print()
        print('NEAREST')
        keep = args.limit if args.limit > 0 else 0
        for d, r in scored[:keep]:
            g = r['geom']
            if r['etype'] == 'MARKET':
                entry = 'MKT'
            elif r['price'] is not None:
                entry = num(r['price'])
            else:
                entry = '-'
            print('  d=%.2f  %s  %s %s entry %s  TP %s SL %s  Pos %.2f  HTF %s  LTF %s  ->  %s' % (
                d, r['folder'], r['side'], r['etype'], entry,
                '-' if r['tp'] is None else num(r['tp']),
                '-' if r['sl'] is None else num(r['sl']),
                g['pos'], fmt_pct(g['htf_ret']), fmt_pct(g['ltf_ret']), r['status']))
        print('  of %d settled rows with geometry; nearest-first; no judgement attached' % len(scored))

    return 0


if __name__ == '__main__':
    sys.exit(main())
