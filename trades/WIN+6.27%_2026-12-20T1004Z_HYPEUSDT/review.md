# Review: WIN+6.27%_2026-12-20T1004Z_HYPEUSDT

Outcome: WIN+6.27%
Window: 2026-12-20T10:05:58Z to 2026-12-22T09:00:00Z, 48 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 67.75 (candle 2026-12-20T20:00:00Z)
Exit: WIN at 63.5 (candle 2026-12-22T06:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-20T10:05:58Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-22T09:11:18Z OPEN -> WIN+6.27%: tp touched (resolve_expired.py)
