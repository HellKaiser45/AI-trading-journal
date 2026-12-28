#!/usr/bin/env python3
"""Stage 1 round 2d — 1d structure + VWAP shelves for the >=20M-liquid universe (BTC/ETH/SOL/XRP)
and the named secondary tier (HYPE/DOGE/ZEC/MAGMA/BNB/ASTER). Local JSON only, no venue calls.
VWAPs are anchored: 24h = last 24 1h bars; session = since 00:00Z today; 5d/7d = last 120/168 1h bars.
"""
import json, datetime
OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
NAMES = ["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","HYPEUSDT","DOGEUSDT","ZECUSDT","MAGMAUSDT","BNBUSDT","ASTERUSDT"]
def load(sym, iv):
    return [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5]))
            for r in json.load(open(f"{OUT}/klines_{sym}_{iv}.json"))]
def iso(ms, f="%m-%dT%H:%M"):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime(f)
def vwap(ks):
    num = sum(((h+l+c)/3)*v for _,o,h,l,c,v in ks); den = sum(v for _,o,h,l,c,v in ks)
    return num/den if den else float("nan")

for sym in NAMES:
    kd, k4, k1 = load(sym,"1d"), load(sym,"4h"), load(sym,"1h")
    print("="*100); print(f"{sym}  1d last 12 bars")
    for t,o,h,l,c,v in kd[-12:]:
        print(f"  {iso(t,'%Y-%m-%d')}  O {o:<11.6g} H {h:<11.6g} L {l:<11.6g} C {c:<11.6g} {'+' if c>=o else '-'}")
    # 1d pivot structure over the last 10 completed bars
    hi = [k[2] for k in kd[-11:-1]]; lo = [k[3] for k in kd[-11:-1]]
    print(f"  1d: last 10 completed highs {['%.6g'%x for x in hi]}")
    print(f"  1d: last 10 completed lows  {['%.6g'%x for x in lo]}")
    last = k1[-1][4]
    v24, v5d, v7d = vwap(k1[-24:]), vwap(k1[-120:]), vwap(k1[-168:])
    today0 = [k for k in k1 if iso(k[0],"%Y-%m-%d")=="2026-12-28"]
    vsess = vwap(today0) if today0 else float("nan")
    print(f"  last {last:.6g} | VWAP 24h {v24:.6g} ({(v24/last-1)*100:+.2f}%) | session(00:00Z) {vsess:.6g} ({(vsess/last-1)*100:+.2f}%)"
          f" | 5d {v5d:.6g} ({(v5d/last-1)*100:+.2f}%) | 7d {v7d:.6g} ({(v7d/last-1)*100:+.2f}%)")
    # 4h: the impulse leg down and the bounce, plus what sits overhead
    print(f"  4h last 8: " + " | ".join(f"{iso(t)} H{h:.6g}/L{l:.6g}/C{c:.6g}" for t,o,h,l,c,v in k4[-8:]))
