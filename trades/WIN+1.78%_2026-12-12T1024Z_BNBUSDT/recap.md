# Recap — WIN+1.78%_2026-12-12T1024Z_BNBUSDT
**TL;DR** WIN +1.78% · A passive long limit at a demand shelf filled on placement candle and banked TP within 18h20m in a risk-off tape.

`BNBUSDT 1h · LONG LIMIT 450.0 · TP 458.0 (+1.78%) / SL 434.0 (−3.56%) · RR 0.45 · 12T10:40Z→14T10:40Z · P(fill) 1.00 · P(TP|fill) 1.00`

## Plan / predicted
Buy the 450.0 demand shelf with a resting limit, target the 458.0 interior magnet, stop 434.0 below the shelf, expecting a mean-reversion bounce off tested support.

## Why (chart input)
BNB was compressing on a repeatedly tested 449-451 floor; the limit waited for price to come back to the inflection rather than chasing mid-air.

## What happened
From `outcome_candles.csv` (576 × 5m): filled at 450.0 on the placement candle 12T10:40Z (price was already at the shelf). Low of the window stayed above 445.5; TP 458.0 printed 13T05:00Z, 18h20m after fill. SL 434.0 never threatened — MAE stayed shallow.

## Right / wrong
Right: the shelf was genuine support, not a fragile floor — no falling-knife risk materialised and the tight interior TP banked cleanly. Wrong (geometry): RR 0.45 was below 1.0 from the start; the trade only worked because the shelf held, exactly the state where a near-market entry would have paid more per unit of risk.

## Right trade
Counterfactual from the same candles: a near-market long at ~449.9 on the fill candle would have reached the same 458.0 TP for +1.80% with ~3.4% less risk carried — the passive limit cost nothing here only because the level printed immediately.

## Lesson
1. A resting limit AT the inflection is fine when spot is already touching it (fill on placement candle); the adverse-selection tax only bites when the limit sits far from spot.
2. RR < 1.0 tickets can still WIN at a strong shelf, but they should be sized as shelf-fades, not trend trades — the 0.45 ratio needs the level to hold, and it held.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`