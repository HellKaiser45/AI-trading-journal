# Review: EXPIRED_2026-12-08T1112Z_XAUUSD1

Outcome: EXPIRED
Window: 2026-12-08T11:12:00Z to 2026-12-09T19:00:00Z, 1908 candles, step 0:01:00 (outcome_candles.csv)
Fill: the stop_market order was never triggered before expire_at

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
