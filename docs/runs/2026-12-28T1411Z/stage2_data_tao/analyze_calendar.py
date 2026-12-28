import re, json, datetime, html
BASE = "AI-trading-journal/docs/runs/2026-12-28T1411Z/stage2_data_tao"
def ts(sec): return datetime.datetime.fromtimestamp(int(sec), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

s = open(f"{BASE}/defillama_unlocks.html", encoding="utf-8", errors="ignore").read()
m = re.search(r'__NEXT_DATA__" type="application/json"[^>]*>(.*?)</script>', s, re.S)
d = json.loads(m.group(1))
pp = d["props"]["pageProps"]
out = {"generatedAtSec": pp.get("generatedAtSec"), "generatedAt_utc": ts(pp["generatedAtSec"]) if pp.get("generatedAtSec") else None,
       "pageClockSec": pp.get("pageClockSec"), "pageClock_utc": ts(pp["pageClockSec"]) if pp.get("pageClockSec") else None,
       "nextWeekUnlocksSentence": pp.get("nextWeekUnlocksSentence"),
       "upcomingUnlockStatistics": pp.get("upcomingUnlockStatistics")}
# find the Bittensor / TAO row
rows = pp.get("data") or []
out["data_rows"] = len(rows)
tao = [r for r in rows if isinstance(r, dict) and (str(r.get("name","")).lower()=="bittensor" or r.get("tSymbol")=="TAO" or "bittensor" in str(r.get("protocolSlug","")).lower())]
out["bittensor_row"] = tao
out["bittensor_row_interpreted"] = None
if tao:
    r = tao[0]
    out["bittensor_row_interpreted"] = {
      "name": r.get("name"), "symbol": r.get("tSymbol"),
      "unlockEvents": r.get("unlockEvents"), "unlocksPerDay": r.get("unlocksPerDay"),
      "next24h": r.get("next24h"), "upcomingEvent": r.get("upcomingEvent"), "lastEvent": r.get("lastEvent"),
      "totalLocked": r.get("totalLocked"), "maxSupply": r.get("maxSupply"),
      "circSupply": r.get("circSupply"), "circSupply30d": r.get("circSupply30d"),
      "circSupply_delta_30d": (r.get("circSupply",0)-r.get("circSupply30d",0)) if isinstance(r.get("circSupply"),(int,float)) else None,
      "implied_net_issuance_per_day_30d": round((r.get("circSupply",0)-r.get("circSupply30d",0))/30,2) if isinstance(r.get("circSupply"),(int,float)) else None,
      "supplyGeneratedAt_utc": ts(r["supplyGeneratedAtSec"]) if r.get("supplyGeneratedAtSec") else None,
      "continuousYearlyPctOfFloat": r.get("continuousYearlyPctOfFloat"),
      "verdict_no_unlock_in_window": (not r.get("upcomingEvent")) and (r.get("next24h",{}).get("total",1)==0) and (r.get("unlocksPerDay",1)==0)}
# biggest upcoming unlocks next 7 days - is TAO in it?
bu = pp.get("biggestUpcomingUnlocks") or []
out["biggestUpcomingUnlocks_names"] = [(x.get("name"), x.get("tSymbol"), x.get("unlockEvents") or x.get("total")) for x in bu][:20]
out["TAO_in_biggest_upcoming"] = any(str(x.get("tSymbol"))=="TAO" or str(x.get("name","")).lower()=="bittensor" for x in bu)

# taostats feature voting + subnetatlas + wutao text (governance / dated events in window)
def strip(p):
    try: x = open(f"{BASE}/{p}", encoding="utf-8", errors="ignore").read()
    except Exception as e: return f"ERR {e}"
    x = re.sub(r'(?is)<(script|style|noscript|svg|head)[^>]*>.*?</\1>', ' ', x)
    x = re.sub(r'(?s)<[^>]+>', ' ', x); x = html.unescape(x)
    x = re.sub(r'[ \t]+', ' ', x); x = re.sub(r'\n\s*\n+', '\n', x)
    return x
fv = strip("taostats_feature_voting.html")
out["taostats_feature_voting_chars"] = len(fv)
lines = [l.strip() for l in fv.split('\n') if re.search(r'vote|voting|proposal|BIP|ends|deadline|Dec|day', l, re.I) and 10 < len(l.strip()) < 400]
seen=set(); ded=[]
for l in lines:
    k=l[:50]
    if k in seen: continue
    seen.add(k); ded.append(l)
out["taostats_feature_voting_lines"] = ded[:40]
sa = strip("subnetatlas_today.html")
out["subnetatlas_chars"] = len(sa)
out["subnetatlas_head"] = sa[:1500]
wu = strip("wutao_insights.html")
out["wutao_chars"] = len(wu); out["wutao_head"] = wu[:800]
print(json.dumps(out, indent=1, default=str))
