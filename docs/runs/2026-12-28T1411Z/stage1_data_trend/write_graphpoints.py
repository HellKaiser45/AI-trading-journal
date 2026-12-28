#!/usr/bin/env python3
"""Stage 1 — write the IDEA folder's graphpoints.csv (1h close path) and graphpoints2.csv (4h close
path) from the FETCHED Aster klines (fetch 14:20:27-14:20:48Z). Transformation only: rows are the
venue's own closes, timestamped at bar openTime, UTC. The last row of each file was a FORMING bar at
fetch time (its close is the last print, not a final close) and is flagged in the header."""
import json, datetime
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
FOLDER = "trades/IDEA_2026-12-28T1411Z_BTCUSDT"
def iso(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
for iv, dest, n in (("1h", "graphpoints.csv", 60), ("4h", "graphpoints2.csv", 42)):
    raw = json.load(open(f"{OUT}/klines_BTCUSDT_{iv}.json"))[-n:]
    lines = ["# graphpoints.csv: UTC points of the chart, one row per point",
             f"# history = Aster fapi.asterdex.com /fapi/v3/klines BTCUSDT {iv} closes, fetched "
             f"2026-12-28T14:20:27-14:20:48Z (round 2); last row = the bar FORMING at fetch (its close "
             f"is the last print, not a final close). Rows after the folder time are the forecast (stage 4).",
             "timestamp,close_price"]
    for r in raw:
        lines.append(f"{iso(int(r[0]))},{float(r[4]):.6g}")
    open(f"{FOLDER}/{dest}", "w").write("\n".join(lines) + "\n")
    print("wrote", dest, len(raw), "rows; last", iso(int(raw[-1][0])), float(raw[-1][4]))
