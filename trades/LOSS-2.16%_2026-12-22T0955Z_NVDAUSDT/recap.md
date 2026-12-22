# Recap — LOSS-2.16%_2026-12-22T0955Z_NVDAUSDT
**TL;DR** LOSS · the stop entry filled the last 0.3% of a −7% day; the SL 0.19 ATR above the failed-bounce high was retested and taken 12h later.

`NVDAUSDT 1h · SHORT STOP_MARKET 134.0 · TP 129.0 (+3.73%) / SL 136.9 (−2.16%) · RR 1.7 · placed 09:58Z → settled 23:14Z · P(fill) 1.00 · P(TP|fill) low`

## Plan / predicted
Fill on a break of the 22 Dec low 134.40/134.58, then 132.2 → 130.5 → 129.0 by 23 Dec 06:00Z; invalidated by an hourly close above 136.64.

## Why (chart input)
Sector-wide semiconductor break: −7.02% 24h, spot 135.4 under every VWAP 6h–72h (v6 136.46, v24 142.23, v168 131.28), ten of the last twelve hourly closes lower, bounce rejected at 136.64, ATR14(1h) 1.40 = 1.03%.

## What happened
Filled 134.0 on the 11:00Z candle (low 133.90), 1.0h after placement. MFE +0.28% (133.63 at 13:00Z) and price never traded below it again; TP 129.0 missed by 4.63 pts. MAE −1.95% at 14:00Z (136.61), −2.05% at 22:00Z (136.75), SL 136.9 printed on the 23:00Z candle (high 137.12, close 137.07). Venue: bought 2.98 NVDA at 136.96, 408.14 USDT, realized −9.12 USDT = −2.28% incl. fee vs the model's −2.16%; 0.06 pt slippage on the stop.

## Right / wrong
Right: the tape read — spot never reclaimed v6 (136.46) for a full hourly close until the retest. Wrong: the premise. The stop entry was designed for continuation and instead caught the exhaustion low; the target needed 3.7% more downside after the leg had already delivered 0.28%. The SL sat 0.26 pt (0.19 ATR) above the 136.64 failed-bounce high, inside the retest range.

## Right trade
Hypothetical, same candles: LONG LIMIT 133.63, TP 136.9 = +2.45% — the paid side was the retest of our own invalidation level.

## Lesson
1. After a −7% day, a stop entry 0.4% below spot bought MFE +0.28% and then 12h of adverse drift: the level was reached but the leg was already spent.
2. A SL 0.19 ATR above the reference high (136.9 vs 136.64) is inside the noise band: price traded 0.48 above that high 12h later with no change in structure.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
