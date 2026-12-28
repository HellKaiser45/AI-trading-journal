#!/usr/bin/env python3
"""Stage 2 round A — run 2026-12-28T0913Z, research desk.
Fresh public-API fetches (no signed calls, no venue writes). Raw payloads + per-call UTC ledger.
Reuses last cycle's endpoint map (docs/runs/2026-12-27T2220Z/stage2_data/fetch_log.txt);
positioning TTL=0 so everything market-facing is re-fetched, not reused.
"""
import json, time, urllib.request, urllib.error, datetime, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(OUT, "fetch_log.txt")
UA = {"User-Agent": "Mozilla/5.0 (research-desk; stage2 read-only)", "Accept": "application/json, text/html;q=0.9, */*;q=0.8"}

def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

def fetch(name, url, method="GET", body=None, timeout=20):
    t0 = now()
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=UA, method=method)
    if data:
        req.add_header("Content-Type", "application/json")
    status, payload, err = None, None, None
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            status = r.status
            payload = r.read()
    except urllib.error.HTTPError as e:
        status = e.code
        try: payload = e.read()
        except Exception: payload = b""
        err = f"HTTP {e.code}"
    except Exception as e:
        err = str(e)
    t1 = now()
    fn = os.path.join(OUT, name)
    if payload:
        with open(fn, "wb") as f: f.write(payload)
    line = f"{t0} -> {t1}  {method} {url}  {'OK' if not err else 'FAIL ' + err} ({len(payload) if payload else 0} bytes) -> {name}\n"
    with open(LOG, "a") as f: f.write(line)
    print(line.strip()[:220])
    return payload

J = []
def add(name, url, **kw): J.append((name, url, kw))

# ---- Aster (venue) public market data ----
add("aster_premiumIndex_all.json", "https://fapi.asterdex.com/fapi/v3/premiumIndex")
for s in ("ZECUSDT", "SOLUSDT"):
    add(f"aster_oi_{s}.json", f"https://fapi.asterdex.com/fapi/v1/openInterest?symbol={s}")
    add(f"aster_fundinghist_{s}.json", f"https://fapi.asterdex.com/fapi/v1/fundingRate?symbol={s}&limit=30")
    add(f"aster_klines_{s}_1h_200.json", f"https://fapi.asterdex.com/fapi/v3/klines?symbol={s}&interval=1h&limit=200")
    add(f"aster_ticker24hr_{s}.json", f"https://fapi.asterdex.com/fapi/v3/ticker/24hr?symbol={s}")
add("aster_klines_BTCUSDT_1h_200.json", "https://fapi.asterdex.com/fapi/v3/klines?symbol=BTCUSDT&interval=1h&limit=200")
add("aster_exchangeInfo.json", "https://fapi.asterdex.com/fapi/v3/exchangeInfo")
# probe: does Aster have an OI-history endpoint now? (404 last cycle)
add("aster_oihist_ZECUSDT_probe.json", "https://fapi.asterdex.com/futures/data/openInterestHist?symbol=ZECUSDT&period=1h&limit=48")

# ---- Binance cross-venue ----
for s in ("ZECUSDT", "SOLUSDT"):
    add(f"binance_pi_{s}.json", f"https://fapi.binance.com/fapi/v1/premiumIndex?symbol={s}")
    add(f"binance_oi_{s}.json", f"https://fapi.binance.com/fapi/v1/openInterest?symbol={s}")
    add(f"binance_oihist_{s}.json", f"https://fapi.binance.com/futures/data/openInterestHist?symbol={s}&period=1h&limit=72")
    add(f"binance_fundinghist_{s}.json", f"https://fapi.binance.com/fapi/v1/fundingRate?symbol={s}&limit=30")
    add(f"binance_toppos_{s}.json", f"https://fapi.binance.com/futures/data/topLongShortPositionRatio?symbol={s}&period=1h&limit=24")
    add(f"binance_globalLS_{s}.json", f"https://fapi.binance.com/futures/data/globalLongShortAccountRatio?symbol={s}&period=1h&limit=24")
    add(f"binance_takerLS_{s}.json", f"https://fapi.binance.com/futures/data/takerlongshortRatio?symbol={s}&period=1h&limit=24")
    add(f"binance_klines_{s}_1h_200.json", f"https://fapi.binance.com/fapi/v1/klines?symbol={s}&interval=1h&limit=200")

# ---- Bybit / OKX / Gate / Bitget / MEXC / Hyperliquid ----
for s in ("ZECUSDT", "SOLUSDT"):
    add(f"bybit_ticker_{s}.json", f"https://api.bybit.com/v5/market/tickers?category=linear&symbol={s}")
    add(f"bybit_fundinghist_{s}.json", f"https://api.bybit.com/v5/market/funding/history?category=linear&symbol={s}&limit=10")
    add(f"bybit_oihist_{s}.json", f"https://api.bybit.com/v5/market/open-interest?category=linear&symbol={s}&intervalTime=1h&limit=48")
for i in ("ZEC-USDT-SWAP", "SOL-USDT-SWAP"):
    add(f"okx_fr_{i}.json", f"https://www.okx.com/api/v5/public/funding-rate?instId={i}")
    add(f"okx_fundinghist_{i}.json", f"https://www.okx.com/api/v5/public/funding-rate-history?instId={i}&limit=10")
    add(f"okx_oi_{i}.json", f"https://www.okx.com/api/v5/public/open-interest?instId={i}")
for c in ("ZEC_USDT", "SOL_USDT"):
    add(f"gate_contract_{c}.json", f"https://api.gateio.ws/api/v4/futures/usdt/contracts/{c}")
for s in ("ZECUSDT", "SOLUSDT"):
    add(f"bitget_fr_{s}.json", f"https://api.bitget.com/api/v2/mix/market/current-fund-rate?symbol={s}&productType=USDT-FUTURES")
    add(f"mexc_detail_{s.replace('USDT','_USDT')}.json", f"https://contract.mexc.com/api/v1/contract/detail?symbol={s.replace('USDT','_USDT')}")
add("hyperliquid_metaAndAssetCtxs.json", "https://api.hyperliquid.xyz/info", method="POST", body={"type": "metaAndAssetCtxs"})

# ---- Deribit expiries + vol ----
add("deribit_btc_options.json", "https://www.deribit.com/api/v2/public/get_instruments?currency=BTC&kind=option&expired=false")
add("deribit_sol_options.json", "https://www.deribit.com/api/v2/public/get_instruments?currency=SOL&kind=option&expired=false")
now_ms = int(time.time() * 1000)
add("deribit_dvol_btc_72h.json", f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&start_timestamp={now_ms - 72*3600*1000}&end_timestamp={now_ms}&resolution=3600")

# ---- Class 2 primary calendars ----
add("fed_2026_december.html", "https://www.federalreserve.gov/newsevents/2026-december.htm")
add("treasury_announced.json", "https://www.treasurydirect.gov/TA_WS/securities/announced?format=json")
add("treasury_auctioned.json", "https://www.treasurydirect.gov/TA_WS/securities/auctioned?format=json")
add("bea_schedule.html", "https://www.bea.gov/news/schedule")
add("bls_12_sched.html", "https://www.bls.gov/schedule/2026/12_sched.htm")  # 403 last cycle; probe once
add("census_calendar.html", "https://www.census.gov/economic-indicators/calendar.html")
add("dallasfed_tmbos.html", "https://www.dallasfed.org/research/surveys/tmbos")

# ---- Class 4 crowd odds ----
for d in (28, 29, 30):
    add(f"polymarket_btc_dec{d}.json", f"https://gamma-api.polymarket.com/events?slug=bitcoin-above-on-december-{d}-2026")
add("polymarket_fed_jan.json", "https://gamma-api.polymarket.com/events?slug=fed-decision-in-january-20260729233815502")

# ---- Class 5 structural ----
add("blockchair_zcash_stats.json", "https://api.blockchair.com/zcash/stats")
add("llama_solana_tvl.json", "https://api.llama.fi/v2/historicalChainTvl/Solana")
add("llama_solana_stables.json", "https://stablecoins.llama.fi/stablecoincharts/Solana")
add("llama_solana_dexs.json", "https://api.llama.fi/overview/dexs/Solana?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true")
add("llama_solana_fees.json", "https://api.llama.fi/summary/fees/Solana?dataType=dailyFees")
add("llama_unlocks_probe.json", "https://api.llama.fi/unlocks")       # 404 last cycle; probe once
add("llama_emissions_probe.json", "https://api.llama.fi/emissions")   # 402 last cycle; probe once

# ---- Class 1 registry watchlist: Aster smart-money public bapi (probe) ----
add("aster_smartmoney_leaderboard.json", "https://www.asterdex.com/bapi/futures/v1/public/future/smart-money/leaderboard")
add("aster_smartmoney_zec_whale.json", "https://www.asterdex.com/bapi/futures/v1/public/future/smart-money/user-position?address=0x7ca83c86b091c86645dd35d042162043e94a1987")

for name, url, kw in J:
    fetch(name, url, **kw)
    time.sleep(0.08)
print("DONE round A:", len(J), "calls")