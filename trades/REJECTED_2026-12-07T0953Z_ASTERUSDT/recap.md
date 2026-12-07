# Recap — REJECTED_2026-12-07T0953Z_ASTERUSDT
**TL;DR** REJECTED · A stalled bounce under a lower high has no paying ticket; the ASTER edge only exists on a floor break or a ceiling reclaim, not in the coil between.

`ASTERUSDT 1h · no order · candidates SHORT LIMIT 0.3845 / SHORT STOP 0.3800 / LONG STOP 0.4060, all EV < 0 · evaluated 2026-12-07T09:53Z→10:56Z · no placement`

## Plan / predicted
No trade. The chart was a post-flush recovery (+8.8% off the 0.3211 wick) that stalled under a lower high at 0.4010, below the 0.4018–0.4055 ceiling and the 12h/24h VWAP (0.3916/0.3926), with the 24h floor at 0.3829 held for 20h. The forecast was a coil, not a breakdown.

## Why (chart input)
HTF down staircase (0.485 → 0.407 → 0.355), LTF bounce rolling over from 0.397 to 0.385, `Pos 0.33`. The empirical study of this exact state (8 episodes since Sep 2025) returned negative EV for every ticket shape; `jev_decide` gave `no_trade` 0.94.

## What happened
No order, so no `outcome_candles.csv`. Live re-read to 10:45Z: price 0.3837–0.3865, still inside the 0.3829–0.4018 coil. Neither the 0.3829 break nor the 0.4055 reclaim printed during evaluation.

## Right / wrong
Right: refusing both directions. A near-market short would have entered 0.6% above the floor with a 5.5% average loss shape; a breakout long would have needed a 4.5% squeeze through a ceiling that rejected twice. The journal's two ASTER wins were floor-failure `STOP_MARKET` shorts; this was not a floor press.

## Right trade
Counterfactual, no order placed: stand aside and re-arm a `SHORT STOP_MARKET` only on a 15m close below 0.3829.

## Lesson
1. A bounce that stalls under a lower high below the 24h VWAP is a no-edge state: on 8 Aster episodes every ticket shape was negative (best −0.01%, worst −2.41% per fill).
2. Coin-denominated OI falling 6.8% over 72h while price recovers means no squeeze fuel on either side; skip the chart rather than force a ticket.

Evidence: `decision_tree.dot` `research_log.txt`
