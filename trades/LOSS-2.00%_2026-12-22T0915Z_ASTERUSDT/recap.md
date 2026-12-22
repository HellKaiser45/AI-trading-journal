# Recap — LOSS-2.00%_2026-12-22T0915Z_ASTERUSDT
**TL;DR** LOSS-2.00% · right level, stop put 0.4% inside its own shelf: one 1h wick took it, the candle closed back below invalidation.

`ASTERUSDT 1h · SHORT LIMIT 0.3995 · TP 0.386 (+3.38%) / SL 0.4075 (−2.00%) · RR 1.69 · 22T09:23Z→22T22:30Z 13.1h`

## Plan / predicted
Short limit 0.3995 = 72h VWAP 0.3994 + broken 0.4010 shelf, 0.5% above spot 0.3974. TP 0.386 over the 20 Dec low 0.3867; SL 0.4075, 0.4% inside the 0.4073–0.4102 shelf named as invalidation. Bounce inside a lower-high/lower-low sequence → resume down.

## Why (chart input)
HTF down (LH 0.4256 → 0.4018 → 0.3976; LL 0.3867 → 0.3819), Pos7 0.49, LTF up five hourly closes into RSI1h 71.8, ATR1h 0.88%. Archive n=70: LIMIT −13.14%, pos 0.25–0.50 +2.97%.

## What happened
Filled on the 10:00Z candle (H 0.40200), 37min after placement. 11h of drift down to 0.3884 (17:00Z): MFE +2.78%, TP 0.386 missed by 0.0024. Reversal from 20:00Z (0.3922 → 0.3998); the 22:00Z candle ran 0.40040 → 0.40960 and took the SL, close 0.40450 — back under the shelf. MAE −2.53%. Venue: 23:28:32Z bought 1001.25 ASTER at 0.40842 avg, −8.92 USDT (fee −0.16), −2.23% vs model −2.00%.

## Right / wrong
Right: the level — 0.3995 sold the exact VWAP/shelf supply and the drift to 0.3884 was the forecast path for 11h. Wrong: the stop. Invalidation was defined on an hourly CLOSE above 0.4073–0.4102; the SL was set at 0.4075 on touch, so a wick booked a loss the stated criterion never triggered.

## Right trade
Hypothetical: LONG 0.3884 (the 17:00Z higher low) → 0.4096 = +5.46%; or the same short with SL 0.4105, untouched, flat.

## Lesson
1. An SL inside the ticket's own close-basis invalidation shelf turns a wick into a loss: 0.4075 vs high 0.40960, close 0.40450. Falsifiable: among SHORT tickets with SL inside a named shelf, what share are wick-only stops?
2. TP 0.386 needed the 21 Dec low 0.3819 broken; price made a higher low 0.3884 instead. Falsifiable: do TPs below the prior day's low convert less often than TPs above it?
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
