# Recap — REJECTED_2026-12-07T1153Z_NVDAUSD1
**TL;DR** REJECTED · Second duplicate of the working NVDA ticket in the same run.

`NVDAUSD1 1h · NVDAUSD1 · LONG STOP_MARKET 145.80 (unchanged, live elsewhere) · never placed · evaluated 2026-12-07T12:00Z`

## Plan / predicted
Identical to the 11:29Z duplicate: the working ticket is PENDING_2026-12-06T2007Z_NVDAUSD1 (trigger 145.80, SL 138.90, TP 153.60). At 12:00Z NVDA printed 131.9, 10.5% below the trigger, Pos 0.04 of the 5d range.

## What happened
Nothing was placed. NVDA ground 138 -> 132 during the session and the 145.80 trigger was never in range.

## Right / wrong
Right: no second ticket. Wrong: the duplicate folder existed at all.

## Right trade
No counterfactual: a long at Pos 0.04 under a falling 72h VWAP is not a shape this journal bids.

## Lesson
1. 1. One instrument, one folder, one live ticket.
2. 2. A STOP trigger more than one ATR (1.1%) beyond spot is a stale ticket: re-price it or cancel it, do not add a second one.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`
