# Recap — WIN+7.71%_2026-12-19T1435Z_ENAUSDT
**TL;DR** WIN+7.71% · A stop order at a 14h box ceiling bought the breakout as it printed and reached TP in 6h; the middle-clamp funding read was the correct tell.

`ENAUSDT 1h · LONG STOP_MARKET 0.1258 · TP 0.1355 (+7.71%) / SL 0.1212 (−3.66%) · RR 1.67 · 14:47Z→21:43Z 6.9h · JEV select 0.51 of 4 · P(TP 0.1355|fill) —`

## Plan / predicted
Stop-market long at 0.1258, one tick over the 0.12571 box ceiling, so the order fills only if the breakout continues. Target 0.1355 = measured move 0.11268 + 0.0230 from the 18 Dec higher low; invalidation the box floor 0.1212. Forecast: 0.12571 gives way, 0.1355 by 20 Dec 22:00Z.

## Why (chart input)
Five-week decline 0.22594→0.07755 that built a two-week base and reclaimed the November top 0.11283; LTF higher lows 0.09465→0.11268, 14h box 0.1212–0.12571 with closes pinned to the ceiling, Pos7 0.96 of a 24.9% span, volume shelves 10–25% below spot, funding at the mid clamp (+0.0050%/8h, not the +0.0100% cap).

## What happened
Placement 14:47Z at spot 0.12449. The 15:00Z candle (high 0.12847) triggered the stop; the model filled at the stop price 0.1258, 0.53h after placement, with no gap. The venue fill is not known beyond the user's report (+7.75 USDT per 798 ENA at 0.1356 = the TP). After the fill no candle printed below 0.12419 (−1.28% from entry) — the SL 0.1212 was never closer than 3.6%. TP 0.1355 printed in the 21:00Z candle (high 0.13579), 6h after the fill; MFE +7.88%.

## Right / wrong
Right: the trigger (the box ceiling gave way in the next hour), the direction, the target (TP printed and the window topped 0.13579, 0.21% past it), and the reading that mid-clamp funding meant the long crowd was not yet crowded. Wrong: nothing material — the forecast date (20 Dec 22:00Z) was 25h later than the print; the 0.1212 stop never faced a test, so the −3.66% risk was never priced by the candles.

## Right trade
Hypothetical: MARKET long at the 14:47Z spot 0.12449 into 0.1355 pays +8.8% against the ticket's +7.71%; waiting for the ceiling to print cost the 1.0% between spot and 0.1258 and bought certainty. 0.12419 low to 0.13579 high pays +9.3%.

## Lesson
1. A stop order one tick above a multi-hour box ceiling filled inside 0.53h and printed TP 6h later: falsifiable — on STOP_MARKET tickets triggered within 1h of placement, how often does TP print inside 24h and how far past TP does the window run?
2. Mid-clamp funding (+0.0050%/8h) on a Pos>0.95 breakout preceded a +7.7% continuation, while the archive's capped-funding names were the ones that failed: falsifiable — do breakout tickets whose funding is below the cap at placement have a higher WIN rate than those at the cap?

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
