#!/usr/bin/env python3
'''book_review.py: stage 0 of every run - what is to be done with the live book.

  book_review.py [--root ROOT] [--now T]

Reads every PENDING / OPEN folder, replays its own outcome_candles.csv (the run must
refresh that file from place_at to now) and prints one line per folder carrying the
verdict:

  SETTLE   tp or sl printed                              -> resolve_expired.py FOLDER
  FILLED   the entry printed and the folder still says PENDING
                                                         -> set_status.py FOLDER OPEN
  CLOSE    LIMIT only: the order was never touched and the ticket's own TP has already
           printed in the window                         -> set_status.py FOLDER EXPIRED
           (an untouched STOP / STOP_MARKET is always KEEP: pulling a stop order is not
           a meaningful action)
  KEEP     nothing to do: untouched, or open and unresolved
  BROKEN   the folder cannot be read, or the journal says OPEN while the candles never
           reach the entry price                        -> check by hand

No verdict is a clock event: every verdict is a price event or a read failure. The
elapsed age_h column is printed for the user's information only and triggers nothing.

This script only reads price. Ending a live folder on your own judgement - after the
stage-0 market read (candles in the ticket's window, chart shape, positioning, news) -
is a separate door and a separate script: exit_now.py [--root ROOT] FOLDER --note TEXT
(PENDING -> EXPIRED, OPEN -> EXPIRED+X.XX% / EXPIRED-X.XX%). KEEP here means "nothing
to do by price", not "leave it alone".'''
import argparse
import contextlib
import datetime
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from journal import (REPO_ROOT, iter_trades, load_trade, num, parse_iso,  # noqa: E402
                     sl_crossed, status_of, tp_crossed, trades_root, ts)
from resolve_expired import PREFIX, load_candles, replay  # noqa: E402

UTC = datetime.timezone.utc


def review_one(path, now, status):
    info = load_trade(path)
    place = info['place_at']
    age_h = (now - place).total_seconds() / 3600.0
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        try:
            candles, step = load_candles(path, place, now)
        except SystemExit:
            raw = err.getvalue().strip()
            if raw.startswith(PREFIX):
                raw = raw[len(PREFIX):]
            reason = raw.splitlines()[0] if raw else 'outcome_candles.csv is unreadable'
            return dict(verdict='BROKEN', info=info, status=status, age_h=age_h, text=reason)
    res = replay(info, candles, costed=True)
    kind = res['kind']
    spot = candles[-1][4]
    side = info['side']

    if kind in ('WIN', 'LOSS'):
        return dict(verdict='SETTLE', info=info, status=status, age_h=age_h,
                    text='%s printed -> resolve_expired.py -> %s' % (
                        'TP' if kind == 'WIN' else 'SL', status_of(res)))
    if kind == 'CLOSE':
        return dict(verdict='CLOSE', info=info, status=status, age_h=age_h,
                    text='TP printed at %s without a fill; order is stale -> set_status.py EXPIRED'
                         % ts(candles[res['tp_i']][0]))
    if kind == 'OPEN':
        if status == 'PENDING':
            return dict(verdict='FILLED', info=info, status=status, age_h=age_h,
                        text='entry printed, marked %+.2f%% (spot %s) -> set_status.py OPEN'
                             % (res['pct'], num(spot)))
        extra = ''
        if sl_crossed(candles[-1], side, info['sl']):
            extra = ' (the last candle already crossed the SL %s)' % num(info['sl'])
        return dict(verdict='KEEP', info=info, status=status, age_h=age_h,
                    text='open, marked %+.2f%% (spot %s)%s' % (res['pct'], num(spot), extra))

    # kind == 'UNFILLED'
    if status == 'OPEN':
        return dict(verdict='BROKEN', info=info, status=status, age_h=age_h,
                    text='journal says OPEN but the candles never reach the entry price %s'
                         % num(info['price']))
    if info['etype'] == 'MARKET':
        entry = 'market'
    else:
        dist = abs(info['price'] - spot) / spot * 100.0
        entry = 'entry %.2f%% away' % dist
    return dict(verdict='KEEP', info=info, status=status, age_h=age_h,
                text='untouched, spot %s, %s' % (num(spot), entry))


def main():
    ap = argparse.ArgumentParser(description='Stage 0: the live book, and what to do with it.')
    ap.add_argument('--root', default=REPO_ROOT,
                    help='repository root or trades directory (default: repo root inferred from scripts/)')
    ap.add_argument('--now')
    a = ap.parse_args()
    now = parse_iso(a.now) if a.now else datetime.datetime.now(UTC)
    root = str(trades_root(a.root))

    rows = []
    for name, path, m in iter_trades(root):
        status = m.group('status')
        if status not in ('PENDING', 'OPEN'):
            continue
        try:
            r = review_one(path, now, status)
        except (Exception, SystemExit) as e:
            r = dict(verdict='BROKEN', info=None, status=status, age_h=None,
                     text=str(e) or e.__class__.__name__)
        r['name'] = name
        r['symbol'] = r['info']['symbol'] if r['info'] else m.group('symbol')
        rows.append(r)

    rows.sort(key=lambda r: (r['info']['place_at'] if r['info']
                             else datetime.datetime.min.replace(tzinfo=UTC), r['name']))
    n_open = sum(1 for r in rows if r['status'] == 'OPEN' or r['verdict'] in ('FILLED', 'SETTLE'))
    print('BOOK %s   pending %d . open %d' % (ts(now), len(rows) - n_open, n_open))
    for r in rows:
        i = r['info']
        if i is None:
            print('%s  BROKEN  %s' % (r['symbol'], r['text']))
            continue
        print('%-9s %-5s %-11s %-12s TP %-10s SL %-10s %5.1fh  %-8s %s' % (
            i['symbol'], i['side'], i['etype'], num(i['price']) if i['price'] else 'market',
            num(i['tp']), num(i['sl']), r['age_h'], r['verdict'], r['text']))
    if not rows:
        print('(empty book)')
    # BROKEN is reported in-band; the BOOK block itself is a successful run.
    return 0


if __name__ == '__main__':
    sys.exit(main())
