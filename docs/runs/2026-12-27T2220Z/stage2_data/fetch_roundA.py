#!/usr/bin/env python3
"""Stage 2 round A (research desk, run 2026-12-27T2220Z): Class 1 positioning.
Aster 1h klines (200 bars) for 5d/7d VWAP; coin OI (Aster current, Binance/Bybit history);
cross-venue ZEC/SOL funding; Deribit expiries + DVOL; Hyperliquid ctxs.
Every call logged with UTC fetch moment; raw JSON saved. Transformation only, no invented numbers.
"""
import json, time, urllib.request, datetime, os

OUT = "docs/runs/2026-12-27T2220Z/stage2_data"
os.makedirs(OUT, exist_ok=True)
log = open(f"{OUT}/fetch_log.txt", "a")

def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

def get(url, name, headers=None, body=None):
    t0 = now()
    try:
        h = {"User-Agent": "stage2-research/1.0"}
        if headers: h.update(headers)
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            h["Content-Type"] = "application/json"
        req = urllib.request.Request(url, headers=h, data=data)
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read().decode()
        t1 = now()
        json.dump(json.loads(raw), open(f"{OUT}/{name}.json", "w"))
        log.write(f"{t0} -> {t1}  GET {url}  OK ({len(raw)} bytes) -> {name}.json\n")
        log.flush()
        return json.loads(raw)
    except Exception as e:
        t1 = now()
        log.write(f"{t0} -> {t1}  GET {url}  FAIL {type(e).__name__}: {e}\n")
        log.flush()
        print(f"FAIL {name}: {type(e).__name__} {e}")
        return None

# --- Aster: long 1h history for VWAP, current OI, funding history ---
for sym in ("ZECUSDT", "SOLUSDT"):
    get(f"https://fapi.asterdex.com/fapi/v3/klines?symbol={sym}&interval=1h&limit=200",
        f"klines_{sym}_1h_200")
    get(f"https://fapi.asterdex.com/fapi/v1/openInterest?symbol={sym}", f"aster_oi_{sym}")
    get(f"https://fapi.asterdex.com/fapi/v1/fundingRate?symbol={sym}&limit=30",
        f"aster_fundinghist_{sym}")
    time.sleep(0.1)

# fresh market-wide funding snapshot (book + candidates)
get("https://fapi.asterdex.com/fapi/v3/premiumIndex", "premiumIndex_all_stage2")

# --- Binance futures (may be geo-blocked; logged either way) ---
for sym in ("ZECUSDT", "SOLUSDT"):
    get(f"https://fapi.binance.com/fapi/v1/premiumIndex?symbol={sym}", f"binance_pi_{sym}")
    get(f"https://fapi.binance.com/futures/data/openInterestHist?symbol={sym}&period=1h&limit=72",
        f"binance_oihist_{sym}")
    get(f"https://fapi.binance.com/fapi/v1/fundingRate?symbol={sym}&limit=30",
        f"binance_fundinghist_{sym}")
    get(f"https://fapi.binance.com/futures/data/topLongShortPositionRatio?symbol={sym}&period=1h&limit=24",
        f"binance_toppos_{sym}")
    time.sleep(0.1)

# --- Bybit ---
for sym in ("ZECUSDT", "SOLUSDT"):
    get(f"https://api.bybit.com/v5/market/tickers?category=linear&symbol={sym}", f"bybit_ticker_{sym}")
    get(f"https://api.bybit.com/v5/market/funding/history?category=linear&symbol={sym}&limit=30",
        f"bybit_fundinghist_{sym}")
    get(f"https://api.bybit.com/v5/market/open-interest?category=linear&symbol={sym}&intervalTime=1h&limit=72",
        f"bybit_oihist_{sym}")
    time.sleep(0.1)

# --- OKX ---
for inst in ("ZEC-USDT-SWAP", "SOL-USDT-SWAP"):
    get(f"https://www.okx.com/api/v5/public/funding-rate?instId={inst}", f"okx_fr_{inst}")
    get(f"https://www.okx.com/api/v5/public/funding-rate-history?instId={inst}&limit=30",
        f"okx_fundinghist_{inst}")
    get(f"https://www.okx.com/api/v5/public/open-interest?instId={inst}", f"okx_oi_{inst}")
    time.sleep(0.1)

# --- Hyperliquid (funding + coin OI for candidates AND live book) ---
get("https://api.hyperliquid.xyz/info", "hyperliquid_metaAndAssetCtxs",
    body={"type": "metaAndAssetCtxs"})

# --- Gate / Bitget / MEXC funding ---
for c in ("ZEC_USDT", "SOL_USDT"):
    get(f"https://api.gateio.ws/api/v4/futures/usdt/contracts/{c}", f"gate_contract_{c}")
for s in ("ZECUSDT", "SOLUSDT"):
    get(f"https://api.bitget.com/api/v2/mix/market/current-fund-rate?symbol={s}&productType=USDT-FUTURES",
        f"bitget_fr_{s}")
for s in ("ZEC_USDT", "SOL_USDT"):
    get(f"https://contract.mexc.com/api/v1/contract/detail?symbol={s}", f"mexc_detail_{s}")

# --- Deribit: expiries (BTC + SOL options/futures) and DVOL ---
get("https://www.deribit.com/api/v2/public/get_instruments?currency=BTC&kind=option&expired=false",
    "deribit_btc_options")
get("https://www.deribit.com/api/v2/public/get_instruments?currency=BTC&kind=future&expired=false",
    "deribit_btc_futures")
get("https://www.deribit.com/api/v2/public/get_instruments?currency=SOL&kind=option&expired=false",
    "deribit_sol_options")
end = int(time.time() * 1000); start = end - 72 * 3600 * 1000
get(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&start_timestamp={start}&end_timestamp={end}&resolution=3600",
    "deribit_dvol_btc_72h")

print("ROUND A DONE", now())
log.close()
