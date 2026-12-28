import json, datetime
BASE = "AI-trading-journal/docs/runs/2026-12-28T1411Z/stage2_data_tao"
def ts(ms): return datetime.datetime.fromtimestamp(int(ms)/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
out = {}

def L(f):
    try: return json.load(open(f"{BASE}/{f}"))
    except Exception as e: return {"_error": str(e)}

# ---- funding cross-venue, normalized ----
ast = L("premiumIndex_TAOUSDT.json")
bn  = L("xv_binance_premiumIndex_TAOUSDT.json")
bb  = L("xv_bybit_ticker_TAOUSDT.json")["result"]["list"][0]
ok  = L("xv_okx_funding_TAO.json")["data"][0]
gt  = L("xv_gate_contract_TAO.json")
bg_doc  = L("xv_bitget_funding_TAO.json")
bg  = bg_doc["data"][0]
ast_fi = [x for x in L("aster_fundingInfo.json") if x["symbol"]=="TAOUSDT"][0]
bn_fi  = [x for x in L("xv_binance_fundingInfo.json") if x["symbol"]=="TAOUSDT"][0]

def row(venue, rate_pct, interval_h, stamp_utc, extra=""):
    return {"venue": venue, "rate_pct_per_interval": round(rate_pct,6), "interval_hours": interval_h,
            "rate_pct_per_day": round(rate_pct*24/interval_h,6),
            "rate_pct_per_8h_equiv": round(rate_pct*8/interval_h,6),
            "stamp_utc": stamp_utc, "note": extra}

funding = []
funding.append(row("Aster",  float(ast["lastFundingRate"])*100, ast_fi["fundingIntervalHours"], ts(ast["time"]), f"mark {ast['markPrice']} nextFund {ts(ast['nextFundingTime'])}"))
funding.append(row("Binance",float(bn["lastFundingRate"])*100,  bn_fi["fundingIntervalHours"],  ts(bn["time"]),  f"mark {bn['markPrice']} nextFund {ts(bn['nextFundingTime'])}"))
funding.append(row("Bybit",  float(bb["fundingRate"])*100, int(bb["fundingIntervalHour"]), ts(int(L("xv_bybit_ticker_TAOUSDT.json")["time"])), f"mark {bb['markPrice']} last {bb['lastPrice']} nextFund {ts(bb['nextFundingTime'])}"))
funding.append(row("OKX",    float(ok["fundingRate"])*100, 8, ts(int(ok["fundingTime"])), f"current_period rate; fundingTime {ts(ok['fundingTime'])} next {ts(ok['nextFundingTime'])}"))
funding.append(row("Gate",   float(gt["funding_rate"])*100, gt["funding_interval"]/3600, "", f"mark {gt['mark_price']} index {gt['index_price']} last {gt['last_price']} position_size {gt['position_size']}"))
funding.append(row("Bitget", float(bg["fundingRate"])*100, int(bg["fundingRateInterval"]), ts(bg_doc["requestTime"]), f"nextUpdate {ts(bg['nextUpdate'])}"))
out["funding_cross_venue"] = funding
out["funding_dispersion_pct_per_day"] = {
  "max": max(f["rate_pct_per_day"] for f in funding), "min": min(f["rate_pct_per_day"] for f in funding),
  "aster_minus_gate_per_day": round([f for f in funding if f["venue"]=="Aster"][0]["rate_pct_per_day"] - [f for f in funding if f["venue"]=="Gate"][0]["rate_pct_per_day"],6),
  "aster_labelled_8h_by_stage1b_but_interval_is": ast_fi["fundingIntervalHours"]}

# Binance funding-rate history (settled prints, 4h interval)
fr = L("xv_binance_fundingRateHist_TAOUSDT.json")
out["binance_funding_history"] = [{"fundingTime": ts(r["fundingTime"]), "rate_pct": round(float(r["fundingRate"])*100,6), "markPrice": r["markPrice"]} for r in fr]

# ---- OI history ----
bnoi = L("xv_binance_oiHist_TAOUSDT.json")
out["binance_oiHist"] = {
 "rows": len(bnoi), "first": {"t": ts(bnoi[0]["timestamp"]), "oi_tao": bnoi[0]["sumOpenInterest"], "usd": round(float(bnoi[0]["sumOpenInterestValue"]),0)},
 "last":  {"t": ts(bnoi[-1]["timestamp"]), "oi_tao": bnoi[-1]["sumOpenInterest"], "usd": round(float(bnoi[-1]["sumOpenInterestValue"]),0)},
 "delta_tao": round(float(bnoi[-1]["sumOpenInterest"])-float(bnoi[0]["sumOpenInterest"]),2),
 "delta_pct": round((float(bnoi[-1]["sumOpenInterest"])/float(bnoi[0]["sumOpenInterest"])-1)*100,3),
 "series_4h": [{"t": ts(r["timestamp"]), "oi": float(r["sumOpenInterest"]), "usd": round(float(r["sumOpenInterestValue"]),0)} for r in bnoi if int(r["timestamp"]) % 14400000 == 0][-14:],
}
bb_oi = L("xv_bybit_oi_TAOUSDT.json")["result"]["list"]   # Bybit returns NEWEST FIRST
bb_oi_s = sorted(bb_oi, key=lambda r: int(r["timestamp"]))
out["bybit_oiHist"] = {"rows": len(bb_oi_s), "first": {"t": ts(bb_oi_s[0]["timestamp"]), "oi": bb_oi_s[0]["openInterest"]},
 "last": {"t": ts(bb_oi_s[-1]["timestamp"]), "oi": bb_oi_s[-1]["openInterest"]},
 "delta_tao": round(float(bb_oi_s[-1]["openInterest"])-float(bb_oi_s[0]["openInterest"]),2),
 "delta_pct": round((float(bb_oi_s[-1]["openInterest"])/float(bb_oi_s[0]["openInterest"])-1)*100,3),
 "series_4h": [{"t": ts(r["timestamp"]), "oi": float(r["openInterest"])} for r in bb_oi_s if int(r["timestamp"]) % 14400000 == 0][-14:]}
ok_oi = L("xv_okx_oi_TAO.json")["data"]   # [ts, oi_contracts, vol_contracts] newest first
ok_s = sorted(ok_oi, key=lambda r: int(r[0]))
out["okx_oiHist"] = {"rows": len(ok_s), "ctVal": "0.01 TAO", "first": {"t": ts(ok_s[0][0]), "oi_contracts": ok_s[0][1], "oi_tao": round(float(ok_s[0][1])*0.01,1)},
 "last": {"t": ts(ok_s[-1][0]), "oi_contracts": ok_s[-1][1], "oi_tao": round(float(ok_s[-1][1])*0.01,1)},
 "delta_pct": round((float(ok_s[-1][1])/float(ok_s[0][1])-1)*100,3),
 "series_4h": [{"t": ts(r[0]), "oi_tao": round(float(r[1])*0.01,1)} for r in ok_s][-12:]}
gs = L("xv_gate_stats_TAO.json")   # newest? check
gs_s = sorted(gs, key=lambda r: int(r["time"]))
out["gate_stats"] = {"rows": len(gs_s), "first_t": ts(gs_s[0]["time"]*1000), "last_t": ts(gs_s[-1]["time"]*1000),
 "first_oi_usd": gs_s[0]["open_interest_usd"], "last_oi_usd": gs_s[-1]["open_interest_usd"],
 "oi_usd_delta_pct": round((gs_s[-1]["open_interest_usd"]/gs_s[0]["open_interest_usd"]-1)*100,3),
 "series": [{"t": ts(r["time"]*1000), "oi_usd": round(r["open_interest_usd"],0), "mark": r["mark_price"],
             "lsr_taker": round(r["lsr_taker"],4), "lsr_account": round(r["lsr_account"],4),
             "top_lsr_size": round(r["top_lsr_size"],4) if r.get("top_lsr_size") else None,
             "long_users": r.get("long_users"), "short_users": r.get("short_users"),
             "long_taker_size": r.get("long_taker_size"), "short_taker_size": r.get("short_taker_size"),
             "long_liq_usd": r.get("long_liq_usd"), "short_liq_usd": r.get("short_liq_usd"),
             "last_funding_pct": round(float(r["last_funding_rate"])*100,6) if r.get("last_funding_rate") else None} for r in gs_s][::4]}
out["gate_liq_totals_usd"] = {"long_liq": sum(float(r.get("long_liq_usd") or 0) for r in gs_s),
                              "short_liq": sum(float(r.get("short_liq_usd") or 0) for r in gs_s),
                              "window": f"{ts(gs_s[0]['time']*1000)} -> {ts(gs_s[-1]['time']*1000)}"}

# Binance L/S ratios
def series(f, key, val):
    d = L(f)
    if not isinstance(d, list): return {"_raw": d}
    return {"rows": len(d), "first": {"t": ts(d[0]["timestamp"]), key: d[0][val]},
            "last": {"t": ts(d[-1]["timestamp"]), key: d[-1][val]},
            "series": [{"t": ts(r["timestamp"]), key: r[val]} for r in d][::6]}
out["binance_globalLongShortAccountRatio"] = series("xv_binance_lsAccount_TAOUSDT.json","ratio","longShortRatio")
out["binance_topLongShortPositionRatio"]   = series("xv_binance_topLsPos_TAOUSDT.json","ratio","longShortRatio")
out["binance_takerLongShortRatio"]         = series("xv_binance_takerLS_TAOUSDT.json","ratio","buySellRatio")

# OI per venue snapshot now
out["oi_snapshot_now"] = {
 "Aster_tao": L("openInterest_TAOUSDT.json")["openInterest"],
 "Aster_usd": round(float(L("openInterest_TAOUSDT.json")["openInterest"])*float(ast["markPrice"]),0),
 "Aster_stamp": ts(L("openInterest_TAOUSDT.json")["time"]),
 "Binance_tao": L("xv_binance_oi_TAOUSDT.json").get("openInterest"),
 "Bybit_tao": bb["openInterest"], "Bybit_usd": float(bb["openInterestValue"]),
 "OKX_tao": round(float(ok_s[-1][1])*0.01,1),
 "Gate_usd": gs_s[-1]["open_interest_usd"],
 "Bitget_tao": L("xv_bitget_oi_TAO.json")["data"]["openInterestList"][0]["size"],
}
ast_tk = L("ticker24hr_TAOUSDT.json")
out["aster_oi_over_qvol"] = round(out["oi_snapshot_now"]["Aster_usd"]/float(ast_tk["quoteVolume"]),3)
out["aster_qvol_24h_usd"] = float(ast_tk["quoteVolume"])
print(json.dumps(out, indent=1, default=str))
