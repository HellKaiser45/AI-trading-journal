# Recap — REJECTED_2026-12-07T1129Z_CLUSD1
**TL;DR** REJECTED · A placeholder probe folder never carried a thesis; the live crude ticket sits in PENDING_2026-12-07T1153Z_CLUSD1.

`CLUSD1 1h · CLUSD1 · SHORT STOP_MARKET 82.00 (breakdown of the 82.87 24h floor) · never placed · evaluated 2026-12-07T12:00Z`

## Plan / predicted
This folder was created at 11:29Z by an early NY-open probe and carried no research, no JEV decision and no forecast rows beyond a bare 78.40 expiry print. The 12:00Z conclave later judged crude a floor-coil (Pos 0.22, funding paying longs) and selected a LONG STOP_MARKET 85.00 breakout instead, finalised in the 11:53Z folder.

## What happened
Nothing was placed. Crude drifted 84.4 -> 83.3 across the London morning, holding above the 82.87 floor and below the 84.83 ceiling; the coil never resolved before the conclave.

## Right / wrong
Right: closing the duplicate rather than guessing a side for it. Wrong: opening it at all — the probe should have written into the one folder per instrument.

## Right trade
No counterfactual: the 82.87-84.83 coil had no clean edge, and the working 85.00 breakout trigger is the shape these candles would have paid if they broke upward.

## Lesson
1. 1. One instrument, one folder: an unfinalised placeholder must be rejected in the run that supersedes it, never left as IDEA.
2. 2. A floor-coil at Pos 0.22 with negative funding is a breakout candidate (LONG STOP above the ceiling), not a passive floor bid.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`
