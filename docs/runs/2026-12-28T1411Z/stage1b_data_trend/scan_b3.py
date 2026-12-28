#!/usr/bin/env python3
"""Stage 1b ROUND B3 — the second-round scan across the four axes round 1 did not deeply explore.

MECHANICAL pre-screen only. It computes numbers so the sleeve knows what to READ and what to price;
it decides nothing, and no number from it enters a ticket unverified (same rule as round 1's
scan_structure.py). Reads only the B1/B2 JSON on disk; no venue calls.

(a) LONG side  : completed 4h higher-high + higher-low (fractal pivots, both pivots CLOSED),
                 with the 1d close sequence agreeing -> a genuine HTF reversal, not a 1h bounce.
                 HYPE's named trigger (a 4h close > 69.777) is checked explicitly.
(b) EXHAUSTION : stretch beyond the 20-bar 4h mean in ATR(1d) units, position in the 20-bar 4h range,
                 vertical-bar check (>=2.5x ATR(4h)) -> setup 1's "genuine stretch, near an extreme".
(c) WICK CATCH : 5m rolling distance-in-window, and how many minutes ago the extreme printed ->
                 setup 6's trigger is the CASCADE, so a stale low is not a candidate.
(d) LOW BETA   : 1h-return correlation and beta vs BTC and vs ZEC over 48h/72h -> independence.
"""
import json, os, datetime, math

OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
UNION = json.load(open(f"{OUT}/union_b1.json"))["union"]
TAGS = json.load(open(f"{OUT}/union_b1.json"))["tags"]
ranked = {d["symbol"]: d for d in json.load(open(f"{OUT}/ranked_b1.json"))}
filters = json.load(open(f"{OUT}/filters_b1.json"))


def load(sym, iv):
    p = f"{OUT}/k_{sym}_{iv}.json"
    if not os.path.exists(p):
        return []
    out = []
    for r in json.load(open(p)):
        out.append((int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])))
    return out


def iso(ms, f="%m-%dT%H:%MZ"):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime(f)


def atr(ks, n=14):
    if len(ks) < n + 1:
        return float("nan")
    trs = [max(ks[i][2] - ks[i][3], abs(ks[i][2] - ks[i - 1][4]), abs(ks[i][3] - ks[i - 1][4]))
           for i in range(1, len(ks))]
    trs = trs[-n:]
    return sum(trs) / len(trs)


def pivots(ks, k=2):
    ph, pl = [], []
    for i in range(k, len(ks) - k):
        w = ks[i - k:i + k + 1]
        if ks[i][2] == max(x[2] for x in w) and sum(1 for x in w if x[2] == ks[i][2]) == 1:
            ph.append((ks[i][0], ks[i][2]))
        if ks[i][3] == min(x[3] for x in w) and sum(1 for x in w if x[3] == ks[i][3]) == 1:
            pl.append((ks[i][0], ks[i][3]))
    return ph, pl


def corr(a, b):
    n = min(len(a), len(b))
    if n < 8:
        return float("nan")
    a, b = a[-n:], b[-n:]
    ma, mb = sum(a) / n, sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    va = math.sqrt(sum((x - ma) ** 2 for x in a))
    vb = math.sqrt(sum((y - mb) ** 2 for y in b))
    return cov / (va * vb) if va and vb else float("nan")


def beta(y, x):
    n = min(len(x), len(y))
    if n < 8:
        return float("nan")
    x, y = x[-n:], y[-n:]
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = sum((a - mx) ** 2 for a in x)
    return num / den if den else float("nan")


def rets(ks, n):
    c = [x[4] for x in ks]
    return [c[i] / c[i - 1] - 1 for i in range(max(1, len(c) - n), len(c))]


btc1 = load("BTCUSDT", "1h")
zec1 = load("ZECUSDT", "1h")
b48, b72 = rets(btc1, 48), rets(btc1, 72)
z48, z72 = rets(zec1, 48), rets(zec1, 72)

rows = []
for sym in UNION:
    k1, k4, kd, k5 = load(sym, "1h"), load(sym, "4h"), load(sym, "1d"), load(sym, "5m")
    if not k4 or not kd or len(k4) < 25:
        continue
    t = ranked.get(sym, {})
    last = k1[-1][4] if k1 else t.get("last", float("nan"))
    a1, a4, ad = atr(k1), atr(k4), atr(kd)

    # ---- (a) LONG axis: completed 4h HH+HL -----------------------------------------------
    ph4, pl4 = pivots(k4, 2)
    h2 = [p[1] for p in ph4[-2:]]
    l2 = [p[1] for p in pl4[-2:]]
    h3 = [p[1] for p in ph4[-3:]]
    l3 = [p[1] for p in pl4[-3:]]
    hh_hl = len(h2) == 2 and len(l2) == 2 and h2[-1] > h2[-2] and l2[-1] > l2[-2]
    hh_hl_strict = len(h3) == 3 and len(l3) == 3 and h3[-1] > h3[-2] > h3[-3] and l3[-1] > l3[-2] > l3[-3]
    lh_ll = len(h2) == 2 and len(l2) == 2 and h2[-1] < h2[-2] and l2[-1] < l2[-2]
    # 1d agreement: last two 1d pivot highs/lows + the close sequence of the last 5 daily bars
    phd, pld = pivots(kd, 2)
    d_up = len(phd) >= 2 and len(pld) >= 2 and phd[-1][1] > phd[-2][1] and pld[-1][1] > pld[-2][1]
    d_cl = [x[4] for x in kd[-5:]]
    d_seq_up = sum(1 for i in range(1, len(d_cl)) if d_cl[i] > d_cl[i - 1])
    d_close_above_prev_high = kd[-1][4] > max(x[2] for x in kd[-6:-1]) if len(kd) > 6 else False
    # structure not broken: last close above the last completed 4h pivot low
    struct_intact = last > (pl4[-1][1] if pl4 else float("nan"))
    long_axis = bool(hh_hl and struct_intact and (d_up or d_seq_up >= 3))

    # ---- (b) EXHAUSTION axis --------------------------------------------------------------
    mean20 = sum(x[4] for x in k4[-20:]) / min(20, len(k4))
    stretch = (last - mean20) / ad if ad else float("nan")
    hi20, lo20 = max(x[2] for x in k4[-20:]), min(x[3] for x in k4[-20:])
    pos20 = (last - lo20) / (hi20 - lo20) if hi20 > lo20 else .5
    lastbar_range_atr = (k4[-1][2] - k4[-1][3]) / a4 if a4 else float("nan")
    exhaust = abs(stretch) >= 1.5 and (pos20 >= 0.85 or pos20 <= 0.15)

    # ---- (c) WICK CATCH axis: live cascade? ----------------------------------------------
    casc = dict(m15=0.0, m30=0.0, m60=0.0, live15=0.0, live30=0.0,
                mins_since_extreme=None, ext_dir=None)
    if len(k5) >= 13:
        c5 = [x[4] for x in k5]
        for w, key in ((3, "m15"), (6, "m30"), (12, "m60")):
            best = 0.0
            for i in range(len(c5) - w, len(c5)):
                if i - w < 0:
                    continue
                best = max(best, abs(c5[i] / c5[i - w] - 1))
            casc[key] = best * 100
        # "live" = the window ENDS at the last (forming) 5m bar
        casc["live15"] = abs(c5[-1] / c5[-4] - 1) * 100 if len(c5) >= 4 else 0.0
        casc["live30"] = abs(c5[-1] / c5[-7] - 1) * 100 if len(c5) >= 7 else 0.0
        lo_i = min(range(len(k5)), key=lambda i: k5[i][3])
        hi_i = max(range(len(k5)), key=lambda i: k5[i][2])
        if k5[lo_i][3] <= k5[hi_i][2]:
            casc["ext_dir"], ext_i = "LOW", lo_i
        else:
            casc["ext_dir"], ext_i = "HIGH", hi_i
        # minutes from the extreme bar's OPEN to the venue "now" (last 5m bar open + ~5min)
        now_ms = k5[-1][0] + 5 * 60 * 1000
        casc["mins_since_extreme"] = round((now_ms - k5[ext_i][0]) / 60000)
    live_cascade = (casc["live15"] >= 2.0) or (casc["live30"] >= 3.0)

    # ---- (d) LOW BETA axis ----------------------------------------------------------------
    s48, s72 = rets(k1, 48), rets(k1, 72)
    rB48, rB72 = corr(s48, b48), corr(s72, b72)
    rZ48 = corr(s48, z48)
    beB = beta(s72, b72)
    low_beta = (not math.isnan(rB48)) and abs(rB48) < 0.45

    # venue facts for the survivors: band caps on the illustrative stop side
    f = filters.get(sym, {})
    mark = t.get("mark", last)
    band_up = mark * float(f["ppUp"]) if f.get("ppUp") else float("nan")
    band_dn = mark * float(f["ppDown"]) if f.get("ppDown") else float("nan")

    rows.append(dict(sym=sym, tags=",".join(TAGS.get(sym, [])), qv=t.get("qv", 0), last=last, mark=mark,
                     chg=t.get("chg"), pos=t.get("pos"), fund=t.get("funding"),
                     hh_hl=bool(hh_hl), hh_hl_strict=bool(hh_hl_strict), lh_ll=bool(lh_ll),
                     d_up=bool(d_up), d_seq_up=d_seq_up, long_axis=bool(long_axis),
                     lastPH=(ph4[-1][1] if ph4 else None), lastPH_t=(iso(ph4[-1][0]) if ph4 else None),
                     prevPH=(ph4[-2][1] if len(ph4) > 1 else None),
                     lastPL=(pl4[-1][1] if pl4 else None), lastPL_t=(iso(pl4[-1][0]) if pl4 else None),
                     prevPL=(pl4[-2][1] if len(pl4) > 1 else None),
                     a1p=a1 / last * 100 if last else None, a4p=a4 / last * 100 if last else None,
                     adp=ad / last * 100 if last else None,
                     stretch=stretch, pos20=pos20, hi20=hi20, lo20=lo20, mean20=mean20,
                     lastbar_atr=lastbar_range_atr, exhaust=bool(exhaust),
                     casc=casc, live_cascade=bool(live_cascade),
                     rB48=rB48, rB72=rB72, rZ48=rZ48, beB=beB, low_beta=bool(low_beta),
                     tick=f.get("tickSize"), ppUp=f.get("ppUp"), ppDown=f.get("ppDown"),
                     band_up=band_up, band_dn=band_dn, minNotional=f.get("minNotional")))

json.dump(rows, open(f"{OUT}/scan_b3.json", "w"), indent=1, default=str)

# =====================================================================================
print("=" * 132)
print("(a) LONG AXIS — completed 4h HH+HL with the structure intact (and 1d agreeing)")
print("=" * 132)
print(f"{'sym':<14}{'qv(M)':>7}{'chg%':>8}{'4hHHHL':>7}{'strict':>7}{'1dUp':>6}{'1dSeq':>6}  "
      f"{'prevPH':>10}{'lastPH(t)':>22}{'prevPL':>10}{'lastPL(t)':>22}{'rB48':>7}")
for r in sorted(rows, key=lambda x: (-(x["hh_hl"] * 2 + x["hh_hl_strict"] + x["d_up"]), -x["qv"])):
    if not (r["hh_hl"] or r["hh_hl_strict"]):
        continue
    print(f"{r['sym']:<14}{r['qv']/1e6:>7.2f}{r['chg']:>8.2f}{str(r['hh_hl']):>7}{str(r['hh_hl_strict']):>7}"
          f"{str(r['d_up']):>6}{r['d_seq_up']:>6}  {r['prevPH'] or 0:>10.6g}"
          f"{(r['lastPH'] or 0):>10.6g}({r['lastPH_t']}){r['prevPL'] or 0:>10.6g}"
          f"{(r['lastPL'] or 0):>10.6g}({r['lastPL_t']}){r['rB48']:>7.2f}")
print(f"\nHYPE named trigger (a 4h CLOSE > 69.777): "
      + "; ".join(f"{iso(x[0])} O{x[1]:.3f} H{x[2]:.3f} L{x[3]:.3f} C{x[4]:.3f}"
                  for x in load("HYPEUSDT", "4h")[-4:]))
h4 = load("HYPEUSDT", "4h")
cl_above = [iso(x[0]) for x in h4 if x[4] > 69.777]
print(f"  4h closes above 69.777 in the last {len(h4)} bars: {cl_above if cl_above else 'NONE'}")
print(f"  forming 4h bar (opened {iso(h4[-1][0])}) high {h4[-1][2]:.3f} close-so-far {h4[-1][4]:.3f} "
      f"-> needs {69.777 - h4[-1][4]:.3f} more to close above the trigger")

print()
print("=" * 132)
print("(b) EXHAUSTION AXIS — |stretch| >= 1.0x ATR(1d) beyond the 20-bar 4h mean, with range position")
print("=" * 132)
print(f"{'sym':<14}{'qv(M)':>7}{'chg%':>8}{'last':>12}{'ATR1d%':>8}{'stretch':>9}{'pos20':>7}"
      f"{'pos24':>7}{'lastbar/ATR4h':>14}{'fund%':>9}  flag")
for r in sorted(rows, key=lambda x: -abs(x["stretch"] or 0))[:22]:
    flag = "EXHAUST>1.5+EXTREME" if r["exhaust"] else ("" if abs(r["stretch"]) < 1.5 else "stretched, mid-range")
    print(f"{r['sym']:<14}{r['qv']/1e6:>7.2f}{r['chg']:>8.2f}{r['last']:>12.6g}{r['adp']:>8.2f}"
          f"{r['stretch']:>9.2f}{r['pos20']:>7.2f}{r['pos']:>7.2f}{r['lastbar_atr']:>14.2f}"
          f"{r['fund']:>9.4f}  {flag}")

print()
print("=" * 132)
print("(c) WICK-CATCH AXIS — 5m distance-in-window; is any cascade LIVE now (14:57Z)?")
print("=" * 132)
print(f"{'sym':<14}{'qv(M)':>7}{'chg%':>8}{'live15%':>9}{'live30%':>9}{'max15%':>8}{'max30%':>8}"
      f"{'max60%':>8}{'ext':>5}{'minSinceExt':>12}  flag")
for r in sorted(rows, key=lambda x: -max(x["casc"]["m30"], x["casc"]["live30"]))[:22]:
    c = r["casc"]
    flag = "LIVE CASCADE" if r["live_cascade"] else ("stale (printed %sm ago)" % c["mins_since_extreme"]
                                                     if c["m30"] >= 3 else "")
    print(f"{r['sym']:<14}{r['qv']/1e6:>7.2f}{r['chg']:>8.2f}{c['live15']:>9.2f}{c['live30']:>9.2f}"
          f"{c['m15']:>8.2f}{c['m30']:>8.2f}{c['m60']:>8.2f}{str(c['ext_dir']):>5}"
          f"{str(c['mins_since_extreme']):>12}  {flag}")

print()
print("=" * 132)
print("(d) LOW-BETA AXIS — 1h-return correlation / beta vs BTC (48h, 72h) and vs the live ZEC short")
print("=" * 132)
print(f"{'sym':<14}{'qv(M)':>7}{'chg%':>8}{'rBTC48':>8}{'rBTC72':>8}{'beta72':>8}{'rZEC48':>8}  flag")
for r in sorted(rows, key=lambda x: abs(x["rB48"]) if not math.isnan(x["rB48"]) else 9):
    flag = "LOW-BETA/independent" if r["low_beta"] else ""
    if math.isnan(r["rB48"]):
        flag = "insufficient bars"
    print(f"{r['sym']:<14}{r['qv']/1e6:>7.2f}{r['chg']:>8.2f}{r['rB48']:>8.2f}{r['rB72']:>8.2f}"
          f"{r['beB']:>8.2f}{r['rZ48']:>8.2f}  {flag}")

print()
print("=" * 132)
print("SUMMARY OF FLAGS")
print("=" * 132)
print("long_axis (completed 4h HH+HL, intact, 1d agreeing):",
      [r["sym"] for r in rows if r["long_axis"]] or "NONE")
print("hh_hl only (pivot pair, no 1d agreement)          :",
      [r["sym"] for r in rows if r["hh_hl"] and not r["long_axis"]] or "NONE")
print("exhaustion (|stretch|>=1.5 ATR1d AND near extreme) :",
      [r["sym"] for r in rows if r["exhaust"]] or "NONE")
print("live cascade (>=2% in 15m or >=3% in 30m, live)    :",
      [r["sym"] for r in rows if r["live_cascade"]] or "NONE")
print("low beta (|r vs BTC 48h| < 0.45)                   :",
      [(r["sym"], round(r["rB48"], 2), round(r["qv"] / 1e6, 2)) for r in rows if r["low_beta"]] or "NONE")
