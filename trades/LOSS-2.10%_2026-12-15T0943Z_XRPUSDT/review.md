# Review: LOSS-2.10%_2026-12-15T0943Z_XRPUSDT

Outcome: LOSS-2.10%
Window: 2026-12-15T12:00:00Z to 2026-12-19T12:00:00Z, 189 candles, step 0:15:00 (outcome_candles.csv)
Fill: STOP_MARKET at 0.7295 (candle 2026-12-16T14:15:00Z)
Exit: LOSS at 0.7448 (candle 2026-12-17T03:30:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.
