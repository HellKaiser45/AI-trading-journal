#!/usr/bin/env python3
import json, os, re, datetime
D=os.path.dirname(os.path.abspath(__file__))
def txt(n):
    with open(os.path.join(D,n),encoding="utf-8",errors="replace") as f: return f.read()
def clean(h): return re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",h))

# ---- FED calendar: exact times ----
fed=clean(txt("fed_2026_december.html"))
print("=== FED statistical release schedule (raw window) ===")
i=fed.find("H.4.1 - Factors")
print(fed[i-40:i+520])
print("\n=== FED FOMC minutes / meetings ===")
for m in re.finditer(r"FOMC (Minutes|Meeting|Press).{0,120}", fed):
    print(" *", m.group(0)[:150])
print("\n=== FED Dec 28 / 29 / 30 context ===")
for m in re.finditer(r"(December\s+(?:28|29|30)[^.]{0,180})", fed):
    print(" *", m.group(0)[:200])
print("\n=== FED speeches around 28 ===")
for m in re.finditer(r"(Speeches|Panel Discussion|Vice Chair|Governor).{0,120}", fed):
    s=m.group(0)[:140]
    if any(x in s for x in ("28","29","30","11:00","Panel")): print(" *", s)

# ---- TREASURY auctions ----
ann=json.load(open(os.path.join(D,"treasury_announced.json")))
auc=json.load(open(os.path.join(D,"treasury_auctioned.json")))
print("\n=== TREASURY announced: count", len(ann), "auctioned:", len(auc))
def dates(rows):
    ds=sorted(set((r.get("auctionDate") or "")[:10] for r in rows if r.get("auctionDate")))
    return ds
ad=dates(ann); ud=dates(auc)
print("announced auctionDate range:", ad[:3], "...", ad[-6:])
print("auctioned  auctionDate range:", ud[:3], "...", ud[-8:])
print("announced Dec28-31:", [r for r in ann if (r.get("auctionDate") or "")[:10] in ("2026-12-28","2026-12-29","2026-12-30","2026-12-31")][:8])
# any security with auctionDate in window via different field
print("announced keys sample:", list(ann[0].keys())[:25] if ann else "none")
# recent note auctions (2yr/5yr/7yr) results
print("\n=== recent note/bond auctions (last 10 by date) ===")
notes=[r for r in auc if r.get("securityType") in ("Note","Bond","FRN") ]
notes=sorted(notes,key=lambda r:r.get("auctionDate",""),reverse=True)[:10]
for r in notes:
    print(" ", r.get("auctionDate"), r.get("securityType"), r.get("securityTerm"), "yield",r.get("highYield"),"bid/cover",r.get("bidToCover"),"offering",r.get("offeringAmt"))
# bills upcoming
print("\n=== announced bills (next 8) ===")
bills=[r for r in ann if r.get("securityType")=="Bill"]
bills=sorted(bills,key=lambda r:r.get("auctionDate",""))[:8]
for r in bills: print(" ", r.get("auctionDate"), r.get("securityTerm"), "ann",r.get("announcementDate"),"offering",r.get("offeringAmt"))

# ---- BLS December schedule ----
bls=clean(txt("bls_12_sched.html"))
print("\n=== BLS December schedule (look for 28/29/30) ===")
for m in re.finditer(r"(December\s+\d{1,2}|Dec\.?\s+\d{1,2}).{0,120}", bls):
    print(" *", m.group(0)[:140])
print("BLS 'no releases' / holiday mentions:")
for m in re.finditer(r"(holiday|no release|not scheduled|Christmas|New Year).{0,100}", bls, re.I):
    print(" *", m.group(0)[:120])

# ---- CENSUS advance indicators exact times ----
cen=txt("census_calendar.html")
print("\n=== CENSUS Dec 28 advance indicators (with time) ===")
for anchor in ("adv_intl_trade","adv_mwts","adv_mrts"):
    i=cen.find('"anchor":"%s"'%anchor)
    if i<0: i=cen.find(anchor)
    seg=cen[i-600:i+200]
    tm=re.findall(r'"(?:releaseTime|time|brTime|relTime)"\s*:\s*"([^"]+)"', seg)
    nr=re.findall(r'"nextRelDate"\s*:\s*"([^"]+)"', seg)
    nm=re.findall(r'"indicatorName"\s*:\s*"([^"]+)"', seg)
    print(f" {anchor}: nextRelDate={nr} time={tm} name={nm}")
# search for 8:30 / 13:30 / release time near advance
for m in re.finditer(r"(8:30|13:30|08:30|10:00|14:00).{0,60}", cen):
    s=m.group(0)[:80]
    if "advance" in s.lower() or "Advance" in s: print("  time?", s)
print("\n=== CENSUS any 'December 28' full rows ===")
for m in re.finditer(r"December 28th, 2026.{0,40}", cen):
    print(" *", m.group(0)[:60])