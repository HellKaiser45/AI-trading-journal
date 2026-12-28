#!/usr/bin/env python3
"""Stage 1b ROUND B2 — kline fetch for the whole 71-symbol union (run 2026-12-28T1411Z).
4h(60) + 1d(30) + 1h(72) + 5m(60 = last 5h) per symbol. PUBLIC reads only."""
import json, urllib.request, datetime, os, time

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
log = open(f"{OUT}/fetch_log_b.txt", "a")


def get(path, params=None):
    url = BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "sleeve-trend-stage1b/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
    except Exception as e:
        log.write(f"{t0}  GET {url}  FAIL {e}\n"); log.flush()
        return None
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK\n"); log.flush()
    return data


UNION = json.load(open(f"{OUT}/union_b1.json"))["union"]
plan = [("4h", 60), ("1d", 30), ("1h", 72), ("5m", 60)]
ok = fail = 0
for s in UNION:
    for iv, lim in plan:
        d = get("/fapi/v3/klines", {"symbol": s, "interval": iv, "limit": lim})
        if d is None:
            fail += 1
            continue
        json.dump(d, open(f"{OUT}/k_{s}_{iv}.json", "w"))
        ok += 1
print(f"fetched {ok} kline payloads, {fail} failures, for {len(UNION)} symbols")
tm = get("/fapi/v3/time")
print("venue clock at end of B2:",
      datetime.datetime.fromtimestamp(tm["serverTime"] / 1000, datetime.timezone.utc)
      .strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z")
log.close()
