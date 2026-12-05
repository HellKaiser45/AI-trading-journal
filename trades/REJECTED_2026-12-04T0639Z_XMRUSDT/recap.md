# Recap — REJECTED_2026-12-04T0639Z_XMRUSDT
**TL;DR** REJECTED · A stub IDEA with no research of its own was closed as a duplicate; the real XMR ticket was already live and had already reached its target.

`XMRUSDT 1h · no ticket · never placed · opened 2026-12-04T06:39Z, rejected 2026-12-04T20:50Z`

## Plan / predicted
Nothing. The folder was created from the template at 06:39Z, three minutes before the real ticket, and never received a thesis — `research_log.txt` remained the unfilled template for fourteen hours.

## Why (chart input)
There was no independent chart read. The only XMR analysis this run was written into the sibling folder, which carries the full geometry: the post-flush higher-low structure, the 343.46 pivot, the 364.25 bounce high, and the two prior impulse legs (446.54→375.34 and 416.31→328.26) used to interior-scale the target.

## What happened
The sibling ticket `PENDING_2026-12-04T0607Z_XMRUSDT` was the live one: SHORT `STOP_MARKET` 342.40, TP 312.00, SL 366.50, 48h window. Its trigger fired on 2026-12-04T08:10Z (1m low 342.00) and its TP 312.00 printed at 2026-12-04T18:25Z (1m low 311.16) — so inside the same session that this duplicate folder was rejected, the real trade had already run the full 8.88% to target.

## Right / wrong
Right: closing the duplicate instead of leaving it dangling. `stats.py --check` fails a repo that still holds an IDEA folder, and this one had no content to promote.

Wrong: it existed at all. Two XMR folders opened 32 minutes apart from the same analysis is a bookkeeping error, and rejecting the stub does not undo the redundancy that produced it.

Wrong, and worth recording: the folder was rejected while still holding only the template `chart.svg` stub, so it now sits in the repo without a `chart_prediction.svg`. The correct order is to build the chart artifacts on the IDEA folder first and finalize second; a terminal folder is frozen to `review.md` and `recap.md`, so the gap can no longer be repaired without breaking the freeze. This is a process defect, not a market judgement.

## Right trade
The right trade was the sibling ticket, and it is already recorded: SHORT 342.40 → TP 312.00, trigger fired, target printed 10h15m later. No counterfactual is needed here.

## Lesson
1. Never open a second folder for a symbol that already has an active ticket: the duplicate either gets rejected (churn, as here) or, worse, gets finalized and doubles correlated exposure on an identical thesis.
2. Build `chart.svg` and `chart_prediction.svg` on the IDEA folder before calling `finalize.py`. Rejection freezes the folder, so any artifact missing at that moment is missing permanently — verified here on a folder rejected from a bare template.
Evidence: `research_log.txt` `graphpoints.csv` sibling folder `PENDING_2026-12-04T0607Z_XMRUSDT`