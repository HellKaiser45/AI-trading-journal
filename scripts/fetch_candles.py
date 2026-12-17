#!/usr/bin/env python3
'''fetch_candles.py: refresh a folder's outcome_candles.csv from the Aster public klines API.

  fetch_candles.py [--root ROOT] FOLDER [--now T] [--interval I]

Reads the symbol, schedule.place_at and entry.interval from FOLDER/trade.toml, fetches
klines from https://fapi.asterdex.com/fapi/v1/klines for place_at -> now (UTC), and
atomically writes FOLDER/outcome_candles.csv with the header time,open,high,low,close.
The interval is read from entry.interval in trade.toml; --interval overrides it (a
legacy folder without entry.interval must pass --interval explicitly, otherwise the
script fails). A bad symbol, an API error or a network failure exits with a clear
error message, never a traceback.
'''
import argparse
import csv
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from journal import (FOLDER_RE, REPO_ROOT, TomlError, die, load_trade,  # noqa: E402
                     parse_iso, read_trade_toml, trades_root, ts)

API = 'https://fapi.asterdex.com/fapi/v1/klines'
PREFIX = 'FETCH FAILED: '
MAX_LIMIT = 1500
TIMEOUT = 20


def interval_from_toml(path, override=None):
    if override:
        return override
    raw = read_trade_toml(os.path.join(path, 'trade.toml'))
    val = raw.get(('entry', 'interval'))
    if isinstance(val, str) and val:
        return val
    die('trade.toml has no entry.interval; pass --interval explicitly '
        '(legacy folders have no recorded interval)', PREFIX)


def interval_ms(interval):
    units = {'s': 1000, 'm': 60 * 1000, 'h': 60 * 60 * 1000,
             'd': 24 * 60 * 60 * 1000, 'w': 7 * 24 * 60 * 60 * 1000}
    s = interval.strip()
    unit = s[-1:]
    if unit in units:
        try:
            n = int(s[:-1])
        except ValueError:
            n = 0
        if n > 0:
            return n * units[unit]
    die('cannot parse interval %r (expected e.g. 1m, 15m, 1h, 4h, 1d)' % interval, PREFIX)


def fetch_page(symbol, interval, start_ms, end_ms):
    params = {
        'symbol': symbol,
        'interval': interval,
        'startTime': str(start_ms),
        'endTime': str(end_ms),
        'limit': str(MAX_LIMIT),
    }
    url = API + '?' + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as resp:
            raw = resp.read().decode('utf-8')
    except urllib.error.HTTPError as e:
        body = ''
        try:
            body = e.read().decode('utf-8', 'replace').strip()
        except Exception:
            pass
        die('HTTP %s from %s: %s' % (e.code, API, body or e.reason), PREFIX)
    except (urllib.error.URLError, OSError) as e:
        die('network error fetching %s: %s' % (API, e), PREFIX)
    try:
        data = json.loads(raw)
    except ValueError as e:
        die('bad JSON from %s: %s' % (API, e), PREFIX)
    if isinstance(data, dict):
        die('API error for %s: %s' % (symbol, data.get('msg') or data), PREFIX)
    if not isinstance(data, list):
        die('unexpected API response for %s: %r' % (symbol, data), PREFIX)
    return data


def fetch_klines(symbol, interval, start_ms, end_ms):
    rows = {}
    cur = start_ms
    while cur <= end_ms:
        batch = fetch_page(symbol, interval, cur, end_ms)
        if not batch:
            break
        last_t = None
        for k in batch:
            try:
                t = int(k[0])
                ohlc = [str(k[1]), str(k[2]), str(k[3]), str(k[4])]
            except (IndexError, TypeError, ValueError):
                die('unreadable kline row for %s: %r' % (symbol, k), PREFIX)
            rows.setdefault(t, ohlc)
            last_t = t if last_t is None else max(last_t, t)
        if last_t is None or last_t < cur or len(batch) < MAX_LIMIT:
            break
        cur = last_t + 1
    if not rows:
        die('no klines returned for %s %s (check the symbol, timeframe and network)'
            % (symbol, interval), PREFIX)
    return sorted(rows.items())


def write_candles(path, rows):
    final = os.path.join(path, 'outcome_candles.csv')
    tmp = os.path.join(path, '.outcome_candles.csv.tmp')
    utc = datetime.timezone.utc
    try:
        with open(tmp, 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh)
            w.writerow(['time', 'open', 'high', 'low', 'close'])
            for t_ms, ohlc in rows:
                t = datetime.datetime.fromtimestamp(t_ms / 1000.0, utc)
                w.writerow([ts(t)] + ohlc)
        os.replace(tmp, final)
    except OSError as e:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass
        die('cannot write %s: %s' % (final, e), PREFIX)
    return final


def main():
    ap = argparse.ArgumentParser(
        description="Fetch a folder's outcome_candles.csv from the Aster public klines API.")
    ap.add_argument('--root', default=REPO_ROOT,
                    help='repository root or trades directory (default: repo root inferred from scripts/)')
    ap.add_argument('folder', help='folder name (or path) of the trade')
    ap.add_argument('--now', help='end cap (default: utcnow)')
    ap.add_argument('--interval', help='timeframe override (default: entry.interval from trade.toml)')
    a = ap.parse_args()

    root = str(trades_root(a.root))
    path = os.path.abspath(a.folder if os.path.isdir(a.folder) else os.path.join(root, a.folder))
    if not os.path.isdir(path):
        die('folder not found: %s' % a.folder, PREFIX)
    name = os.path.basename(path)
    if not FOLDER_RE.match(name):
        die('not a valid trade folder name: %s' % name, PREFIX)
    try:
        info = load_trade(path)
        interval = interval_from_toml(path, a.interval)
    except (TomlError, OSError, UnicodeDecodeError) as e:
        die('bad trade.toml in %s: %s' % (path, e), PREFIX)
    now = parse_iso(a.now) if a.now else datetime.datetime.now(datetime.timezone.utc)
    if info['place_at'] >= now:
        die('%s place_at %s is not before now %s' % (name, ts(info['place_at']), ts(now)), PREFIX)

    step_ms = interval_ms(interval)
    place_ms = int(info['place_at'].timestamp() * 1000)
    # Floor to the interval boundary containing place_at so the candle that
    # overlaps placement is included (Aster aligns klines to interval boundaries).
    start_ms = place_ms - (place_ms % step_ms)
    end_ms = int(now.timestamp() * 1000)
    rows = fetch_klines(info['symbol'], interval, start_ms, end_ms)
    final = write_candles(path, rows)
    print('wrote %d candles to %s (%s %s)' % (
        len(rows), os.path.relpath(final, os.path.dirname(root)), info['symbol'], interval))


if __name__ == '__main__':
    main()
