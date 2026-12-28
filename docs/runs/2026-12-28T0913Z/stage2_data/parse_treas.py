#!/usr/bin/env python3
import json, os, re
D=os.path.dirname(os.path.abspath(__file__))
ann=json.load(open(os.path.join(D,"treasury_announced.json")))
auc=json.load(open(os.path.join(D,"treasury_auctioned.json")))
# find date-ish keys
keys=list(ann[0].keys())
datekeys=[k for k in keys if "date" in k.lower() or "auction" in k.lower()]
print("DATE/AUCTION KEYS:", datekeys)
# show a sample record's date fields
r=ann[0]
print("sample announced:", {k:r.get(k) for k in datekeys})
# Determine the auction date field
for cand in ("auctionDate","originalAuctionDate","originalIssueDate","issueDate","datedDate","securityTerm"):
    vals=[x.get(cand) for x in ann[:5]]
    print(cand, "->", vals)
# Use whatever holds the auction date; scan for Dec 28-31
def getdate(x):
    for k in ("auctionDate","originalAuctionDate"):
        if x.get(k): return x[k][:10]
    return None
print("\nANNOUNCED with auction Dec28-31:")
hit=[x for x in ann if getdate(x) in ("2026-12-28","2026-12-29","2026-12-30","2026-12-31")]
for x in hit[:15]:
    print(" ", getdate(x), x.get("securityType"), x.get("securityTerm"), "ann",(x.get("announcementDate") or "")[:10], "offering",x.get("offeringAmount") or x.get("offeringAmt"))
print("count announced Dec28-31:", len(hit))
print("\nANNOUNCED next 12 by auction date:")
sd=sorted([x for x in ann if getdate(x)],key=getdate)
for x in sd[:12]:
    print(" ", getdate(x), x.get("securityType"), x.get("securityTerm"), "ann",(x.get("announcementDate") or "")[:10])
print("\nAUCTIONED last 12 by auction date (results):")
ud=sorted([x for x in auc if getdate(x)],key=getdate,reverse=True)
for x in ud[:12]:
    print(" ", getdate(x), x.get("securityType"), x.get("securityTerm"), "highYield",x.get("highYield") or x.get("highDiscountRate"),"bid/cover",x.get("bidToCoverRatio"))

# CENSUS raw time fields
cen=open(os.path.join(D,"census_calendar.html"),encoding="utf-8",errors="replace").read()
print("\n=== CENSUS adv_intl_trade raw segment ===")
i=cen.find('adv_intl_trade')
print(cen[i-700:i+120].replace("\\",""))