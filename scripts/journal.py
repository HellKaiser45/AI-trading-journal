#!/usr/bin/env python3
"""journal.py — the shared record layer for the journal scripts (stdlib only, Python >= 3.8).

Format and arithmetic only: the folder-name grammar, the trade.toml reader, the
required-file lists, and the small helpers every script needs. No trading rules,
no clocks.
"""
import csv
import datetime
import os
import re
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.normpath(os.path.join(HERE, '..'))
UTC = datetime.timezone.utc
NL = chr(10)

# Folder status grammar lives here once; FOLDER_RE embeds it and STATUS_RE matches
# a bare status (used by set_status.py).
STATUS_PATTERN = (
    r"(?:WIN\+\d+\.\d{2}%|LOSS-\d+\.\d{2}%|EXPIRED[+-]\d+\.\d{2}%"
    r"|IDEA|PENDING|OPEN|EXPIRED)"
)
STATUS_RE = re.compile("^" + STATUS_PATTERN + "$")
FOLDER_RE = re.compile(
    r"^(?P<status>" + STATUS_PATTERN + r")"
    r"_(?P<dt>\d{4}-\d{2}-\d{2}T\d{4}Z)_(?P<symbol>[A-Z0-9]+)(?:-(?P<counter>\d+))?$"
)
TOML_HEADER = re.compile(r"^\[([A-Za-z_][A-Za-z0-9_]*)\]$")
TOML_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.+)$")
NUMBER = re.compile(r"^[+-]?\d+(\.\d+)?$")
DATETIME = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
ENTRY_TYPES = ("MARKET", "LIMIT", "STOP", "STOP_MARKET")
# Candle intervals the Aster klines fetcher supports (entry.interval grammar).
ASTER_INTERVALS = ("1m", "3m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "8h", "12h", "1d", "3d", "1w")
# Per-stage file contract: IDEA has the four template files, a live folder adds the
# prediction, ticket and candles, and a terminal folder also has its review and recap.
REQUIRED_IDEA = ("chart.svg", "decision_tree.dot", "graphpoints.csv", "research_log.txt")
REQUIRED_LIVE = REQUIRED_IDEA + ("chart_prediction.svg", "trade.toml", "outcome_candles.csv")
REQUIRED_TERMINAL = REQUIRED_LIVE + ("review.md", "recap.md")
CANDLE_FILENAMES = ("outcome_candles.csv",)
# State machine over status kinds (terminal kinds have no outgoing edges).
ALLOWED = {
    "IDEA": {"PENDING", "OPEN"},
    "PENDING": {"OPEN", "EXPIRED"},
    "OPEN": {"WIN", "LOSS", "EXPIRED_PCT"},
}
# Both EXPIRED forms are discretionary closes: EXPIRED (a pulled resting order, no %) and
# EXPIRED+X.XX% / EXPIRED-X.XX% (an open position closed at market). Only exit_now.py
# grades the second one, the same way only resolve_expired.py grades WIN / LOSS.
TERMINAL = ("WIN", "LOSS", "EXPIRED_PCT", "EXPIRED")


class TomlError(Exception):
    pass


def warn(msg):
    print("warning: " + msg, file=sys.stderr)


def die(msg, prefix="error: ", code=1):
    print(prefix + msg, file=sys.stderr)
    sys.exit(code)


def ts(d):
    return d.strftime('%Y-%m-%dT%H:%M:%SZ')


def trades_root(root_arg=None):
    """Resolve --root to the trades directory.

    ROOT may be the repository root (the usual case: <root>/trades exists) or the
    trades directory itself (contains _template or trade folders). Default is the
    repository root inferred from this file's location.
    """
    base = Path(root_arg).expanduser().resolve() if root_arg else Path(REPO_ROOT).resolve()
    if not base.is_dir():
        die("ROOT not found: %s" % base)
    candidate = base / "trades"
    if candidate.is_dir():
        return candidate
    if (base / "_template").is_dir():
        return base
    try:
        entries = list(base.iterdir())
    except OSError:
        entries = []
    for entry in entries:
        if entry.is_dir() and FOLDER_RE.match(entry.name):
            return base
    die("ROOT is neither a repo root (with trades/) nor a trades directory: %s" % base)


def sl_crossed(candle, side, sl):
    """True when candle prints the stop-loss level. candle = (time, open, high, low, close)."""
    if sl is None:
        return False
    return (candle[3] <= sl) if side == 'LONG' else (candle[2] >= sl)


def tp_crossed(candle, side, tp):
    """True when candle prints the take-profit level."""
    if tp is None:
        return False
    return (candle[2] >= tp) if side == 'LONG' else (candle[3] <= tp)


def _strip_comment(line):
    in_str = False
    for i, ch in enumerate(line):
        if ch == '"':
            in_str = not in_str
        elif ch == "#" and not in_str:
            return line[:i]
    return line


def _parse_value(raw):
    if len(raw) >= 2 and raw.startswith('"') and raw.endswith('"'):
        return raw[1:-1]
    if NUMBER.match(raw):
        return float(raw)
    if DATETIME.match(raw):
        return raw
    raise TomlError("unsupported value: %r" % raw)


def read_trade_toml(path):
    data = {}
    section = ""
    with open(path, encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = _strip_comment(raw).strip()
            if not line:
                continue
            m = TOML_HEADER.match(line)
            if m:
                section = m.group(1)
                continue
            m = TOML_KEY.match(line)
            if not m:
                raise TomlError("line %d: cannot parse %r" % (lineno, line))
            key = (section, m.group(1))
            if key in data:
                raise TomlError("line %d: duplicate key %s" % (lineno, m.group(1)))
            try:
                data[key] = _parse_value(m.group(2).strip())
            except TomlError as e:
                raise TomlError("line %d: %s" % (lineno, e))
    return data


def is_legacy_toml(data):
    """True when a parsed trade.toml carries any pre-cutover key or a [checkmate] table."""
    for section, key in data:
        if key in ("expire_at", "cancel_at", "trail") or section == "checkmate":
            return True
    return False


def validate_trade(data):
    def get(section, key, required=True):
        k = (section, key)
        if k not in data:
            if required:
                raise TomlError("missing %s.%s" % (section or "top-level", key))
            return None
        return data[k]

    symbol = get("", "symbol")
    if not isinstance(symbol, str) or not symbol:
        raise TomlError("symbol must be a non-empty string")
    side = get("", "side")
    if side not in ("LONG", "SHORT"):
        raise TomlError("side must be LONG or SHORT")
    etype = get("entry", "type")
    if etype not in ENTRY_TYPES:
        raise TomlError("entry.type must be one of %s" % ", ".join(ENTRY_TYPES))
    price = get("entry", "price", required=(etype != "MARKET"))
    if price is not None and not isinstance(price, float):
        raise TomlError("entry.price must be a number")
    if etype == "MARKET" and price is not None:
        raise TomlError("MARKET entry must not have a price")
    tp = get("exit", "tp")
    if not isinstance(tp, float):
        raise TomlError("exit.tp must be a number")
    sl = get("exit", "sl")
    if not isinstance(sl, float):
        raise TomlError("exit.sl must be a number")
    # entry.ref_price is the reference price a MARKET ticket's levels are checked
    # against; legacy MARKET tickets predate it, so it stays optional.
    ref_price = get("entry", "ref_price", required=False)
    if ref_price is not None and not isinstance(ref_price, float):
        raise TomlError("entry.ref_price must be a number")
    # entry.interval records the candle size the ticket was written on. Legacy
    # folders predate it, so it stays optional and parses as None.
    interval = get("entry", "interval", required=False)
    if interval is not None and interval not in ASTER_INTERVALS:
        raise TomlError("entry.interval must be one of %s" % ", ".join(ASTER_INTERVALS))
    # Levels must bracket the entry: an impossible ticket cannot be graded, so it is
    # rejected here rather than in any one consumer (same rule as finalize.py).
    if (sl >= tp) if side == "LONG" else (tp >= sl):
        raise TomlError("exit.tp and exit.sl are on the wrong sides of each other for a %s" % side)
    check_px = ref_price if etype == "MARKET" else price
    if check_px is not None:  # legacy MARKET tickets have no ref_price: ordering unjudgeable
        if (sl >= check_px) if side == "LONG" else (check_px >= sl):
            raise TomlError("exit.sl is on the wrong side of the entry price for a %s" % side)
        if not ((sl < check_px < tp) if side == "LONG" else (tp < check_px < sl)):
            raise TomlError("entry price must sit between exit.sl and exit.tp")
    # schedule = place_at only: a ticket has no clock. Legacy folders may still carry
    # schedule.expire_at, schedule.cancel_at and exit.trail keys; they are ignored.
    place_at = get("schedule", "place_at")
    if not isinstance(place_at, str) or not DATETIME.match(place_at):
        raise TomlError("schedule.place_at must be an unquoted UTC datetime")
    # Legacy tolerance only: old folders may carry a [checkmate] table (group/role)
    # from the retired paired-leg era. It is read without error and otherwise ignored.
    group = get("checkmate", "group", required=False)
    role = get("checkmate", "role", required=False)
    return {
        "symbol": symbol, "side": side, "etype": etype, "price": price,
        "ref_price": ref_price, "interval": interval, "tp": tp, "sl": sl,
        "place_at": place_at, "group": group, "role": role,
    }


def parse_iso(s):
    s = s.strip()
    if s.isdigit():
        v = int(s)
        if v > 10 ** 11:
            v //= 1000
        return datetime.datetime.fromtimestamp(v, UTC)
    d = datetime.datetime.fromisoformat(s.replace(" ", "T").replace("Z", "+00:00"))
    return d.replace(tzinfo=UTC) if d.tzinfo is None else d.astimezone(UTC)


def read_pretrade_geometry(folder_path, place_at_str=None):
    """Extract pre-trade chart geometry (HTF trend, LTF momentum, range position, range span) from graphpoints.csv."""
    gp_path = os.path.join(folder_path, "graphpoints.csv")
    if not os.path.isfile(gp_path):
        return None
    cutoff = None
    if place_at_str:
        try:
            cutoff = parse_iso(place_at_str)
        except Exception:
            cutoff = None
    if cutoff is None:
        m = FOLDER_RE.match(os.path.basename(os.path.normpath(folder_path)))
        if m:
            dt_tok = m.group("dt")  # YYYY-MM-DDTHHMMZ
            try:
                cutoff = parse_iso("%s:%s:00Z" % (dt_tok[:13], dt_tok[13:15]))
            except Exception:
                cutoff = None
    pts = []
    try:
        with open(gp_path, encoding="utf-8") as fh:
            lines = [ln for ln in fh if ln.strip() and not ln.lstrip().startswith("#")]
        rd = csv.DictReader(lines)
        for row in rd:
            # A single bad row is skipped, not fatal to the whole folder's geometry.
            try:
                norm = {k.strip().lower().replace(" ", "_"): v for k, v in row.items() if k}
                t_raw = norm.get("timestamp") or norm.get("time")
                p_raw = norm.get("close_price") or norm.get("close") or norm.get("price")
                if not t_raw or not p_raw:
                    continue
                t = parse_iso(t_raw)
                p = float(p_raw)
            except Exception:
                continue
            if cutoff is None or t <= cutoff:
                pts.append((t, p))
    except Exception:
        return None
    if len(pts) < 4:
        return None
    pts.sort(key=lambda x: x[0])
    prices = [x[1] for x in pts]
    spot = prices[-1]
    hi, lo = max(prices), min(prices)
    if spot <= 0 or hi <= lo:
        return None
    htf_ret = (spot - prices[0]) / prices[0] * 100.0
    q_idx = max(0, len(prices) - max(2, len(prices) // 4))
    ltf_ret = (spot - prices[q_idx]) / prices[q_idx] * 100.0
    pos = (spot - lo) / (hi - lo)
    range_pct = (hi - lo) / spot * 100.0
    return {
        "spot": spot,
        "high": hi,
        "low": lo,
        "htf_ret": htf_ret,
        "ltf_ret": ltf_ret,
        "pos": pos,
        "range_pct": range_pct,
        "n_points": len(pts),
    }


def parse_status(status):
    if status.startswith("WIN+"):
        return "WIN", float(status[3:-1])
    if status.startswith("LOSS-"):
        return "LOSS", float(status[4:-1])
    if status.startswith("EXPIRED+") or status.startswith("EXPIRED-"):
        return "EXPIRED_PCT", float(status[7:-1])
    return status, None


def status_of(res):
    """Folder status for a settled outcome; None when there is nothing to settle."""
    k, p = res["kind"], res["pct"]
    if k == "WIN":
        return "WIN+%.2f%%" % abs(p)
    if k == "LOSS":
        return "LOSS-%.2f%%" % abs(p)
    return None


def num(x):
    if x is None:
        return "-"
    s = ("%.10f" % x).rstrip("0")
    return s + "0" if s.endswith(".") else s


def fmt_pct(v):
    return "-" if v is None else "%+.2f%%" % v


def iter_trades(root):
    """Yield (name, path, match) for every valid trade folder under root, sorted by name."""
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if name.startswith(".") or name.startswith("_") or not os.path.isdir(path):
            continue
        m = FOLDER_RE.match(name)
        if not m:
            warn("skip %s: malformed folder name" % name)
            continue
        yield name, path, m


def load_trade(path):
    """Read and validate FOLDER/trade.toml, with schedule.place_at parsed to a datetime.

    A ticket has place_at only: legacy schedule.expire_at / schedule.cancel_at keys are
    tolerated in old folders and ignored.
    """
    info = validate_trade(read_trade_toml(os.path.join(path, "trade.toml")))
    info["place_at"] = parse_iso(info["place_at"])
    return info
