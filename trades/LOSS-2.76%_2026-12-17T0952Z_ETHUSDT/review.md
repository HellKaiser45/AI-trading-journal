# Review: LOSS-2.76%_2026-12-17T0952Z_ETHUSDT

Outcome: LOSS-2.76%
Window: 2026-12-17T10:00:00Z to 2026-12-18T10:00:00Z, 25 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h (legacy folder without entry.interval; assumed 1h)
Fill: LIMIT at 1414.0 (candle 2026-12-17T10:00:00Z)
Exit: LOSS at 1453.0 (candle 2026-12-17T14:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-18T10:07:54Z OPEN -> LOSS-2.76%: sl touched (resolve_expired.py)
