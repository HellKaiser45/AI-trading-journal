# Review: WIN+5.10%_2026-12-06T1959Z_SKHYNIXUSD1

Outcome: WIN+5.10%
Window: 2026-12-06T22:00:00Z to 2026-12-08T22:00:00Z (settled early at TP; candles cover 22:00Z Dec 06 to 11:25Z Dec 07), 162 candles, step 300s (outcome_candles.csv)

Fill: STOP_MARKET at 980.0 (candle 2026-12-06T22:00:00Z, the first candle after place_at)
Exit: WIN at 930.0 (candle 2026-12-07T10:15:00Z)

Rules: LIMIT/STOP/STOP_MARKET fills at its price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the pending fill candle is ignored;
expiry price = close of the last candle before expire_at.

Note: settled manually with set_status.py (PENDING -> OPEN -> WIN+5.10%) once the 5m tape printed
the TP touch and the folder was still inside its expire window; the fill model in
resolve_expired.py reproduces the same result over the fetched candles.
