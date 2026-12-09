# Review: EXPIRED-0.12%_2026-12-06T2012Z_SOLUSDT

Outcome: EXPIRED-0.12%
Window: 2026-12-07T02:00:00Z to 2026-12-09T02:00:00Z, 576 candles, step 0:05:00 (outcome_candles.csv)
Fill: STOP_MARKET at 59.9 (candle 2026-12-07T16:55:00Z)
Exit: EXPIRED_PCT at 59.97 (candle 2026-12-09T01:55:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
