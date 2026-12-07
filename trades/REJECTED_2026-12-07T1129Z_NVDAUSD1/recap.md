# Recap — REJECTED_2026-12-07T1129Z_NVDAUSD1
**TL;DR** REJECTED · Duplicate probe folder; NVDA is already live as PENDING_2026-12-06T2007Z (LONG STOP 145.8) and no second ticket was due.

`NVDAUSD1 1h · NVDAUSD1 · LONG STOP_MARKET 145.80 (working ticket, unchanged) · never placed · evaluated 2026-12-07T12:00Z`

## Plan / predicted
This 11:29Z placeholder carried only a template research log and an empty graphpoints file; the working NVDA ticket was finalised on 12-06 at 20:07Z with trigger 145.80, SL 138.90, TP 153.60. NVDA later fell to 131.9 (Pos 0.04 of its 5d range, -8.7% 72h), which makes the 145.80 trigger unreachable inside the expiry and argues against adding a fresh ticket rather than for one.

## What happened
Nothing was placed from this folder. NVDA fell 138 -> 132 across 12-07 01:00Z-12:00Z, never approaching 145.80.

## Right / wrong
Right: not stacking a second semiconductor long into a one-way decline. Wrong: leaving an empty IDEA behind an earlier probe.

## Right trade
No counterfactual on NVDA: a long at Pos 0.04 under a falling 72h VWAP is the falling-knife cohort this journal does not bid.

## Lesson
1. 1. Never open a second folder for an instrument that already has a live PENDING ticket.
2. 2. An unreachable STOP trigger is not a position: if price has moved >1 ATR away from the trigger, re-evaluate rather than let it expire silently.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`
