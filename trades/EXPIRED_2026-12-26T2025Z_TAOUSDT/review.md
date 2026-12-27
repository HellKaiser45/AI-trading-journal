# Review: EXPIRED_2026-12-26T2025Z_TAOUSDT

Outcome: EXPIRED (the resting order was pulled; nothing was ever held, so the folder
carries no percentage and counts in no sum).

Reason: the pullback the ticket was priced for arrived and stopped 0.77% short of the bid.
The LONG LIMIT at 178.2 was never touched — the lowest print on the venue between
placement and this read was **179.58**, in the 2026-12-27T06:00Z candle — and the market
then turned and is now 3.8% above the bid at 184.94. The bid was a bet that the 61.8%
retrace of 170.57 -> 190.57 (178.21) would be reached; the retrace stopped at 179.58, one
and a half points above it, and the breakout re-asserted instead.

What has NOT happened, and is recorded so the next read does not misread this as a
refutation of the idea: the target 189.5 never printed (highest print in the ticket's life
189.01, 0.26% short), and the read's own invalidation — an hourly close below 177.18 —
never printed either (lowest hourly close 180.35). The read was not refuted. It was
mis-sequenced, which for a resting bid is the same thing.

Window: 2026-12-26T20:00:00Z to 2026-12-27T09:00:00Z, 14 candles, step 1:00:00
(`outcome_candles.csv`, Aster fapi 1h klines, fetched 2026-12-27T09:55Z). Interval 1h.

Fill: none. Closest print 179.58 (27 Dec 06:00Z), 0.77% above the 178.2 bid.

Exit: none. The stop at 174.3 and the target at 189.5 rested the whole time as orphans
with no position behind them and are cancelled with the entry.

Orders as left by the last verified venue read (2026-12-26T20:12Z snapshot; no
authenticated read in this run): entry 609197273 BUY LIMIT 2.80 @ 178.20; SL 609197349
STOP_MARKET SELL reduce-only 2.80 @ 174.30; TP 609197412 TAKE_PROFIT_MARKET SELL
reduce-only 2.80 @ 189.50.

Sequence observed, hour by hour (Aster, close): 186.63 -> 184.32 -> 186.87 -> 185.28 ->
184.73 -> 182.85 -> 182.18 -> 181.61 -> 180.94 -> 180.35 -> 180.61 -> 182.66 -> 183.10 ->
184.94. The market gave back 190.57 -> 179.58 over the first ten hours of the ticket's
life, closed the 06:00Z hour back above 180, and then ran to 184.94 — a higher low at
179.58 and a re-test of the 185s.

- 2026-12-26T20:25:00Z IDEA -> PENDING: limit order placed on the venue.
- 2026-12-27T10:00:00Z PENDING -> EXPIRED: the bid was never touched (lowest print 179.58,
  0.77% above it) and the market moved 3.8% away from it. Entry 609197273, the orphan SL
  609197349 and the orphan TP 609197412 pulled; replaced in the same run by
  PENDING_2026-12-27T1000Z_TAOUSDT, re-priced UP to 179.7 (the 27 Dec low print plus
  twelve cents) with the same 174.3 stop and the same 189.5 target.
