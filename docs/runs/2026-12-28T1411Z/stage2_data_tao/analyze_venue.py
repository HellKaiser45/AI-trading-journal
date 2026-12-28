import json, datetime, sys, os

BASE = "AI-trading-journal/docs/runs/2026-12-28T1411Z/stage2_data_tao"

def ts(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]+"Z"

out = {}

# server time / clock anchor
t = json.load(open(f"{BASE}/time.json"))
out["serverTime"] = {"raw": t["serverTime"], "utc": ts(t["serverTime"])}

pi = json.load(open(f"{BASE}/premiumIndex_TAOUSDT.json"))
out["premiumIndex_TAO"] = {"utc": ts(pi["time"]), "mark": pi["markPrice"], "index": pi["indexPrice"],
                           "estSettle": pi["estimatedSettlePrice"], "lastFundingRate": pi["lastFundingRate"],
                           "fundingPct_per8h": round(float(pi["lastFundingRate"])*100, 6),
                           "nextFundingTime": ts(pi["nextFundingTime"])}

oi = json.load(open(f"{BASE}/openInterest_TAOUSDT.json"))
out["openInterest_TAO"] = {"utc": ts(oi["time"]), "oi_coins": oi["openInterest"],
                           "notional_usd_at_mark": round(float(oi["openInterest"])*float(pi["markPrice"]), 2)}

tk = json.load(open(f"{BASE}/ticker24hr_TAOUSDT.json"))
out["ticker24hr_TAO"] = {"closeTime_utc": ts(tk["closeTime"]), "last": tk["lastPrice"], "chgPct": tk["priceChangePercent"],
                         "high": tk["highPrice"], "low": tk["lowPrice"], "qvol_usd": tk["quoteVolume"],
                         "count": tk.get("count")}
for s in ["BTCUSDT","ZECUSDT"]:
    p = json.load(open(f"{BASE}/premiumIndex_{s}.json"))
    out[f"premiumIndex_{s}"] = {"utc": ts(p["time"]), "mark": p["markPrice"], "fundingPct_per8h": round(float(p["lastFundingRate"])*100,6)}

# 1m klines
k1 = json.load(open(f"{BASE}/klines_TAOUSDT_1m.json"))
rows1 = []
for r in k1:
    rows1.append({"open": ts(r[0]), "O": float(r[1]), "H": float(r[2]), "L": float(r[3]), "C": float(r[4]),
                  "vol": float(r[5]), "closeTime": ts(r[6]), "qvol": float(r[7]), "ntrades": r[8],
                  "takerBuyBase": float(r[9]), "takerBuyQuote": float(r[10])})
out["klines_1m_count"] = len(rows1)
out["klines_1m_first"] = rows1[0]["open"]
out["klines_1m_last"] = rows1[-1]["open"]

# The scorekeeper's counterfactual window: 16:06 - 16:13Z (placement 16:12:27.750Z)
def in_win(r, a, b):
    return a <= r["open"] < b
w = [r for r in rows1 if r["open"] >= "2026-12-28T16:00" and r["open"] <= "2026-12-28T16:21"]
out["window_16_00_to_16_21"] = w
hi_window = max([r["H"] for r in w]) if w else None
out["window_high_16_00_16_21"] = hi_window
out["any_print_ge_176.60_in_window"] = sorted(set([r["open"] for r in w if r["H"] >= 176.60]))
pre = [r for r in rows1 if r["open"] >= "2026-12-28T16:06" and r["open"] < "2026-12-28T16:13"]
out["preplacement_16_06_to_16_13_high"] = max([r["H"] for r in pre]) if pre else None
out["preplacement_touches_ge_176.60"] = sorted(set([r["open"] for r in pre if r["H"] >= 176.60]))
# whole fetched 1m series
out["series_1m_max_high"] = max([r["H"] for r in rows1])
out["series_1m_touches_ge_176.60"] = sorted(set([r["open"] for r in rows1 if r["H"] >= 176.60]))

# 1h klines: falsifier = completed 1h close above 177.66
k1h = json.load(open(f"{BASE}/klines_TAOUSDT_1h.json"))
rows1h = []
for r in k1h:
    rows1h.append({"open": ts(r[0]), "O": float(r[1]), "H": float(r[2]), "L": float(r[3]), "C": float(r[4]),
                   "vol": float(r[5]), "closeTime": ts(r[6]), "qvol": float(r[7]), "ntrades": r[8]})
out["klines_1h_last8"] = rows1h[-8:]
comp = [r for r in rows1h if r["closeTime"] <= out["serverTime"]["utc"]]
# a bar is COMPLETED if its closeTime <= now
out["last_completed_1h"] = comp[-1] if comp else None
out["completed_1h_closes_above_177.66_since_26Dec"] = [r["open"] for r in rows1h if r["C"] > 177.66]
out["forming_1h_bar"] = rows1h[-1]

# 4h
k4 = json.load(open(f"{BASE}/klines_TAOUSDT_4h.json"))
rows4 = [{"open": ts(r[0]), "O": float(r[1]), "H": float(r[2]), "L": float(r[3]), "C": float(r[4]),
          "closeTime": ts(r[6]), "qvol": float(r[7])} for r in k4]
out["klines_4h_last6"] = rows4[-6:]
out["completed_4h_closes_above_180.40"] = [r["open"] for r in rows4 if r["C"] > 180.40 and r["closeTime"] <= out["serverTime"]["utc"]]

# depth 1000: cumulative 1% ask / bid vs mark
d = json.load(open(f"{BASE}/depth1000_TAOUSDT.json"))
mark = float(pi["markPrice"])
last = float(tk["lastPrice"])
ref = mark
asks = [[float(p), float(q)] for p, q in d["asks"]]
bids = [[float(p), float(q)] for p, q in d["bids"]]
def cum(side, refpct):
    lim_up = refpct[0]; lim_dn = refpct[1]; tot = 0.0; n = 0; lvls = []
    if side == "ask":
        for p, q in asks:
            if p <= lim_up:
                tot += p*q; n += 1
                if len(lvls) < 6: lvls.append([p, q, round(p*q,2)])
    else:
        for p, q in bids:
            if p >= lim_dn:
                tot += p*q; n += 1
                if len(lvls) < 6: lvls.append([p, q, round(p*q,2)])
    return {"levels": n, "coins": round(sum(q for p,q in (asks if side=='ask' else bids) if (p<=lim_up if side=='ask' else p>=lim_dn)),4),
            "usd": round(tot,2), "top_levels": lvls}
out["depth_stamp"] = {"lastUpdateId": d.get("lastUpdateId"), "E_utc": ts(d["E"]) if "E" in d else None}
out["depth_ref"] = {"ref_used": "mark", "mark": mark, "upper_1pct": round(mark*1.01,4), "lower_1pct": round(mark*0.99,4)}
out["depth_ask_1pct"] = cum("ask", (mark*1.01, None))
out["depth_bid_1pct"] = cum("bid", (None, mark*0.99))
out["gate_1pct_ask_500k_PASS"] = out["depth_ask_1pct"]["usd"] >= 500000

# band check at current mark: entry/TP/SL vs +/-5% PERCENT_PRICE
band = {"mark": mark, "upper": round(mark*1.05,4), "lower": round(mark*0.95,4)}
band["entry_176.60"] = {"pct_from_mark": round((176.60/mark-1)*100,4), "in_band": mark*0.95 <= 176.60 <= mark*1.05}
band["tp_167.16"] = {"pct_from_mark": round((167.16/mark-1)*100,4), "in_band": mark*0.95 <= 167.16 <= mark*1.05}
band["sl_183.50"] = {"pct_from_mark": round((183.50/mark-1)*100,4), "in_band": mark*0.95 <= 183.50 <= mark*1.05}
band["min_mark_for_tp_in_band"] = round(167.16/0.95,4)
band["max_mark_for_sl_in_band"] = round(183.50/1.05,4)
band["min_mark_for_sl_in_band"] = round(183.50/1.05,4)
out["band_at_current_mark"] = band

print(json.dumps(out, indent=1, default=str))
