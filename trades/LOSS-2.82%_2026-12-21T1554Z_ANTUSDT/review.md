# Review: LOSS-2.82%_2026-12-21T1554Z_ANTUSDT

Outcome: LOSS-2.82%
Window: 2026-12-21T15:55:48Z to 2026-12-22T09:00:00Z, 19 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 141.8 (candle 2026-12-21T16:00:00Z)
Exit: LOSS at 145.8 (candle 2026-12-21T19:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-21T15:55:48Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-22T09:11:18Z PENDING -> OPEN: limit filled in candle 2026-12-21T16:00:00Z
- 2026-12-22T09:11:18Z OPEN -> LOSS-2.82%: sl touched (resolve_expired.py)
