# Review: LOSS-2.00%_2026-12-22T0915Z_ASTERUSDT

Outcome: LOSS-2.00%
Window: 2026-12-22T09:23:13Z to 2026-12-22T22:00:00Z, 14 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 0.3995 (candle 2026-12-22T10:00:00Z)
Exit: LOSS at 0.4075 (candle 2026-12-22T22:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-22T09:23:14Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-22T22:30:48Z OPEN -> LOSS-2.00%: sl touched (resolve_expired.py)
