#!/usr/bin/env python3
'''resolve_expired.py: settle a PENDING / OPEN folder whose bracket has resolved.

  resolve_expired.py --list [--now T]
  resolve_expired.py FOLDER [--now T] [--dry-run] [--force]

--list prints one line per live PENDING/OPEN folder: what market data to fetch.
FOLDER needs FOLDER/outcome_candles.csv (header time,open,high,low,close; UTC; any timeframe,
the finer the better) covering place_at up to now. The script replays the fill model with NO
clock at all (a resting order rests, a position runs until TP or SL prints), renames the
folder through set_status.py (PENDING -> OPEN -> result when a pending order filled) and
writes review.md. Outcomes are WIN, LOSS, OPEN (filled, bracket unresolved) and UNFILLED
(the order was never touched): only WIN or LOSS settles a folder. --now is only the end cap
of the candle scan.

Fill model (pessimistic about drift), then the measured cost model is applied
(scripts/costs.py): entry and exit slippage in adverse bps off the ticket level plus
maker/taker fees per leg, so the booked %% is the result the venue would have shown.
No funding, no partial fills:
  MARKET        fills at max(open, close) for LONG / min(open, close) for SHORT on the first candle
  STOP/STOP_MARKET  fills at max(stop, open) for LONG / min(stop, open) for SHORT on the trigger candle
                (a gap through the stop fills at the gap, never better than the stop)
  LIMIT         fills at its limit price on touch (never worse; no favourable gap granted)
The fill candle counts only the SL; TP inside the fill candle is ignored for every entry type.
After the fill candle a stop that gaps is filled at the worse of the stop and the candle open.
An untouched LIMIT whose own TP prints before any fill returns kind CLOSE (stale order).

Intrabar sequence inside the overlapping candle cannot be established from OHLC bars, so
the SL-first assumption applies: a candle touching both SL and TP is graded as a LOSS.
The candle whose interval overlaps place_at is included in the scan and used for the
fill and for TP/SL detection. If that candle is missing (the first available candle
starts after place_at), the gap after placement is unobserved and the outcome is
recorded as AMBIGUOUS in review.md (the outcome is still written); a placement inside
an available candle gets only a plain note.
'''
import argparse
import csv
import datetime
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import costs  # noqa: E402
from journal import (CANDLE_FILENAMES, FOLDER_RE, NL, REPO_ROOT, TOML_HEADER,  # noqa: E402
                     TOML_KEY, TomlError, die, iter_trades, load_trade, num,
                     parse_iso, sl_crossed, status_of, tp_crossed, trades_root, ts)

TIME_COLS = ('time', 'timestamp', 'open_time', 'datetime', 'date')
PREFIX = 'RESOLVE FAILED: '


def _dur(td):
    s = td.total_seconds()
    if abs(s) >= 3600:
        return '%.1fh' % (s / 3600.0)
    return '%.0fm' % (s / 60.0)


def interval_ms(interval):
    units = {'s': 1000, 'm': 60 * 1000, 'h': 60 * 60 * 1000,
             'd': 24 * 60 * 60 * 1000, 'w': 7 * 24 * 60 * 60 * 1000}
    s = str(interval).strip()
    unit = s[-1:]
    if unit in units:
        try:
            n = int(s[:-1])
        except ValueError:
            n = 0
        if n > 0:
            return n * units[unit]
    die('cannot parse entry.interval %r (expected e.g. 1m, 15m, 1h, 4h, 1d)' % interval, PREFIX)


def _gap_issues(candles, step, had_interval):
    """Return (holes, spacing_mismatch) for an already-selected candle window.

    holes: list of (prev_time, next_time, gap) where gap > step (incomplete data).
    spacing_mismatch: actual min spacing when it is finer than the configured step,
    i.e. the CSV spacing does not match entry.interval; otherwise None.
    """
    holes = []
    for a, b in zip(candles, candles[1:]):
        g = b[0] - a[0]
        if g > step:
            holes.append((a[0], b[0], g))
    spacing_mismatch = None
    if had_interval and len(candles) >= 2:
        min_gap = min(b[0] - a[0] for a, b in zip(candles, candles[1:]))
        if min_gap < step:
            spacing_mismatch = min_gap
    return holes, spacing_mismatch


def write_fill_price(path, fill_px):
    """Persist [entry] fill_price into trade.toml atomically, preserving all else."""
    toml_path = os.path.join(path, 'trade.toml')
    with open(toml_path, encoding='utf-8', newline='') as fh:
        text = fh.read()
    lines = text.splitlines(keepends=True)
    entry_start = None
    entry_end = len(lines)
    for i, raw in enumerate(lines):
        m = TOML_HEADER.match(raw.strip())
        if not m:
            continue
        if m.group(1) == 'entry' and entry_start is None:
            entry_start = i
        elif entry_start is not None and entry_end == len(lines):
            entry_end = i
    new_line = 'fill_price = ' + num(fill_px) + NL
    if entry_start is None:
        body = text if (not text or text.endswith(NL)) else text + NL
        out_text = body + NL + '[entry]' + NL + new_line
    else:
        replace_idx = None
        last_key_idx = entry_start
        for i in range(entry_start + 1, entry_end):
            stripped = lines[i].strip()
            if not stripped:
                continue
            m = TOML_KEY.match(stripped)
            if m:
                last_key_idx = i
                if m.group(1) == 'fill_price':
                    replace_idx = i
        if replace_idx is not None:
            lines[replace_idx] = new_line
        else:
            if not lines[last_key_idx].endswith(('\n', '\r')):
                lines[last_key_idx] = lines[last_key_idx] + NL
            lines.insert(last_key_idx + 1, new_line)
        out_text = ''.join(lines)
    tmp = os.path.join(path, '.trade.toml.tmp')
    try:
        with open(tmp, 'w', encoding='utf-8', newline='') as fh:
            fh.write(out_text)
        os.replace(tmp, toml_path)
    except OSError as e:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass
        die('cannot write fill_price to %s: %s' % (toml_path, e), PREFIX)


def load_candles(path, t0, t1, interval=None):
    f = None
    for fname in CANDLE_FILENAMES:
        cand = os.path.join(path, fname)
        if os.path.isfile(cand):
            f = cand
            break
    if f is None:
        die('%s is missing in %s' % (CANDLE_FILENAMES[0], path), PREFIX)
    rows = {}
    with open(f, newline='', encoding='utf-8') as fh:
        rd = csv.DictReader(fh)
        rd.fieldnames = [x.strip().lower() for x in (rd.fieldnames or [])]
        tcol = None
        for c in TIME_COLS:
            if c in rd.fieldnames:
                tcol = c
                break
        if tcol is None or any(c not in rd.fieldnames for c in ('open', 'high', 'low', 'close')):
            die('outcome_candles.csv needs a header with time,open,high,low,close', PREFIX)
        for r in rd:
            try:
                t = parse_iso(r[tcol])
                ohlc = tuple(float(r[k]) for k in ('open', 'high', 'low', 'close'))
            except (ValueError, KeyError, TypeError):
                die('unreadable row in outcome_candles.csv: %r' % (r,), PREFIX)
            if t in rows:
                die('duplicate timestamp in outcome_candles.csv: %s' % ts(t), PREFIX)
            o, h, l, c = ohlc
            if not all(math.isfinite(x) for x in ohlc):
                die('non-finite price in outcome_candles.csv at %s: %r' % (ts(t), ohlc), PREFIX)
            if any(x <= 0 for x in ohlc):
                die('zero or negative price in outcome_candles.csv at %s: %r' % (ts(t), ohlc), PREFIX)
            if h < l:
                die('high < low in outcome_candles.csv at %s: high=%s low=%s' % (ts(t), h, l), PREFIX)
            if not (l <= o <= h):
                die('open outside [low, high] in outcome_candles.csv at %s: open=%s low=%s high=%s' % (ts(t), o, l, h), PREFIX)
            if not (l <= c <= h):
                die('close outside [low, high] in outcome_candles.csv at %s: close=%s low=%s high=%s' % (ts(t), c, l, h), PREFIX)
            rows[t] = ohlc
    # Select every candle whose interval [t, t+step) intersects [place_at, now),
    # so the candle overlapping placement is included for the fill and TP/SL scan.
    all_times = sorted(rows)
    if len(all_times) < 2:
        die('fewer than 2 candles between place_at and now', PREFIX)
    all_gaps = [b - a for a, b in zip(all_times, all_times[1:])]
    if interval is not None:
        step = datetime.timedelta(milliseconds=interval_ms(interval))
    else:
        step = min(all_gaps)
    times = [t for t in all_times if t < t1 and t + step > t0]
    if len(times) < 2:
        die('fewer than 2 candles between place_at and now', PREFIX)
    gaps = [b - a for a, b in zip(times, times[1:])]
    start_late = times[0] - t0
    end_early = t1 - times[-1]
    if start_late > 2 * step or end_early > 2 * step:
        parts = []
        if start_late > 2 * step:
            parts.append('first candle %s starts %s after place_at' % (ts(times[0]), _dur(start_late)))
        if end_early > 2 * step:
            parts.append('last candle %s is %s before now' % (ts(times[-1]), _dur(end_early)))
        die('candles do not cover place_at to now (step %s): %s' % (step, '; '.join(parts)), PREFIX)
    if max(gaps) > 4 * step:
        die('candle series has holes longer than 4 steps (max gap %s, step %s): fetch it again'
            % (_dur(max(gaps)), step), PREFIX)
    return [(t,) + rows[t] for t in times], step


def replay(info, candles, costed=False):
    # candle = (time, open, high, low, close)
    # costed=True books the result the venue would have shown (slippage + fees);
    # costed=False replays the gross fill model only - the prices a perfect fill gets,
    # which is what the unit tests and --dry-run style inspection want.
    up = info['side'] == 'LONG'
    tp, sl, entry = info['tp'], info['sl'], info['price']
    etype = info['etype']

    # no-hands: nothing cancels a resting order, so the fill scan runs to the last candle.
    fill_i, fill_px, tp_from = 0, None, 0
    if etype == 'LIMIT':
        fill_i = None
        for i, c in enumerate(candles):
            if (c[3] <= entry) if up else (c[2] >= entry):
                fill_i = i
                break
            if tp_crossed(c, info['side'], tp):
                return {'kind': 'CLOSE', 'pct': None, 'tp_i': i}
        if fill_i is None:
            return {'kind': 'UNFILLED', 'pct': None}
        fill_px, tp_from = entry, fill_i + 1   # TP in the fill candle: order unknown, ignored
    elif etype in ('STOP', 'STOP_MARKET'):
        fill_i = None
        for i, c in enumerate(candles):
            if (c[2] >= entry) if up else (c[3] <= entry):
                fill_i = i
                break
        if fill_i is None:
            return {'kind': 'UNFILLED', 'pct': None}
        # A gap through the stop fills at the gap, never better than the stop price.
        open_px = candles[fill_i][1]
        fill_px = max(entry, open_px) if up else min(entry, open_px)
        tp_from = fill_i + 1
    else:
        # MARKET: fill at the worse of the first candle's open and close (adverse drift).
        c = candles[0]
        fill_px = max(c[1], c[4]) if up else min(c[1], c[4])
        fill_i = 0
        tp_from = 1   # fill candle counts only the SL, never the TP

    def done(kind, exit_px, i, level=None):
        p = (exit_px - fill_px) / fill_px * 100.0
        signed = p if up else -p
        label = kind
        label_note = None
        if kind == 'WIN' and signed <= 0:
            label = 'LOSS'
            label_note = 'TP level resolved but realised %% is %+.2f%% (<= 0); booked as LOSS' % signed
        elif kind == 'LOSS' and signed >= 0:
            label = 'WIN'
            label_note = 'SL level resolved but realised %% is %+.2f%% (>= 0); booked as WIN' % signed
        # The measured cost model (scripts/costs.py): slippage in adverse bps off the
        # ticket level plus maker/taker fees per leg. Slippage is charged only on a fill
        # that landed at the ticket's own level, so a gapped fill is not charged twice.
        c = costs.apply(info, fill_px, exit_px, label, level=level)
        net = c['net_pct'] if (costed and c['net_pct'] is not None) else signed
        if costed and c['net_pct'] is not None:
            if label == 'WIN' and net <= 0:
                label = 'LOSS'
                label_note = ('cost-adjusted realised %% is %+.2f%% (<= 0); booked as LOSS' % net)
            elif label == 'LOSS' and net >= 0:
                label = 'WIN'
                label_note = ('cost-adjusted realised %% is %+.2f%% (>= 0); booked as WIN' % net)
        return {'kind': label, 'pct': net, 'gross_pct': signed, 'cost': c,
                'fill_i': fill_i, 'fill_px': fill_px,
                'exit_i': i, 'exit_px': exit_px, 'label_note': label_note}

    for i in range(fill_i, len(candles)):
        c = candles[i]
        if sl_crossed(c, info['side'], sl):     # SL first: a candle touching both is a LOSS
            if i > fill_i:
                # A gap through the stop after the fill exits at the worse of stop and open.
                exit_px = min(sl, c[1]) if up else max(sl, c[1])
            else:
                exit_px = sl
            return done('LOSS', exit_px, i, level=sl)
        if i >= tp_from and tp_crossed(c, info['side'], tp):
            return done('WIN', tp, i, level=tp)
    # filled, bracket unresolved: mark to the last candle close
    return done('OPEN', candles[-1][4], len(candles) - 1, level=None)


def set_status(root, name, status, note, force=False):
    cmd = [sys.executable, os.path.join(HERE, 'set_status.py'), '--root', str(root),
           name, status, '--note', note]
    if force:
        cmd.append('--force')
    env = dict(os.environ)
    env['_JOURNAL_GRADING'] = '1'
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       universal_newlines=True, env=env)
    if r.returncode != 0:
        die('set_status.py refused %s -> %s: %s' % (name, status, r.stderr.strip()), PREFIX)
    return r.stdout.strip().split(' -> ')[-1]


def write_review(path, final, res, candles, step, info, first_gap=None,
                 interval=None, legacy_interval=False):
    lines = ['# Review: ' + os.path.basename(path), '', 'Outcome: ' + final,
             'Window: %s to %s, %d candles, step %s (outcome_candles.csv)' % (
                 ts(info['place_at']), ts(candles[-1][0]), len(candles), step),
             'Interval: %s%s' % (
                 interval or 'unknown',
                 ' (legacy folder without entry.interval; assumed %s)' % interval
                 if legacy_interval else ''),
             'Fill: %s at %s (candle %s)' % (
                 info['etype'], num(res['fill_px']), ts(candles[res['fill_i']][0])),
             'Exit: %s at %s (candle %s)' % (
                 res['kind'], num(res['exit_px']), ts(candles[res['exit_i']][0]))]
    c = res.get('cost')
    if c and c.get('net_pct') is not None:
        lines.append('Costs: gross %+.2f%% -> booked %+.2f%% '
                     '(entry slip %+.1f bps, exit slip %+.1f bps, fee %.2f bps; scripts/costs.py)'
                     % (c['gross_pct'], c['net_pct'], c['entry_slip_bps'],
                        c['exit_slip_bps'], c['fee_bps']))
        lines.append('Cost fill: entry %s, exit %s (the prices the venue would have filled)'
                     % (num(c['entry_fill']), num(c['exit_fill'])))
    if res.get('label_note'):
        lines.append('Label: ' + res['label_note'])
    if first_gap and first_gap.total_seconds() > 0:
        mins = int(round(first_gap.total_seconds() / 60.0))
        lines.append('Data quality: the first %d minutes after placement are unobserved; '
                     'the outcome is AMBIGUOUS' % mins)
    elif first_gap is not None:
        lines.append('Placement falls inside the first candle; intrabar sequence unknown, '
                     'graded with the conservative fill model.')
    had_interval = not legacy_interval
    holes, spacing_mismatch = _gap_issues(candles, step, had_interval)
    for a_t, b_t, g in holes:
        lines.append('Data quality: missing candles between %s and %s (%s gap > step %s); '
                     'the outcome is AMBIGUOUS' % (ts(a_t), ts(b_t), _dur(g), _dur(step)))
    if spacing_mismatch is not None:
        lines.append('Data quality: candle spacing %s differs from configured interval step %s; '
                     'the outcome is AMBIGUOUS' % (_dur(spacing_mismatch), _dur(step)))
    lines += ['',
              'Cost model: entry slippage +14.1 bps on STOP/STOP_MARKET/MARKET, 0 on LIMIT;',
              'exit slippage +3.3 bps on a stop fill, -3.4 bps on a TP touch; fees 1.25 bps maker',
              'and 4.0 bps taker per leg (scripts/costs.py, measured from real venue fills);',
              'Rules: MARKET fills at the worse of the first candle open and close;',
              'STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);',
              'LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;',
              'a candle touching both is a LOSS; TP in the fill candle is ignored for every type;',
              'the scan runs from the candle overlapping place_at to the last available candle.']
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
    ap = argparse.ArgumentParser(description='Settle a PENDING/OPEN folder whose bracket has resolved (no clock).')
    ap.add_argument('--root', default=REPO_ROOT,
                    help='repository root or trades directory (default: repo root inferred from scripts/)')
    ap.add_argument('folder', nargs='?')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--now', help='scan end cap (default: utcnow)')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--force', action='store_true', help='pass --force to set_status.py')
    a = ap.parse_args()
    now = parse_iso(a.now) if a.now else datetime.datetime.now(datetime.timezone.utc)
    root = str(trades_root(a.root))

    if a.list or not a.folder:
        found = 0
        for name, path, m in iter_trades(root):
            if m.group('status') not in ('PENDING', 'OPEN'):
                continue
            try:
                info = load_trade(path)
            except (TomlError, OSError, UnicodeDecodeError) as e:
                print('warning: skip %s: %s' % (name, e), file=sys.stderr)
                continue
            found += 1
            print('FOLDER=%s SYMBOL=%s SIDE=%s TYPE=%s ENTRY=%s TP=%s SL=%s FROM=%s TO=%s' % (
                name, info['symbol'], info['side'], info['etype'], num(info['price']),
                num(info['tp']), num(info['sl']), ts(info['place_at']), ts(now)))
        if not found:
            print('no live PENDING/OPEN folder')
        return

    path = os.path.abspath(a.folder if os.path.isdir(a.folder) else os.path.join(root, a.folder))
    name = os.path.basename(path)
    root = os.path.dirname(path)
    m = FOLDER_RE.match(name)
    if not os.path.isdir(path) or not m or m.group('status') not in ('PENDING', 'OPEN'):
        die('%s is not a PENDING or OPEN folder' % name, PREFIX)
    try:
        info = load_trade(path)
    except (TomlError, OSError, UnicodeDecodeError) as e:
        die('bad trade.toml in %s: %s' % (path, e), PREFIX)
    if info['place_at'] > now:
        die('%s is placed in the future (%s)' % (name, ts(info['place_at'])), PREFIX)
    interval_cfg = info.get('interval')
    candles, step = load_candles(path, info['place_at'], now, interval=interval_cfg)
    first_gap = candles[0][0] - info['place_at']
    holes, spacing_mismatch = _gap_issues(candles, step, interval_cfg is not None)
    if first_gap.total_seconds() > 0:
        mins = int(round(first_gap.total_seconds() / 60.0))
        print('warning: %s: first candle starts %s after place_at; the first %d minutes '
              'are unobserved and the outcome is AMBIGUOUS' % (
                  name, _dur(first_gap), mins), file=sys.stderr)
    for a_t, b_t, g in holes:
        print('warning: %s: missing candles between %s and %s (%s gap > step %s); '
              'the outcome is AMBIGUOUS' % (
                  name, ts(a_t), ts(b_t), _dur(g), _dur(step)), file=sys.stderr)
    if spacing_mismatch is not None:
        print('warning: %s: candle spacing %s differs from configured interval step %s; '
              'the outcome is AMBIGUOUS' % (
                  name, _dur(spacing_mismatch), _dur(step)), file=sys.stderr)
    res = replay(info, candles, costed=True)
    kind = res['kind']
    if kind == 'UNFILLED':
        if m.group('status') == 'OPEN':
            die('journal says OPEN but the candles never reach the order price: check by hand', PREFIX)
        print('%s: the %s order was never touched - nothing to settle' % (name, info['etype'].lower()))
        return
    if kind == 'OPEN':
        print('%s: filled and still open (marked %+.2f%%) - the bracket has not decided, leave it alone'
              % (name, res['pct']))
        return
    if kind == 'CLOSE':
        print('%s: TP printed without a fill - the resting order is stale; mark it EXPIRED via set_status.py'
              % name)
        return
    final = status_of(res)
    if a.dry_run:
        print('%s would become %s' % (name, final))
        return
    interval = info.get('interval')
    legacy_interval = interval is None
    if legacy_interval:
        interval = '1h'
    cur = name
    if m.group('status') == 'PENDING':
        cur = set_status(root, cur, 'OPEN', '%s filled in candle %s' % (
            info['etype'].lower(), ts(candles[res['fill_i']][0])), a.force)
    notes = {'WIN': 'tp touched', 'LOSS': 'sl touched'}
    note = res.get('label_note') or notes[kind]
    cur = set_status(root, cur, final, note + ' (resolve_expired.py)', a.force)
    write_review(os.path.join(root, cur), final, res, candles, step, info, first_gap,
                 interval=interval, legacy_interval=legacy_interval)
    c = res.get('cost') or {}
    write_fill_price(os.path.join(root, cur), c.get('entry_fill', res['fill_px']))
    print('%s -> %s' % (name, cur))


if __name__ == '__main__':
    main()
