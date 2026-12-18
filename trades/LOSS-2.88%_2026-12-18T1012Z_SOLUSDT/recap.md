# Recap — LOSS-2.88%_2026-12-18T1012Z_SOLUSDT
**TL;DR** LOSS · A fade of a broken shelf was reclaimed on the next hourly close; a stop parked under the 18 Dec high died in the same 2-hour move.

`SOLUSDT 1h · SHORT LIMIT 55.60 · TP 53.05 (+4.59%) / SL 57.20 (−2.88%) · RR 1.59 · 10:16Z→17:00Z 6.7h · P(fill) 0.66 · P(TP|fill) 0.75`

## Plan / predicted
Short the retest of the broken 55.24-55.89 shelf + 48h/72h VWAP 55.59-55.60 at 55.60; forecast path: reject there and slide to the 52.96-53.01 double bottom by 19 Dec 16:00Z. SL 57.20 above the 24h VWAP 56.93 and the 18 Dec high 56.82; TP just above the double bottom.

## Why (chart input)
19-day downtrend, spot 54.92 below all six VWAPs, third rejection at 58.65-58.71, Pos 0.14 of the 51.87-74.23 range, 6h shelf 55.24-55.89 broken at 08:00Z.

## What happened
LIMIT filled in candle 14:00Z (high 56.44 crossed 55.60; close 55.56). MFE +1.55% (low 54.74, fill candle); MAE −3.04% (high 57.29, 16:00Z). Candle 15:00Z closed 56.30, above entry and above the shelf ceiling; candle 16:00Z printed 57.29 → SL 57.20. The post-fill low 54.74 stayed 1.69 (3.2%) above TP 53.05. Venue fills closed at 57.22-57.23.

## Right / wrong
Right: entry geometry — 55.60 was touched 3.8h after placement, the fill was the level asked for. Wrong: the rejection never happened; the shelf reloaded instead of refusing, and the stop sat on a level the market was trading through.

## Right trade
Hypothetical: no short paid after the 14:00Z fill; a LONG from the 14:00Z open 54.84 to the 16:00Z high 57.29 ran +4.47% in two hours.

## Lesson
1. A shelf fade is answered by the first hourly close back above the shelf ceiling, not by the stop: the close at 56.30 came one candle after the fill, 1.3% before the SL. Falsifiable: on shelf-fade shorts, how often does the SL print before an hourly close reclaims the shelf?
2. JEV flagged the stop as "0.2% above the 18 Dec high 56.82, not an invalidating level", and the 16:00Z candle took out 56.82 and 57.20 in one hour. Falsifiable: do shorts whose SL is <0.6% above the last swing high reach TP before a wick takes the stop?

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
