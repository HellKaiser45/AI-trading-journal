# Recap — EXPIRED_2026-12-07T1153Z_CLUSD1
**TL;DR** EXPIRED · Floor-coil LONG breakout trigger sat 1.62% above the window high and never filled ($0); the coil broke down, not up — confirmation cost nothing, the read was wrong.

`CLUSD1 1h · LONG STOP_MARKET 85.00 · TP 87.50 (+2.94%) / SL 82.40 (−3.06%) · RR 0.96 · 2026-12-07T12:40Z→2026-12-08T21:00Z · P(fill) n/e · P(TP|fill) n/e`

## Plan / predicted
LONG STOP 85.0 above the 84.83 24h high, filling only on confirmed NY-open breakout momentum; TP 87.5 interior of the 81.76–88.16 range, SL 82.4 below the floor wick envelope; $0 if the coil holds.

## Why (chart input)
HTF range-down (5d −5.3%), LTF flat compression at Pos 0.22 near the 5d floor, funding −0.028% (shorts pay longs); energy leg uncorrelated with the crypto book.

## What happened
Never triggered: window high 83.62 (Dec 7 13:35Z), 1.62% below the 85.0 trigger. Instead price broke the 81.76 floor to 80.72 (Dec 8 01:05Z, −1.27% through the floor) and closed the window at 81.94. No fill, no loss.

## Right / wrong
The STOP_MARKET architecture did its job — a passive LONG LIMIT at the floor would have caught the breakdown. The directional read (up-break) was wrong: the fragile floor gave way down, the journal's breakdown-flip state.

## Right trade
Labelled counterfactual: SHORT STOP below the 81.76 floor would have filled Dec 8 ~00Z and paid ~1.2% into 80.72; the fragile-floor flip, not the ceiling breakout, was the paid side of this coil.

## Lesson
1. In an HTF downtrend with spot in the bottom quartile, prefer the fragile-floor SHORT flip over a ceiling-breakout LONG: here the up-trigger missed by 1.62% while the floor broke 1.27%.
2. Unfilled confirmation triggers cost $0 — the loss was opportunity, not capital (n=1, sceptical).
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
