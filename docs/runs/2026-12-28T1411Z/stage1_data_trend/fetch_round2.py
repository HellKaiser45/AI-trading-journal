#!/usr/bin/env python3
"""Stage 1 round 2 — run 2026-12-28T1411Z (sleeve-trend).
Fetch 1h/4h/1d klines for the shortlisted universe + depth for the biggest names. PUBLIC reads only.
Transformation only: no chart reading here, no invented numbers.
"""
import json, urllib.request, datetime, os

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/fetch_log.txt", "a")

def get(path, params=None):
    url = BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "sleeve-trend-stage1/1.0"})
    with urllib.request.urlopen(req, timeout=40) as r:
        data = json.loads(r.read().decode())
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK ({len(json.dumps(data))} bytes)\n"); log.flush()
    return data

UNIVERSE = ["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","HYPEUSDT","DOGEUSDT","BNBUSDT","ASTERUSDT",
            "ZECUSDT","ENAUSDT","TAOUSDT","LTCUSDT","LINKUSDT","XMRUSDT","NEARUSDT","MAGMAUSDT",
            "TRUSTUSDT","RIVERUSDT","BELUSDT","SKYAIUSDT","BTWUSDT","STRKUSDT","LITUSDT","UNIUSDT",
            "AVAXUSDT","ATOMUSDT","PUMPUSDT","1000PEPEUSDT"]

for sym in UNIVERSE:
    for iv, lim in (("1h", 120), ("4h", 90), ("1d", 40)):
        try:
            k = get("/fapi/v3/klines", {"symbol": sym, "interval": iv, "limit": lim})
            json.dump(k, open(f"{OUT}/klines_{sym}_{iv}.json", "w"))
        except Exception as e:
            print("FAIL", sym, iv, e)
    print("fetched", sym, datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ"))
log.close()
