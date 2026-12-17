#!/usr/bin/env python3
'''book_review.py: stage 0 of every run - what is to be done with the live book.

  book_review.py [--root ROOT] [--now T]

Reads every PENDING / OPEN folder, replays its own outcome_candles.csv (the run must
refresh that file from place_at to now) and prints one line per folder carrying the
action:

  SETTLE   the bracket has resolved (tp or sl printed)   -> resolve_expired.py FOLDER
  FILLED   the order is in the money and the folder still says PENDING
                                                         -> set_status.py FOLDER OPEN
  CANCEL   the entry never filled and the ticket's own SL has already printed: the
           setup is void                                   -> cancel the order on the UI
  KEEP     nothing to do
  CANDLES  outcome_candles.csv is missing or stale        -> fetch place_at .. now

There is no clock anywhere in this file.  Every action is a price event, never a time
event: an untouched order whose invalidation level printed filled later and lost 6
times out of 8 in this journal's own archive (-5.77R), while the untouched orders whose
invalidation never printed filled later and won 3 out of 4 (+4.68R).
'''
import argparse
import contextlib
import datetime
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'trades'))
sys.path.insert(0, HERE)
from resolve_expired import load_candles, load_trade, replay, ts  # noqa: E402
from set_status import FOLDER_RE  # noqa: E402
from stats import REVIEW_DAYS  # noqa: E402

UTC = datetime.timezone.utc


def fmt(x):
    if x is None:
        return '-'
    return ('%.10f' % x).rstrip('0').rstrip('.')


def sl_printed(candles, info, since):
    up = info['side'] == 'LONG'
    sl = info['sl']
    for c in candles:
        if c[0] < since:
            continue
        if (c[3] <= sl) if up else (c[2] >= sl):
            return True
    return False


def review_one(path, now):
    info = load_trade(path)
    place = info['place_at']
    age_h = (now - place).total_seconds() / 3600.0
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            candles, step = load_candles(path, place, now)
    except SystemExit:
        return dict(action='CANDLES', text='outcome_candles.csv missing or stale (fetch place_at .. now)',
                    info=info, age_h=age_h)
    res = replay(info, candles)
    spot = candles[-1][4]
    if res['kind'] == 'WIN':
        return dict(action='SETTLE', text='TP printed -> resolve_expired.py -> %s' % ('WIN+%.2f%%' % abs(res['pct'])),
                    info=info, age_h=age_h)
    if res['kind'] == 'LOSS':
        return dict(action='SETTLE', text='SL printed -> resolve_expired.py -> %s' % ('LOSS-%.2f%%' % abs(res['pct'])),
                    info=info, age_h=age_h)
    if res['kind'] == 'EXPIRED_PCT':
        act = 'FILLED' if os.path.basename(path).startswith('PENDING') else 'KEEP'
        tail = (' -> set_status.py OPEN' if act == 'FILLED' else '')
        return dict(action=act,
                    text='filled, open, marked %+.2f%% (spot %s)%s' % (res['pct'], fmt(spot), tail),
                    info=info, age_h=age_h)
    # untouched
    if sl_printed(candles, info, place):
        return dict(action='CANCEL', text='untouched and the SL level %s has already printed -> the setup is void'
                                          % fmt(info['sl']), info=info, age_h=age_h)
    dist = abs(info['price'] - spot) / spot * 100.0 if info['price'] else 0.0
    horizon = place + datetime.timedelta(days=REVIEW_DAYS)
    stale = ' (past the %dd review horizon: call it stale)' % REVIEW_DAYS if horizon <= now else ''
    return dict(action='KEEP', text='untouched, spot %s, entry %.2f%% away%s' % (fmt(spot), dist, stale),
                info=info, age_h=age_h)


def main():
    ap = argparse.ArgumentParser(description='Stage 0: the live book, and what to do with it.')
    ap.add_argument('--root', default=ROOT)
    ap.add_argument('--now')
    a = ap.parse_args()
    now = datetime.datetime.fromisoformat(a.now.replace('Z', '+00:00')) if a.now else datetime.datetime.now(UTC)
    if now.tzinfo is None:
        now = now.replace(tzinfo=UTC)
    root = os.path.abspath(a.root)
    rows = []
    for name in sorted(os.listdir(root)):
        m = FOLDER_RE.match(name)
        if not m or m.group('status') not in ('PENDING', 'OPEN'):
            continue
        path = os.path.join(root, name)
        if not os.path.isdir(path):
            continue
        r = review_one(path, now)
        rows.append((r, name))
    rows.sort(key=lambda x: x[0]['info']['place_at'])
    n_open = sum(1 for r, n in rows if n.startswith('OPEN'))
    print('BOOK %s   pending %d . open %d' % (ts(now), len(rows) - n_open, n_open))
    for r, name in rows:
        i = r['info']
        print('%-9s %-5s %-11s %-12s TP %-10s SL %-10s %5.1fh  %-8s %s' % (
            i['symbol'], i['side'], i['etype'], fmt(i['price']) if i['price'] else 'market',
            fmt(i['tp']), fmt(i['sl']), r['age_h'], r['action'], r['text']))
    if not rows:
        print('(empty book)')


if __name__ == '__main__':
    main()
