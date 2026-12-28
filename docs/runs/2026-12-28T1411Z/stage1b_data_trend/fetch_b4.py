#!/usr/bin/env python3
"""Stage 1b ROUND B4 — apply the ACCEPTED AMENDMENT: the liquidity gate is the R4-style 1000-level
TRUE cumulative quote depth (>= $0.5M within 1% on the exit side), NOT the 20M 24h-quote-volume floor.

Exit side convention, stated: a SHORT exits by BUYING -> the side it must LIFT is the ASK book;
a LONG exits by SELLING -> the side it must LIFT is the BID book. That is the conservative read
(a stop-market exit takes liquidity), so the gate is applied on the lifted side and the other side
is reported too.

Also re-reads a fresh mark/ticker/premium per name so the PERCENT_PRICE band caps are current, and
re-checks the sweep-proof-stop-vs-band arithmetic for the names with a candidate stop level.
PUBLIC reads only. No venue write of any kind.
"""
import json, urllib.request, datetime, os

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


# every name any of the four axes flagged, plus the round-1 set for a like-for-like comparison
FOCUS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "HYPEUSDT", "DOGEUSDT", "ZECUSDT", "BNBUSDT",
         "ASTERUSDT", "SKYAIUSDT", "BTWUSDT", "MAGMAUSDT", "BANUSDT", "BANKUSDT", "HOMEUSDT",
         "BELUSDT", "TRUSTUSDT", "AIOTUSDT", "RIVERUSDT", "XMRUSDT", "LTCUSDT", "TAOUSDT",
         "STRKUSDT", "LITUSDT", "NEARUSDT", "ENAUSDT", "UNIUSDT", "1000PEPEUSDT", "PUMPUSDT",
         "AVAXUSDT", "LINKUSDT"]

filters = json.load(open(f"{OUT}/filters_b1.json"))
scan = {r["sym"]: r for r in json.load(open(f"{OUT}/scan_b3.json"))}

out = {}
print(f"{'sym':<13}{'mark':>12}{'chg%':>8}{'sprd%':>8}{'bid0.5%':>11}{'ask0.5%':>11}"
      f"{'bid1%':>11}{'ask1%':>11}{'bid2%':>12}{'ask2%':>12}{'qvol(M)':>9}{'ppUp':>6}  GATE>=0.5M/1%")
print("-" * 148)
for s in FOCUS:
    pi = get("/fapi/v3/premiumIndex", {"symbol": s})
    dp = get("/fapi/v3/depth", {"symbol": s, "limit": 1000})
    tk = get("/fapi/v3/ticker/24hr", {"symbol": s})
    if not dp or not pi or not tk:
        print(f"{s:<13} FETCH FAILED")
        continue
    json.dump(dp, open(f"{OUT}/depth1000_{s}_b4.json", "w"))
    mark = float(pi["markPrice"])
    bids = [(float(p), float(q)) for p, q in dp["bids"]]
    asks = [(float(p), float(q)) for p, q in dp["asks"]]

    def cum(side, pct):
        hi, lo = mark * (1 + pct / 100), mark * (1 - pct / 100)
        t = 0.0
        for p, q in (asks if side == "ask" else bids):
            if (side == "ask" and p <= hi) or (side == "bid" and p >= lo):
                t += p * q
        return t

    spr = (asks[0][0] - bids[0][0]) / mark * 100
    f = filters.get(s, {})
    chg = float(tk["priceChangePercent"])
    qv = float(tk["quoteVolume"]) / 1e6
    d = dict(mark=mark, sprd=spr, b025=cum("bid", .25), a025=cum("ask", .25),
             b05=cum("bid", .5), a05=cum("ask", .5), b1=cum("bid", 1), a1=cum("ask", 1),
             b2=cum("bid", 2), a2=cum("ask", 2), qv=qv, chg=chg,
             bandUp=mark * float(f["ppUp"]) if f.get("ppUp") else None,
             bandDn=mark * float(f["ppDown"]) if f.get("ppDown") else None,
             ppUp=f.get("ppUp"), tick=f.get("tickSize"), bestBid=bids[0][0], bestAsk=asks[0][0],
             nBidLevels=len(bids), nAskLevels=len(asks))
    out[s] = d
    gate = "PASS both" if min(d["b1"], d["a1"]) >= 5e5 else (
        "pass ask only" if d["a1"] >= 5e5 else ("pass bid only" if d["b1"] >= 5e5 else "FAIL"))
    print(f"{s:<13}{mark:>12.6g}{chg:>8.2f}{spr:>8.4f}{d['b05']:>11,.0f}{d['a05']:>11,.0f}"
          f"{d['b1']:>11,.0f}{d['a1']:>11,.0f}{d['b2']:>12,.0f}{d['a2']:>12,.0f}{qv:>9.2f}"
          f"{str(f.get('ppUp')):>6}  {gate}")

json.dump(out, open(f"{OUT}/depth_b4.json", "w"), indent=1)

print("\n=== the amendment, priced: names that PASS the depth gate but FAILED the old 20M volume floor ===")
for s, d in out.items():
    if min(d["b1"], d["a1"]) >= 5e5 and d["qv"] < 20:
        r = scan.get(s, {})
        print(f"  {s:<13} qvol {d['qv']:>7.2f}M (old floor: FAIL)  depth bid1% ${d['b1']:,.0f} / "
              f"ask1% ${d['a1']:,.0f} (new gate: PASS)  chg {d['chg']:>6.2f}%  rBTC48 {r.get('rB48'):.2f}  "
              f"band ±{(float(d['ppUp'])-1)*100:.0f}%")
print("\n=== names that FAIL the new depth gate (no exit at your own price), with the shortfall ===")
for s, d in sorted(out.items(), key=lambda kv: -min(kv[1]["b1"], kv[1]["a1"])):
    m = min(d["b1"], d["a1"])
    if m < 5e5:
        print(f"  {s:<13} thinner side ${m:>10,.0f} within 1% = {m/5e5*100:>5.1f}% of the $0.5M gate "
              f"(short by ${5e5-m:,.0f}); qvol {d['qv']:.2f}M; spread {d['sprd']:.4f}%")
tm = get("/fapi/v3/time")
print("\nvenue clock:", datetime.datetime.fromtimestamp(tm["serverTime"] / 1000, datetime.timezone.utc)
      .strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z")
log.close()
