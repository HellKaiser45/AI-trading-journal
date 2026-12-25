#!/usr/bin/env python3
"""Trader registry - the 100 % win-rate cohort, top 10 by score.

A read-only reference layer for the journal. It never decides a trade: it
scores addresses that were selected elsewhere (the cohort CSV) and keeps a
dated list of the best ten, moving any address with a losing row into the
graveyard.

    score = closed_trades * win_rate * cumulated_pct
      win_rate       winning rows / closed rows
      cumulated_pct  sum of pct_gain over closed rows

    eligibility: >= MIN_TRADES closed rows and no negative row.

Usage
    python3 scripts/registry.py --refresh registry/cohort_100pct.csv
    python3 scripts/registry.py --list
    python3 scripts/registry.py --check 0x7ca83c86
    python3 scripts/registry.py --refresh SRC.csv --root .

The registry lives in <root>/registry/traders_top10.json, the refusals in
<root>/registry/audit.log (append-only).
"""
import argparse
import csv
import json
import os
import sys
import time

MIN_TRADES = 20
TOP_N = 10
FIELDS = ("address", "coin", "side", "pct_gain", "duration_mins")


def _find_root(root):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if root:
        return os.path.abspath(root)
    return here


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def load_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            g = _num(r.get("pct_gain"))
            a = (r.get("address") or "").strip().lower()
            if not a or g is None:
                continue
            rows.append({"address": a, "coin": (r.get("coin") or "").strip(),
                         "side": (r.get("side") or "").strip().lower(),
                         "pct_gain": g, "duration_mins": _num(r.get("duration_mins")) or 0.0})
    return rows


def aggregate(rows):
    """Per-address stats. win_rate is over closed rows; nothing is annualised."""
    acc = {}
    for r in rows:
        a = acc.setdefault(r["address"], {"n": 0, "wins": 0, "sum": 0.0,
                                          "best": None, "worst": None,
                                          "losses": 0, "holds": 0.0,
                                          "coins": set(), "sides": set()})
        a["n"] += 1
        a["sum"] += r["pct_gain"]
        a["best"] = r["pct_gain"] if a["best"] is None else max(a["best"], r["pct_gain"])
        a["worst"] = r["pct_gain"] if a["worst"] is None else min(a["worst"], r["pct_gain"])
        a["holds"] += r["duration_mins"]
        a["coins"].add(r["coin"])
        a["sides"].add(r["side"])
        if r["pct_gain"] > 0:
            a["wins"] += 1
        else:
            a["losses"] += 1
    out = []
    for addr, a in acc.items():
        win_rate = a["wins"] / a["n"] if a["n"] else 0.0
        out.append({
            "address": addr,
            "n_trades": a["n"],
            "win_rate": round(win_rate, 6),
            "win_pct": round(100.0 * win_rate, 2),
            "cumulated_pct": round(a["sum"], 4),
            "median_gain": None,
            "best_gain": round(a["best"], 4),
            "worst_gain": round(a["worst"], 4),
            "losses": a["losses"],
            "mean_hold_min": round(a["holds"] / a["n"], 1) if a["n"] else 0.0,
            "coins": sorted(a["coins"])[:12],
            "sides": sorted(a["sides"]),
            "score": round(a["n"] * win_rate * a["sum"], 2),
            "status": "active" if (a["losses"] == 0 and a["n"] >= MIN_TRADES) else
                      ("loss_on_book" if a["losses"] else "below_floor"),
        })
    out.sort(key=lambda e: (-e["score"], -e["cumulated_pct"], e["address"]))
    return out


def _median(vals):
    if not vals:
        return None
    s = sorted(vals)
    m = len(s) // 2
    return round(s[m] if len(s) % 2 else (s[m - 1] + s[m]) / 2.0, 4)


def refresh(root, src):
    rows = load_rows(src)
    stats = aggregate(rows)
    by_addr = {}
    for r in rows:
        by_addr.setdefault(r["address"], []).append(r["pct_gain"])
    for e in stats:
        e["median_gain"] = _median(by_addr.get(e["address"], []))
    active = [e for e in stats if e["status"] == "active"]
    top = active[:TOP_N]
    reserve = active[TOP_N:]
    dropped = [e for e in stats if e["status"] == "loss_on_book"]
    rest = [e for e in stats if e["status"] == "below_floor"]
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    reg_dir = os.path.join(root, "registry")
    os.makedirs(reg_dir, exist_ok=True)
    doc = {
        "updated_at": now,
        "source": os.path.basename(src),
        "rows": len(rows),
        "addresses": len(stats),
        "min_trades": MIN_TRADES,
        "score_formula": "closed_trades * win_rate * cumulated_pct",
        "top10": top,
        "reserve": [{"address": e["address"], "n_trades": e["n_trades"],
                     "score": e["score"]} for e in reserve],
        "graveyard": dropped,
        "unlisted": [{"address": e["address"], "n_trades": e["n_trades"],
                      "score": e["score"], "reason": "below_floor"} for e in rest],
        "note": "reference evidence only - the registry never decides a trade; JEV does",
    }
    path = os.path.join(reg_dir, "traders_top10.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2)
        fh.write("\n")
    with open(os.path.join(reg_dir, "audit.log"), "a", encoding="utf-8") as fh:
        fh.write("%s refresh src=%s rows=%d addresses=%d top=%d graveyard=%d\n" % (
            now, os.path.basename(src), len(rows), len(stats), len(top), len(dropped)))
        for e in dropped:
            fh.write("%s remove %s reason=loss_on_book worst=%.2f\n" % (now, e["address"], e["worst_gain"]))
        for e in top:
            fh.write("%s top %s n=%d score=%.2f\n" % (now, e["address"], e["n_trades"], e["score"]))
    print("registry %s: %d rows, %d addresses, top %d, graveyard %d" % (
        now, len(rows), len(stats), len(top), len(dropped)))
    print("written %s" % path)
    return doc


def _load_doc(root):
    path = os.path.join(root, "registry", "traders_top10.json")
    if not os.path.exists(path):
        sys.exit("no registry at %s - run --refresh first" % path)
    with open(path, encoding="utf-8") as fh:
        return json.load(fh), path


def cmd_list(root):
    doc, path = _load_doc(root)
    print("REGISTRY %s  source %s  rows %d  addresses %d" % (
        doc["updated_at"], doc["source"], doc["rows"], doc["addresses"]))
    print("%-44s %5s %6s %9s %9s %7s" % ("address", "n", "win%", "cum%", "score", "med%"))
    for e in doc["top10"]:
        print("%-44s %5d %6.2f %9.2f %9.2f %7s" % (
            e["address"], e["n_trades"], e["win_pct"], e["cumulated_pct"],
            e["score"], e["median_gain"]))
    if doc["graveyard"]:
        print("GRAVEYARD")
        for e in doc["graveyard"]:
            print("%-44s worst %.2f  n %d" % (e["address"], e["worst_gain"], e["n_trades"]))
    print("reference only - not a signal")


def cmd_check(root, addr):
    doc, _ = _load_doc(root)
    a = addr.strip().lower()
    for section in ("top10", "graveyard"):
        for e in doc[section]:
            if e["address"].startswith(a):
                print(json.dumps(e, indent=2))
                print("section:", section)
                return
    print("not listed: %s" % a)


def main(argv=None):
    p = argparse.ArgumentParser(description="trader registry (read-only reference)")
    p.add_argument("--root", default=None, help="repository root")
    p.add_argument("--refresh", metavar="CSV", default=None, help="rebuild the registry from a cohort CSV")
    p.add_argument("--list", action="store_true", help="print the top 10")
    p.add_argument("--check", metavar="ADDRESS", default=None, help="one address")
    a = p.parse_args(argv)
    root = _find_root(a.root)
    if a.refresh:
        if not os.path.exists(a.refresh):
            sys.exit("no such file: %s" % a.refresh)
        refresh(root, a.refresh)
        return 0
    if a.list:
        cmd_list(root)
        return 0
    if a.check:
        cmd_check(root, a.check)
        return 0
    p.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
