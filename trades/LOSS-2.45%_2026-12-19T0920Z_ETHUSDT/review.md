# Review: LOSS-2.45%_2026-12-19T0920Z_ETHUSDT

Outcome: LOSS-2.45%
Window: 2026-12-19T09:38:09Z to 2026-12-21T15:00:00Z, 55 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 1552.0 (candle 2026-12-19T17:00:00Z)
Exit: LOSS at 1514.0 (candle 2026-12-21T01:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-19T09:38:09Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-19T21:43:29Z PENDING -> OPEN: limit filled in candle 2026-12-19T10:00Z (book_review FILLED)
- 2026-12-21T15:37:45Z OPEN -> LOSS-2.45%: sl touched (resolve_expired.py)
