# Review: WIN+7.14%_2026-12-18T1037Z_ANTUSDT

Outcome: WIN+7.14%
Window: 2026-12-18T10:41:03Z to 2026-12-18T20:00:00Z, 11 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 137.2 (candle 2026-12-18T14:00:00Z)
Exit: WIN at 147.0 (candle 2026-12-18T19:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-18T10:41:03Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-18T20:05:20Z OPEN -> WIN+7.14%: tp touched (resolve_expired.py)
