#!/usr/bin/env python3
"""Stage 1 search round 2 — run 2026-12-28T0913Z. Fetch Aster fapi public klines (1d/4h/1h)
+ one-call premiumIndex (funding) + exchangeInfo (filters) for the shortlist.
Fetch moment logged per call to fetch_log.txt. Raw JSON saved under stage1_data/.
Transformation only — no chart reading, no invented numbers."""
import json, time, urllib.request, datetime, os

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T0913Z/stage1_data"
os.makedirs(OUT, exist_ok=True)

SHORTLIST = ["ZECUSDT","SOLUSDT","MAGMAUSDT","ENAUSDT","ANTUSDT","HYPEUSDT",
             "STRKUSDT","XRPUSDT","BTCUSDT","ETHUSDT","NEARUSDT","BELUSDT",
             "RIVERUSDT","TAOUSDT","DOGEUSDT","BNBUSDT"]

log = open(f"{OUT}/fetch_log.txt", "a")

def get(path, params=None):
    url = BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "stage1-research/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        data = json.loads(r.read().decode())
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK ({len(json.dumps(data))} bytes)\n")
    log.flush()
    return data

pi = get("/fapi/v3/premiumIndex")
json.dump(pi, open(f"{OUT}/premiumIndex_all.json","w"))
ei = get("/fapi/v3/exchangeInfo")
json.dump(ei, open(f"{OUT}/exchangeInfo.json","w"))

for sym in SHORTLIST:
    for tf, lim in (("1d", 30), ("4h", 42), ("1h", 72)):
        k = get("/fapi/v3/klines", {"symbol": sym, "interval": tf, "limit": lim})
        json.dump(k, open(f"{OUT}/klines_{sym}_{tf}.json","w"))
        time.sleep(0.12)

print("done", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
log.close()
