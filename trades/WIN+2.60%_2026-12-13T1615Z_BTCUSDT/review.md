# Review: WIN+2.60%_2026-12-13T1615Z_BTCUSDT

Outcome: WIN+2.60%
Window: 2026-12-13T16:20:00Z to 2026-12-15T13:00:00Z, 536 candles, step 0:05:00 (outcome_candles.csv)
Resting window: 2026-12-13T16:20:00Z to 2026-12-14T12:00:00Z - an unfilled stop_market is cancelled at cancel_at
Fill: STOP_MARKET at 47330 (candle 2026-12-14T01:45:00Z)
Exit: WIN at 46100 (candle 2026-12-14T22:30:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
