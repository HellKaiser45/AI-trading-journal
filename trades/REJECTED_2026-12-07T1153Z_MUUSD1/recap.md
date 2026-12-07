# Recap — REJECTED_2026-12-07T1153Z_MUUSD1
**TL;DR** REJECTED · The MU short was structurally right but a third correlated short on a book that already carries SKHYNIX and SOL shorts.

`MUUSD1 1h · MUUSD1 · SHORT STOP_MARKET below the 691.8 5d floor · never placed · evaluated 2026-12-07T12:00Z`

## Plan / predicted
MU printed a fresh 5d low at 691.8 (Pos 0.01, -6.1% 24h, -3.6% under VWAP72 719.6) with SOXL at Pos 0.00 and NVDA at Pos 0.04: semiconductors were one-way down and a short was the aligned side. The MU/LIT pair scored 0.38 at the first conclave against QQQ 0.44, and the correlation audit refused a third same-direction ticket on the semiconductor complex.

## What happened
Nothing was placed. MU slid 705 -> 693 through 12-07 and printed 691.8 as a new low at 12:15Z.

## Right / wrong
Right: direction, and refusing to stack. Wrong: the book was already short semis via SKHYNIX, so the marginal ticket added risk without adding information.

## Right trade
Counterfactual from the same candles: a SHORT STOP under 691.8 filled on the 12:15Z breakdown and was never stopped; the journal's capital was better spent on the uncorrelated QQQ/CL pair.

## Lesson
1. 1. Directional alignment is not sufficient: count the correlation group first, and at two same-direction tickets the next aligned idea is a NO_TRADE regardless of score.
2. 2. Pos <= 0.05 with a fresh 5d low is a breakdown-short shape only when it is the first ticket on that complex.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`
