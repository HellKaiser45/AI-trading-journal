#!/usr/bin/env python3
"""Stage 1 round 2b — structural narrowing scan (sleeve-trend, run 2026-12-28T1411Z).
MECHANICAL pre-screen only: it computes pivots/ATR/retrace so the agent knows which charts to RENDER
and READ WITH ITS OWN VISION. It does not decide anything and no number from it enters a ticket
unverified. Reads the round-2 JSON already on disk; no venue calls.
"""
import json, os, datetime

OUT = "docs/runs/2026-12-28T1411Z/stage1_data_trend"
UNIV = ["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","HYPEUSDT","DOGEUSDT","BNBUSDT","ASTERUSDT","ZECUSDT",
        "ENAUSDT","TAOUSDT","LTCUSDT","LINKUSDT","XMRUSDT","NEARUSDT","MAGMAUSDT","TRUSTUSDT","RIVERUSDT",
        "BELUSDT","SKYAIUSDT","BTWUSDT","STRKUSDT","LITUSDT","UNIUSDT","AVAXUSDT","ATOMUSDT","PUMPUSDT",
        "1000PEPEUSDT"]

def load(sym, iv):
    p = f"{OUT}/klines_{sym}_{iv}.json"
    if not os.path.exists(p): return []
    return [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in json.load(open(p))]

def iso(ms, f="%m-%dT%H:%MZ"):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime(f)

def atr(ks, n=14):
    if len(ks) < n+1: return float("nan")
    trs = []
    for i in range(1, len(ks)):
        h, l, pc = ks[i][2], ks[i][3], ks[i-1][4]
        trs.append(max(h-l, abs(h-pc), abs(l-pc)))
    trs = trs[-n:]
    return sum(trs)/len(trs)

def pivots(ks, k=2):
    """fractal pivots: high[i] strictly above the k bars each side -> pivot high; same for lows."""
    ph, pl = [], []
    for i in range(k, len(ks)-k):
        w = ks[i-k:i+k+1]
        if ks[i][2] == max(x[2] for x in w) and sum(1 for x in w if x[2] == ks[i][2]) == 1:
            ph.append((ks[i][0], ks[i][2]))
        if ks[i][3] == min(x[3] for x in w) and sum(1 for x in w if x[3] == ks[i][3]) == 1:
            pl.append((ks[i][0], ks[i][3]))
    return ph, pl

rows = []
for sym in UNIV:
    k1, k4, kd = load(sym, "1h"), load(sym, "4h"), load(sym, "1d")
    if not k4 or not kd: continue
    last = k1[-1][4]
    a1, a4, ad = atr(k1), atr(k4), atr(kd)
    ph4, pl4 = pivots(k4, 2)
    phd, pld = pivots(kd, 2)
    # 4h structure from the last 3 pivots of each kind
    h3 = [p[1] for p in ph4[-3:]]; l3 = [p[1] for p in pl4[-3:]]
    if len(h3) == 3 and len(l3) == 3:
        if h3[-1] > h3[-2] > h3[-3] and l3[-1] > l3[-2] > l3[-3]: s4 = "HH+HL(up)"
        elif h3[-1] < h3[-2] < h3[-3] and l3[-1] < l3[-2] < l3[-3]: s4 = "LH+LL(down)"
        elif h3[-1] > h3[-2] and l3[-1] < l3[-2]: s4 = "widening"
        elif h3[-1] < h3[-2] and l3[-1] > l3[-2]: s4 = "coil"
        else: s4 = "mixed"
    else: s4 = "n/a"
    hd3 = [p[1] for p in phd[-2:]]; ld3 = [p[1] for p in pld[-2:]]
    s1d = ("up" if len(hd3)==2 and hd3[-1]>hd3[-2] else "") + ("down" if len(hd3)==2 and hd3[-1]<hd3[-2] else "")
    # nearest pivots (the levels a rest would be measured against)
    lastPH = ph4[-1] if ph4 else (0, float("nan"))
    lastPL = pl4[-1] if pl4 else (0, float("nan"))
    prevPH = ph4[-2] if len(ph4) > 1 else (0, float("nan"))
    prevPL = pl4[-2] if len(pl4) > 1 else (0, float("nan"))
    # impulse leg: largest close-to-close 4h run in the last 12 bars, signed
    seg = k4[-12:]
    up_leg = max((seg[j][4]-seg[i][4]) for i in range(len(seg)) for j in range(i+1, len(seg)))
    dn_leg = min((seg[j][4]-seg[i][4]) for i in range(len(seg)) for j in range(i+1, len(seg)))
    # retrace of the dominant leg, as a fraction
    if abs(dn_leg) >= up_leg:
        leg, dirn = dn_leg, "DOWN"
        # find the low of that leg then the bounce since
        lo_i = min(range(len(seg)), key=lambda i: seg[i][4])
        retr = (last - seg[lo_i][4]) / abs(leg) if leg else float("nan")
        ext = (last - seg[lo_i][3]) / ad if ad else float("nan")
    else:
        leg, dirn = up_leg, "UP"
        hi_i = max(range(len(seg)), key=lambda i: seg[i][4])
        retr = (seg[hi_i][4] - last) / leg if leg else float("nan")
        ext = (seg[hi_i][2] - last) / ad if ad else float("nan")
    mean20 = sum(x[4] for x in k4[-20:])/min(20, len(k4))
    stretch = (last-mean20)/ad if ad else float("nan")
    # 1h last-6-bar shape: is it resting (small range) or impulsive?
    r6 = [abs(x[4]-x[1])/x[1]*100 for x in k1[-6:]]
    rows.append(dict(sym=sym, last=last, s4=s4, s1d=s1d, a1p=a1/last*100, a4p=a4/last*100, adp=ad/last*100,
                     lastPH=lastPH[1], lastPH_t=iso(lastPH[0]), lastPL=lastPL[1], lastPL_t=iso(lastPL[0]),
                     prevPH=prevPH[1], prevPL=prevPL[1], dirn=dirn, legpct=leg/last*100, retr=retr,
                     ext_ad=ext, stretch_ad=stretch, rest6=max(r6)))

print(f"{'sym':<13}{'last':>11}{'4h struct':>11} {'1d':>5} {'ATR1h%':>7}{'ATR4h%':>7}{'ATR1d%':>7} "
      f"{'leg':>5}{'leg%':>7}{'retr':>6}{'ext/ATRd':>9}{'stretch':>8}  {'lastPH(t)':>26}  {'lastPL(t)':>26}")
for r in rows:
    print(f"{r['sym']:<13}{r['last']:>11.6g}{r['s4']:>11} {r['s1d']:>5} {r['a1p']:>7.2f}{r['a4p']:>7.2f}{r['adp']:>7.2f} "
          f"{r['dirn']:>5}{r['legpct']:>7.2f}{r['retr']:>6.2f}{r['ext_ad']:>9.2f}{r['stretch_ad']:>8.2f}  "
          f"{r['lastPH']:>10.6g}({r['lastPH_t']})  {r['lastPL']:>10.6g}({r['lastPL_t']})")
json.dump(rows, open(f"{OUT}/round2b_structure.json", "w"), indent=1, default=str)
