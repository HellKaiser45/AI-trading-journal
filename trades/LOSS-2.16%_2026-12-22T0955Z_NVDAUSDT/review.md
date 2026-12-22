# Review: LOSS-2.16%_2026-12-22T0955Z_NVDAUSDT

Outcome: LOSS-2.16%
Window: 2026-12-22T09:58:44Z to 2026-12-22T23:00:00Z, 15 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: STOP_MARKET at 134.0 (candle 2026-12-22T11:00:00Z)
Exit: LOSS at 136.9 (candle 2026-12-22T23:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-22T09:58:44Z IDEA -> PENDING: stop_market order via finalize.py
- 2026-12-22T23:14:05Z OPEN -> LOSS-2.16%: sl touched (resolve_expired.py)
