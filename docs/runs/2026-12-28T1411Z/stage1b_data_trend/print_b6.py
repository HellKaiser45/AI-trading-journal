#!/usr/bin/env python3
"""Stage 1b ROUND B6b — print the B6 payloads already on disk (no new venue calls)."""
import json, datetime, os
OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"


def iso(ms, f="%m-%dT%H:%M:%SZ"):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime(f)


print("=" * 116)
print("WALL FILTER — the same-size level across three snapshots 40s apart (setup 6's real/display/iceberg test)")
print("=" * 116)
for s in ["TAOUSDT", "ENAUSDT"]:
    print(f"\n{s}")
    for i in (1, 2, 3):
        p = f"{OUT}/wallsnap{i}_{s}.json"
        if not os.path.exists(p):
            print(f"  snap{i}: missing")
            continue
        d = json.load(open(p))
        mark = float(d["pi"]["markPrice"])
        bids = [(float(a), float(b)) for a, b in d["depth"]["bids"]]
        asks = [(float(a), float(b)) for a, b in d["depth"]["asks"]]

        def cum(side, pct):
            hi, lo = mark * (1 + pct / 100), mark * (1 - pct / 100)
            return sum(p_ * q for p_, q in (asks if side == "ask" else bids)
                       if (side == "ask" and p_ <= hi) or (side == "bid" and p_ >= lo))
        ta = max(asks[:60], key=lambda x: x[0] * x[1])
        tb = max(bids[:60], key=lambda x: x[0] * x[1])
        print(f"  snap{i} mark {mark:>10.6g} best {bids[0][0]:.6g}/{asks[0][0]:.6g} "
              f"sprd {(asks[0][0]-bids[0][0])/mark*100:.4f}%  cum1% bid ${cum('bid',1):,.0f} / "
              f"ask ${cum('ask',1):,.0f}  | biggest ask {ta[0]:.6g}x{ta[1]:,.1f} (${ta[0]*ta[1]:,.0f}, "
              f"{(ta[0]/mark-1)*100:+.2f}% from mark)  biggest bid {tb[0]:.6g}x{tb[1]:,.1f} "
              f"(${tb[0]*tb[1]:,.0f}, {(tb[0]/mark-1)*100:+.2f}%)")
        big = [(p_, q) for p_, q in asks if p_ * q >= 25000][:14]
        print("        asks >= $25k: " + ", ".join(f"{p_:.6g}x{q:,.0f}(${p_*q:,.0f})" for p_, q in big))
        bigb = [(p_, q) for p_, q in bids if p_ * q >= 25000][:14]
        print("        bids >= $25k: " + ", ".join(f"{p_:.6g}x{q:,.0f}(${p_*q:,.0f})" for p_, q in bigb))

print()
print("=" * 116)
print("(b) OPEN INTEREST + crowding (B6 payloads)")
print("=" * 116)
for s in ["TAOUSDT", "ENAUSDT", "BTCUSDT", "ZECUSDT"]:
    p = f"{OUT}/oi_{s}_b6.json"
    if not os.path.exists(p):
        print(f"  {s}: missing")
        continue
    d = json.load(open(p))
    n = float(d["oi"]["openInterest"]); mark = float(d["prem"]["markPrice"])
    qv = float(d["ticker"]["quoteVolume"]); last = float(d["ticker"]["lastPrice"])
    print(f"  {s:<11} OI {n:,.2f} = ${n*mark:,.0f} notional (t {iso(int(d['oi']['time']),'%H:%M:%S')}) | "
          f"24h qvol ${qv/1e6:.2f}M | OI/qvol {n*mark/qv:.2f}x | funding "
          f"{float(d['prem']['lastFundingRate'])*100:.4f}%/8h | last {last:.6g} "
          f"(24h {float(d['ticker']['priceChangePercent']):.2f}%, H {float(d['ticker']['highPrice']):.6g} "
          f"L {float(d['ticker']['lowPrice']):.6g}, ticker closeTime {iso(int(d['ticker']['closeTime']))})")

print()
print("=" * 116)
print("(c) FRESH BARS (B6 payloads) — TAO base ceiling / floor, ENA")
print("=" * 116)
for s in ["TAOUSDT", "ENAUSDT"]:
    d = json.load(open(f"{OUT}/fresh_{s}_b6.json"))
    print(f"\n{s} 1h (last 10):")
    for r in d["1h"][-10:]:
        qv = float(r[7]); tb = float(r[10])
        pct = f"{tb/qv*100:.0f}%" if qv else "n/a (0 vol)"
        print(f"   {iso(int(r[0]),'%m-%dT%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {qv/1e3:.0f}k takerBuy {pct}")
    print(f"{s} 5m (last 14):")
    for r in d["5m"][-14:]:
        qv = float(r[7]); tb = float(r[10])
        pct = f"{tb/qv*100:.0f}%" if qv else "n/a (0 vol)"
        print(f"   {iso(int(r[0]),'%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} takerBuy {pct}")
    print(f"{s} 1m (last 12): " + " | ".join(f"{iso(int(r[0]),'%H:%M')} {float(r[4]):.6g}" for r in d["1m"][-12:]))
    print(f"{s} 4h (last 4):")
    for r in d["4h"][-4:]:
        print(f"   {iso(int(r[0]))} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} closes {iso(int(r[6]),'%m-%dT%H:%M')}")

print()
print("=" * 116)
print("(d) HYPE long-axis trigger")
print("=" * 116)
d = json.load(open(f"{OUT}/fresh_HYPEUSDT_b6.json"))
for r in d["4h"]:
    forming = int(r[6]) > 1798470000000
    print(f"  {iso(int(r[0]))} O{float(r[1]):.4f} H{float(r[2]):.4f} L{float(r[3]):.4f} C{float(r[4]):.4f} "
          f"closes {iso(int(r[6]),'%m-%dT%H:%M')}{'   <-- FORMING' if forming else ''}")
last = float(d["ticker"]["lastPrice"]); mark = float(d["prem"]["markPrice"]); form = d["4h"][-1]
print(f"  HYPE last {last:.4f} (ticker closeTime {iso(int(d['ticker']['closeTime']))}) mark {mark:.4f} "
      f"(premium time {iso(int(d['prem']['time']))}) funding {float(d['prem']['lastFundingRate'])*100:.4f}%")
print(f"  named trigger = a 4h CLOSE above 69.777: forming bar close-so-far {float(form[4]):.4f} -> "
      f"needs {69.777-float(form[4]):+.4f} ({(69.777/float(form[4])-1)*100:+.2f}%); the bar closes "
      f"{iso(int(form[6]),'%m-%dT%H:%MZ')}; its high so far is {float(form[2]):.4f} "
      f"({(69.777/float(form[2])-1)*100:+.2f}% above the high)")
print(f"  4h closes above 69.777 in the last 4 bars: "
      f"{[iso(int(r[0])) for r in d['4h'] if float(r[4]) > 69.777] or 'NONE'}")
