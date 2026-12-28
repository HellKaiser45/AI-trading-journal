#!/usr/bin/env python3
"""Stage 1 round 1 — run 2026-12-28T1411Z (sleeve-trend, candidate search).
Fetch the full Aster futures 24hr ticker sweep (one call) + exchangeInfo + premiumIndex, then rank.
Transformation only: no chart reading, no invented numbers. PUBLIC market-data reads only.
"""
import json, urllib.request, datetime, os, math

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
    log.write(f"{t0} -> {t1}  GET {url}  OK ({len(json.dumps(data))} bytes)\n")
    log.flush()
    return data

rows = get("/fapi/v3/ticker/24hr")
json.dump(rows, open(f"{OUT}/ticker24hr_all.json", "w"))
ex = get("/fapi/v3/exchangeInfo")
json.dump(ex, open(f"{OUT}/exchangeInfo.json", "w"))
prem = get("/fapi/v3/premiumIndex")
json.dump(prem, open(f"{OUT}/premiumIndex_all.json", "w"))

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
btc = next(r for r in rows if r["symbol"] == "BTCUSDT")
ct = int(btc["closeTime"])
print("fetched", len(rows), "tickers at", now)
print("venue clock anchor BTC closeTime", ct, "=",
      datetime.datetime.fromtimestamp(ct/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"))
print("BTC last", btc["lastPrice"], "chg%", btc["priceChangePercent"], "hi", btc["highPrice"], "lo", btc["lowPrice"])

status = {s["symbol"]: s["status"] for s in ex["symbols"]}
tick = {s["symbol"]: {f["filterType"]: f for f in s["filters"]} for s in ex["symbols"]}
fund = {p["symbol"]: p for p in prem} if isinstance(prem, list) else {}

RWA = ("USD1", "XAU", "XAG", "CL", "NVDA", "MSTR", "SOXL", "SAMSUNG", "UNITREE", "QQQ", "MU", "SNDK",
       "SKHYNIX", "TSLA", "AAPL", "SPY", "ANT", "COIN", "MARA", "NATGAS", "BTCUP", "ETHUP")

def scan(row):
    s = row["symbol"]
    if not s.endswith("USDT"):
        return None
    qv = float(row["quoteVolume"])
    last = float(row["lastPrice"])
    hi, lo = float(row["highPrice"]), float(row["lowPrice"])
    chg = float(row["priceChangePercent"])
    pos = (last - lo) / (hi - lo) if hi > lo else 0.5
    return dict(symbol=s, qv=qv, last=last, hi=hi, lo=lo, chg=chg, pos=round(pos, 3),
                status=status.get(s), rwa=any(s.startswith(p) for p in RWA))

scanned = [x for x in (scan(r) for r in rows) if x and x["status"] == "TRADING"]
liq = sorted([x for x in scanned if x["qv"] >= 20_000_000], key=lambda d: -d["qv"])
print(f"\nUSDT pairs TRADING: {len(scanned)} | with 24h quoteVol >= 20M: {len(liq)}")
print(f"{'symbol':<14}{'qvol(M)':>9}{'last':>13}{'chg%':>8}{'rangePos':>9}  {'funding%':>9}  rwa")
for d in liq:
    f = fund.get(d["symbol"], {})
    fr = float(f.get("lastFundingRate", 0)) * 100 if f else float("nan")
    print(f"{d['symbol']:<14}{d['qv']/1e6:>9.1f}{d['last']:>13.6g}{d['chg']:>8.2f}{d['pos']:>9.2f}"
          f"  {fr:>9.4f}  {'RWA' if d['rwa'] else ''}")

json.dump(dict(liq=liq, all_count=len(scanned)), open(f"{OUT}/round1_scan.json", "w"), indent=1)
log.close()
