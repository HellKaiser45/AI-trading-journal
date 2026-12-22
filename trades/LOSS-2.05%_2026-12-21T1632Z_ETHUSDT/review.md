# Review: LOSS-2.05%_2026-12-21T1632Z_ETHUSDT

Outcome: LOSS-2.05%
Window: 2026-12-21T16:33:45Z to 2026-12-22T09:00:00Z, 18 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: STOP_MARKET at 1466.0 (candle 2026-12-21T20:00:00Z)
Exit: LOSS at 1496.0 (candle 2026-12-22T02:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-21T16:33:45Z IDEA -> PENDING: stop_market order via finalize.py
- 2026-12-22T09:11:18Z PENDING -> OPEN: stop_market filled in candle 2026-12-21T20:00:00Z
- 2026-12-22T09:11:19Z OPEN -> LOSS-2.05%: sl touched (resolve_expired.py)
