#!/usr/bin/env python3
"""Stage 2 round A analysis: VWAP shelves (5d/7d + sessions), coin OI deltas,
cross-venue funding, Deribit expiries inside horizon, DVOL, Hyperliquid ctxs.
Reads only fetched JSON. Prints a summary; saves summary JSON. No invented numbers.
"""
import json, datetime, os

D = "docs/runs/2026-12-27T2220Z/stage2_data"
def load(n):
    try: return json.load(open(f"{D}/{n}.json"))
    except Exception: return None

def ts(ms): return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%m-%d %H:%MZ")

out = {}
for sym in ("ZECUSDT", "SOLUSDT"):
    k = load(f"klines_{sym}_1h_200")
    if not k: continue
    # kline rows: [openTime,o,h,l,c,vol,closeTime,...]
    rows = [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in k]
    last_open = rows[-1][0]
    now_ms = datetime.datetime.now(datetime.timezone.utc).timestamp()*1000
    forming = last_open + 3600*1000 > now_ms
    done = rows[:-1] if forming else rows[:]
    def vwap(sub):
        num = sum(((h+l+c)/3)*v for _,o,h,l,c,v in sub)
        den = sum(v for _,o,h,l,c,v in sub)
        return num/den if den else None
    res = {"forming_bar_excluded": forming, "last_completed_close": done[-1][4],
           "last_completed_bar": ts(done[-1][0]), "bars_fetched": len(rows)}
    for label, n in (("12h",12),("24h",24),("48h",48),("72h",72),("5d",120),("7d",168)):
        res[f"vwap_{label}"] = round(vwap(done[-n:]), 4) if len(done)>=n else None
    # session-anchored VWAPs (00:00Z anchors)
    for day in (21,25,26,27):
        anchor = datetime.datetime(2026,12,day,0,0,tzinfo=datetime.timezone.utc).timestamp()*1000
        sub = [r for r in done if r[0] >= anchor]
        res[f"session_vwap_dec{day}"] = round(vwap(sub),4) if sub else None
        res[f"session_dec{day}_bars"] = len(sub)
    # volume profile: top volume bars in 7d
    wk = done[-168:]
    top = sorted(wk, key=lambda r: -r[5])[:6]
    res["top_volume_bars_7d"] = [(ts(r[0]), r[4], round(r[5],1)) for r in top]
    out[sym] = res

print("=== VWAP / price geometry (Aster 1h, typical-price x base volume) ===")
print(json.dumps(out, indent=1))

print("\n=== COIN OI ===")
for sym in ("ZECUSDT","SOLUSDT"):
    a = load(f"aster_oi_{sym}")
    print(f"Aster {sym}: {a}")
    b = load(f"binance_oihist_{sym}")
    if b:
        pts = [(ts(int(x['timestamp'])), float(x['sumOpenInterest']), float(x['sumOpenInterestValue'])) for x in b]
        print(f"Binance {sym} OI hist (coin, USDT): first {pts[0]}, 24h-ago {pts[-25] if len(pts)>=25 else pts[0]}, 12h-ago {pts[-13] if len(pts)>=13 else pts[0]}, last {pts[-1]}")
        mx = max(pts, key=lambda p:p[1]); mn = min(pts, key=lambda p:p[1])
        print(f"  72h max {mx}  min {mn}")
    y = load(f"bybit_oihist_{sym}")
    if y and y.get('result',{}).get('list'):
        lst = y['result']['list']
        pts = [(ts(int(x['timestamp'])), float(x['openInterest'])) for x in lst][::-1]
        print(f"Bybit {sym} OI hist: first {pts[0]}, last {pts[-1]}, 24h-ago {pts[-25] if len(pts)>=25 else pts[0]}")
    o = load(f"okx_oi_{sym.replace('USDT','-USDT-SWAP')}")
    if o and o.get('data'): print(f"OKX {sym}: {o['data'][0]}")

print("\n=== FUNDING cross-venue (current + recent settlements) ===")
for sym,inst in (("ZECUSDT","ZEC-USDT-SWAP"),("SOLUSDT","SOL-USDT-SWAP")):
    print(f"--- {sym} ---")
    ah = load(f"aster_fundinghist_{sym}")
    if ah: print("Aster last 6:", [(ts(int(x['fundingTime'])), x['fundingRate']) for x in ah[-6:]])
    bp = load(f"binance_pi_{sym}")
    if bp: print("Binance pi:", {k:bp.get(k) for k in ('lastFundingRate','nextFundingTime','markPrice','indexPrice')})
    bh = load(f"binance_fundinghist_{sym}")
    if bh: print("Binance last 6:", [(ts(int(x['fundingTime'])), x['fundingRate']) for x in bh[-6:]])
    bt = load(f"bybit_ticker_{sym}")
    if bt and bt.get('result',{}).get('list'):
        t = bt['result']['list'][0]
        print("Bybit:", {k:t.get(k) for k in ('fundingRate','nextFundingTime','openInterest','lastPrice','markPrice')})
    yh = load(f"bybit_fundinghist_{sym}")
    if yh and yh.get('result',{}).get('list'):
        print("Bybit last 6:", [(ts(int(x['fundingRateTimestamp'])), x['fundingRate']) for x in yh['result']['list'][:6]])
    of = load(f"okx_fr_{inst}")
    if of and of.get('data'): print("OKX:", {k:of['data'][0].get(k) for k in ('fundingRate','nextFundingRate','fundingTime','method')})
    oh = load(f"okx_fundinghist_{inst}")
    if oh and oh.get('data'): print("OKX last 6:", [(ts(int(x['fundingTime'])), x['fundingRate']) for x in oh['data'][:6]])
    g = load(f"gate_contract_{sym.replace('USDT','_USDT')}")
    if g: print("Gate:", {k:g.get(k) for k in ('funding_rate','funding_interval','funding_next_apply','mark_price','quanto_multiplier')})
    bg = load(f"bitget_fr_{sym}")
    if bg and bg.get('data'): print("Bitget:", bg['data'])
    mx = load(f"mexc_detail_{sym.replace('USDT','_USDT')}")
    if mx and mx.get('data'): print("MEXC:", {k:mx['data'].get(k) for k in ('fundingRate','nextFundingRateTime','fairPrice')})

hl = load("hyperliquid_metaAndAssetCtxs")
if hl:
    uni = hl[0]['universe']; ctxs = hl[1]
    print("--- Hyperliquid ---")
    for name in ("BTC","SOL","ZEC","HYPE","AVAX","TAO"):
        for i,u in enumerate(uni):
            if u['name']==name:
                c = ctxs[i]
                print(name, {k:c.get(k) for k in ('funding','openInterest','markPx','oraclePx','premium')})

print("\n=== DERIBIT expiries (horizon 27 Dec 22:45Z -> 29 Dec ~10:00Z) ===")
h0 = datetime.datetime(2026,12,27,22,45,tzinfo=datetime.timezone.utc).timestamp()*1000
h1 = datetime.datetime(2026,12,29,10,0,tzinfo=datetime.timezone.utc).timestamp()*1000
for f in ("deribit_btc_options","deribit_btc_futures","deribit_sol_options"):
    d = load(f)
    if d and d.get('result'):
        exps = sorted({int(x['expiration_timestamp']) for x in d['result']})
        inside = [ts(e) for e in exps if h0 <= e <= h1]
        nxt = [ts(e) for e in exps if e > h0][:6]
        print(f"{f}: n={len(d['result'])} expiries inside horizon: {inside}; next 6: {nxt}")
dv = load("deribit_dvol_btc_72h")
if dv and dv.get('result',{}).get('data'):
    data = dv['result']['data']
    print("DVOL BTC first/last:", data[0], data[-1], "min/max close:", min(x[4] for x in data), max(x[4] for x in data))

json.dump(out, open(f"{D}/vwap_summary.json","w"), indent=1)
print("\nANALYSIS DONE", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
