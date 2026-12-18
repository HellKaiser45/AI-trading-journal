# Recap — EXPIRED_2026-12-14T1042Z_ZECUSDT
**TL;DR** EXPIRED · The fade level was 2.3% above a falling market: never touched, and the whole planned 4% down-move printed the same afternoon without us.

`ZECUSDT 1h · SHORT LIMIT 729.0 · TP 700.0 (+3.98%) / SL 752.0 (−3.15%) · RR 1.26 · placed→pulled 94.1h · P(fill) not recorded in folder`

## Plan / predicted
A passive short at 729.0 (the 728-733 descending supply cluster) with SL 752.0 (733.8 pivot + ~1.8 ATR) and TP 700.0 (interior 72% toward the 683/689 double bottom). Forecast: a bounce into 729 then a leg down to 700.

## Why (chart input)
HTF downtrend −27%/12 days, lower-high chain 749.6 → 738.5 → 730.9, LTF stalled, Pos 0.105 (bottom decile), floor 706-710 tested three times, ATR14(1h) ~10 points. A passive LONG was rejected as a falling knife; the shop was "price is mid-air between the 706 floor and the 731 ceiling".

## What happened
Placement 2026-12-14T12:00Z at spot ~715. The highest high in the 94.1h window was 712.40 (the 12:00Z candle itself, 0.2% above the placement open); price never traded above 712.4 again. The limit at 729.0 was therefore never touched — 2.3% away from the best print and 19% away at the extreme. TP 700.0 printed on the 14:00Z candle (low 694.00), two hours after placement; price later fell to a 593.69 low (16 Dec 16:00Z), 18.6% below the entry, last close 639.07.

## Right / wrong
Right on direction and on the level structure: the HTF downtrend resumed exactly as drawn, 700 printed within 2h and the move ran 5x the TP distance. Wrong on the entry: the fade was priced at a shelf the market never retested, while the actual rejection happened at 712.4 — 17 points lower. The setup was correct and unexecutable.

## Right trade
Hypothetical, from outcome_candles.csv: SHORT at the 12:00Z open 710.36 with a stop above the 12:00Z high 712.40 (2.9–3.0% risk envelope instead of 5.2%) to the 16 Dec low 593.69 = +16.4%. Never a trade result.

## Lesson
1. With Pos 0.105 and a stall below the ceiling, a limit 2.3% above spot in a market that never traded above 712.4 for four days was a fill that required an event (a bounce to the shelf) the LTF had already declined to produce.
2. Where the level is 2%+ from spot and the LTF is not bouncing, the same geometry exists at the near side of the shelf — 710.36 was tradeable with 0.4% of overhead risk.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
