# Review: LOSS-7.02%_2026-11-18T1036Z_LITUSDT

Outcome: LOSS-7.02%
Window: 2026-11-18T10:40:00Z to 2026-11-25T10:40:00Z, 672 candles, step 0:15:00 (outcome_candles.csv)
Fill: LIMIT at 2.83237 (candle 2026-11-18T11:00:00Z)
Exit: LOSS at 2.63359 (candle 2026-11-20T02:30:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
