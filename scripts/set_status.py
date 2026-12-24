#!/usr/bin/env python3
"""set_status.py — rename a trade folder to a new status (stdlib only). The folder name is the record.

  set_status.py [--root ROOT] FOLDER NEW_STATUS [--note TEXT] [--force]

--note appends one line to the folder's review.md, created if absent:
  - <UTC ISO timestamp> <OLD> -> <NEW>: <note text>
It is the only place a close or cancel reason is persisted.
"""
import argparse
import datetime
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from journal import (ALLOWED, FOLDER_RE, REPO_ROOT, STATUS_RE, TomlError,  # noqa: E402
                     die, load_trade, parse_status, trades_root)

PENDING_TYPES = {'LIMIT', 'STOP', 'STOP_MARKET'}


def entry_type(path):
    try:
        return load_trade(path)['etype']
    except (TomlError, OSError, UnicodeDecodeError):
        return None


def main():
    ap = argparse.ArgumentParser(description="Rename a trade folder to a new status.")
    ap.add_argument("--root", default=REPO_ROOT,
                    help="repository root or trades directory (default: repo root inferred from scripts/)")
    ap.add_argument("folder", help="folder name (or path) of the trade")
    ap.add_argument("new_status", help="e.g. OPEN, WIN+5.32%%, LOSS-2.10%%")
    ap.add_argument("--note", default=None, help="appended to review.md as the reason line")
    ap.add_argument("--force", action="store_true",
                    help="override the state machine (a forbidden transition is otherwise fatal)")
    args = ap.parse_args()

    root = str(trades_root(args.root))

    path = args.folder if os.path.isdir(args.folder) else os.path.join(root, args.folder)
    if not os.path.isdir(path):
        die("folder not found: %s" % args.folder)
    name = os.path.basename(os.path.normpath(path))

    m = FOLDER_RE.match(name)
    if not m:
        die("not a valid trade folder name: %s" % name)

    new_status = args.new_status
    if not STATUS_RE.match(new_status):
        die("invalid status: %r" % new_status)

    old_status = m.group("status")
    dt = m.group("dt")
    symbol = m.group("symbol")
    if new_status == old_status:
        die("folder already has status %s" % old_status)

    old_kind, new_kind = parse_status(old_status)[0], parse_status(new_status)[0]
    if new_kind in ('WIN', 'LOSS', 'EXPIRED_PCT') and os.environ.get('_JOURNAL_GRADING') != '1':
        die('refusing to set result status %s: WIN/LOSS come from resolve_expired.py and '
            'EXPIRED+-% from exit_now.py; run one of those on this folder' % new_status)
    if not args.force and new_kind not in ALLOWED.get(old_kind, set()):
        die('transition %s -> %s is not in the state machine (--force to override)' % (old_status, new_status))
    if old_status == 'IDEA' and new_status in ('PENDING', 'OPEN'):
        etype = entry_type(path)
        if etype is None:
            die('no valid trade.toml: use finalize.py, not set_status.py, to leave IDEA')
        if new_status == 'PENDING' and etype not in PENDING_TYPES:
            die('PENDING needs entry.type in (LIMIT, STOP, STOP_MARKET) (MARKET goes straight to OPEN)')
        if new_status == 'OPEN' and etype != 'MARKET':
            die('IDEA -> OPEN needs entry.type = MARKET (pending orders go to PENDING)')

    base = "%s_%s_%s" % (new_status, dt, symbol)
    candidate = base
    n = 2
    while os.path.exists(os.path.join(root, candidate)):
        candidate = "%s-%d" % (base, n)
        n += 1
    newname = candidate
    newpath = os.path.join(root, newname)

    check = FOLDER_RE.match(newname)
    if not check or check.group("dt") != dt or check.group("symbol") != symbol:
        die("internal error: date/symbol tokens would change; refusing rename")

    os.rename(path, newpath)

    if args.note:
        review = os.path.join(newpath, 'review.md')
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        existing = ''
        if os.path.isfile(review):
            with open(review, encoding='utf-8') as fh:
                existing = fh.read()
        gap = '' if (not existing or existing.endswith('\n')) else '\n'
        with open(review, 'a', encoding='utf-8') as fh:
            fh.write('%s- %s %s -> %s: %s\n' % (gap, stamp, old_status, new_status, args.note))

    print("%s -> %s" % (name, newname))


if __name__ == "__main__":
    main()
