# Recap — EXPIRED+0.94%_2026-11-27T1358Z_BZUSDT
**TL;DR** EXPIRED +0.94% · The breakdown short was right in direction but the 87.32 target demanded −4.36% in a 48h window that only ever printed −1.42%.

`BZUSDT 1h · SHORT STOP_MARKET 91.30 · TP 87.32 (+4.36%) / SL 93.75 (−2.68%) · RR 1.62 · 2026-11-27T13:58Z→2026-11-29T14:00Z`

## Plan / predicted
Trigger short below the crude floor at 91.30 as Brent broke down, targeting 87.32 with the stop at 93.75 above the overshoot block.

## Why (chart input)
BZ was consolidating directly on a multi-session floor while the HTF structure was rolling over; the floor was the fragile boundary, so the breakdown trigger was the honest entry.

## What happened
Filled 2026-11-27T14:30Z at 91.30, 32m after placement. MAE was only −0.01% (91.31) — the entry was, effectively, the window high. MFE was just 90.00 (−1.42%), and price then spent the rest of the window inside a 90.00–91.31 band. Neither 87.32 nor 93.75 printed. Expiry close 90.44 → **+0.94%**.

## Right / wrong
Right: the trigger architecture, the fill placement at the exact top of the window range, and the −0.01% MAE. Wrong: the target geometry — 87.32 required −4.36% from a floor break in an asset whose volatility compresses hard over a weekend, exactly the `EXPIRED+4.01% UNIUSDT` failure mode.

## Right trade
Counterfactual, same candles: the same SHORT STOP_MARKET with an interior TP near the 90.00 measured wave low (~+1.4%) banks a WIN in hours. The direction paid 1.42 points; the ticket captured 0.94 of them.

## Lesson
1. Size a crude/perp TP from the measured forward distribution, not from the structural distance left on the chart: MFE was 1.42% against a 4.36% target.
2. A −0.01% MAE does not rescue a geometry error — record this as a geometry miss, not a direction win.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`