# Recap — REJECTED_2026-12-06T2007Z_XAUUSD1
**TL;DR** REJECTED (cancelled before fill) · a breakout trigger must sit outside the prior session's overshoot block, or the only print above it lands before the order goes live.

`XAUUSD1 1h · LONG STOP_MARKET 3816.50 · TP 3893.00 (+2.00%) / SL 3762.00 (−1.43%) · RR 1.40 · placed 2026-12-07T02:00Z → cancelled 2026-12-07T12:00Z · P(fill) — · P(TP|fill) —`

## Plan / predicted
Setup B breakout: trigger 2.43 above the 3814.07 five-day high so the Sydney/Tokyo
risk-off bid had to confirm before the order existed. Stop below the 3794.37 prior
24h low and the 48h/72h VWAPs; target the interior 0.72x of the 3816.50→3899.73 leg.

## Why (chart input)
240h range 3562.64–3899.73, Pos 0.73, HTF +6.9% with a defended 3638.32 higher
low and a compressed LTF coil under 3814.07. Funding 0, ATR 0.11%.

## What happened
Per the Aster 5m tape, the session high 3830.94 printed at ~01:00Z on Dec 7, one
hour **before** the 02:00Z placement. Price crossed 3816.50 while no order was
live, then reversed to 3759.34 and sat at ~3778 at cancellation. The 5m replay
from 02:00Z shows no touch of 3816.50, so the folder was never filled.

## Right / wrong
The directional read was right (gold did break 3816.50) but the sequencing was
wrong: the trigger was inside the Asia-session overshoot block and the move
happened before placement. A stop order cannot capture a level that is crossed
before it exists.

## Right trade
Counterfactual from the same candles: a trigger at 3836.00 (outside the whole
3826–3831 overshoot block) would still be pending and unfilled at 12:00Z, which
is the correct state for a breakout ticket.

## Lesson
1. Place a breakout `STOP_MARKET` no later than the prior session close, or move
   the trigger outside the full prior-session overshoot block (here ≥ 3831,
   ideally 0.25 ATR above it).
2. Re-check the 5m tape for pre-placement touches before finalising any pending
   trigger; a level crossed before `place_at` is not a signal.

Evidence: `decision_tree.dot` `research_log.txt` `graphpoints.csv` `chart_prediction.svg`
