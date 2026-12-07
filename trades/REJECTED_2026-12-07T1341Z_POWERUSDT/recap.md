# Recap — REJECTED_2026-12-07T1341Z_POWERUSDT
**TL;DR** REJECTED · A 46-hour-old listing whose hourly ATR (14.7%) is wider than its whole distribution box has no paying ticket; every trigger-to-stop distance exceeds the reward to an interior target.

`POWERUSDT 1h · no order · candidates SHORT STOP 0.1518 / LONG STOP 0.1870 / SHORT LIMIT 0.1845, all RR < 1 or far-passive · evaluated 2026-12-07T13:41Z→13:52Z · no placement`

## Plan / predicted
No trade. The chart was a post-parabolic distribution: a 0.0955 → 0.21719 launch in ten hours (high Dec 7 01:00Z), then four rejections of a 0.1830–0.1858 ceiling over rising lows 0.1523 → 0.1618, with one flush wick to 0.13608 bought back inside the same bar. Spot 0.1737 sat 3.7% above the 24h VWAP (0.1674) and 5.2% below the ceiling, `Pos 0.76`. The forecast was a coil between 0.1523 and 0.1860, not a resolution.

## Why (chart input)
ATR14(1h) 0.0255 = 14.7% of spot: one hourly ATR spans the entire 0.152–0.186 box, so no stop could sit outside the overshoot envelope. `jev_decide` gave `no_trade` 0.94; both STOP tickets were CONTRADICTED on interior-TP RR ≥ 1 (short 0.79, long 0.63) and the SHORT LIMIT on stop-distance and order type.

## What happened
No order, so no `outcome_candles.csv`. Live re-read to 13:00Z: price 0.1618–0.1830, still inside the box; neither the 0.1523 floor break nor the 0.1860 reclaim printed during evaluation.

## Right / wrong
Right: refusing both boundary triggers rather than tightening the stop into a 14.7%-ATR noise band to manufacture R:R. The SHORT LIMIT at the ceiling (RR 1.37) was the tempting shape and would have been a far passive order under a four-touch ceiling while the LTF printed higher lows.

## Right trade
Counterfactual, no order placed: stand aside and re-arm a `SHORT STOP_MARKET` only on a 15m close below 0.1523, or a `LONG STOP_MARKET` on a 15m close above 0.1860 with volume — and only once the hourly ATR compresses below roughly 8%.

## Lesson
1. On a listing younger than ~3 days, compare ATR to the structural box first: if one hourly ATR spans the box, no envelope stop exists and the answer is NO_TRADE regardless of how clean the ceiling looks.
2. Binance-futures coin OI +163% over 48h while price sits 20% under its high means positions are still building into the box — squeeze fuel, not a directional signal; it argues for a breakout trigger, never a mid-box limit.

Evidence: `decision_tree.dot` `research_log.txt` `graphpoints.csv` `chart.svg`
