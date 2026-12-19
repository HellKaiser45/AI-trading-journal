# Review: WIN+7.71%_2026-12-19T1435Z_ENAUSDT

Outcome: WIN+7.71%
Window: 2026-12-19T14:47:19Z to 2026-12-19T21:00:00Z, 8 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: STOP_MARKET at 0.1258 (candle 2026-12-19T15:00:00Z)
Exit: WIN at 0.1355 (candle 2026-12-19T21:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-19T14:47:20Z IDEA -> PENDING: stop_market order via finalize.py
- 2026-12-19T21:43:35Z PENDING -> OPEN: stop-market filled in candle 2026-12-19T15:00Z (book_review FILLED)
- 2026-12-19T21:44:01Z OPEN -> WIN+7.71%: tp touched (resolve_expired.py)
