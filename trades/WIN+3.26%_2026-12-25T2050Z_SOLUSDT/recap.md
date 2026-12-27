# Recap — WIN+3.26%_2026-12-25T2050Z_SOLUSDT

**TL;DR** WIN +3.26% · the forecast written on 25 Dec had SOL filling 61.45 and reaching
59.45 by 2026-12-27T03:00Z; the market filled the bid five hours early and printed the
target one hour early, on the tick, twice. Direction, level and timing were all right.
The only thing the forecast got wrong was the shape of the road: it drew a one-way
24-hour drift, and the tape spent 22 of the 28 hours going nowhere.

`SOLUSDT 1h · SHORT LIMIT 61.45 · TP 59.45 (−3.26%) / SL 62.70 (+2.03%) · R:R 1.60 ·
placed 2026-12-25T20:53Z → filled 22:00Z → TP 2026-12-27T02:00Z`

## Plan / predicted
`60.98 → 60.78 → 61.05 → 61.45 (fill, 26 Dec 03:00Z) → 60.80 → 60.20 → 59.60 → 59.45
(27 Dec 03:00Z)`. One fill, then a straight 24-hour slide into the target.

## What happened
The bid filled at 61.45 in the 2026-12-25T22:00Z candle, five hours ahead of the forecast's
own fill hour. The highest print after the fill was 61.83, so the trade never worked
against the entry by more than 0.6%. Then the market sat: closes 59.70, 59.80, 60.02,
60.29, 59.92, 59.95, 59.70, 59.53 — a 59.6-60.6 band for a day, with the 26 Dec high only
60.45. The target was touched at 2026-12-27T02:00Z (low 59.38) and again in the 03:00Z
candle, whose low printed exactly 59.45. The forecast's endpoint hour was 03:00Z.

## Right / wrong
Right: everything that mattered. The entry level (the 25 Dec 02:00-04:00 shelf) and the
exit level (the 20 Dec low shelf) were both traded to the tick, and the direction — the
base breaking down rather than up — was correct against a tape where BTC rose 1.7% and
ZEC rose 1.1% over the same window. The short was the right side of a mixed book.
Wrong, mildly: the path. The 24-hour straight line was a second, hidden forecast, and it
was wrong — the market needed 22 hours of range before it paid, and it paid in two hours.
A stop trailed to near-breakeven on the strength of the drawn path would have been a
mistake in that band (see the lesson below).

## Right trade
Holding to the TP was right. The 26 Dec 20:45Z trail of the stop from 62.70 to 61.90 cut
open risk from 10.2 USDT to 3.7 USDT and the market never came within 1.4% of it — a
free improvement in this instance, but see the lesson.

## Lesson
1. **A trailed stop is a claim about the noise, not about the thesis.** The 61.90 stop was
   put 0.07 above the highest print of the whole trade (61.83). With ATR14(1h) at 0.35
   (0.57%) on 26 Dec prices, a stop that satisfies the record's own "1 x ATR outside the
   swing" rule was 62.18. It survived because SOL never retested 61.8, not because 61.90
   was outside the noise. Falsifiable: on the next trail, measure the distance in ATR to
   the nearest swing high rather than in ticks, and count how many trailed stops get
   swept before the TP fills.
2. **A path that requires the price to move steadily is a second, unhidden forecast.** The
   endpoint was right and the path was wrong; the trade paid anyway because a bracket
   does not care about the road. Two of the last three recap lessons now say the same
   thing from opposite directions (TAO 16:00Z: the market arrived too fast; SOL 20:50Z:
   the market arrived too slow). The endpoint is the forecast. Draw the path, but do not
   size, trail or abandon on it.
3. This is the record's cleanest TP-to-the-tick fill: 59.45 touched twice, exit at 59.45,
   no slippage assumed in the grade. Worth remembering that a limit TP inside a shelf is
   the cheapest exit the venue offers — it paid maker fees, not taker.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
`graphpoints.csv` `chart_prediction.svg`
