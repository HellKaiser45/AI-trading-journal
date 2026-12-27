#!/usr/bin/env python3
"""Round A2: Binance 1h klines (deeper venue) for VWAP cross-check; funding-cap duration."""
import json, urllib.request, datetime, os
D = "docs/runs/2026-12-27T2220Z/stage2_data"
log = open(f"{D}/fetch_log.txt", "a")
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
def get(url, name):
    t0 = now()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "stage2-research/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r: raw = r.read().decode()
        json.dump(json.loads(raw), open(f"{D}/{name}.json", "w"))
        log.write(f"{t0} -> {now()}  GET {url}  OK ({len(raw)} bytes) -> {name}.json\n"); log.flush()
        return json.loads(raw)
    except Exception as e:
        log.write(f"{t0} -> {now()}  GET {url}  FAIL {type(e).__name__}: {e}\n"); log.flush()
        print("FAIL", name, e); return None

def ts(ms): return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%m-%d %H:%MZ")

for sym in ("ZECUSDT","SOLUSDT"):
    k = get(f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval=1h&limit=200", f"binance_klines_{sym}_1h_200")
    if k:
        rows = [(int(r[0]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in k]
        now_ms = datetime.datetime.now(datetime.timezone.utc).timestamp()*1000
        done = rows[:-1] if rows[-1][0]+3600000 > now_ms else rows
        def vwap(sub):
            n = sum(((h+l+c)/3)*v for _,h,l,c,v in sub); d = sum(v for _,h,l,c,v in sub)
            return round(n/d,4) if d else None
        print(f"Binance {sym}: last completed {ts(done[-1][0])} close {done[-1][3]}")
        for label,n in (("12h",12),("24h",24),("48h",48),("72h",72),("5d",120),("7d",168)):
            print(f"  vwap_{label}: {vwap(done[-n:])}")
        for day in (25,26,27):
            a = datetime.datetime(2026,12,day,tzinfo=datetime.timezone.utc).timestamp()*1000
            sub = [r for r in done if r[0]>=a]
            print(f"  session_dec{day}: {vwap(sub)} ({len(sub)} bars)")

# funding cap duration: full fetched histories
for sym in ("ZECUSDT","SOLUSDT"):
    for venue in ("aster","binance"):
        h = json.load(open(f"{D}/{venue}_fundinghist_{sym}.json"))
        rates = [(ts(int(x['fundingTime'])), float(x['fundingRate'])) for x in h]
        cap = [r for r in rates if abs(r[1]) >= 0.00009999]
        print(f"{venue} {sym}: {len(rates)} settlements fetched, first {rates[0]}, at +cap: {len(cap)}; streak from {cap[0][0] if cap else None}")
print("A2 DONE", now())
