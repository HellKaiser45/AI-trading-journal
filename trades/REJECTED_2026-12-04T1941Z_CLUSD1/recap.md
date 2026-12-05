# Recap — REJECTED_2026-12-04T1941Z_CLUSD1
**TL;DR** REJECTED · A mechanical RR 1.76 flag died on three independent tests; the leg was never a trade, and the crude/chip pairing logic was the only sound part.

`CLUSD1 1h · LONG STOP_MARKET 86.60 · TP 87.27 / SL 81.60 · RR 0.13 · never placed · evaluated 2026-12-04T19:41Z`

## Plan / predicted
Nothing was placed. The idea under test was a second, uncorrelated long leg on WTI crude to offset the NVDAUSD1 short: trigger a breakout above 84.35 into the 86.60 shelf, target 87.27, stop under today's 81.76 low.

## Why (chart input)
The scan ranked CLUSD1 with RR 1.76 because the outer extreme at 88.81 (11-28) sat 6.6% above the breakout pivot while the structural stop was only 1.28% below spot. Crude was also flat-to-up on the higher timeframe (+1.8% on the visible window per the scan) and genuinely uncorrelated with a semiconductor-equity short.

## What happened
Nothing — this folder is a documented non-trade. Spot 83.22 at evaluation, inside the 82.66-83.90 volume point-of-control block rather than at a shelf edge, with a fresh 5-day low at 81.76 printed the same day.

## Right / wrong
Right: the correlation reasoning. Crude versus a chip perp is one of the few genuinely uncorrelated pairings available on this venue.

Wrong, on three independent axes. (1) Cohort: HTF -1.7%, LTF -4.8% at Pos 0.22 is a textbook falling-knife long, the cohort that has run 2 positive to 10 negative for -18.79% across 12 filled orders. (2) Envelope: the only honest stop, 81.60, is 1.83x ATR14(1h) but 0.99x ATR14(1d) — a single day's noise can take it. (3) Reward: quoted as a momentum-confirmed entry, the 86.60 trigger left only 0.67 points to an interior 87.27 target, RR 0.13; quoted as a near-market entry at 83.22 the RR 2.30 exists only because the stop was mis-sized, which is the artificial mid-air stop the manual forbids.

## Right trade
There was no clean crude trade in this geometry. The counterfactual worth recording is that the 81.76 low was defended and price closed +1.8% off it, so a long from 81.90 with a 79.90 stop would have been the shape that worked — but that requires the 48h OI and volume-climax confirmation Aster cannot provide (no openInterestHist endpoint), so it is not a setup this journal can validate.

## Lesson
1. A mechanical RR screen is a candidate generator, not a decision: CLUSD1 scored 1.76 and every one of the three coherence tests killed it. Treat any single-number ranking as an input to the cohort and envelope filters, never as a conclusion.
2. Two-sided headline risk (Hormuz drone strike and Iranian de-escalation diplomacy in the same 24h) sets a floor on how wide a crude stop must be. A 1.27% stop cannot be correct on an instrument whose daily ATR is 3.50%.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`