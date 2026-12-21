# Recap — LOSS-2.45%_2026-12-19T0920Z_ETHUSDT
**TL;DR** LOSS · The entry worked (+2.02% in 20h) but the TP sat above a high-volume rejection high and the stop 0.05% under an already-retested low.

`ETHUSDT 1h · LONG LIMIT 1552.0 · TP 1625.0 (+4.70%) / SL 1514.0 (−2.45%) · RR 1.92 · 54.0h · JEV p=0.68 of 4`

## Plan / predicted
Buy the box-floor retest: 1552.0, 0.95% under spot 1566.83, on the 12h VWAP 1557.93 / box floor 1547.75. SL under the 19 Dec 00:00Z low 1514.00; TP 1625.0 from the measured move 1547.75+75 = 1623. Forecast: dip fills, reclaim 1589.28, 1625 by 20 Dec 08:00Z.

## Why (chart input)
HTF: a 64h +22.0% recovery from 1302.34 into a 7d high 1589.28. LTF: an 8h box 1547.75–1589.28 after the 08:00Z candle printed 1589.28 on 48,385 ETH (largest hour of the day) and closed 1.3% below it. Pos 0.92, ATR14(1h) 21.82 (1.39%), RSI1h 70.9, funding +0.0100%/8h, coin OI +3.32% 24h / +6.77% 48h.

## What happened
LIMIT filled at 1552.0 on the 17:00Z candle (low 1530.76), 7.4h after placement. MFE +2.02% (1583.35, 20 Dec 13:00Z) — a lower high under 1589.28 and 2.6% short of TP; nothing in the window exceeded 1583.35. The 20 Dec 14:00Z candle turned (1563.67 → 1515.00), the 22:00Z candle printed 1514.67 and closed 1524.75, and SL 1514.0 was touched on the 21 Dec 01:00Z candle (low 1510.88). MAE −5.32% (1469.46); last close 1476.38.

## Right / wrong
Right: the entry. Wrong: the TP required clearing 1589.28, a level that had just printed on record volume; and 1514.00 was called "the breakout base" while it was also the day's low inside a box whose top had already failed.

## Right trade
Hypothetical, from `outcome_candles.csv`: SHORT the 20 Dec 13:00Z high 1583.35 to the 21 Dec 14:00Z low 1469.46 = +7.2%.

## Lesson
1. A TP needing a break of a rejection high printed on >2x average hourly volume asks the window to exceed its own structure; 54h max was 1583.35. Falsifiable: how often does a 48-72h window exceed such a high?
2. A stop at a level already retested once (1514.0 vs the 20 Dec 22:00Z low 1514.67) is swept on the retest.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
