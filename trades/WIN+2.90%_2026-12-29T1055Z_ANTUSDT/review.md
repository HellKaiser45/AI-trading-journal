# Review — ANTUSDT LONG LIMIT 155.00 → WIN+2.90%

**Outcome: WIN+2.90%.** TP 159.50 touched; bracket closed the position at the target.

- **Fill:** the 155.00 bid was taken in the 11:00Z candle (low 154.89 crossed the limit), the candle overlapping `place_at` 11:06Z. Fill price 155.00. (The 12:00Z candle low 154.58 also crosses 155.00, so the fill is robust to intra-candle timing of the placement.) Fill-candle SL 151.80 not touched (low 154.89).
- **Exit:** TP 159.50 printed in the 15:00Z candle (high 159.57). No SL touch in any candle between fill and exit (lows 154.58 / 155.16 / 154.39 all above 151.80).
- **Window walked:** 11:00Z → 20:00Z (last available 1h candle at the 20:38Z stage-0 read). Graded exit at 15:00Z.
- **Booked:** (159.50 − 155.00) / 155.00 = **+2.90%** gross on one unit, per the record's price-move convention (no fees/funding).

**Why it ended:** TP touched, not a stop and not a pull. The crowd-short squeeze / range-resolution long resolved UP to the target within ~4h of the fill.

**What the tape did after the exit (context, not P&L):** ANT reversed hard from 157.74 (15:00Z close) to a 149.60 low by 19:00Z — below the 152.19 range-floor falsifier. The TP banked +2.90% before that flush; had the position been held for a "range holds" thesis it would have been stopped. The bracket, not the path, banked the money.

Venue: Aster DEX, ANTUSDT 1h. Source: /fapi/v1/klines (fetched 20:38Z), premiumIndex mark 150.83 at the read.