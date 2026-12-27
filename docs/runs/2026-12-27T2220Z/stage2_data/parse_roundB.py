#!/usr/bin/env python3
"""Round B parse + retries."""
import json, re, urllib.request, datetime, os
D = "docs/runs/2026-12-27T2220Z/stage2_data"
log = open(f"{D}/fetch_log.txt", "a")
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
def get(url, name, headers=None, raw_html=False):
    t0 = now()
    try:
        h = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36", "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"}
        if headers: h.update(headers)
        req = urllib.request.Request(url, headers=h)
        with urllib.request.urlopen(req, timeout=25) as r: raw = r.read().decode(errors="replace")
        open(f"{D}/{name}.{'html' if raw_html else 'json'}", "w").write(raw)
        log.write(f"{t0} -> {now()}  GET {url}  OK ({len(raw)} bytes) -> {name}\n"); log.flush()
        return raw
    except Exception as e:
        log.write(f"{t0} -> {now()}  GET {url}  FAIL {type(e).__name__}: {e}\n"); log.flush()
        print("FAIL", name, type(e).__name__, str(e)[:120]); return None

def strip(h):
    h = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", h)
    return re.sub(r"<[^>]+>", " ", h)

print("=== FED December 2026 calendar (raw text around FOMC/minutes) ===")
h = open(f"{D}/fed_2026_december.html").read()
t = strip(h)
t = re.sub(r"\s+", " ", t)
for m in re.finditer(r"(FOMC|Minutes|Beige|H\.4|H\.8|G\.19|G\.5)", t):
    print(" ...", t[max(0,m.start()-160):m.start()+200].strip())
print("\n=== FED January 2027 (FOMC meeting dates) ===")
h = open(f"{D}/fed_2027_january.html").read(); t = re.sub(r"\s+"," ",strip(h))
for m in re.finditer(r"FOMC", t):
    print(" ...", t[max(0,m.start()-120):m.start()+220].strip())

print("\n=== BEA schedule (Dec 2026 / Jan 2027 rows) ===")
h = open(f"{D}/bea_schedule.html").read(); t = re.sub(r"\s+"," ",strip(h))
i = t.find("December")
print(t[max(0,i-100):i+1500] if i>=0 else t[:1200])

print("\n=== DOL claims schedule (release dates) ===")
h = open(f"{D}/dol_claims_schedule.html").read(); t = re.sub(r"\s+"," ",strip(h))
i = t.lower().find("december")
print(t[max(0,i-200):i+1200] if i>=0 else t[:1200])

print("\n=== Blockchair Zcash stats ===")
try:
    b = json.load(open(f"{D}/blockchair_zcash_stats.json"))
    print(json.dumps(b.get("data", b), indent=1)[:2000])
except Exception as e: print("parse fail", e)

print("\n=== Polymarket public-search results ===")
for n in ("polymarket_search_btc_dec30","polymarket_search_fed_jan"):
    try:
        p = json.load(open(f"{D}/{n}.json"))
        print(n, json.dumps(p)[:1800])
    except Exception as e: print(n, "parse fail", e)

print("\n=== Farside BTC / SOL (first rows) ===")
for n in ("farside_btc","farside_sol"):
    h = open(f"{D}/{n}.html").read(); t = re.sub(r"\s+"," ",strip(h))
    print(n, len(h), t[:600])

print("\n=== DefiLlama Solana DEX/fees ===")
for n in ("llama_solana_dexs","llama_solana_fees"):
    try:
        p = json.load(open(f"{D}/{n}.json"))
        keys = {k:p.get(k) for k in ("total24h","total48h","total7d","change_1d","change_7d") if k in p}
        print(n, keys)
    except Exception as e: print(n, "parse fail", e)

print("\n=== RETRIES ===")
get("https://www.bls.gov/schedule/2026/12_sched.htm", "bls_2026_dec", raw_html=True)
get("https://www.bls.gov/schedule/news_release/2026/12_sched.htm", "bls_2026_dec_alt", raw_html=True)
get("https://gamma-api.polymarket.com/events?limit=100&active=true&closed=false&order=volume24hr&ascending=false",
    "polymarket_top100_retry", headers={"Accept": "application/json"})
get("https://api.llama.fi/emissions/solana", "llama_emissions_solana")
get("https://api.llama.fi/emissions/zcash", "llama_emissions_zcash")
print("B2 DONE", now())
