#!/usr/bin/env python3
"""Stage 1 search round 2 summary: structure from fetched Aster klines (fetch 22:35-22:36Z),
funding from premiumIndex, tradability from exchangeInfo. Transformation of fetched data only.
"""
import json, datetime

OUT = "docs/runs/2026-12-27T2220Z/stage1_data"
SHORTLIST = ["ETHUSDT","SOLUSDT","XRPUSDT","DOGEUSDT","BNBUSDT","ZECUSDT","ENAUSDT",
             "STRKUSDT","LITUSDT","SKYAIUSDT","BTWUSDT","BELUSDT","MAGMAUSDT",
             "RIVERUSDT","ASTERUSDT","SAHARAUSDT"]

pi = {r["symbol"]: r for r in json.load(open(f"{OUT}/premiumIndex_all.json"))}
ei = {s["symbol"]: s for s in json.load(open(f"{OUT}/exchangeInfo.json"))["symbols"]}

def klines(sym, tf):
    raw = json.load(open(f"{OUT}/klines_{sym}_{tf}.json"))
    # [openTime, open, high, low, close, volume, closeTime, ...]
    return [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in raw]

def ts(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%m-%dT%H:%MZ")

def atr(ks, n=14):
    trs = []
    for i in range(1, len(ks)):
        h, l, pc = ks[i][2], ks[i][3], ks[i-1][4]
        trs.append(max(h-l, abs(h-pc), abs(l-pc)))
    if len(trs) < n: return None
    a = sum(trs[:n])/n
    for tr in trs[n:]:
        a = (a*(n-1)+tr)/n
    return a

def swings(ks, w=2):
    hi, lo = [], []
    for i in range(w, len(ks)-w):
        if all(ks[i][2] >= ks[j][2] for j in range(i-w, i+w+1) if j != i):
            hi.append((ts(ks[i][0]), ks[i][2]))
        if all(ks[i][3] <= ks[j][3] for j in range(i-w, i+w+1) if j != i):
            lo.append((ts(ks[i][0]), ks[i][3]))
    return hi[-6:], lo[-6:]

def filters(sym):
    s = ei.get(sym)
    if not s: return "NOT LISTED"
    f = {x["filterType"]: x for x in s["filters"]}
    pf = f.get("PRICE_FILTER", {}); ls = f.get("LOT_SIZE", {}); mn = f.get("MIN_NOTIONAL", {})
    od = s.get("onboardDate")
    ods = datetime.datetime.fromtimestamp(od/1000, datetime.timezone.utc).strftime("%Y-%m-%d") if od else "?"
    return (f"status {s['status']} tick {pf.get('tickSize')} step {ls.get('stepSize')} "
            f"minQty {ls.get('minQty')} minNotional {mn.get('notional')} listed {ods}")

for sym in SHORTLIST:
    print("="*100)
    print(sym, "|", filters(sym))
    p = pi.get(sym, {})
    fr = p.get("lastFundingRate"); nft = p.get("nextFundingTime")
    nfts = datetime.datetime.fromtimestamp(int(nft)/1000, datetime.timezone.utc).strftime("%m-%dT%H:%MZ") if nft else "?"
    print(f"  funding {fr} (next {nfts})  mark {p.get('markPrice')}  index {p.get('indexPrice')}")
    for tf in ("1d","4h","1h"):
        ks = klines(sym, tf)
        if not ks:
            print(f"  {tf}: NO DATA"); continue
        hi = max(k[2] for k in ks); lo = min(k[3] for k in ks)
        a = atr(ks)
        last = ks[-1]
        forming = last[0] + (86400000 if tf=="1d" else 14400000 if tf=="4h" else 3600000) > int(datetime.datetime.now(datetime.timezone.utc).timestamp()*1000)
        print(f"  {tf}: n={len(ks)} range {lo:.6g}..{hi:.6g} lastClose {last[4]:.6g} ({ts(last[0])}{' FORMING' if forming else ''}) "
              f"ATR14 {a:.6g} ({a/last[4]*100:.2f}%)" if a else f"  {tf}: n={len(ks)} range {lo:.6g}..{hi:.6g} lastClose {last[4]:.6g}")
        if tf == "1d":
            print("    daily closes last 10:", ", ".join(f"{ts(k[0])[:5]}:{k[4]:.6g}" for k in ks[-10:]))
        if tf == "4h":
            sh, sl = swings(ks)
            print("    4h swing highs:", ", ".join(f"{t}:{v:.6g}" for t,v in sh))
            print("    4h swing lows: ", ", ".join(f"{t}:{v:.6g}" for t,v in sl))
        if tf == "1h":
            print("    1h closes last 12:", ", ".join(f"{ts(k[0])}:{k[4]:.6g}" for k in ks[-12:]))
            sh, sl = swings(ks)
            print("    1h swing highs:", ", ".join(f"{t}:{v:.6g}" for t,v in sh))
            print("    1h swing lows: ", ", ".join(f"{t}:{v:.6g}" for t,v in sl))
