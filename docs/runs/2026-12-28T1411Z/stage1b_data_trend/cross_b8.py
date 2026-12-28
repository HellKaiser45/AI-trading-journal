#!/usr/bin/env python3
"""Stage 1b ROUND B8 — cross-check at the moment of proposal (R6-style): fresh 1h/4h/5m/1m + ticker +
premiumIndex + one depth read for TAO (the candidate), ENA (runner-up), BTC (macro anchor) and HYPE
(long-axis trigger). Every level the sleeve writes in the writeup gets checked against these payloads;
the payloads' OWN stamps are quoted, not the local clock. PUBLIC reads only."""
import json, urllib.request, datetime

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


def iso(ms, f="%m-%dT%H:%M:%SZ"):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime(f)


out = {}
for s in ["TAOUSDT", "ENAUSDT", "BTCUSDT", "HYPEUSDT", "ZECUSDT"]:
    d = {}
    d["ticker"] = get("/fapi/v3/ticker/24hr", {"symbol": s})
    d["prem"] = get("/fapi/v3/premiumIndex", {"symbol": s})
    d["1h"] = get("/fapi/v3/klines", {"symbol": s, "interval": "1h", "limit": 6})
    d["5m"] = get("/fapi/v3/klines", {"symbol": s, "interval": "5m", "limit": 8})
    d["1m"] = get("/fapi/v3/klines", {"symbol": s, "interval": "1m", "limit": 12})
    d["4h"] = get("/fapi/v3/klines", {"symbol": s, "interval": "4h", "limit": 4})
    if s in ("TAOUSDT", "ENAUSDT"):
        d["depth"] = get("/fapi/v3/depth", {"symbol": s, "limit": 1000})
    out[s] = d
    json.dump(d, open(f"{OUT}/cross_{s}_b8.json", "w"))
    tk, pi = d["ticker"], d["prem"]
    print(f"\n=== {s} ===")
    print(f"  ticker last {float(tk['lastPrice']):.6g}  chg {float(tk['priceChangePercent']):.2f}%  "
          f"H {float(tk['highPrice']):.6g} L {float(tk['lowPrice']):.6g}  qvol ${float(tk['quoteVolume'])/1e6:.2f}M  "
          f"(closeTime {iso(int(tk['closeTime']))})")
    print(f"  mark {float(pi['markPrice']):.6g} index {float(pi['indexPrice']):.6g} funding "
          f"{float(pi['lastFundingRate'])*100:.4f}%/8h next {iso(int(pi['nextFundingTime']),'%H:%M')} "
          f"(premium time {iso(int(pi['time']))})")
    print("  1h:")
    for r in d["1h"]:
        qv = float(r[7]); tb = float(r[10])
        pct = f"{tb/qv*100:.0f}%" if qv else "n/a"
        print(f"    {iso(int(r[0]),'%m-%dT%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} "
              f"L{float(r[3]):.6g} C{float(r[4]):.6g} qvol {qv/1e3:.0f}k takerBuy {pct}"
              f"{'  FORMING' if int(r[6]) > int(d['ticker']['closeTime']) else ''}")
    print("  5m: " + " | ".join(f"{iso(int(r[0]),'%H:%M')} C{float(r[4]):.6g}" for r in d["5m"][-6:]))
    print("  1m: " + " | ".join(f"{iso(int(r[0]),'%H:%M')} C{float(r[4]):.6g}" for r in d["1m"][-8:]))
    if s in ("TAOUSDT", "ENAUSDT"):
        mark = float(pi["markPrice"])
        bids = [(float(p), float(q)) for p, q in d["depth"]["bids"]]
        asks = [(float(p), float(q)) for p, q in d["depth"]["asks"]]

        def cum(side, pct_):
            hi, lo = mark * (1 + pct_ / 100), mark * (1 - pct_ / 100)
            return sum(p * q for p, q in (asks if side == "ask" else bids)
                       if (side == "ask" and p <= hi) or (side == "bid" and p >= lo))
        print(f"  depth1000: cum1% bid ${cum('bid',1):,.0f} / ask ${cum('ask',1):,.0f} "
              f"(gate $500,000)  best {bids[0][0]:.6g}/{asks[0][0]:.6g} "
              f"sprd {(asks[0][0]-bids[0][0])/mark*100:.4f}%")
        if s == "TAOUSDT":
            print("  TAO ask ladder 176.0-184.5 (price, size, $):")
            for p, q in [(p, q) for p, q in asks if 176.0 <= p <= 184.5][:30]:
                print(f"     {p:>8.2f} {q:>9.2f} ${p*q:>10,.0f}")
            print("  TAO bid ladder 166.0-176.0 (price, size, $):")
            for p, q in [(p, q) for p, q in bids if 166.0 <= p <= 176.0][:30]:
                print(f"     {p:>8.2f} {q:>9.2f} ${p*q:>10,.0f}")

tm = get("/fapi/v3/time")
print(f"\nvenue clock: {datetime.datetime.fromtimestamp(tm['serverTime']/1000, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]}Z")
log.close()
