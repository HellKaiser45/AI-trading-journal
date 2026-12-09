# Recap — EXPIRED_2026-12-07T1158Z_QQQUSD1
**TL;DR** EXPIRED · The 663.5 coil-ceiling trigger was 1.7% over spot and the coil broke down instead: 642.2 low, 652.13 high, never fired. $0.

`QQQUSD1 1h · LONG STOP_MARKET 663.5 · TP 672.5 (+1.36%) / SL 654.5 (−1.36%) · RR 1.00 · 07T12:40Z→08T21:00Z · P(fill) 0.00 realised · P(TP|fill) n/a`

## Plan / predicted
Buy the break of the 662.8 24h-high coil ceiling at the NY open, targeting the 672.5 interior of the 646.1–676.1 5d range, stop back inside the coil at 654.5.

## Why (chart input)
Tightest coil on the board (4.6% 5d range, ATR 0.5%), Pos 0.23, dVWAP72 −0.3%, funding 0, OI 870 — thin and directionless, so the trigger was meant to let momentum pick the side.

## What happened
From `outcome_candles.csv` (388 × 5m): the NY session sold off to **642.2** at 07T18:00Z — through the coil floor 646.1 — then recovered to **652.13** by 08T14:50Z. Window close 651.24. High never came within 1.7% of the 663.5 trigger.

## Right / wrong
Right: no passive fill, $0 risk realised. Wrong: only the upside leg was placed on a two-sided coil whose HTF leaned down; the breakdown side (the one that actually fired) had no ticket. A straddle was the geometry-matched structure and was not chosen.

## Right trade
Counterfactual, same candles: a SHORT STOP_MARKET at 645.8 (below the 646.1 floor) fills 07T17:xx and pays ~0.55% to 642.2 — small; the honest read is that this pre-FOMC coil paid neither side meaningfully inside 30h.

## Lesson
1. On a genuine 50/50 compressed coil, place both stop legs (Setup D) or neither: the single long leg watched the floor break with no position.
2. A 1.36% TP against a 1.36% SL (RR 1.0) needs >50% hit-rate edge to exist; pre-FOMC index chop supplies none.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
