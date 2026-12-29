#!/usr/bin/env python3
# Run 2026-12-29T1055Z — stage 0 book review data + full-venue screen. Public GETs only.
import json, urllib.request, time, datetime, os, sys

BASE = "https://fapi.asterdex.com"
OUT = os.path.dirname(os.path.abspath(__file__))
ledger = []

def get(path, params=None, tag=""):
    url = BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    t0 = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    req = urllib.request.Request(url, headers={"User-Agent": "pm-desk/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode())
    fn = os.path.join(OUT, tag + ".json")
    with open(fn, "w") as f:
        json.dump(data, f)
    ledger.append(f"{t0} GET {url} -> {fn} ({len(json.dumps(data))} bytes)")
    return data

def ts(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# clock anchor
t = get("/fapi/v1/time", tag="time")
print("ANCHOR serverTime", t["serverTime"], ts(t["serverTime"]), "| shell", datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ"))

tick = get("/fapi/v1/ticker/24hr", tag="ticker24hr_all")
prem = get("/fapi/v1/premiumIndex", tag="premiumIndex_all")
finfo = get("/fapi/v1/fundingInfo", tag="fundingInfo_all")

# exinfo (already loaded per user; re-use local copy, note its stamp)
with open(os.path.join(OUT, "..", "exinfo.json")) as f:
    ex = json.load(f)
print("exinfo serverTime", ex["serverTime"], ts(ex["serverTime"]))

symmeta = {}
for s in ex["symbols"]:
    f = {x["filterType"]: x for x in s["filters"]}
    pp = f.get("PERCENT_PRICE", {})
    symmeta[s["symbol"]] = {
        "status": s["status"],
        "underlyingType": s.get("underlyingType"),
        "tick": f.get("PRICE_FILTER", {}).get("tickSize"),
        "step": f.get("LOT_SIZE", {}).get("stepSize"),
        "minNotional": f.get("MIN_NOTIONAL", {}).get("notional"),
        "ppMultUp": pp.get("multiplierUp"), "ppMultDown": pp.get("multiplierDown"),
        "triggerProtect": s.get("triggerProtect"),
    }

fmap = {}
for x in finfo:
    fmap[x["symbol"]] = x
pmap = {x["symbol"]: x for x in prem}

rows = []
for x in tick:
    sym = x["symbol"]
    m = symmeta.get(sym, {})
    if m.get("status") != "TRADING":
        continue
    if not sym.endswith("USDT"):
        continue
    if m.get("underlyingType") not in (None, "COIN"):
        continue  # exclude RWA/equity/index perps
    p = pmap.get(sym, {})
    fi = fmap.get(sym, {})
    interval = fi.get("fundingIntervalHours", 8)
    fr = float(p.get("lastFundingRate", 0) or 0)
    qvol = float(x["quoteVolume"])
    mark = float(p.get("markPrice", 0) or 0)
    index = float(p.get("indexPrice", 0) or 0)
    prem_pct = (mark/index - 1)*100 if index else 0
    rows.append({
        "sym": sym, "last": float(x["lastPrice"]), "chg24h": float(x["priceChangePercent"]),
        "qvolM": qvol/1e6, "high": float(x["highPrice"]), "low": float(x["lowPrice"]),
        "fr_pct": fr*100, "int_h": interval, "fr_day_pct": fr*100*24/interval,
        "fr_apr_pct": fr*100*24/interval*365, "prem_pct": prem_pct,
        "nextFund": ts(int(p["nextFundingTime"])) if p.get("nextFundingTime") else None,
        "cap": fi.get("fundingRateCap"), "floor": fi.get("fundingRateFloor"),
        "tick": m.get("tick"), "step": m.get("step"), "minNotional": m.get("minNotional"),
        "ppUp": m.get("ppMultUp"), "ppDown": m.get("ppMultDown"),
    })

rows.sort(key=lambda r: -r["qvolM"])
print(f"\nTRADING COIN USDT perps: {len(rows)}")
print("\n=== TOP 45 BY 24H QUOTE VOLUME ($M) ===")
print(f"{'sym':<16}{'last':>12}{'chg%':>8}{'qvol$M':>10}{'fund%/int':>11}{'int':>4}{'fund%/day':>11}{'APR%':>9}{'prem%':>8}")
for r in rows[:45]:
    print(f"{r['sym']:<16}{r['last']:>12.6g}{r['chg24h']:>8.2f}{r['qvolM']:>10.2f}{r['fr_pct']:>11.4f}{r['int_h']:>4}{r['fr_day_pct']:>11.4f}{r['fr_apr_pct']:>9.1f}{r['prem_pct']:>8.3f}")

liq = [r for r in rows if r["qvolM"] >= 1.0]
print(f"\n=== FUNDING EXTREMES among qvol >= $1M (n={len(liq)}) ===")
print("-- most POSITIVE (longs pay; short collects) --")
for r in sorted(liq, key=lambda r: -r["fr_day_pct"])[:15]:
    print(f"{r['sym']:<16} qvol {r['qvolM']:>8.2f}M  chg {r['chg24h']:>7.2f}%  fund {r['fr_pct']:+.4f}%/{r['int_h']}h = {r['fr_day_pct']:+.4f}%/day = {r['fr_apr_pct']:+.1f}% APR  prem {r['prem_pct']:+.3f}%  cap {r['cap']}")
print("-- most NEGATIVE (shorts pay; long collects) --")
for r in sorted(liq, key=lambda r: r["fr_day_pct"])[:15]:
    print(f"{r['sym']:<16} qvol {r['qvolM']:>8.2f}M  chg {r['chg24h']:>7.2f}%  fund {r['fr_pct']:+.4f}%/{r['int_h']}h = {r['fr_day_pct']:+.4f}%/day = {r['fr_apr_pct']:+.1f}% APR  prem {r['prem_pct']:+.3f}%  floor {r['floor']}")

print("\n=== MARK vs INDEX premium extremes (qvol >= $1M) ===")
for r in sorted(liq, key=lambda r: -abs(r["prem_pct"]))[:12]:
    print(f"{r['sym']:<16} prem {r['prem_pct']:+.3f}%  qvol {r['qvolM']:.2f}M  fund {r['fr_pct']:+.4f}%/{r['int_h']}h")

print("\n=== 24H MOVERS (qvol >= $1M) ===")
for r in sorted(liq, key=lambda r: -r["chg24h"])[:10]:
    print(f"UP   {r['sym']:<16} {r['chg24h']:+7.2f}%  last {r['last']:.6g}  qvol {r['qvolM']:.2f}M  fund {r['fr_day_pct']:+.4f}%/day")
for r in sorted(liq, key=lambda r: r["chg24h"])[:10]:
    print(f"DOWN {r['sym']:<16} {r['chg24h']:+7.2f}%  last {r['last']:.6g}  qvol {r['qvolM']:.2f}M  fund {r['fr_day_pct']:+.4f}%/day")

# specific names the user mentioned
print("\n=== USER-NAMED CHECKS ===")
for sym in ("CAKEUSDT", "ASTERUSDT"):
    r = next((x for x in rows if x["sym"] == sym), None)
    if r:
        print(f"{sym}: qvol ${r['qvolM']*1e6:,.0f}  chg {r['chg24h']:+.2f}%  fund {r['fr_pct']:+.4f}%/{r['int_h']}h = {r['fr_apr_pct']:+.1f}% APR  prem {r['prem_pct']:+.3f}%")
    else:
        print(sym, "not in TRADING COIN USDT set")
print("wstETH listed?", any("WSTETH" in s["symbol"].upper() for s in ex["symbols"]))

# stage 0 candles: TAO since placement, BTC since placement
for sym, start, tag in (("TAOUSDT", 1798473600000, "tao_1h_since_place"),   # 28 Dec 16:00Z
                        ("BTCUSDT", 1798495200000, "btc_1h_since_place")):   # 28 Dec 22:00Z
    k = get("/fapi/v1/klines", {"symbol": sym, "interval": "1h", "startTime": start, "limit": 100}, tag=tag)
    print(f"\n=== {sym} 1h since placement ({len(k)} bars) ===")
    for b in k:
        print(ts(b[0]), f"O{float(b[1]):.2f} H{float(b[2]):.2f} L{float(b[3]):.2f} C{float(b[4]):.2f} vol{float(b[5]):.1f}")

with open(os.path.join(OUT, "fetch_log.txt"), "w") as f:
    f.write("\n".join(ledger) + "\n")
with open(os.path.join(OUT, "screen_rows.json"), "w") as f:
    json.dump(rows, f, indent=1)
print("\nDONE. ledger:", len(ledger), "calls")
