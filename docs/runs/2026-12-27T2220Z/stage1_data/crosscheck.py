#!/usr/bin/env python3
"""Stage 1 cross-check: fresh kline endpoint reads vs the levels read off the rendered charts.
Also pins exact candle values quoted in research_log / decision_tree. Appends to fetch_log.txt.
"""
import json, urllib.request, datetime

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-27T2220Z/stage1_data"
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

for sym in ("ZECUSDT", "SOLUSDT"):
    print("="*90); print(sym)
    fresh = get("/fapi/v3/klines", {"symbol": sym, "interval": "1h", "limit": 4})
    tk = get("/fapi/v3/ticker/24hr", {"symbol": sym})
    print(f"  fresh 1h last 4 bars (openTime O H L C V):")
    for r in fresh:
        print(f"    {iso(int(r[0]))}  O {r[1]}  H {r[2]}  L {r[3]}  C {r[4]}  V {float(r[5]):,.0f}")
    print(f"  fresh 24h ticker: last {tk['lastPrice']} high {tk['highPrice']} low {tk['lowPrice']} chg {tk['priceChangePercent']}% closeTime {iso(int(tk['closeTime']))}")
    stored = json.load(open(f"{OUT}/klines_{sym}_1h.json"))
    print(f"  stored 22:00Z bar close at fetch: {stored[-1][4]}  | fresh forming close: {fresh[-1][4]}")
    # pin exact candles for the levels quoted
    want = {
        "ZECUSDT": ["2026-12-25T15", "2026-12-25T22", "2026-12-26T04", "2026-12-26T13",
                     "2026-12-26T22", "2026-12-27T08", "2026-12-27T13", "2026-12-27T14",
                     "2026-12-27T17", "2026-12-27T18", "2026-12-27T19", "2026-12-27T20", "2026-12-27T21"],
        "SOLUSDT": ["2026-12-25T10", "2026-12-25T22", "2026-12-26T02", "2026-12-26T10",
                     "2026-12-26T18", "2026-12-27T02", "2026-12-27T13", "2026-12-27T18",
                     "2026-12-27T19", "2026-12-27T20", "2026-12-27T21"],
    }[sym]
    for r in stored:
        t = datetime.datetime.fromtimestamp(int(r[0])/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H")
        if t in want:
            print(f"    pinned {iso(int(r[0]))}  O {r[1]}  H {r[2]}  L {r[3]}  C {r[4]}  V {float(r[5]):,.0f}")
    # 4h structure levels quoted
    k4 = json.load(open(f"{OUT}/klines_{sym}_4h.json"))
    lo4 = min(k4, key=lambda r: float(r[3])); hi4 = max(k4, key=lambda r: float(r[2]))
    print(f"  4h window low {lo4[3]} at {iso(int(lo4[0]))} | 4h window high {hi4[2]} at {iso(int(hi4[0]))}")
print("cross-check done", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
log.close()
