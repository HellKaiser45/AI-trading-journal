# Review: LOSS-4.76%_2026-12-18T1037Z_ZECUSDT

Outcome: LOSS-4.76%
Window: 2026-12-18T10:41:05Z to 2026-12-22T20:00:00Z, 107 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: STOP_MARKET at 630.0 (candle 2026-12-21T15:00:00Z)
Exit: LOSS at 660.0 (candle 2026-12-22T19:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-18T10:41:05Z IDEA -> PENDING: stop_market order via finalize.py
- 2026-12-22T20:06:47Z OPEN -> LOSS-4.76%: sl touched (resolve_expired.py)
