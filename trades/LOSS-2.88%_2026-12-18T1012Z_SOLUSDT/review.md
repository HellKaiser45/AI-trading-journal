# Review: LOSS-2.88%_2026-12-18T1012Z_SOLUSDT

Outcome: LOSS-2.88%
Window: 2026-12-18T10:16:30Z to 2026-12-18T16:00:00Z, 7 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 55.6 (candle 2026-12-18T14:00:00Z)
Exit: LOSS at 57.2 (candle 2026-12-18T16:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-18T10:16:30Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-18T17:00:18Z PENDING -> OPEN: limit filled in candle 2026-12-18T14:00:00Z
- 2026-12-18T17:00:18Z OPEN -> LOSS-2.88%: sl touched (resolve_expired.py)
