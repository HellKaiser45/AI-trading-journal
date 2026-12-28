#!/usr/bin/env python3
"""Stage 1b ROUND B1 — run 2026-12-28T1411Z (sleeve-trend, focused second round).

Purpose: search the axes round 1 did NOT deeply explore —
  (a) the LONG side / relative strength: a genuine higher-timeframe HH+HL, not a 1h bounce in a 4h/1d downtrend
  (b) EXHAUSTION (setup 1): >~1.5x ATR(1d) stretch near an extreme
  (c) WICK CATCH (setup 6): a cascade LIVE now (set distance in a brief window)
  (d) non-BTC-correlated (low beta) names with a fresh rest

Liquidity gate for this round is the ACCEPTED AMENDMENT: the R4 1000-level true cumulative quote
depth (>= $0.5M within 1% on the exit side) INSTEAD of the 20M 24h-quote-volume floor.
So B1 deliberately does NOT pre-filter on quote volume; it screens on structure/motion and carries
qvol as a reported number only.

PUBLIC market-data reads only. No venue write of any kind.
"""
import json, urllib.request, datetime, os

BASE = "https://fapi.asterdex.com"
OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/fetch_log_b.txt", "a")


def get(path, params=None, quiet=False):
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
    n = len(json.dumps(data))
    log.write(f"{t0} -> {t1}  GET {url}  OK ({n} bytes)\n" if not quiet
              else f"{t0} -> {t1}  GET {url}  OK\n")
    log.flush()
    return data


# ---------- anchor the venue clock ----------
tm = get("/fapi/v3/time")
srv = datetime.datetime.fromtimestamp(tm["serverTime"] / 1000, datetime.timezone.utc)
print(f"VENUE CLOCK ANCHOR: serverTime {tm['serverTime']} = {srv.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]}Z")

tick = get("/fapi/v3/ticker/24hr")
prem = get("/fapi/v3/premiumIndex")
ex = get("/fapi/v3/exchangeInfo")
json.dump(tick, open(f"{OUT}/ticker24hr_all_b1.json", "w"))
json.dump(prem, open(f"{OUT}/premiumIndex_all_b1.json", "w"))
json.dump(ex, open(f"{OUT}/exchangeInfo_b1.json", "w"))

status = {s["symbol"]: s["status"] for s in ex["symbols"]}
filters = {}
for s in ex["symbols"]:
    f = {x["filterType"]: x for x in s.get("filters", [])}
    pp = f.get("PERCENT_PRICE", {})
    tk = f.get("PRICE_FILTER", {})
    lot = f.get("LOT_SIZE", {})
    mn = f.get("MIN_NOTIONAL", {})
    filters[s["symbol"]] = dict(
        status=s["status"], tickSize=tk.get("tickSize"), stepSize=lot.get("stepSize"),
        minQty=lot.get("minQty"), minNotional=mn.get("notional"),
        ppUp=pp.get("multiplierUp"), ppDown=pp.get("multiplierDown"),
        base=s.get("baseAsset"), quote=s.get("quoteAsset"), onboard=s.get("onboardDate"))
json.dump(filters, open(f"{OUT}/filters_b1.json", "w"))

fund = {p["symbol"]: p for p in prem}

# RWA / equity / commodity perps are OUT of this sleeve's universe this run (charter, written 14:19Z)
RWA = ("USD1", "XAU", "XAG", "CL", "NVDA", "MSTR", "SOXL", "SAMSUNG", "UNITREE", "QQQ", "MU", "SNDK",
       "SKHYNIX", "TSLA", "AAPL", "SPY", "ANT", "COIN", "MARA", "NATGAS", "MSFT", "AMZN", "GOOG",
       "META", "NVDA", "PLTR", "AMD", "SMCI", "GME", "XAG")

rows = []
for r in tick:
    s = r["symbol"]
    if not s.endswith("USDT") or status.get(s) != "TRADING":
        continue
    if any(s.startswith(p) for p in RWA):
        continue
    hi, lo, last = float(r["highPrice"]), float(r["lowPrice"]), float(r["lastPrice"])
    if last <= 0:
        continue
    rows.append(dict(symbol=s, qv=float(r["quoteVolume"]), last=last, hi=hi, lo=lo,
                     chg=float(r["priceChangePercent"]),
                     pos=round((last - lo) / (hi - lo), 3) if hi > lo else .5,
                     funding=round(float(fund.get(s, {}).get("lastFundingRate", 0)) * 100, 4),
                     mark=float(fund.get(s, {}).get("markPrice", last) or last)))

print(f"universe: {len(tick)} tickers -> {len(rows)} TRADING non-RWA USDT perps")
json.dump(rows, open(f"{OUT}/ranked_b1.json", "w"), indent=1)

# ---------- the union screen (structure/motion, NOT volume) ----------
by_qv = sorted(rows, key=lambda d: -d["qv"])
up = sorted(rows, key=lambda d: -d["chg"])[:45]                       # (a) long axis: only up-movers can have printed a HH
strong_liq = [d for d in by_qv[:60] if d["pos"] >= 0.55]               # (a) liquid names in the upper half of the 24h range
stretched_up = [d for d in rows if d["chg"] >= 8 and d["qv"] >= 1e6]   # (b) exhaustion-fade candidates (up side)
stretched_dn = [d for d in rows if d["chg"] <= -8 and d["qv"] >= 1e6]  # (b)/(c) exhaustion + live-cascade candidates (down side)
watch_tier = [d for d in rows if d["symbol"] in
              ("BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "HYPEUSDT", "DOGEUSDT", "BNBUSDT",
               "ASTERUSDT", "ZECUSDT", "MAGMAUSDT", "ENAUSDT", "TAOUSDT", "LTCUSDT", "LINKUSDT",
               "XMRUSDT", "NEARUSDT", "TRUSTUSDT", "RIVERUSDT", "BELUSDT", "SKYAIUSDT", "BTWUSDT",
               "STRKUSDT", "LITUSDT", "UNIUSDT", "AVAXUSDT", "ATOMUSDT", "PUMPUSDT", "1000PEPEUSDT")]

union = {}
for grp, tag in ((by_qv[:20], "LIQ20"), (up, "UP"), (strong_liq, "STRONG"),
                 (stretched_up, "STRETCH-UP"), (stretched_dn, "STRETCH-DN"), (watch_tier, "WATCH")):
    for d in grp:
        union.setdefault(d["symbol"], []).append(tag)
UNION = sorted(union)
print(f"UNION for kline fetch: {len(UNION)} symbols")
print(json.dumps({k: union[k] for k in UNION}, indent=0))
json.dump({"union": UNION, "tags": union}, open(f"{OUT}/union_b1.json", "w"), indent=1)

print("\n--- top 25 by qvol (qvol reported, NOT used as the gate this round) ---")
print(f"{'symbol':<14}{'qvol(M)':>9}{'last':>13}{'chg%':>8}{'pos':>7}{'fund%':>9}")
for d in by_qv[:25]:
    print(f"{d['symbol']:<14}{d['qv']/1e6:>9.2f}{d['last']:>13.6g}{d['chg']:>8.2f}{d['pos']:>7.2f}{d['funding']:>9.4f}")

print("\n--- up-movers (long axis), top 20 by 24h change with qvol>=1M ---")
for d in [x for x in up if x["qv"] >= 1e6][:20]:
    print(f"{d['symbol']:<14}{d['qv']/1e6:>8.2f}M  chg {d['chg']:>8.2f}%  pos {d['pos']:>5.2f}  last {d['last']:.6g}  fund {d['funding']:>7.4f}%")

print("\n--- down-movers |chg|>=8% qvol>=1M (exhaustion / live-cascade axis) ---")
for d in sorted(stretched_dn, key=lambda x: x["chg"])[:20]:
    print(f"{d['symbol']:<14}{d['qv']/1e6:>8.2f}M  chg {d['chg']:>8.2f}%  pos {d['pos']:>5.2f}  last {d['last']:.6g}  fund {d['funding']:>7.4f}%")
log.close()
