#!/usr/bin/env python3
"""Stage 1 round 6 — (a) BTC 4h interior structure below the flush low + DOGE 1d/4h structure
(local JSON); (b) CROSS-CHECK: fresh klines?limit=5 + ticker/24hr + premiumIndex for BTC/DOGE/HYPE
vs the levels read off the rendered charts (own vision). Pins every quoted candle. PUBLIC reads only."""
import json, urllib.request, datetime
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
BASE = "https://fapi.asterdex.com"
log = open(f"{OUT}/fetch_log.txt", "a")
def get(path, params=None):
    url = BASE + path
    if params: url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "sleeve-trend-stage1/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode())
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK\n"); log.flush()
    return data
def iso(ms, f="%m-%dT%H:%M"):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime(f)

print("### BTC 4h 19-23 Dec: the demand below 47659 ###")
k = [(int(r[0]),float(r[1]),float(r[2]),float(r[3]),float(r[4]),float(r[5])) for r in json.load(open(f"{OUT}/klines_BTCUSDT_4h.json"))]
for t,o,h,l,c,v in k:
    if "12-19" <= iso(t,"%m-%d") <= "12-23":
        print(f"  {iso(t)}  O {o:.1f} H {h:.1f} L {l:.1f} C {c:.1f} V {v:,.0f}")
print("### BTC 1d 14-21 Dec lows (deeper demand) ###")
kd = [(int(r[0]),float(r[1]),float(r[2]),float(r[3]),float(r[4]),float(r[5])) for r in json.load(open(f"{OUT}/klines_BTCUSDT_1d.json"))]
for t,o,h,l,c,v in kd[-16:]:
    print(f"  {iso(t,'%Y-%m-%d')}  O {o:.1f} H {h:.1f} L {l:.1f} C {c:.1f}")
print("### DOGE 1d last 12 + 4h 20-26 Dec (demand below 0.04669) ###")
dd = [(int(r[0]),float(r[1]),float(r[2]),float(r[3]),float(r[4]),float(r[5])) for r in json.load(open(f"{OUT}/klines_DOGEUSDT_1d.json"))]
for t,o,h,l,c,v in dd[-12:]:
    print(f"  {iso(t,'%Y-%m-%d')}  O {o:.6f} H {h:.6f} L {l:.6f} C {c:.6f}")
d4 = [(int(r[0]),float(r[1]),float(r[2]),float(r[3]),float(r[4]),float(r[5])) for r in json.load(open(f"{OUT}/klines_DOGEUSDT_4h.json"))]
for t,o,h,l,c,v in d4:
    if "12-20" <= iso(t,"%m-%d") <= "12-24":
        print(f"  4h {iso(t)}  O {o:.6f} H {h:.6f} L {l:.6f} C {c:.6f} V {v:,.0f}")

print("\n### CROSS-CHECK vs fresh endpoint ###")
for sym in ("BTCUSDT","DOGEUSDT","HYPEUSDT"):
    fresh = get("/fapi/v3/klines", {"symbol": sym, "interval": "1h", "limit": 5})
    tk = get("/fapi/v3/ticker/24hr", {"symbol": sym})
    pi = get("/fapi/v3/premiumIndex", {"symbol": sym})
    print(f"{sym} fresh 1h last 5 (openTime O H L C V):")
    for r in fresh:
        print(f"   {iso(int(r[0]))}  O {float(r[1]):.6g}  H {float(r[2]):.6g}  L {float(r[3]):.6g}  C {float(r[4]):.6g}  V {float(r[5]):,.0f}")
    print(f"   ticker last {tk['lastPrice']} hi {tk['highPrice']} lo {tk['lowPrice']} chg {tk['priceChangePercent']}% "
          f"closeTime {iso(int(tk['closeTime']),'%H:%M:%S')}Z | mark {float(pi['markPrice']):.6g} idx {float(pi['indexPrice']):.6g} "
          f"funding {float(pi['lastFundingRate'])*100:+.4f}% premTime {iso(int(pi['time']),'%H:%M:%S')}Z")
log.close()
