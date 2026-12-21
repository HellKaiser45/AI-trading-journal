# Review: LOSS-2.63%_2026-12-19T1435Z_SOLUSDT

Outcome: LOSS-2.63%
Window: 2026-12-19T14:47:16Z to 2026-12-21T15:00:00Z, 50 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 58.9 (candle 2026-12-20T03:00:00Z)
Exit: LOSS at 57.35 (candle 2026-12-21T14:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-19T14:47:16Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-21T15:37:46Z OPEN -> LOSS-2.63%: sl touched (resolve_expired.py)
