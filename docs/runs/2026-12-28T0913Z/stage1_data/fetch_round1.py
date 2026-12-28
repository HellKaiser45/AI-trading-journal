#!/usr/bin/env python3
"""Stage 1 search round 1 — run 2026-12-28T0913Z (strategy desk).
Fetch the full Aster futures 24hr ticker sweep (one call, weight 40) and log the moment.
Transformation only — no chart reading, no invented numbers.
"""
import json, urllib.request, datetime, os

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T0913Z/stage1_data"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/fetch_log.txt", "a")

def get(path, params=None):
    url = BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "stage1-research/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode())
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK ({len(json.dumps(data))} bytes)\n")
    log.flush()
    return data

rows = get("/fapi/v3/ticker/24hr")
json.dump(rows, open(f"{OUT}/ticker24hr_all.json", "w"))
print("fetched", len(rows), "symbols at", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
# venue clock anchor: BTC closeTime
btc = next(r for r in rows if r["symbol"] == "BTCUSDT")
ct = int(btc["closeTime"])
print("BTCUSDT closeTime", ct, "=", datetime.datetime.fromtimestamp(ct/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"))
log.close()
