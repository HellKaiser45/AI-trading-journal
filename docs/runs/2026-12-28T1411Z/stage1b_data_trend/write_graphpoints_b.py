#!/usr/bin/env python3
"""Stage 1b — build the IDEA folder's graphpoints.csv (1h closes) and graphpoints2.csv (4h closes)
for TAOUSDT from the fetched payloads. History rows only; forecast rows are stage 4's.
Sources: k_TAOUSDT_1h.json / k_TAOUSDT_4h.json (round B2, fetched 14:56:00-14:57:10Z) and
cross_TAOUSDT_b8.json (cross-check fetch 15:18:05-15:18:35Z, whose 14:00Z bar is COMPLETED and whose
15:00Z bar is FORMING)."""
import json, datetime

OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
FOLDER = "trades/IDEA_2026-12-28T1411Z_TAOUSDT"


def iso(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


k1 = json.load(open(f"{OUT}/k_TAOUSDT_1h.json"))
b8 = json.load(open(f"{OUT}/cross_TAOUSDT_b8.json"))
rows1 = [(int(r[0]), float(r[4])) for r in k1[-60:]]
# the B2 last row (14:00Z) was FORMING at 14:56Z; the B8 fetch shows it COMPLETED at the same close,
# and adds the 15:00Z forming bar. Replace the tail with the cross-checked values.
b8h = [(int(r[0]), float(r[4])) for r in b8["1h"]]
for t, c in b8h:
    rows1 = [(tt, cc) for tt, cc in rows1 if tt != t] + [(t, c)]
rows1.sort()
with open(f"{FOLDER}/graphpoints.csv", "w") as f:
    f.write("# graphpoints.csv: UTC points of the chart, one row per point\n")
    f.write("# history = Aster fapi.asterdex.com /fapi/v3/klines TAOUSDT 1h closes, fetched "
            "2026-12-28T14:56:00-14:57:10Z (round B2); the last two rows refreshed by the cross-check "
            "fetch 2026-12-28T15:18:05-15:18:35Z (round B8): the 14:00Z bar completed 175.26 and the "
            "15:00Z row is the bar FORMING at that fetch (its close is the last print, not a final "
            "close). Rows after the folder time are the forecast (stage 4).\n")
    f.write("timestamp,close_price\n")
    for t, c in rows1:
        f.write(f"{iso(t)},{c:.6g}\n")
print(f"wrote {FOLDER}/graphpoints.csv with {len(rows1)} rows; last {iso(rows1[-1][0])} {rows1[-1][1]:.6g}")

k4 = json.load(open(f"{OUT}/k_TAOUSDT_4h.json"))
rows4 = [(int(r[0]), float(r[4])) for r in k4[-42:]]
b84 = [(int(r[0]), float(r[4])) for r in b8["4h"]]
for t, c in b84:
    rows4 = [(tt, cc) for tt, cc in rows4 if tt != t] + [(t, c)]
rows4.sort()
with open(f"{FOLDER}/graphpoints2.csv", "w") as f:
    f.write("# graphpoints2.csv: UTC points of chart2 (the 4h read), one row per point\n")
    f.write("# history = Aster fapi.asterdex.com /fapi/v3/klines TAOUSDT 4h closes, fetched "
            "2026-12-28T14:56:00-14:57:10Z (round B2), last row refreshed by the cross-check fetch "
            "2026-12-28T15:18:05-15:18:35Z (round B8); the 12:00Z row is FORMING at that fetch.\n")
    f.write("timestamp,close_price\n")
    for t, c in rows4:
        f.write(f"{iso(t)},{c:.6g}\n")
print(f"wrote {FOLDER}/graphpoints2.csv with {len(rows4)} rows; last {iso(rows4[-1][0])} {rows4[-1][1]:.6g}")
