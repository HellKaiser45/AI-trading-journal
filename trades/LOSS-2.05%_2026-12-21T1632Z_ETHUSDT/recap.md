# Recap — LOSS-2.05%_2026-12-21T1632Z_ETHUSDT
**TL;DR** LOSS-2.05% · the breakdown trigger filled at the 168h VWAP, never got past +0.6%, and a 1507.78 squeeze took the stop 6h on.

`ETHUSDT 1h · SHORT STOP_MARKET 1466.0 · TP 1420.0 (+3.14%) / SL 1496.0 (−2.05%) · RR 1.53 · 21T16:33Z→22T09:11Z 16.6h`

## Plan / predicted
Stop-market short 1466.0 = break of the 21 Dec low 1469.46 into the 168h VWAP 1463.05, filling only on continuation. TP 1420.0 above the 18 Dec lows 1418.84/1414.71; SL 1496.0 above the 21 Dec 14:00Z high 1494.87.

## Why (chart input)
7d high 1589.28 (19 Dec) → lower high 1583.35 (20 Dec 13:00Z); lower lows 1510.88 → 1492.80 → 1487.05 → 1469.46 on rising volume (14:00Z 45.5M qv, the day's largest); spot below VWAP 6h–72h, ATR 0.92%, Pos7 0.62. Funding pinned +0.0100%/8h through the fall, coin OI 93,244 ETH flat; ETH's own archive 0 win / 5 loss.

## What happened
Placed 16:33:45Z at spot 1477.99; filled on the 20:00Z candle (low 1457.50) at 1466.0, no gap. Best before exit +0.58% — 1457.50 was the fill candle's own low and nothing printed under 1472.29 after. The 22:00Z candle ran to 1495.56 and the 22 Dec 02:00Z high 1507.78 took the SL 1496.0, 6h after the fill. MAE −2.85%. After the stop the tape fell to 1446.17 (07:00Z, +1.35%), 1.8% short of TP. Last close 1476.20; TP never printed.

## Right / wrong
Right: the entry level and the fill. Wrong: the location — 1466.0 sat on the 168h VWAP 1463.05, the only VWAP below spot, the likeliest place for a counter-trend bounce. The 0.58% MFE says it was never in profit, and ETH's 0/5 record predicted it.

## Right trade
Hypothetical: the 02:00Z high 1507.78 to the 07:00Z low 1446.17 pays +4.09% short.

## Lesson
1. Both short entries at an extreme in the last 12h (ANT 141.80, ETH 1466.0) were stopped in 3–6h by a 3–5% bounce — falsifiable: of SHORT tickets entered at the day's low or 168h VWAP, how many reach TP inside 6h of filling?
2. ETH's record (0W/6L, −9.63%) was the worst in the book and predicted this loss — falsifiable: does per-symbol archive (n≥5) carry the same sign as the next trade?
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
