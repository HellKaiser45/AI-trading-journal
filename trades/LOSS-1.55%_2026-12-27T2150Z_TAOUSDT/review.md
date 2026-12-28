# Review: LOSS-1.55%_2026-12-27T2150Z_TAOUSDT

Outcome: LOSS-1.55% (PAPER) — the stop-loss at 178.40 was touched on the tape. The ticket was a
LONG, so the booked move is the fall from the 181.20 paper fill to the 178.40 exit:
(178.40 − 181.20) / 181.20 = −1.5453% gross on one unit, rounded −1.55%. This is a PAPER grade:
the venue is FLAT — the 181.2 bid was NEVER PLACED (prior-cycle signature failure), so there is
no venue fill, no venue exit, and no realized PnL. The record carries a paper fill at 181.2 and
grades it against the candles per record-format.

Ticket as written: LONG LIMIT 181.20, TP 190.00, SL 178.40, place_at 2026-12-27T21:50:00Z,
interval 1h. fill_price 181.20 was added by the director's signed stage-4/5 update (~23:37Z) on
the 23:00Z bar touch. Levels were NOT amended after the fill (thesis contract); the 178.40 stop
stood as written — the twice-rejected 0.44-ATR cushion, kept so the paper grade answers the defect
honestly.

Window walked: 2026-12-27T21:00:00Z (the candle overlapping place_at) to 2026-12-28T09:00:00Z,
13 candles, step 1h (`outcome_candles.csv`, Aster fapi 1h klines fetched 2026-12-28T09:17:48Z; the
09:00Z bar was still forming at fetch — close 175.44 is the last print, not a final close). 1m
detail fetched 09:17:49Z (617 bars since 23:00Z).

## The director-signed gate, applied with the pre-committed print

The s4_update gate: "when the 23:00Z bar closes at 00:00Z — IF it closes >= 179.5, a venue
placement may be considered ONLY as a NEW recorded decision with SL 174.70 (R:R 1.35); IF it
closes < 179.5 the premise is REFUTED — next stage 0 closes the paper ticket at market (EXPIRED±%)
naming the 23:00Z close."

- The 23:00Z bar close (prints 00:00Z) = **181.80** (1h kline O 182.06 H 182.70 L 179.11 C 181.80;
  cross-checked by aggregating the 60 x 1m bars of that hour — exact match).
- 181.80 >= 179.5 -> the premise was NOT refuted at the gate moment. The **>=179.5 branch fires**;
  the <179.5 expiry branch did NOT fire.
- GATE DELAY, named honestly: the gate was due 00:00Z; this run started 09:13Z (fetches
  09:17–09:20Z) — ~9h13m late. The pre-committed 00:00Z print (181.80) is used as the gate moment,
  not any later price. The delay did not change the gate's answer (the print is fixed); it only
  means the desk applying it is late.

## The paper walk and the grade

- Fill: the 181.2 bid was first touched at 23:11Z (1m low 180.58); 33 x 1m bars <= 181.2 in the
  23:00Z hour. The fill candle counts SL only: 23:00Z low 179.11 > 178.40 — no stop in the fill
  candle; TP 190 not printed in it either (high 182.70).
- After the fill: TP 190.0 NEVER touched (max high 182.90 at 00:00Z; zero 1m bars >= 190). SL 178.40
  first touched 28 Dec 04:20Z (1m bar O 178.56 H 178.56 L 178.36 C 178.44), inside the 04:00Z 1h
  bar (low 177.69, close 179.01). No candle touches both TP and SL.
- Grade: SL touched -> LOSS at the SL level 178.40, paper exit 28 Dec 04:20Z (1m touch) / 04:00Z
  bar. (178.40 − 181.20)/181.20 = −1.55%.

## How the gate and the grading rules interact

The gate kept the paper ticket ALIVE at 00:00Z (close 181.80 >= 179.5). The as-written SL then took
it out at 04:20Z — BEFORE any new stage-4 decision existed (this run is the first desk since the
gate). So the ticket is terminal by its OWN BRACKET, not by the gate's expiry branch (which never
fired). The >=179.5 branch's pre-committed option — a NEW venue ticket with SL 174.70 ONLY — is
MOOT: no live paper ticket remains, so there is nothing to flag for stage 4. The idea's own
invalidation (1h close < 179.5) first printed on the SAME 04:00Z bar (close 179.01, prints 05:00Z),
after the SL touch — the stop and the premise-death are one event, and the stop is the grade.

Counterfactual (record, not grade): the pre-committed alternative SL 174.70 would ALSO have been
taken — the 07:00Z bar low 174.00 — at (174.70 − 181.20)/181.20 = −3.59%. The wider cushion would
have lost MORE, not saved the ticket; the premise (breakout continuation to 190) was wrong
overnight as BTC rolled −3%. TAO last 175.44 (09:12:20Z ticker) sits below both stops. On THIS
ticket the tight cushion lost less — one instance, not a rule; the direction failure dominated the
cushion debate.

## Venue re-confirmed flat this run

positionAmt 0.0000 (positionRisk 09:17:52Z), openOrders TAOUSDT = [] (09:17:53Z), userTrades
TAOUSDT since 27 Dec 22:00Z = [] (09:17:55Z). The bid was never placed; no venue action and no
execution flag for TAO. The 24h ticker (closeTime 09:12:20.650Z): last 175.440, −4.105%, high
189.350, low 174.000.

- 2026-12-27T21:50:00Z ticket written (IDEA -> PENDING); venue NOT placed (signature failure).
- 2026-12-27T23:11Z paper fill 181.2 (23:00Z bar touch); fill_price added ~23:37Z by director.
- 2026-12-28T00:00Z gate print 181.80 >= 179.5 -> premise alive, >=179.5 branch.
- 2026-12-28T04:20Z SL 178.40 touched -> PENDING -> LOSS-1.55% (paper).
- 2026-12-28T09:20Z stage 0 applied the gate, graded, renamed, review.md + recap.md written (run 2026-12-28T0913Z).
