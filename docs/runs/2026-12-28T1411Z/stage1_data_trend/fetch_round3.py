#!/usr/bin/env python3
"""Stage 1 round 3 — run 2026-12-28T1411Z (sleeve-trend).
For the narrowed set: fresh ticker/24hr + premiumIndex + depth (the operative liquidity test: can the
sleeve LEAVE at its own price) + the symbol's exchangeInfo filters (tick/step/minNotional/PERCENT_PRICE).
PUBLIC market-data reads only. No venue writes."""
import json, urllib.request, datetime, os

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
log = open(f"{OUT}/fetch_log.txt", "a")

def get(path, params=None):
    url = BASE + path
    if params: url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "sleeve-trend-stage1/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode())
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK ({len(json.dumps(data))} bytes)\n"); log.flush()
    return data

NARROW = ["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","HYPEUSDT","DOGEUSDT","ZECUSDT","MAGMAUSDT",
          "ASTERUSDT","BNBUSDT"]
ex = json.load(open(f"{OUT}/exchangeInfo.json"))
bysym = {s["symbol"]: s for s in ex["symbols"]}

print("### exchangeInfo filters (fetched 14:19Z) ###")
for s in NARROW:
    d = bysym[s]
    f = {x["filterType"]: x for x in d["filters"]}
    pp = f.get("PERCENT_PRICE", {})
    mn = f.get("MIN_NOTIONAL", {})
    pr = f.get("PRICE_FILTER", {})
    ls = f.get("LOT_SIZE", {})
    print(f"{s:<12} status {d['status']:<8} tick {pr.get('tickSize'):<10} step {ls.get('stepSize'):<9} "
          f"minQty {ls.get('minQty'):<9} minNotional {mn.get('notional', mn.get('minNotional')):<6} "
          f"PERCENT_PRICE up {pp.get('multiplierUp')} down {pp.get('multiplierDown')} "
          f"idx {pp.get('multiplierUp', '')and''}{pp.get('multiplierDown','')and''} "
          f"maxLeverage {d.get('maxLeverage', d.get('filters')) if isinstance(d.get('maxLeverage'),(int,float)) else '?'}")

print("\n### fresh ticker + premiumIndex + depth ###")
for s in NARROW:
    tk = get("/fapi/v3/ticker/24hr", {"symbol": s})
    pi = get("/fapi/v3/premiumIndex", {"symbol": s})
    dp = get("/fapi/v3/depth", {"symbol": s, "limit": 50})
    json.dump(dict(ticker=tk, premium=pi, depth=dp), open(f"{OUT}/snap_{s}.json", "w"))
    last = float(tk["lastPrice"]); mark = float(pi["markPrice"]); idx = float(pi["indexPrice"])
    bids = [(float(p), float(q)) for p, q in dp["bids"]]
    asks = [(float(p), float(q)) for p, q in dp["asks"]]
    spread = asks[0][0] - bids[0][0]
    spr_pct = spread / last * 100
    # cumulative quote depth within 0.5% / 1% / 2% of the touch, each side
    def cum(side, pct):
        lim = last * (1 + pct/100) if side == "ask" else last * (1 - pct/100)
        tot = 0.0
        for p, q in (asks if side == "ask" else bids):
            if (side == "ask" and p <= lim) or (side == "bid" and p >= lim):
                tot += p * q
        return tot
    print(f"{s:<12} last {last:<12.6g} mark {mark:<12.6g} idx {idx:<12.6g} chg24h {float(tk['priceChangePercent']):>6.2f}%  "
          f"hi {float(tk['highPrice']):.6g} lo {float(tk['lowPrice']):.6g}")
    print(f"{'':<12} funding {float(pi['lastFundingRate'])*100:+.4f}%/8h  next {datetime.datetime.fromtimestamp(int(pi['nextFundingTime'])/1000, datetime.timezone.utc).strftime('%H:%MZ')}  "
          f"spread {spread:.6g} ({spr_pct:.4f}%)  bid {bids[0][0]:.6g}x{bids[0][1]:.4g}  ask {asks[0][0]:.6g}x{asks[0][1]:.4g}")
    print(f"{'':<12} depth quote USDT within 0.5%: bid {cum('bid',0.5):>12,.0f} ask {cum('ask',0.5):>12,.0f} | "
          f"1%: bid {cum('bid',1):>12,.0f} ask {cum('ask',1):>12,.0f} | 2%: bid {cum('bid',2):>11,.0f} ask {cum('ask',2):>11,.0f}")
    print(f"{'':<12} ticker time {datetime.datetime.fromtimestamp(int(tk['closeTime'])/1000, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')[:-5]}Z  "
          f"premium time {datetime.datetime.fromtimestamp(int(pi['time'])/1000, datetime.timezone.utc).strftime('%H:%M:%S.%fZ')[:-5]}Z")
log.close()
