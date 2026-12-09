# Review: EXPIRED_2026-12-05T2044Z_UNIUSDT

Outcome: EXPIRED
Window: 2026-12-05T22:05:00Z to 2026-12-08T22:00:00Z, 863 candles, step 0:05:00 (outcome_candles.csv)
Fill: the limit order was never triggered before expire_at

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
