#!/usr/bin/env python3
"""Stage 1 round 4 — run 2026-12-28T1411Z (sleeve-trend).
(a) 1000-level depth -> real cumulative quote depth at 0.25/0.5/1/2% (can the sleeve LEAVE at its price?)
(b) openInterest + openInterestHist (coin-denominated OI change: new positions vs covering)
(c) correlation of each candidate's 1h returns with ZECUSDT and BTCUSDT over 24h/48h (concentration price)
(d) VWAP shelf table + the interior structure below the flush low, for BTC/DOGE/BNB
PUBLIC reads only."""
import json, urllib.request, datetime, os, math

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
log = open(f"{OUT}/fetch_log.txt", "a")

def get(path, params=None):
    url = BASE + path
    if params: url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "sleeve-trend-stage1/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
    except Exception as e:
        log.write(f"{t0}  GET {url}  FAIL {e}\n"); log.flush(); return None
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK ({len(json.dumps(data))} bytes)\n"); log.flush()
    return data

NARROW = ["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","HYPEUSDT","DOGEUSDT","ZECUSDT","BNBUSDT","ASTERUSDT"]

print("### (a) 1000-level depth: cumulative QUOTE depth (USDT) each side ###")
print(f"{'sym':<12}{'mark':>11}  {'bid0.25%':>11}{'ask0.25%':>11} {'bid0.5%':>11}{'ask0.5%':>11} "
      f"{'bid1%':>11}{'ask1%':>11} {'bid2%':>12}{'ask2%':>12} {'spread%':>8}")
for s in NARROW:
    pi = get("/fapi/v3/premiumIndex", {"symbol": s})
    dp = get("/fapi/v3/depth", {"symbol": s, "limit": 1000})
    if not dp or not pi: continue
    json.dump(dp, open(f"{OUT}/depth1000_{s}.json","w"))
    mark = float(pi["markPrice"])
    bids = [(float(p), float(q)) for p,q in dp["bids"]]; asks = [(float(p), float(q)) for p,q in dp["asks"]]
    def cum(side, pct):
        hi = mark*(1+pct/100); lo = mark*(1-pct/100); t = 0.0
        for p,q in (asks if side=="ask" else bids):
            if (side=="ask" and p<=hi) or (side=="bid" and p>=lo): t += p*q
        return t
    spr = (asks[0][0]-bids[0][0])/mark*100
    print(f"{s:<12}{mark:>11.6g}  {cum('bid',.25):>11,.0f}{cum('ask',.25):>11,.0f} {cum('bid',.5):>11,.0f}{cum('ask',.5):>11,.0f} "
          f"{cum('bid',1):>11,.0f}{cum('ask',1):>11,.0f} {cum('bid',2):>12,.0f}{cum('ask',2):>12,.0f} {spr:>8.4f}")

print("\n### (b) open interest NOW (coin-denominated) + taker buy/sell ratio ###")
print("   NOTE: /futures/data/v1/openInterestHist is NOT served by Aster (returns an HTML error page,"
      " logged as FAIL) -> no OI history from the venue. Absence logged for stage 2.")
for s in NARROW:
    oi = get("/fapi/v3/openInterest", {"symbol": s})
    if not oi: continue
    now = float(oi["openInterest"])
    ot = datetime.datetime.fromtimestamp(int(oi["time"])/1000, datetime.timezone.utc).strftime("%H:%M:%SZ")
    snap = json.load(open(f"{OUT}/snap_{s}.json"))
    mark = float(snap["premium"]["markPrice"])
    tk = get("/fapi/v3/ticker/24hr", {"symbol": s})
    wq, wv = float(tk["weightedAvgPrice"]), float(tk["quoteVolume"])
    print(f"{s:<12} OI {now:>14,.2f} coins = {now*mark:>13,.0f} USDT (t {ot}) | 24h qvol {wv/1e6:>7.1f}M"
          f" | OI/qvol {now*mark/wv:>6.2f}x")

print("\n### (c) 1h-return correlations vs ZECUSDT and BTCUSDT ###")
def rets(sym, n):
    ks = json.load(open(f"{OUT}/klines_{sym}_1h.json"))
    c = [float(r[4]) for r in ks]
    return [c[i]/c[i-1]-1 for i in range(len(c)-n, len(c))]
def corr(a, b):
    n = min(len(a), len(b)); a, b = a[-n:], b[-n:]
    ma, mb = sum(a)/n, sum(b)/n
    cov = sum((x-ma)*(y-mb) for x,y in zip(a,b))
    va = math.sqrt(sum((x-ma)**2 for x in a)); vb = math.sqrt(sum((y-mb)**2 for y in b))
    return cov/(va*vb) if va and vb else float("nan")
zr24, zr48, br24, br48 = rets("ZECUSDT",24), rets("ZECUSDT",48), rets("BTCUSDT",24), rets("BTCUSDT",48)
print(f"{'sym':<12}{'r vs ZEC 24h':>13}{'48h':>8}{'r vs BTC 24h':>14}{'48h':>8}{'beta~BTC 48h':>14}")
for s in NARROW:
    if s in ("ZECUSDT","BTCUSDT"):
        pass
    r24, r48 = rets(s,24), rets(s,48)
    bnum = sum((x-sum(r48)/len(r48))*(y-sum(br48)/len(br48)) for x,y in zip(r48,br48))
    bden = sum((y-sum(br48)/len(br48))**2 for y in br48)
    print(f"{s:<12}{corr(r24,zr24):>13.3f}{corr(r48,zr48):>8.3f}{corr(r24,br24):>14.3f}{corr(r48,br48):>8.3f}{bnum/bden:>14.2f}")
print(f"  (ZEC vs BTC: r24 {corr(zr24,br24):.3f}  r48 {corr(zr48,br48):.3f})")
log.close()
