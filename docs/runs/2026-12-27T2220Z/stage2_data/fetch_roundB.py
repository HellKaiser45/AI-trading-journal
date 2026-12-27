#!/usr/bin/env python3
"""Stage 2 round B: Class 2 calendar (Fed/BLS/BEA/DOL), DefiLlama unlocks/emissions probes,
Polymarket gamma (Class 4), structural endpoints (Class 5). All calls logged."""
import json, urllib.request, datetime, os, re
D = "docs/runs/2026-12-27T2220Z/stage2_data"
log = open(f"{D}/fetch_log.txt", "a")
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
def get(url, name, save=True, raw_html=False):
    t0 = now()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) stage2-research/1.0", "Accept": "*/*"})
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read().decode(errors="replace")
        if save:
            ext = "html" if raw_html else "json"
            open(f"{D}/{name}.{ext}", "w").write(raw)
        log.write(f"{t0} -> {now()}  GET {url}  OK ({len(raw)} bytes) -> {name}\n"); log.flush()
        return raw
    except Exception as e:
        log.write(f"{t0} -> {now()}  GET {url}  FAIL {type(e).__name__}: {e}\n"); log.flush()
        print("FAIL", name, type(e).__name__, str(e)[:120]); return None

# --- Class 2: official calendars ---
get("https://www.federalreserve.gov/newsevents/2026-december.htm", "fed_2026_december", raw_html=True)
get("https://www.federalreserve.gov/newsevents/2027-january.htm", "fed_2027_january", raw_html=True)
get("https://www.bls.gov/schedule/news_release/2026.htm", "bls_2026_schedule", raw_html=True)
get("https://www.bea.gov/news/schedule", "bea_schedule", raw_html=True)
get("https://oui.doleta.gov/unemploy/claims.asp", "dol_claims_schedule", raw_html=True)

# --- Class 2: DefiLlama unlocks/emissions probes ---
for url, name in (
    ("https://api.llama.fi/unlocks", "llama_unlocks"),
    ("https://defillama-datasets.llama.fi/unlocks.json", "llama_unlocks_datasets"),
    ("https://api.llama.fi/emissions", "llama_emissions_list"),
):
    get(url, name)

# --- Class 4: Polymarket gamma ---
get("https://gamma-api.polymarket.com/events?limit=100&active=true&closed=false&order=volume24hr&ascending=false", "polymarket_top100")
get("https://gamma-api.polymarket.com/public-search?q=bitcoin%20december%2030", "polymarket_search_btc_dec30")
get("https://gamma-api.polymarket.com/public-search?q=fed%20decision%20january", "polymarket_search_fed_jan")

# --- Class 5: structural ---
get("https://api.blockchair.com/zcash/stats", "blockchair_zcash_stats")
get("https://api.llama.fi/overview/dexs/Solana?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true", "llama_solana_dexs")
get("https://api.llama.fi/summary/fees/Solana?dataType=dailyFees", "llama_solana_fees")
get("https://farside.co.uk/sol/", "farside_sol", raw_html=True)
get("https://farside.co.uk/btc/", "farside_btc", raw_html=True)
print("ROUND B DONE", now())
