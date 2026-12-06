# Recap — WIN+15.70%_2026-12-03T0929Z_ASTERUSDT
**TL;DR** WIN +15.70% · Breakdown `STOP_MARKET` plus an interior TP banked the direction; the wick overshot the target by 4.02%, costing 3.39 points.

`ASTERUSDT 1h · SHORT STOP_MARKET 0.395 · TP 0.333 (+15.70%) / SL 0.418 (−5.82%) · RR 2.70 · 03T09:50Z→05T09:45Z · P(fill) 1.00 · P(TP|fill) 1.00`

## Plan / predicted
Sell the failure of the tested 0.40 floor in an HTF downtrend, entering only on confirmation via `STOP_MARKET` 0.3950. Prior down-leg 0.4830→0.4000 = 0.0830 projects to 0.3120; TP was the interior 75%, 0.3330; SL 0.4180 above the 0.4142 bounce high, a 3-ATR24 envelope.

## Why (chart input)
Price pressed a fragile floor rather than bouncing, the manual's fragile-floor condition: do not bid the floor, sell its failure. The trigger sat under the pivot so it could only fill if the floor gave way.

## What happened
Filled at 0.395 on the **first candle** of the window (03T09:50Z) — zero idle exposure. Window high **0.41750** left the SL **0.0005 (0.13%)** away; MAE **−5.70%** against a −5.82% stop, so the envelope held by one tick. Low **0.31960** printed 04T23:05Z, **+19.09%** from trigger; TP printed that same candle.

## Right / wrong
Right: direction, and `STOP_MARKET` — it filled instantly, the opposite of the far-passive-limit failure mode (`t_extreme < t_fill`). Right: interior scaling; a TP at the full 0.3120 would have expired at +7.92%. Wrong, marginally: 75% was timid; the wick reached 90.8% of the projection.

## Right trade
Counterfactual, same candles: TP 0.3200 (~90% of projection) banks **+18.99%** without touching 0.418. TP 0.3120 expires +7.92%. The chosen geometry captured 82.2% of the 19.09% excursion.

## Lesson
1. For momentum-confirmed floor-failure breakdowns, scale TP to 90–95% of the measured-move projection, not 75%: this cascade reached 90.8% of projection, so 75% cost 3.39 points of a 19.09% move.
2. Keep `STOP_MARKET` for floor failures: filling on the first candle is strictly better than a resting limit carrying adverse-selection risk.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`