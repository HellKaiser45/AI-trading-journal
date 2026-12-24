#!/usr/bin/env python3
'''exit_now.py: the agent's discretionary exit from a live folder (stage 0).

  exit_now.py [--root ROOT] FOLDER --note TEXT [--now T] [--dry-run]

Stage 0 normally waits for price: TP or SL prints and resolve_expired.py settles the
folder. This script is the other door, and it is a judgement, never a clock. The run
makes it after the market read of the live book (the tape, the chart shape inside the
window, the news on the symbol): a ticket is not a law, it can be ended early.

  PENDING -> EXPIRED          the resting order is pulled before it filled. No position
                              was ever held, so the folder carries no %
  OPEN    -> EXPIRED+X.XX%    the live position is closed at market at the last close of
           | EXPIRED-X.XX%    outcome_candles.csv, cost-adjusted: the entry fill the
                              venue would have got, a taker exit (4.0 bps fee + 3.3 bps
                              measured taker exit slippage; scripts/costs.py)

--note is the reason and it is required: it is written into review.md, which is the only
place a close reason lives. The script refuses:

  - a folder whose bracket has already resolved (SETTLE: resolve_expired.py settles that),
  - a PENDING folder whose entry has already printed (set_status.py FOLDER OPEN first).

It writes review.md (and entry.fill_price for an OPEN folder), renames the folder through
set_status.py and prints the new name. recap.md stays the agent's to write, this run.
'''
import argparse
import datetime
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import costs  # noqa: E402
from journal import (FOLDER_RE, NL, REPO_ROOT, TomlError, die, load_trade, num,  # noqa: E402
                     parse_iso, trades_root, ts)
from resolve_expired import (PREFIX, _dur, _gap_issues, load_candles, replay,  # noqa: E402
                             set_status, write_fill_price, write_review)

UTC = datetime.timezone.utc


def expired_status(pct):
    """EXPIRED+X.XX% / EXPIRED-X.XX% - the folder status of a discretionary close."""
    return 'EXPIRED%s%.2f%%' % ('+' if pct >= 0 else '-', abs(pct))


def quality_lines(candles, step, first_gap, had_interval):
    lines = []
    if first_gap and first_gap.total_seconds() > 0:
        mins = int(round(first_gap.total_seconds() / 60.0))
        lines.append('Data quality: the first %d minutes after placement are unobserved; '
                     'the outcome is AMBIGUOUS' % mins)
    elif first_gap is not None:
        lines.append('Placement falls inside the first candle; intrabar sequence unknown, '
                     'graded with the conservative fill model.')
    holes, spacing_mismatch = _gap_issues(candles, step, had_interval)
    for a_t, b_t, g in holes:
        lines.append('Data quality: missing candles between %s and %s (%s gap > step %s); '
                     'the outcome is AMBIGUOUS' % (ts(a_t), ts(b_t), _dur(g), _dur(step)))
    if spacing_mismatch is not None:
        lines.append('Data quality: candle spacing %s differs from configured interval step %s; '
                     'the outcome is AMBIGUOUS' % (_dur(spacing_mismatch), _dur(step)))
    return lines


def write_cancel_review(path, final, info, candles, step, note, interval, first_gap,
                        had_interval):
    lines = ['# Review: ' + os.path.basename(path), '', 'Outcome: ' + final,
             'Reason: ' + note + ' (exit_now.py, stage 0 discretion)',
             'Window: %s to %s, %d candles, step %s (outcome_candles.csv)' % (
                 ts(info['place_at']), ts(candles[-1][0]), len(candles), step),
             'Interval: %s' % interval,
             'Fill: the %s at %s was never touched before the cancel' % (
                 info['etype'].lower(), num(info['price']))]
    lines += quality_lines(candles, step, first_gap, had_interval)
    lines += ['',
              'No position was ever opened: a pulled order carries no %, so this folder is',
              'EXPIRED and counts in no sum.']
    review = os.path.join(path, 'review.md')
    existing = ''
    if os.path.isfile(review):
        with open(review, encoding='utf-8') as fh:
            existing = fh.read().rstrip(NL)
    if existing:
        lines += ['', existing]
    with open(review, 'w', encoding='utf-8') as fh:
        fh.write(NL.join(lines) + NL)


def main():
    ap = argparse.ArgumentParser(
        description='Discretionary exit: pull a resting order or close an open position.')
    ap.add_argument('--root', default=REPO_ROOT,
                    help='repository root or trades directory (default: repo root inferred from scripts/)')
    ap.add_argument('folder', help='folder name (or path) of the live trade')
    ap.add_argument('--note', required=True,
                    help='the reason for the exit; persisted to review.md')
    ap.add_argument('--now', help='scan end cap (default: utcnow)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    now = parse_iso(a.now) if a.now else datetime.datetime.now(UTC)
    root_trades = str(trades_root(a.root))
    path = os.path.abspath(a.folder if os.path.isdir(a.folder)
                           else os.path.join(root_trades, a.folder))
    name = os.path.basename(path)
    m = FOLDER_RE.match(name)
    if not os.path.isdir(path) or not m or m.group('status') not in ('PENDING', 'OPEN'):
        die('%s is not a PENDING or OPEN folder' % name, PREFIX)
    status = m.group('status')
    root = os.path.dirname(path)
    try:
        info = load_trade(path)
    except (TomlError, OSError, UnicodeDecodeError) as e:
        die('bad trade.toml in %s: %s' % (path, e), PREFIX)
    if info['place_at'] > now:
        die('%s is placed in the future (%s)' % (name, ts(info['place_at'])), PREFIX)

    interval_cfg = info.get('interval')
    candles, step = load_candles(path, info['place_at'], now, interval=interval_cfg)
    first_gap = candles[0][0] - info['place_at']
    had_interval = interval_cfg is not None
    res = replay(info, candles, costed=True)

    if res['kind'] in ('WIN', 'LOSS'):
        die('%s: the bracket already resolved (TP/SL printed) - resolve_expired.py settles it, '
            'not a discretionary exit' % name, PREFIX)
    if status == 'PENDING' and res['kind'] == 'OPEN':
        die('%s: the entry has already printed - set_status.py %s OPEN, then exit the position'
            % (name, name), PREFIX)
    if status == 'OPEN' and res['kind'] == 'UNFILLED':
        die('%s: the journal says OPEN but the candles never reach the entry price - check by hand'
            % name, PREFIX)

    interval = interval_cfg or '1h'

    if status == 'PENDING':
        if a.dry_run:
            print('%s would become EXPIRED (resting %s pulled)' % (name, info['etype'].lower()))
            return
        cur = set_status(root, name, 'EXPIRED',
                         '%s (resting %s at %s pulled, stage 0 discretion)' % (
                             a.note, info['etype'].lower(), num(info['price'])))
        write_cancel_review(os.path.join(root, cur), 'EXPIRED', info, candles, step, a.note,
                            interval, first_gap, had_interval)
        print('%s -> %s' % (name, cur))
        print('recap.md is the agent\'s to write, this run')
        return

    # OPEN: close at market at the last close, cost-adjusted (taker exit leg).
    exit_px = candles[-1][4]
    c = costs.apply(info, res['fill_px'], exit_px, 'CLOSE')
    net = c['net_pct']
    final = expired_status(net)
    if a.dry_run:
        print('%s would become %s (close at market at %s, cost-adjusted %s)' % (
            name, final, num(exit_px), '%+.2f%%' % net))
        return
    cur = set_status(root, name, final,
                     '%s (closed at market at %s, stage 0 discretion)' % (a.note, num(exit_px)))
    newpath = os.path.join(root, cur)
    out = {'kind': 'EXPIRED_PCT', 'pct': net, 'gross_pct': c['gross_pct'], 'cost': c,
           'fill_i': res['fill_i'], 'fill_px': res['fill_px'],
           'exit_i': len(candles) - 1, 'exit_px': exit_px, 'label_note': None}
    write_review(newpath, final, out, candles, step, info, first_gap,
                 interval=interval, legacy_interval=not had_interval)
    write_fill_price(newpath, c['entry_fill'])
    print('%s -> %s' % (name, cur))
    print('recap.md is the agent\'s to write, this run')


if __name__ == '__main__':
    main()
