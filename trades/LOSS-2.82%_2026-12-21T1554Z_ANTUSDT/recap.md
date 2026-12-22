# Recap — LOSS-2.82%_2026-12-21T1554Z_ANTUSDT
**TL;DR** LOSS-2.82% · the bounce filled the short limit in the first hour and never stopped going up; stopped 3h on, the exit candle closing at its high.

`ANTUSDT 1h · SHORT LIMIT 141.8 · TP 130.6 (+7.90%) / SL 145.8 (−2.82%) · RR 2.80 · 21T15:55Z→22T09:11Z 17.3h · JEV p 0.55 conf 0.44`

## Plan / predicted
Short limit 141.80 into the 6h/12h VWAP cluster 141.15–142.04 and the broken 140 shelf, 0.52% above spot. TP 130.60 above the 17 Dec higher low 130.08; SL 145.80 above the 24h VWAP 145.34. Forecast 141.06 → 141.8, then 137 → 130.6.

## Why (chart input)
A Nasdaq-100 add executed at Friday's close left three days of lower highs 156.22/155.73/155.08/152.90 on a flat 149.92–150.09 floor; the first session without the index bid broke vertically (14:30Z 15m bar 150.54 → 141.49 on 3.67M qv). Below all six VWAPs, RSI 12.2 (15m) / 16.2 (1h), coin OI +56% in 3 days.

## What happened
Placed 15:55:48Z at spot 140.50; filled in the next candle (16:00Z, high 143.14). MFE +2.11% printed in that fill candle (low 138.81), then no further low: 144.00 → 144.26 → the 19:00Z candle ran to 146.39, closing 146.37 — SL 145.80 touched 3h after the fill. MAE −5.12% (149.06 at 20:00Z, an hour after the stop). Last close 145.85.

## Right / wrong
Right: the level — the bounce came as forecast and filled the limit. Wrong: what followed. The RSI 12/16 print was a washout, not distribution: the snap-back never stalled at the VWAP cluster and ran 8.6% off the low in five hours. The 21 Nov ANT recap (short limit swept by the cash-close magnet) records the same failure.

## Right trade
Hypothetical: a LONG from the 16:00Z low 138.81 to the 20:00Z high 149.06 = +7.4%.

## Lesson
1. Both ANTUSDT losses (this, and LOSS-1.82% on 21 Nov) are SHORT LIMITs placed below the official Nasdaq cash close — falsifiable: do SHORT fills during the cash session do worse than fills outside it?
2. A 1h RSI of 16 after a −9% vertical break marked the low (138.81 was the window low) — falsifiable: on tickets quoting RSI < 20, how often is the fill candle's low the window low?
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
