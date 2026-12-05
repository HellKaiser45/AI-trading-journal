# Review: EXPIRED_2026-12-01T1011Z_SKHYNIXUSD1

Outcome: EXPIRED
Window: 2026-12-01T10:35:00Z to 2026-12-03T10:15:00Z, 572 candles, step 0:05:00 (outcome_candles.csv)
Fill: the stop_market order was never triggered before expire_at

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
