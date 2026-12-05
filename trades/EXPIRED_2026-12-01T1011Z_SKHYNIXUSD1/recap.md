# Recap — EXPIRED_2026-12-01T1011Z_SKHYNIXUSD1
**TL;DR** EXPIRED · The 930.00 breakdown trigger never filled — the window low stopped 1.71% short of it — and the stock perp then rallied to 1031, so the unfilled order cost $0 against a +9% bounce.

`SKHYNIXUSD1 1h · SHORT STOP_MARKET 930.00 · TP 881.00 (−5.27%) / SL 964.00 (+3.66%) · RR 1.44 · placed 2026-12-01T10:35Z, expired 2026-12-03T10:15Z`

## Plan / predicted
Trigger short only on a confirmed breakdown below the 930.00 floor of a freshly broken semiconductor perp, targeting 881.00 with the stop above the 964.00 rejection block.

## Why (chart input)
SKHYNIX had printed a blow-off high near 1000 and rolled over; the floor at 930 was the level whose loss would confirm the HTF downtrend had resumed, so the entry was a breakdown trigger rather than a passive bid at the floor.

## What happened
Never filled. The window low was 945.90 on 2026-12-01T15:15Z, 1.71% above the 930.00 trigger, and the window high was 1031.00. Price spent the full 48h oscillating above the trigger and closed the window without reaching it.

## Right / wrong
Right: using a `STOP_MARKET` instead of a passive or market short. The order cost nothing while the underlying bounced hard off the floor — a market short at placement would have been run over by a +9% move.

Wrong: the trigger was placed too far below the floor relative to the instrument's measured volatility. A perp that ranges 945–1031 in 48h needed a trigger either just under a nearer pivot or no order at all.

## Right trade
The counterfactual that would have paid: long the defended 945.90 floor toward 1000. That is a labelled counterfactual off these candles, not a trade result, and it was not available to this book under an HTF-downtrend compass.

## Lesson
1. A `STOP_MARKET` that never fills is a successful non-event, not a miss: 0 of 1 windows reached the trigger while the adverse-side excursion was +9%.
2. Size the trigger distance from measured range, not from the visual floor: a 48h range of 85 points (945.90–1031.00) made a 1.71% gap unreachable, so the trigger should have been within ~1 ATR of the pivot.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`