#!/usr/bin/env python3
'''finalize.py: the only legal way to end an agent run on an IDEA folder.

  finalize.py [--root ROOT] FOLDER --side LONG|SHORT --type MARKET|LIMIT|STOP|STOP_MARKET [--price P] [--ref-price R] --interval I --chart-interval CI --tp X --sl Y

--price is required for LIMIT / STOP / STOP_MARKET; --ref-price is required for MARKET and is
persisted to trade.toml as entry.ref_price so an R multiple can be computed for a MARKET fill.

Takes the decision as parameters, checks the ticket is well formed (levels on the correct sides,
valid datetime shape, no incompatible flags), writes trade.toml, then calls set_status.py so the
folder becomes PENDING (LIMIT/STOP/STOP_MARKET) or OPEN (MARKET). Prints the BRIEF block on
stdout. Says nothing about the size of the numbers.
'''
import argparse
import datetime
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from journal import (ASTER_INTERVALS, DATETIME, ENTRY_TYPES, FOLDER_RE, NL,  # noqa: E402
                     REPO_ROOT, TomlError, die, num, read_trade_toml, trades_root,
                     validate_trade)

PREFIX = 'FINALIZE FAILED: '


def q(s):
    return chr(34) + s + chr(34)


def pct(a, b):
    return (a - b) / b * 100.0


def resolve(root, folder):
    path = folder if os.path.isdir(folder) else os.path.join(root, folder)
    if not os.path.isdir(path):
        die('folder not found: ' + folder, PREFIX)
    name = os.path.basename(os.path.normpath(path))
    m = FOLDER_RE.match(name)
    if not m or m.group('status') != 'IDEA':
        die('%s is not an IDEA folder' % name, PREFIX)
    return os.path.normpath(path), name, m.group('symbol')


def main():
    ap = argparse.ArgumentParser(description='Finish an IDEA folder: PENDING (resting order) or OPEN (market).')
    ap.add_argument('--root', default=REPO_ROOT,
                    help='repository root or trades directory (default: repo root inferred from scripts/)')
    ap.add_argument('folder')
    ap.add_argument('--side', type=str.upper, choices=['LONG', 'SHORT'], required=True)
    ap.add_argument('--type', dest='etype', type=str.upper, choices=list(ENTRY_TYPES), required=True)
    ap.add_argument('--price', type=float)
    ap.add_argument('--ref-price', dest='ref_price', type=float,
                    help='current market reference price; required for MARKET (validates levels, ' +
                         'is persisted as entry.ref_price, prints %%)')
    ap.add_argument('--interval', required=True,
                    help='candle interval for settlement, one of: ' + ', '.join(ASTER_INTERVALS))
    ap.add_argument('--chart-interval', dest='chart_interval', required=True,
                    help='candle interval of the chart the user showed, one of: ' +
                         ', '.join(ASTER_INTERVALS))
    ap.add_argument('--tp', type=float, required=True, help='take-profit level')
    ap.add_argument('--sl', type=float, required=True, help='stop-loss level')
    a = ap.parse_args()
    if a.interval not in ASTER_INTERVALS:
        die('--interval must be one of %s (got %r)' % (', '.join(ASTER_INTERVALS), a.interval), PREFIX)
    if a.chart_interval not in ASTER_INTERVALS:
        die('--chart-interval must be one of %s (got %r)' % (
            ', '.join(ASTER_INTERVALS), a.chart_interval), PREFIX)
    path, name, symbol = resolve(str(trades_root(a.root)), a.folder)
    root = os.path.dirname(os.path.abspath(path))
    toml_path = os.path.join(path, 'trade.toml')

    if a.etype != 'MARKET' and a.price is None:
        die('%s needs --price' % a.etype, PREFIX)
    if a.etype == 'MARKET' and a.price is not None:
        die('MARKET must not have --price (use --ref-price)', PREFIX)
    if a.etype == 'MARKET' and a.ref_price is None:
        die('MARKET needs --ref-price (the current market price the levels are checked against)', PREFIX)
    now = datetime.datetime.now(datetime.timezone.utc)
    place_at = now.strftime('%Y-%m-%dT%H:%M:%SZ')
    # schedule = place_at only: a ticket has no clock at all.
    up = a.side == 'LONG'
    if (a.sl >= a.tp) if up else (a.tp >= a.sl):
        die('tp and sl are on the wrong sides of each other for a ' + a.side, PREFIX)
    check_px = a.price if a.price is not None else a.ref_price
    if check_px is not None:  # always set: --price for resting orders, --ref-price for MARKET
        if (a.sl >= check_px) if up else (check_px >= a.sl):
            die('sl is on the wrong side of entry price for a ' + a.side, PREFIX)
        if not ((a.sl < check_px < a.tp) if up else (a.tp < check_px < a.sl)):
            die('entry price must sit between sl and tp', PREFIX)

    lines = ['# trade.toml: written by finalize.py, do not edit by hand',
             'symbol   = ' + q(symbol), 'side     = ' + q(a.side), '',
             '[entry]', 'type     = ' + q(a.etype),
             'interval = ' + q(a.interval),
             'chart_interval = ' + q(a.chart_interval)]
    if a.price is not None:
        lines.append('price    = ' + num(a.price))
    if a.ref_price is not None:
        lines.append('ref_price = ' + num(a.ref_price))
    lines += ['', '[exit]', 'tp       = ' + num(a.tp), 'sl       = ' + num(a.sl)]
    lines += ['', '[schedule]', 'place_at  = ' + place_at]
    lines.append('')
    with open(toml_path, 'w', encoding='utf-8') as fh:
        fh.write(NL.join(lines))
    try:
        validate_trade(read_trade_toml(toml_path))
    except (TomlError, OSError) as e:
        die('generated trade.toml is invalid: %s' % e, PREFIX)
    status = 'OPEN' if a.etype == 'MARKET' else 'PENDING'
    note = '%s order via finalize.py' % a.etype.lower()

    res = subprocess.run([sys.executable, os.path.join(HERE, 'set_status.py'), '--root', root,
                          name, status, '--note', note],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    if res.returncode != 0:
        die('set_status.py refused: ' + res.stderr.strip(), PREFIX)
    newname = res.stdout.strip().split(' -> ')[-1]
    if os.path.isdir(os.path.join(root, name)) or not os.path.isdir(os.path.join(root, newname)):
        die('folder rename did not happen as expected', PREFIX)

    ref = a.price if a.price is not None else a.ref_price
    entry = '@ ' + num(a.price) if a.price is not None else (
        '@ market (~%s)' % num(a.ref_price) if a.ref_price is not None else '@ market')
    out = ['%s  %s  %s %s' % (symbol, a.side, a.etype, entry)]
    sgn = 1 if up else -1
    parts = []
    if ref is not None:
        parts.append('TP %s (%+.2f%%)' % (num(a.tp), sgn * pct(a.tp, ref)))
    else:
        parts.append('TP %s' % num(a.tp))
    if ref is not None:
        parts.append('SL %s (%+.2f%%)' % (num(a.sl), sgn * pct(a.sl, ref)))
    else:
        parts.append('SL %s' % num(a.sl))
    out.append('   '.join(parts))
    out.append('Place %s' % place_at)
    out.append('Status: %s   Folder: %s' % (status, newname))
    print(NL.join(out))


if __name__ == '__main__':
    main()
