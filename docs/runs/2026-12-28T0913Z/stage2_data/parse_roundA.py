#!/usr/bin/env python3
"""Stage 2 round A parse — run 2026-12-28T0913Z. Reads raw payloads, computes the class-1/2/4/5 answers."""
import json, os, re, datetime, statistics

D = os.path.dirname(os.path.abspath(__file__))
def load(n):
    with open(os.path.join(D, n)) as f: return json.load(f)
def loadtxt(n):
    with open(os.path.join(D, n), encoding="utf-8", errors="replace") as f: return f.read()

def ts(ms): return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%d %H:%MZ")

out = {}

# ---------- tickers / venue clock ----------
tick = {}
for s in ("ZECUSDT","SOLUSDT"):
    t = load(f"aster_ticker24hr_{s}.json")
    tick[s] = {"last": t["lastPrice"], "chgPct": t["priceChangePercent"], "high": t["highPrice"], "low": t["lowPrice"],
               "closeTime": ts(int(t["closeTime"])), "qvol": t["quoteVolume"]}
out["tickers"] = tick

# ---------- exchangeInfo filters ----------
ei = load("aster_exchangeInfo.json")
filt = {}
for sym in ei["symbols"]:
    if sym["symbol"] in ("ZECUSDT","SOLUSDT"):
        f = {x["filterType"]: x for x in sym["filters"]}
        filt[sym["symbol"]] = {"status": sym["status"], "tick": f.get("PRICE_FILTER",{}).get("tickSize"),
            "step": f.get("LOT_SIZE",{}).get("stepSize"), "minQty": f.get("LOT_SIZE",{}).get("minQty"),
            "minNotional": f.get("MIN_NOTIONAL",{}).get("notional"),
            "percentPrice": f.get("PERCENT_PRICE",{}), "onboard": sym.get("onboardDate")}
out["venue_filters"] = filt

# ---------- funding cross-venue ----------
pi_all = load("aster_premiumIndex_all.json")
pi = {x["symbol"]: x for x in pi_all}
fund = {"aster": {}}
for s in ("ZECUSDT","SOLUSDT","BTCUSDT"):
    x = pi[s]
    fund["aster"][s] = {"last": x["lastFundingRate"], "mark": x["markPrice"], "index": x["indexPrice"], "next": ts(int(x["nextFundingTime"]))}
for s in ("ZECUSDT","SOLUSDT"):
    h = load(f"aster_fundinghist_{s}.json")
    rates = [float(r["fundingRate"]) for r in h]
    fund["aster"][s]["hist30"] = {"n": len(rates), "pin_count_0.0001": sum(1 for r in rates if abs(r-0.0001)<1e-9),
        "min": min(rates), "max": max(rates), "last3": [(ts(int(r["fundingTime"])), r["fundingRate"]) for r in h[-3:]]}
    b = load(f"binance_pi_{s}.json")
    bh = load(f"binance_fundinghist_{s}.json")
    brates = [float(r["fundingRate"]) for r in bh]
    fund.setdefault("binance", {})[s] = {"last": b["lastFundingRate"], "mark": b["markPrice"], "next": ts(int(b["nextFundingTime"])),
        "hist30_pin": sum(1 for r in brates if abs(r-0.0001)<1e-9), "min": min(brates), "max": max(brates),
        "last3": [(ts(int(r["fundingTime"])), r["fundingRate"]) for r in bh[-3:]]}
    by = load(f"bybit_ticker_{s}.json")["result"]["list"][0]
    byh = load(f"bybit_fundinghist_{s}.json")["result"]["list"]
    fund.setdefault("bybit", {})[s] = {"last": by["fundingRate"], "next": ts(int(by["nextFundingTime"])), "mark": by["markPrice"],
        "hist_last3": [(ts(int(r["fundingRateTimestamp"])), r["fundingRate"]) for r in byh[:3]]}
    ok = load(f"okx_fr_{s.replace('USDT','-USDT-SWAP')}.json")["data"][0]
    okh = load(f"okx_fundinghist_{s.replace('USDT','-USDT-SWAP')}.json")["data"]
    fund.setdefault("okx", {})[s] = {"last": ok["fundingRate"], "next": ts(int(ok["nextFundingTime"])),
        "hist_last3": [(ts(int(r["fundingTime"])), r["fundingRate"]) for r in okh[:3]]}
    g = load(f"gate_contract_{s.replace('USDT','_USDT')}.json")
    fund.setdefault("gate", {})[s] = {"last": g.get("funding_rate"), "cap": g.get("funding_rate_limit"), "interval_h": g.get("funding_interval")}
    bg = load(f"bitget_fr_{s}.json")["data"]
    fund.setdefault("bitget", {})[s] = bg[0] if bg else None
    mx = load(f"mexc_detail_{s.replace('USDT','_USDT')}.json")["data"]
    fund.setdefault("mexc", {})[s] = {"fundingRate": mx.get("fundingRate"), "maxFunding": mx.get("maxFundingRate"), "minFunding": mx.get("minFundingRate")}
hl = load("hyperliquid_metaAndAssetCtxs.json")
uni, ctxs = hl[0], hl[1]
for i, a in enumerate(uni["universe"]):
    if a["name"] in ("ZEC","SOL"):
        c = ctxs[i]
        fund.setdefault("hyperliquid", {})[a["name"]] = {"funding_h": c["funding"], "oi_coin": c["openInterest"], "mark": c["markPx"], "premium": c.get("premium")}
out["funding"] = fund

# ---------- OI ----------
oi = {}
for s in ("ZECUSDT","SOLUSDT"):
    a = load(f"aster_oi_{s}.json")
    oi[s] = {"aster_coin": a["openInterest"], "aster_time": ts(int(a["time"]))}
    bh = load(f"binance_oihist_{s}.json")
    rows = [(int(r["timestamp"]), float(r["sumOpenInterest"]), float(r["sumOpenInterestValue"])) for r in bh]
    last = rows[-1]
    def chg(hours):
        target = last[0] - hours*3600*1000
        cand = min(rows, key=lambda r: abs(r[0]-target))
        return round((last[1]/cand[1]-1)*100, 2)
    peak = max(rows, key=lambda r: r[1]); trough = min(rows, key=lambda r: r[1])
    oi[s]["binance"] = {"now_coin": last[1], "now_usd": last[2], "asof": ts(last[0]),
        "chg_12h_pct": chg(12), "chg_24h_pct": chg(24), "chg_72h_pct": chg(72),
        "peak": [ts(peak[0]), peak[1]], "trough": [ts(trough[0]), trough[1]],
        "series_last8": [(ts(r[0]), r[1]) for r in rows[-8:]]}
    b = load(f"binance_oi_{s}.json")
    oi[s]["binance_now"] = {"coin": b["openInterest"], "time": ts(int(b["time"]))}
    byh = load(f"bybit_oihist_{s}.json")["result"]["list"]
    byrows = [(int(r["timestamp"]), float(r["openInterest"])) for r in byh][::-1]
    oi[s]["bybit"] = {"now": byrows[-1][1], "asof": ts(byrows[-1][0]),
        "chg24_pct": round((byrows[-1][1]/byrows[-25][1]-1)*100,2) if len(byrows)>24 else None,
        "first": [ts(byrows[0][0]), byrows[0][1]]}
    ok = load(f"okx_oi_{s.replace('USDT','-USDT-SWAP')}.json")["data"][0]
    oi[s]["okx"] = {"oi_coin": ok["oi"], "oi_usd": ok["oiUsd"], "asof": ts(int(ok["ts"]))}
out["oi"] = oi

# ---------- Binance long/short ratios ----------
ls = {}
for s in ("ZECUSDT","SOLUSDT"):
    d = {}
    for k, fn in (("topPos","binance_toppos"),("globalAcct","binance_globalLS"),("taker","binance_takerLS")):
        rows = load(f"{fn}_{s}.json")
        field = "buySellRatio" if k=="taker" else "longShortRatio"
        d[k] = {"now": rows[-1][field], "asof": ts(int(rows[-1]["timestamp"])),
                "24h_ago": rows[0][field], "first_asof": ts(int(rows[0]["timestamp"]))}
        if k=="topPos": d[k]["longPct_now"] = rows[-1].get("longAccount")
    ls[s] = d
out["binance_ratios"] = ls

# ---------- klines: VWAP + correlation ----------
def klines(fn):
    rows = load(fn)
    # [openTime,o,h,l,c,vol,closeTime,...]; drop forming bar (closeTime > now)
    now_ms = datetime.datetime.now(datetime.timezone.utc).timestamp()*1000
    out=[]
    for r in rows:
        if int(r[6]) <= now_ms:
            out.append({"t": int(r[0]), "o": float(r[1]), "h": float(r[2]), "l": float(r[3]), "c": float(r[4]), "v": float(r[5]), "ct": int(r[6])})
    return out

def vwap(bars, n):
    sel = bars[-n:]
    num = sum((b["h"]+b["l"]+b["c"])/3*b["v"] for b in sel)
    den = sum(b["v"] for b in sel)
    return round(num/den, 2) if den else None

def vwap_since(bars, start_ms):
    sel = [b for b in bars if b["t"] >= start_ms]
    num = sum((b["h"]+b["l"]+b["c"])/3*b["v"] for b in sel)
    den = sum(b["v"] for b in sel)
    return round(num/den,2) if den else None

def day_ms(d):  # Dec day 2026 00:00Z
    return int(datetime.datetime(2026,12,d,0,0,tzinfo=datetime.timezone.utc).timestamp()*1000)

vw = {}
series = {}
for venue, pre in (("aster","aster"),("binance","binance")):
    for s in ("ZECUSDT","SOLUSDT"):
        bars = klines(f"{pre}_klines_{s}_1h_200.json")
        series[(venue,s)] = bars
        d = {"last_completed": [ts(bars[-1]["ct"]), bars[-1]["c"]], "n_bars": len(bars)}
        for n,label in ((12,"12h"),(24,"24h"),(48,"48h"),(72,"72h"),(120,"5d"),(168,"7d")):
            d[label] = vwap(bars,n)
        for day in (26,27,28):
            d[f"sess_Dec{day}"] = vwap_since(bars, day_ms(day))
        d["week_anchor_Dec21"] = vwap_since(bars, day_ms(21))
        vw[f"{venue}_{s}"] = d
out["vwap"] = vw

def rets(bars):
    return [bars[i]["c"]/bars[i-1]["c"]-1 for i in range(1,len(bars))]
def corr(a,b):
    n=min(len(a),len(b)); a=a[-n:]; b=b[-n:]
    ma,mb=statistics.mean(a),statistics.mean(b)
    cov=sum((x-ma)*(y-mb) for x,y in zip(a,b))
    va=sum((x-ma)**2 for x in a); vb=sum((y-mb)**2 for y in b)
    r=cov/(va*vb)**0.5 if va and vb else None
    beta=cov/vb if vb else None
    return round(r,3), round(beta,3)
cor={}
btc = klines("aster_klines_BTCUSDT_1h_200.json")
for s in ("ZECUSDT","SOLUSDT"):
    zb = series[("aster",s)]
    for label, n in (("72h",72),("today_24h",24),("48h",48)):
        r,beta = corr(rets(zb)[-n:], rets(btc)[-n:])
        cor[f"{s}_BTC_{label}"] = {"r":r,"beta":beta}
r,beta = corr(rets(series[("aster","ZECUSDT")])[-72:], rets(series[("aster","SOLUSDT")])[-72:])
cor["ZEC_SOL_72h"]={"r":r,"beta":beta}
r,beta = corr(rets(series[("aster","ZECUSDT")])[-24:], rets(series[("aster","SOLUSDT")])[-24:])
cor["ZEC_SOL_today_24h"]={"r":r,"beta":beta}
out["correlation"]=cor

# ---------- Deribit expiries + DVOL ----------
inst = load("deribit_btc_options.json")["result"]
win_start = day_ms(28)+9*3600*1000+45*60*1000
win_end = day_ms(31)
exp = sorted(set(i["expiration_timestamp"] for i in inst))
in_win = [ts(e) for e in exp if win_start <= e <= win_end]
nxt = [ts(e) for e in exp if e > win_end][:3]
dv = load("deribit_dvol_btc_72h.json")["result"]["data"]
out["deribit"] = {"btc_option_expiries_in_window_28Dec0945Z_31Dec00Z": in_win, "next_after": nxt,
    "dvol_last": dv[-1][4] if dv else None, "dvol_72h_min": min(r[3] for r in dv), "dvol_72h_max": max(r[2] for r in dv),
    "sol_options_count": len(load("deribit_sol_options.json")["result"])}

# ---------- Polymarket ----------
pm={}
for d in (28,29,30):
    ev = load(f"polymarket_btc_dec{d}.json")
    if not ev: pm[f"dec{d}"]="EMPTY"; continue
    e=ev[0]; mk={}
    for m in e.get("markets",[]):
        q=m.get("question",""); outcomes=json.loads(m.get("outcomePrices","[]")) if isinstance(m.get("outcomePrices"),str) else m.get("outcomePrices",[])
        mk[q]={"prices":outcomes,"vol":m.get("volume"),"liquidity":m.get("liquidity"),"endDate":m.get("endDate")}
    pm[f"dec{d}"]={"title":e.get("title"),"markets":mk}
fed = load("polymarket_fed_jan.json")
if fed:
    e=fed[0]; mk={}
    for m in e.get("markets",[]):
        prices=json.loads(m.get("outcomePrices","[]")) if isinstance(m.get("outcomePrices"),str) else m.get("outcomePrices",[])
        mk[m.get("question","")]={"prices":prices,"vol":m.get("volume")}
    pm["fed_jan"]={"title":e.get("title"),"updated":e.get("updatedAt"),"markets":mk}
out["polymarket"]=pm

# ---------- Fed December calendar ----------
fedhtml = loadtxt("fed_2026_december.html")
text = re.sub(r"<[^>]+>", " ", fedhtml)
text = re.sub(r"\s+", " ", text)
rows=[]
for m in re.finditer(r"(December\s+(2[6-9]|3[01])[^A-Za-z]{0,3}(?:2026)?)(.{0,220})", text):
    rows.append(m.group(0)[:260])
out["fed_dec_calendar_snips"]=rows[:40]
# H.4.1 / H.8 / H.10 mentions
for pat in (r"H\.4\.1.{0,160}", r"H\.8.{0,160}", r"H\.10.{0,160}", r"Minutes.{0,160}", r"FOMC.{0,160}"):
    ms=[m.group(0)[:200] for m in re.finditer(pat, text)]
    out.setdefault("fed_patterns",{})[pat]=ms[:8]

# ---------- Treasury auctions ----------
ann = load("treasury_announced.json")
auc = load("treasury_auctioned.json")
def filt_a(rows):
    r=[]
    for x in rows:
        ad = x.get("auctionDate","")
        if ad and ad[:10] in ("2026-12-28","2026-12-29","2026-12-30","2026-12-31"):
            r.append({k:x.get(k) for k in ("securityType","securityTerm","auctionDate","auctionTime","offeringAmt","announcementDate","cusip")})
    return r
out["treasury_announced_in_window"]=filt_a(ann)
out["treasury_auctioned_in_window"]=filt_a(auc)
recent=[{k:x.get(k) for k in ("securityType","securityTerm","auctionDate","auctionTime","highYield","bidToCover","offeringAmt")} for x in auc if x.get("auctionDate","")[:10] in ("2026-12-22","2026-12-23","2026-12-24","2026-12-26","2026-12-27")]
out["treasury_recent_results"]=recent[:12]

# ---------- BLS / BEA / Census ----------
bls = loadtxt("bls_12_sched.html"); bt = re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",bls))
out["bls_dec_snips"]=[m.group(0)[:200] for m in re.finditer(r"(Dec(?:ember)?\.?\s*(?:2[6-9]|3[01])).{0,160}", bt)][:20]
bea = loadtxt("bea_schedule.html"); bet=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",bea))
out["bea_dec_snips"]=[m.group(0)[:220] for m in re.finditer(r"(Dec(?:ember)?\.?\s*(?:2[6-9]|3[01])).{0,180}", bet)][:20]
cen = loadtxt("census_calendar.html"); ct=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",cen))
out["census_dec_snips"]=[m.group(0)[:220] for m in re.finditer(r"(Dec(?:ember)?\.?\s*(?:2[6-9]|3[01])).{0,180}", ct)][:20]
out["census_advance_snips"]=[m.group(0)[:260] for m in re.finditer(r"Advance.{0,220}", ct)][:8]

# ---------- Blockchair ZEC ----------
bc = load("blockchair_zcash_stats.json")["data"]
out["zcash_stats"]={k:bc.get(k) for k in ("blocks","transactions","inflation_24h","inflation_usd_24h","circulation","circulation_usd","market_price_usd","hashrate_24h","difficulty","best_block_height","best_block_time","mempool_transactions")}
inf = bc.get("inflation_24h")
if inf: out["zcash_stats"]["inflation_ZEC_per_day"]=round(inf/1e8,1)

# ---------- Solana structural ----------
tvl = load("llama_solana_tvl.json")
out["solana_tvl"]={"last":[tvl[-1]["date"], round(tvl[-1]["tvl"]/1e9,3)],"7d_ago":[tvl[-8]["date"], round(tvl[-8]["tvl"]/1e9,3)],
    "chg7d_pct": round((tvl[-1]["tvl"]/tvl[-8]["tvl"]-1)*100,2)}
st = load("llama_solana_stables.json")
last=st[-1]; wk=st[-8]
def stot(x):
    tc=x.get("totalCirculatingUSD") or x.get("totalCirculating") or {}
    if isinstance(tc,dict): return sum(v for v in tc.values() if isinstance(v,(int,float)))
    return tc
def sdate(x): return datetime.datetime.fromtimestamp(int(x["date"]),datetime.timezone.utc).strftime("%Y-%m-%d")
out["solana_stables"]={"last_date":sdate(last),"last_B":round(stot(last)/1e9,3),"7d_ago_date":sdate(wk),"7d_ago_B":round(stot(wk)/1e9,3),
    "chg7d_pct":round((stot(last)/stot(wk)-1)*100,2)}
dex = load("llama_solana_dexs.json")
out["solana_dex"]={"total24h":dex.get("total24h"),"total7d":dex.get("total7d"),"change_24h":dex.get("change_24h"),"change_7d":dex.get("change_7d")}
fe = load("llama_solana_fees.json")
out["solana_fees"]={"total24h":fe.get("total24h"),"total7d":fe.get("total7d"),"total30d":fe.get("total30d"),"change_24h":fe.get("change_24h"),"change_7d":fe.get("change_7d")}

with open(os.path.join(D,"roundA_summary.json"),"w") as f: json.dump(out,f,indent=1,default=str)
print(json.dumps(out,indent=1,default=str)[:12000])
print("...FULL SUMMARY -> roundA_summary.json")