#!/usr/bin/env python3
"""Stage 1 cross-check — run 2026-12-28T0913Z. Fresh kline endpoint reads vs the levels read off
the rendered charts (own vision). Pins exact candle values quoted in research_log/decision_tree.
Appends to fetch_log.txt. Transformation only."""
import json, urllib.request, datetime

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T0913Z/stage1_data"
log = open(f"{OUT}/fetch_log.txt", "a")

def get(path, params=None):
    url = BASE + path
    if params: url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "stage1-research/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        data = json.loads(r.read().decode())
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK\n"); log.flush()
    return data

def iso(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%m-%dT%H:%MZ")

want = {
    "ZECUSDT": ["2026-12-25T22","2026-12-27T13","2026-12-27T18","2026-12-27T20","2026-12-27T23",
                 "2026-12-28T02","2026-12-28T03","2026-12-28T04","2026-12-28T07","2026-12-28T08"],
    "SOLUSDT": ["2026-12-25T10","2026-12-25T22","2026-12-26T18","2026-12-27T02","2026-12-27T19",
                 "2026-12-28T01","2026-12-28T02","2026-12-28T07","2026-12-28T08"],
}
for sym in ("ZECUSDT","SOLUSDT"):
    print("="*90); print(sym)
    fresh = get("/fapi/v3/klines", {"symbol": sym, "interval": "1h", "limit": 4})
    tk = get("/fapi/v3/ticker/24hr", {"symbol": sym})
    print("  fresh 1h last 4 bars (openTime O H L C V):")
    for r in fresh:
        print(f"    {iso(int(r[0]))}  O {r[1]}  H {r[2]}  L {r[3]}  C {r[4]}  V {float(r[5]):,.0f}")
    print(f"  fresh 24h ticker: last {tk['lastPrice']} high {tk['highPrice']} low {tk['lowPrice']} chg {tk['priceChangePercent']}% closeTime {iso(int(tk['closeTime']))}")
    stored = json.load(open(f"{OUT}/klines_{sym}_1h.json"))
    print(f"  stored 09:00Z forming close at fetch: {stored[-1][4]}  | fresh forming close: {fresh[-1][4]}")
    for r in stored:
        t = datetime.datetime.fromtimestamp(int(r[0])/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H")
        if t in want[sym]:
            print(f"    pinned {iso(int(r[0]))}  O {r[1]}  H {r[2]}  L {r[3]}  C {r[4]}  V {float(r[5]):,.0f}")
    k4 = json.load(open(f"{OUT}/klines_{sym}_4h.json"))
    lo4 = min(k4, key=lambda r: float(r[3])); hi4 = max(k4, key=lambda r: float(r[2]))
    print(f"  4h window low {lo4[3]} at {iso(int(lo4[0]))} | 4h window high {hi4[2]} at {iso(int(hi4[0]))}")
    # specific 4h structure lows quoted as targets
    for r in k4:
        t = datetime.datetime.fromtimestamp(int(r[0])/1000, datetime.timezone.utc).strftime("%m-%dT%H:%MZ")
        if sym=="ZECUSDT" and t in ("12-23T12:00Z","12-24T20:00Z"):
            print(f"    4h target structure {t}  L {r[3]}  C {r[4]}")
        if sym=="SOLUSDT" and t in ("12-22T04:00Z","12-23T12:00Z"):
            print(f"    4h target structure {t}  L {r[3]}  C {r[4]}")
print("cross-check done", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
log.close()
