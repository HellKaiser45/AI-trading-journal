# Review: LOSS-1.57%_2026-12-20T0917Z_BNBUSDT

Outcome: LOSS-1.57%
Window: 2026-12-20T09:33:35Z to 2026-12-21T15:00:00Z, 31 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: LIMIT at 447.0 (candle 2026-12-20T14:00:00Z)
Exit: LOSS at 440.0 (candle 2026-12-21T11:00:00Z)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-20T09:33:35Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-21T15:37:46Z OPEN -> LOSS-1.57%: sl touched (resolve_expired.py)
