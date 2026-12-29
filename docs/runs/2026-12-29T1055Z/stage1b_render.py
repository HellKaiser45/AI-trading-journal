#!/usr/bin/env python3
# Run 2026-12-29T1055Z — stage 1b positioning + funding persistence + chart render. Public GETs.
import json, urllib.request, datetime, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle

OUT = os.path.dirname(os.path.abspath(__file__))
ledger = []
def get(url, tag):
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "pm-desk/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
        fn = os.path.join(OUT, tag + ".json"); json.dump(data, open(fn, "w"))
        ledger.append(f"{t0} GET {url} -> {tag}.json OK")
        return data
    except Exception as e:
        ledger.append(f"{t0} GET {url} -> FAIL {e}")
        return None
def ts(ms): return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%m-%dT%H:%MZ")

# ANT funding persistence (Aster settled history)
fr = get("https://fapi.asterdex.com/fapi/v1/fundingRate?symbol=ANTUSDT&limit=40", "ant_fundingRate")
if fr:
    print("=== ANTUSDT settled funding (last 24) ===")
    for x in fr[-24:]:
        print(ts(int(x["fundingTime"])), f"{float(x['fundingRate'])*100:+.4f}%")
# ZEC premium (missed earlier)
zp = get("https://fapi.asterdex.com/fapi/v1/premiumIndex?symbol=ZECUSDT", "prem_ZECUSDT")
if zp: print("ZEC mark", zp["markPrice"], "index", zp["indexPrice"], "fund", zp["lastFundingRate"], "next", ts(int(zp["nextFundingTime"])))
# BTC Binance positioning fresh
for ep, tag in (("openInterestHist?symbol=BTCUSDT&period=1h&limit=16","btc_bin_oi"),
                ("topLongShortPositionRatio?symbol=BTCUSDT&period=1h&limit=12","btc_bin_top"),
                ("takerlongshortRatio?symbol=BTCUSDT&period=1h&limit=12","btc_bin_taker")):
    d = get("https://fapi.binance.com/futures/data/"+ep, tag)
    if d:
        print(f"=== BTC Binance {tag} ===")
        for x in d[-12:]:
            k = {kk:vv for kk,vv in x.items() if kk not in ('symbol',)}
            print(ts(int(x.get('timestamp',0))), k)
# ANT Binance (may not list this equity perp)
ao = get("https://fapi.binance.com/futures/data/openInterestHist?symbol=ANTUSDT&period=1h&limit=8", "ant_bin_oi")
print("ANT Binance OI:", "listed" if ao else "NOT listed / no data")
# DefiLlama unlocks
ul = get("https://api.llama.fi/unlocks", "llama_unlocks")
if ul:
    try:
        nd = ul.get("__NEXT_DATA__") or ul
        print("unlocks payload keys:", list(ul.keys())[:8])
    except Exception as e:
        print("unlocks parse", e)

# ---- chart render from saved klines ----
def render(sym, iv, bars, fname, title):
    data = json.load(open(os.path.join(OUT, f"k_{sym}_{iv}.json")))
    data = data[-bars:]
    times = [datetime.datetime.fromtimestamp(b[0]/1000, datetime.timezone.utc) for b in data]
    o=[float(b[1]) for b in data]; h=[float(b[2]) for b in data]; l=[float(b[3]) for b in data]; c=[float(b[4]) for b in data]; v=[float(b[5]) for b in data]
    fig,(ax,axv)=plt.subplots(2,1,figsize=(16,9),gridspec_kw={'height_ratios':[4,1]},sharex=True)
    x=mdates.date2num(times)
    w = (x[1]-x[0])*0.6 if len(x)>1 else 0.02
    for i in range(len(x)):
        col='#26a69a' if c[i]>=o[i] else '#ef5350'
        ax.plot([x[i],x[i]],[l[i],h[i]],color=col,lw=0.8)
        ax.add_patch(Rectangle((x[i]-w/2,min(o[i],c[i])),w,abs(c[i]-o[i]) or 1e-9,color=col))
    ax.set_title(title); ax.grid(alpha=0.25); ax.xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H:%M'))
    axv.bar(x,v,width=w,color=['#26a69a' if c[i]>=o[i] else '#ef5350' for i in range(len(x))]); axv.grid(alpha=0.25)
    axv.xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H:%M'))
    fig.autofmt_xdate(); fig.tight_layout()
    fig.savefig(os.path.join(OUT,fname),dpi=110); plt.close(fig)
    print("rendered", fname, f"{len(data)} bars, last C {c[-1]:.6g} H {max(h):.6g} L {min(l):.6g}")

for sym in ("ANTUSDT","BTCUSDT","ZECUSDT"):
    render(sym,"1h",72,f"{sym}_1h.png",f"{sym} 1h (Aster fapi, 72 bars)")
    render(sym,"4h",42,f"{sym}_4h.png",f"{sym} 4h (Aster fapi, 42 bars)")

open(os.path.join(OUT,"fetch_log_stage1b.txt"),"w").write("\n".join(ledger)+"\n")
print("DONE", len(ledger), "calls")
