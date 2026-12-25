# Review: LOSS-3.11%_2026-12-24T1041Z_ETHUSDT

Outcome: LOSS-3.11%
Window: 2026-12-24T10:32:26Z to 2026-12-25T15:00:00Z, 30 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: STOP_MARKET at 1592.5 (candle 2026-12-24T15:00:00Z)
Exit: LOSS at 1547.0 (candle 2026-12-24T18:00:00Z)
Costs: gross -2.86% -> booked -3.11% (entry slip +14.1 bps, exit slip +3.3 bps, fee 8.00 bps; scripts/costs.py)
Cost fill: entry 1594.745425, exit 1546.48949 (the prices the venue would have filled)
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

Cost model: entry slippage +14.1 bps on STOP/STOP_MARKET/MARKET, 0 on LIMIT;
exit slippage +3.3 bps on a stop fill, -3.4 bps on a TP touch; fees 1.25 bps maker
and 4.0 bps taker per leg (scripts/costs.py, measured from real venue fills);
Rules: MARKET fills at the worse of the first candle open and close;
STOP/STOP_MARKET fills at the worse of the stop and the trigger open (a gap fills at the gap);
LIMIT fills at its limit price on touch; TP and SL fill at their level on touch;
a candle touching both is a LOSS; TP in the fill candle is ignored for every type;
the scan runs from the candle overlapping place_at to the last available candle.

- 2026-12-24T10:32:26Z IDEA -> PENDING: stop_market order via finalize.py
- 2026-12-25T15:31:54Z PENDING -> OPEN: stop_market filled in candle 2026-12-24T15:00:00Z
- 2026-12-25T15:31:54Z OPEN -> LOSS-3.11%: sl touched (resolve_expired.py)
