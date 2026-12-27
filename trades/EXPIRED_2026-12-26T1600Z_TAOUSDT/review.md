# Review: EXPIRED_2026-12-26T1600Z_TAOUSDT

Outcome: EXPIRED (the resting order was pulled; nothing was ever held, so the folder
carries no percentage and counts in no sum).

Reason: the order was never touched and its own TP already printed. The LONG LIMIT at
175.5 was never reached - the lowest print on the venue (Aster 1h) between placement
and this read was 177.18 in the 17:00Z candle, 0.96% above the bid - while the 190.00
target was traded through at 19:00Z, when the same candle ran to a high of 190.57. A
target that prints before the entry is a bracket that has already paid out to nobody.

Window: 2026-12-26T16:00:00Z to 2026-12-26T20:00:00Z, 5 candles, step 1:00:00
(`outcome_candles.csv`, Aster fapi 1h klines).

Interval: 1h.

Fill: none. The limit at 175.5 was never touched. The closest the market came was
177.18, in the 17:00Z candle.

Exit: none. No position was opened, so no TP and no SL could fill; the reduce-only
STOP_MARKET at 168.3 rested the whole time as an orphan with no position behind it and
is cancelled with the entry.

Bracket as observed on the venue at 20:15Z: entry BUY LIMIT 175.5, orderId 608724158,
executedQty 0.0000, avgPrice 0.0 - NEW; SL STOP_MARKET SELL reduce-only 2.849 @ 168.3,
orderId 608724470, NEW. NO TAKE-PROFIT ORDER WAS PRESENT. The temporary reduce-only
TAKE_PROFIT_MARKET @ 190.0 that the placing run attached at 16:03Z (orderId 608725727)
is not in the book any more, so for the four hours this ticket rested it had a stop and
no target. That is the one structural defect of this ticket and it is written down here
rather than smoothed over: a resting entry whose exit order has silently disappeared is
worse than a resting entry that never had one, because the second read assumes it is
there.

Sequence observed, hour by hour (Aster, close): 178.24 -> 177.80 -> 181.47 -> 188.66
-> 184.75. The market never went back into the 177.18-179.52 shelf the entry was
anchored in; it went the other way, and it did it on the largest hourly volume of the
day (923.2 contracts in the 19:00Z candle against 173-706 in the six hours before).

- 2026-12-26T16:02:11Z IDEA -> PENDING: limit order placed on the venue.
- 2026-12-26T20:25:00Z PENDING -> EXPIRED: the order was never touched (lowest print
  177.18, 0.96% above the 175.5 bid) and its own TP at 190.00 already printed (high
  190.57 at 19:00Z). Entry 608724158 and the orphan SL 608724470 pulled; replaced in
  the same run by PENDING_2026-12-26T2025Z_TAOUSDT, re-priced to where the market is.
