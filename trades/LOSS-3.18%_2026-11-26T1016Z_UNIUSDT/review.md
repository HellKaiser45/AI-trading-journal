# Review: LOSS-3.18%_2026-11-26T1016Z_UNIUSDT

Outcome: LOSS-3.18%
Window: 2026-11-26T10:16:00Z to 2026-11-28T10:16:00Z, 576 candles, step 0:05:00 (outcome_candles.csv)
Fill: LIMIT at 4.715 (candle 2026-11-26T10:45:00Z)
Exit: LOSS at 4.565 (candle 2026-11-26T15:00:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
