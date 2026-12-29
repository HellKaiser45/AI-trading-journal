#!/usr/bin/env python3
# Run 2026-12-29T1055Z — stage 1 candidate data. Public GETs only.
import json, urllib.request, datetime, os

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
    ledger.append(f"{t0} GET {url} -> {fn}")
    return data

def ts(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%m-%dT%H:%MZ")

CANDS = ["MAGMAUSDT", "BTWUSDT", "ANTUSDT", "BELUSDT", "SKYAIUSDT", "BTCUSDT", "ZECUSDT", "XAUUSDT"]

# fundingInfo detail for candidates
fi = json.load(open(os.path.join(OUT, "fundingInfo_all.json")))
print("=== fundingInfo raw for candidates ===")
for x in fi:
    if x["symbol"] in CANDS:
        print(json.dumps(x))

for sym in CANDS:
    print(f"\n########## {sym} ##########")
    for iv, lim, tag in (("1h", 96, "1h"), ("4h", 60, "4h"), ("1d", 30, "1d")):
        k = get("/fapi/v1/klines", {"symbol": sym, "interval": iv, "limit": lim}, tag=f"k_{sym}_{tag}")
        if iv == "1h":
            print(f"-- 1h last 30 bars --")
            for b in k[-30:]:
                print(ts(b[0]), f"O{float(b[1]):.6g} H{float(b[2]):.6g} L{float(b[3]):.6g} C{float(b[4]):.6g} v{float(b[5]):.4g} qv{float(b[7]):.4g} n{b[8]} tb{float(b[10]):.4g}")
        elif iv == "4h":
            print(f"-- 4h last 18 bars --")
            for b in k[-18:]:
                print(ts(b[0]), f"O{float(b[1]):.6g} H{float(b[2]):.6g} L{float(b[3]):.6g} C{float(b[4]):.6g} v{float(b[5]):.4g}")
        else:
            print(f"-- 1d last 10 bars --")
            for b in k[-10:]:
                print(ts(b[0]), f"O{float(b[1]):.6g} H{float(b[2]):.6g} L{float(b[3]):.6g} C{float(b[4]):.6g} v{float(b[5]):.4g}")
    # depth 1000
    d = get("/fapi/v1/depth", {"symbol": sym, "limit": 1000}, tag=f"depth_{sym}")
    bids = [(float(p), float(q)) for p, q in d["bids"]]
    asks = [(float(p), float(q)) for p, q in d["asks"]]
    best_b, best_a = bids[0][0], asks[0][0]
    mid = (best_b + best_a) / 2
    def cum(side, pct):
        tot = 0.0
        for p, q in side:
            if side is bids and p < mid * (1 - pct): break
            if side is asks and p > mid * (1 + pct): break
            tot += p * q
        return tot
    print(f"DEPTH best {best_b:.6g}/{best_a:.6g} spread {(best_a/best_b-1)*100:.4f}% | 0.5%: bid ${cum(bids,0.005):,.0f} ask ${cum(asks,0.005):,.0f} | 1%: bid ${cum(bids,0.01):,.0f} ask ${cum(asks,0.01):,.0f} | 2%: bid ${cum(bids,0.02):,.0f} ask ${cum(asks,0.02):,.0f}")
    print("top5 bids:", [(p, q) for p, q in bids[:5]])
    print("top5 asks:", [(p, q) for p, q in asks[:5]])
    oi = get("/fapi/v1/openInterest", {"symbol": sym}, tag=f"oi_{sym}")
    print("OI:", oi["openInterest"], "=", f"${float(oi['openInterest'])*mid:,.0f}", "at", ts(int(oi["time"])))
    p = get("/fapi/v1/premiumIndex", {"symbol": sym}, tag=f"prem_{sym}")
    print(f"mark {p['markPrice']} index {p['indexPrice']} lastFunding {p['lastFundingRate']} next {ts(int(p['nextFundingTime']))} time {ts(int(p['time']))}")

with open(os.path.join(OUT, "fetch_log_candidates.txt"), "w") as f:
    f.write("\n".join(ledger) + "\n")
print("\nDONE", len(ledger), "calls")
