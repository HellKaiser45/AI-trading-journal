# Review: EXPIRED_2026-12-13T1047Z_ASTERUSDT

Outcome: EXPIRED
Window: 2026-12-13T11:15:00Z to 2026-12-15T11:15:00Z, 576 candles, step 0:05:00 (outcome_candles.csv)
Resting window: 2026-12-13T11:15:00Z to 2026-12-14T11:15:00Z - an unfilled limit is cancelled at cancel_at
Fill: the limit order was never triggered before cancel_at

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
