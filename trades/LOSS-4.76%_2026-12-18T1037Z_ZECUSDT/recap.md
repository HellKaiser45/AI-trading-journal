# Recap — LOSS-4.76%_2026-12-18T1037Z_ZECUSDT
**TL;DR** LOSS-4.76% · filled 2.5 days late after an 11% rally, ran to within 0.63% of TP, then a 2-hour +12% squeeze took the stop.

`ZECUSDT 1h · SHORT STOP_MARKET 630.0 · TP 585.0 (+7.14%) / SL 660.0 (−4.76%) · RR 1.50 · 18T10:41Z→22T20:06Z 105.4h`

## Plan / predicted
Stop-market short 630.0, 0.9% under the 18 Dec low 636.16, filling only on continuation. TP 585.0 above the 16 Dec floor 593.69; SL 660.0 above the 24h VWAP 665.6, below the 689.56 invalidation. Thesis: LH ladder 1014 → 737 → 720 with 593.69 broken, funding at the +0.0100% cap.

## Why (chart input)
HTF down, Pos 0.28, LTF a failed 17 Dec squeeze to 689.56 that slid 11h back to 636.16. ATR1h 1.35%. Archive n=60: SHORT +43.39%, ZEC n=12 +17.68%.

## What happened
Placed 18 Dec 10:41Z at ~638. Untouched 3 days while price rallied 11.4% to 708.97 (20 Dec 13:00Z) — the 689.56 invalidation printed and the resting stop ignored it. Filled 21 Dec 15:00Z at 630.0 (open 642.72). MFE +6.55% at the 22 Dec 18:00Z low 588.71 — TP missed by 3.71 points. The 19:00Z candle ran 596.87 → 663.94 and took the SL, 28h after fill; MAE −5.39%. Venue: 22 Dec 20:59:26Z bought back 0.634 ZEC at 660.80, realised −20.39 USDT (fee −0.17) — 0.12% worse than the model's 660.0, one candle later.

## Right / wrong
Right: direction — the slide to 588.71 was the forecast path, landed on the floor cluster. Wrong: freshness. Trigger and SL rested on 18 Dec structure an 11.4% rally had already invalidated, so the SL sat inside the range the reversal covered in two candles, and the TP was 0.63% under a low the move had run 6.55% past.

## Right trade
Hypothetical: short the 20 Dec high 708.97 → 22 Dec low 588.71 = +16.96%, same side, 11% better entry.

## Lesson
1. A resting STOP_MARKET is filled by any later break, even one inside an invalidated structure — this filled at 630 after the 689.56 invalidation printed. Falsifiable: of SHORT STOP_MARKET fills after price exceeded the ticket's invalidation, what share reach TP?
2. TP 585.0 sat 1.4% under the 593.69 floor and missed by 0.63%; 8 points higher it books +10%. Falsifiable: do TPs <2% under a prior major low convert less often than TPs at/above it?
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
