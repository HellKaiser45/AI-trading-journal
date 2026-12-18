# Review: WIN+4.57%_2026-12-16T1112Z_LTCUSDT

Outcome: WIN+4.57%
Window: 2026-12-16T14:35:00Z to 2026-12-18T22:00:00Z, 57 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h (legacy folder without entry.interval; assumed 1h)
Fill: LIMIT at 40.45 (candle 2026-12-16T15:00:00Z)
Exit: WIN at 42.3 (candle 2026-12-18T22:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-18T22:20:41Z OPEN -> WIN+4.57%: tp touched (resolve_expired.py)
