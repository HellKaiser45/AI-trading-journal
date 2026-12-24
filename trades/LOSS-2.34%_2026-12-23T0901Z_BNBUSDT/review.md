# Review: LOSS-2.34%_2026-12-23T0901Z_BNBUSDT

Outcome: LOSS-2.34%
Window: 2026-12-23T09:08:57Z to 2026-12-24T09:00:00Z, 25 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: STOP_MARKET at 448.0 (candle 2026-12-23T14:00:00Z)
Exit: LOSS at 458.5 (candle 2026-12-24T05:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-23T09:08:57Z IDEA -> PENDING: stop_market order via finalize.py
- 2026-12-24T09:32:34Z PENDING -> OPEN: stop_market filled in candle 2026-12-23T14:00:00Z
- 2026-12-24T09:32:34Z OPEN -> LOSS-2.34%: sl touched (resolve_expired.py)
