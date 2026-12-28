#!/usr/bin/env python3
"""Stage 1 round 2c — print the fetched 4h + 1h bars for the liquid shortlist so the agent can see
the rest/retest shape before rendering. Reads local JSON only."""
import json, datetime
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
def load(sym, iv):
    return [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5]))
            for r in json.load(open(f"{OUT}/klines_{sym}_{iv}.json"))]
def iso(ms, f="%m-%dT%H:%M"):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime(f)
for sym in ["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT","HYPEUSDT","XRPUSDT","BNBUSDT","XMRUSDT","MAGMAUSDT","LINKUSDT"]:
    k4, k1 = load(sym,"4h"), load(sym,"1h")
    print("="*104); print(f"{sym}  4h last 14 bars (fetched 14:20Z)")
    for t,o,h,l,c,v in k4[-14:]:
        bar = "+" if c>=o else "-"
        print(f"  {iso(t)}  O {o:<12.6g} H {h:<12.6g} L {l:<12.6g} C {c:<12.6g} V {v:>14,.0f} {bar}")
    print(f"{sym}  1h last 16 bars")
    for t,o,h,l,c,v in k1[-16:]:
        bar = "+" if c>=o else "-"
        print(f"  {iso(t)}  O {o:<12.6g} H {h:<12.6g} L {l:<12.6g} C {c:<12.6g} V {v:>14,.0f} {bar}")
