#!/usr/bin/env python3
"""Stage 1b ROUND B6 — verification of the leading independent candidate (TAO), the runner-up (ENA),
the HYPE long-axis trigger, and the macro anchor (BTC).

(a) THREE 1000-level depth snapshots ~40s apart -> setup 6's wall filter: does the size at one price
    STAY while trades print into it (real), vanish as price approaches (display), or reappear one tick
    away (iceberg)? Also the largest individual levels each side and how the 1% cumulative depth moves.
(b) openInterest (coin-denominated) + OI/qvol = is the book crowded?
(c) fresh 1m/5m/1h/4h bars -> is the base ceiling still refused, is the floor still held, and what is
    the exact spot at the moment of the proposal (the levels get cross-checked against these).
(d) HYPE: the named trigger is a 4h CLOSE above 69.777 -> distance to it and when the bar closes.
PUBLIC reads only. No venue write of any kind.
"""
import json, urllib.request, datetime, time, os

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
log = open(f"{OUT}/fetch_log_b.txt", "a")


def get(path, params=None):
    url = BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "sleeve-trend-stage1b/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
    except Exception as e:
        log.write(f"{t0}  GET {url}  FAIL {e}\n"); log.flush()
        return None
    t1 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    log.write(f"{t0} -> {t1}  GET {url}  OK\n"); log.flush()
    return data


def iso(ms, f="%m-%dT%H:%M:%SZ"):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime(f)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ")


CAND = ["TAOUSDT", "ENAUSDT"]
print("=" * 118)
print("(a) THREE depth snapshots ~40s apart — setup 6's wall filter (real / display / iceberg)")
print("=" * 118)
snaps = {}
for i in (1, 2, 3):
    print(f"\n--- snapshot {i}  (local {now()}) ---")
    for s in CAND:
        pi = get("/fapi/v3/premiumIndex", {"symbol": s})
        dp = get("/fapi/v3/depth", {"symbol": s, "limit": 1000})
        ag = get("/fapi/v3/ticker/bookTicker", {"symbol": s})
        if not dp:
            continue
        json.dump({"pi": pi, "depth": dp, "book": ag}, open(f"{OUT}/wallsnap{i}_{s}.json", "w"))
        mark = float(pi["markPrice"])
        bids = [(float(p), float(q)) for p, q in dp["bids"]]
        asks = [(float(p), float(q)) for p, q in dp["asks"]]

        def cum(side, pct):
            hi, lo = mark * (1 + pct / 100), mark * (1 - pct / 100)
            return sum(p * q for p, q in (asks if side == "ask" else bids)
                       if (side == "ask" and p <= hi) or (side == "bid" and p >= lo))

        top_ask = max(asks[:60], key=lambda x: x[0] * x[1])
        top_bid = max(bids[:60], key=lambda x: x[0] * x[1])
        snaps.setdefault(s, []).append(dict(mark=mark, b1=cum("bid", 1), a1=cum("ask", 1),
                                            b05=cum("bid", .5), a05=cum("ask", .5),
                                            bestBid=bids[0], bestAsk=asks[0],
                                            topAsk=top_ask, topBid=top_bid))
        print(f"  {s:<11} mark {mark:.6g}  best {bids[0][0]:.6g}/{asks[0][0]:.6g} "
              f"(spread {(asks[0][0]-bids[0][0])/mark*100:.4f}%)")
        print(f"     cum within 0.5%: bid ${cum('bid',.5):,.0f} / ask ${cum('ask',.5):,.0f}"
              f"   within 1%: bid ${cum('bid',1):,.0f} / ask ${cum('ask',1):,.0f}")
        print(f"     largest ask level in the top 60: {top_ask[0]:.6g} x {top_ask[1]:,.2f} = "
              f"${top_ask[0]*top_ask[1]:,.0f}   largest bid level: {top_bid[0]:.6g} x {top_bid[1]:,.2f}"
              f" = ${top_bid[0]*top_bid[1]:,.0f}")
        # the ask ladder around the base ceiling / stop zone for TAO
        if s == "TAOUSDT":
            band = [(p, q) for p, q in asks if 175.0 <= p <= 182.5]
            print("     ask ladder 175.0-182.5 (price, size, $):")
            for p, q in band[:26]:
                print(f"        {p:>8.2f}  {q:>9.2f}  ${p*q:>10,.0f}")
            bandb = [(p, q) for p, q in bids if 167.0 <= p <= 176.0]
            print("     bid ladder 167.0-176.0 (price, size, $) — the target side:")
            for p, q in bandb[:26]:
                print(f"        {p:>8.2f}  {q:>9.2f}  ${p*q:>10,.0f}")
    if i < 3:
        time.sleep(40)

print("\n--- wall persistence across the three snapshots ---")
for s in CAND:
    print(f"  {s}: mark " + " -> ".join(f"{x['mark']:.6g}" for x in snaps[s])
          + " | ask1% $" + " -> $".join(f"{x['a1']:,.0f}" for x in snaps[s])
          + " | bid1% $" + " -> $".join(f"{x['b1']:,.0f}" for x in snaps[s]))
    print(f"        top ask level " + " -> ".join(f"{x['topAsk'][0]:.6g}x{x['topAsk'][1]:.0f}" for x in snaps[s])
          + " | top bid level " + " -> ".join(f"{x['topBid'][0]:.6g}x{x['topBid'][1]:.0f}" for x in snaps[s]))

print()
print("=" * 118)
print("(b) open interest + crowding")
print("=" * 118)
for s in CAND + ["BTCUSDT", "ZECUSDT"]:
    oi = get("/fapi/v3/openInterest", {"symbol": s})
    tk = get("/fapi/v3/ticker/24hr", {"symbol": s})
    pi = get("/fapi/v3/premiumIndex", {"symbol": s})
    if not oi:
        continue
    n = float(oi["openInterest"]); mark = float(pi["markPrice"]); qv = float(tk["quoteVolume"])
    print(f"  {s:<11} OI {n:,.2f} coins = ${n*mark:,.0f} notional (t {iso(int(oi['time']),'%H:%M:%S')}) | "
          f"24h qvol ${qv/1e6:.2f}M | OI/qvol {n*mark/qv:.2f}x | funding "
          f"{float(pi['lastFundingRate'])*100:.4f}%/8h | last {float(tk['lastPrice']):.6g}")
    json.dump({"oi": oi, "ticker": tk, "prem": pi}, open(f"{OUT}/oi_{s}_b6.json", "w"))

print()
print("=" * 118)
print("(c) fresh bars — TAO base: is the ceiling still refused, is the floor still held?")
print("=" * 118)
for s in CAND:
    k1 = get("/fapi/v3/klines", {"symbol": s, "interval": "1h", "limit": 12})
    k5 = get("/fapi/v3/klines", {"symbol": s, "interval": "5m", "limit": 18})
    k1m = get("/fapi/v3/klines", {"symbol": s, "interval": "1m", "limit": 30})
    k4 = get("/fapi/v3/klines", {"symbol": s, "interval": "4h", "limit": 6})
    json.dump({"1h": k1, "5m": k5, "1m": k1m, "4h": k4}, open(f"{OUT}/fresh_{s}_b6.json", "w"))
    print(f"\n  {s} 1h (last 8, venue):")
    for r in k1[-8:]:
        print(f"    {iso(int(r[0]),'%m-%dT%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} "
              f"L{float(r[3]):.6g} C{float(r[4]):.6g} qvol {float(r[7])/1e3:.0f}k "
              f"takerBuyQ {float(r[10])/1e3:.0f}k ({float(r[10])/float(r[7])*100:.0f}%)")
    print(f"  {s} 5m (last 10):")
    for r in k5[-10:]:
        print(f"    {iso(int(r[0]),'%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} takerBuy {float(r[10])/float(r[7])*100:.0f}%")
    print(f"  {s} 1m (last 8): " + " | ".join(f"{iso(int(r[0]),'%H:%M')} C{float(r[4]):.6g}" for r in k1m[-8:]))
    print(f"  {s} 4h (last 4):")
    for r in k4[-4:]:
        print(f"    {iso(int(r[0]))} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g}  (closes at {iso(int(r[6]),'%H:%M')})")

print()
print("=" * 118)
print("(d) HYPE long-axis trigger: a 4h CLOSE above 69.777")
print("=" * 118)
h4 = get("/fapi/v3/klines", {"symbol": "HYPEUSDT", "interval": "4h", "limit": 4})
ht = get("/fapi/v3/ticker/24hr", {"symbol": "HYPEUSDT"})
hp = get("/fapi/v3/premiumIndex", {"symbol": "HYPEUSDT"})
json.dump({"4h": h4, "ticker": ht, "prem": hp}, open(f"{OUT}/fresh_HYPEUSDT_b6.json", "w"))
for r in h4:
    print(f"  {iso(int(r[0]))} O{float(r[1]):.4f} H{float(r[2]):.4f} L{float(r[3]):.4f} C{float(r[4]):.4f}"
          f"  closes {iso(int(r[6]),'%m-%dT%H:%M')}  {'<-- FORMING' if int(r[6]) > 1798470000000 else ''}")
last = float(ht["lastPrice"]); mark = float(hp["markPrice"])
form = h4[-1]
print(f"  HYPE last {last:.4f} mark {mark:.4f} (ticker closeTime {iso(int(ht['closeTime']))}, "
      f"premium time {iso(int(hp['time']))})")
print(f"  forming 4h bar high {float(form[2]):.4f}; close-so-far {float(form[4]):.4f}; "
      f"trigger 69.777 -> needs {69.777-float(form[4]):+.4f} ({(69.777/float(form[4])-1)*100:+.2f}%) "
      f"and the bar closes {iso(int(form[6]),'%m-%dT%H:%MZ')}")
print(f"  4h closes above 69.777 among the last 4 bars: "
      f"{[iso(int(r[0])) for r in h4 if float(r[4]) > 69.777] or 'NONE'}")

tm = get("/fapi/v3/time")
print(f"\nvenue clock at end of B6: "
      f"{datetime.datetime.fromtimestamp(tm['serverTime']/1000, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]}Z")
log.close()
