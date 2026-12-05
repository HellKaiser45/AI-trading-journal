# Review: LOSS-4.05%_2026-11-29T0932Z_AVAXUSDT

Outcome: LOSS-4.05%
Window: 2026-11-29T09:32:00Z to 2026-12-01T09:32:00Z, 576 candles, step 0:05:00 (outcome_candles.csv)
Fill: LIMIT at 6.42 (candle 2026-11-29T13:20:00Z)
Exit: LOSS at 6.68 (candle 2026-12-01T02:20:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
