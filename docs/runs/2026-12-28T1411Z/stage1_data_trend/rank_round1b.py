#!/usr/bin/env python3
"""Stage 1 round 1b — rank the already-fetched 24hr sweep locally (no new venue call).
The 20M floor was too high for holiday-week Aster: print the top 45 USDT pairs by quote volume."""
import json, datetime
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
rows = json.load(open(f"{OUT}/ticker24hr_all.json"))
ex = json.load(open(f"{OUT}/exchangeInfo.json"))
prem = json.load(open(f"{OUT}/premiumIndex_all.json"))
status = {s["symbol"]: s["status"] for s in ex["symbols"]}
fund = {p["symbol"]: p for p in prem}
RWA = ("USD1","XAU","XAG","CL","NVDA","MSTR","SOXL","SAMSUNG","UNITREE","QQQ","MU","SNDK","SKHYNIX",
       "TSLA","AAPL","SPY","ANT","COIN","MARA","NATGAS")
out = []
for r in rows:
    s = r["symbol"]
    if not s.endswith("USDT") or status.get(s) != "TRADING":
        continue
    hi, lo, last = float(r["highPrice"]), float(r["lowPrice"]), float(r["lastPrice"])
    out.append(dict(symbol=s, qv=float(r["quoteVolume"]), last=last, hi=hi, lo=lo,
                    chg=float(r["priceChangePercent"]),
                    pos=round((last-lo)/(hi-lo),3) if hi>lo else .5,
                    funding=round(float(fund.get(s,{}).get("lastFundingRate",0))*100,4),
                    rwa=any(s.startswith(p) for p in RWA)))
out.sort(key=lambda d: -d["qv"])
print(f"{'#':>3} {'symbol':<14}{'qvol(M)':>9}{'last':>13}{'chg%':>8}{'pos':>7}{'fund%':>9}  tag")
for i,d in enumerate(out[:45],1):
    tag = "RWA" if d["rwa"] else ""
    if d["chg"] >= 6: tag += " BIG-UP"
    if d["chg"] <= -6: tag += " BIG-DOWN"
    print(f"{i:>3} {d['symbol']:<14}{d['qv']/1e6:>9.2f}{d['last']:>13.6g}{d['chg']:>8.2f}{d['pos']:>7.2f}{d['funding']:>9.4f}  {tag}")
print("\n--- movers with qvol >= 3M, |chg| >= 4% (structure candidates, both directions) ---")
mv = [d for d in out if d["qv"]>=3e6 and abs(d["chg"])>=4]
mv.sort(key=lambda d: -d["chg"])
for d in mv:
    print(f"{d['symbol']:<14}{d['qv']/1e6:>8.2f}M  chg {d['chg']:>7.2f}%  pos {d['pos']:>5.2f}  last {d['last']:.6g}  hi {d['hi']:.6g} lo {d['lo']:.6g}  fund {d['funding']:.4f}%  {'RWA' if d['rwa'] else ''}")
json.dump(out, open(f"{OUT}/round1_ranked.json","w"), indent=1)
