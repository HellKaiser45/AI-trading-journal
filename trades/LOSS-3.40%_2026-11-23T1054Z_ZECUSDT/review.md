# Review: LOSS-3.40%_2026-11-23T1054Z_ZECUSDT

Outcome: LOSS-3.40%
Window: 2026-11-23T10:54:00Z to 2026-11-25T10:54:00Z, 576 candles, step 0:05:00 (outcome_candles.csv)
Fill: LIMIT at 795 (candle 2026-11-23T11:35:00Z)
Exit: LOSS at 822 (candle 2026-11-23T13:55:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
