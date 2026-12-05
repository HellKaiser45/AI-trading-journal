# Review: LOSS-4.83%_2026-11-28T1127Z_HYPEUSDT

Outcome: LOSS-4.83%
Window: 2026-11-28T11:27:00Z to 2026-11-30T11:40:00Z, 578 candles, step 0:05:00 (outcome_candles.csv)
Fill: STOP_MARKET at 62.1 (candle 2026-11-28T17:45:00Z)
Exit: LOSS at 65.1 (candle 2026-11-29T16:15:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
