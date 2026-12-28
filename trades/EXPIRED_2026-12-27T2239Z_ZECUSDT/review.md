# Review: EXPIRED_2026-12-27T2239Z_ZECUSDT

Outcome: EXPIRED (bare, no %) — the resting SHORT LIMIT offer at 810.00 was never filled and is
expired by stage-0 judgment under the ticket's own pre-committed MISS CONDITION. The order was
never touched, so there is no fill, no exit, and no PnL to book. A ticket that never filled and
was pulled is EXPIRED and carries no percentage (record-format).

Ticket as written: SHORT LIMIT 0.500 @ 810.00, TP 743.80, SL 848.00, place_at
2026-12-27T23:37:14Z, interval 1h, 5x cross. Placed on the venue 2026-12-27T23:50:48.200Z via
place_strategy_order: strategyId 40103034, clientStrategyId ZEC-20261227T2239Z, OTOCO, WORKING,
failureCode 0. Entry orderId 3045943463 (SELL LIMIT 810, qty 0.500, GTC). TP/SL legs PENDING
(orderId 0), spawn ONLY on entry fill (MARK_PRICE + priceProtect, closePosition=true, mutual-cancel).

Window walked: 2026-12-27T23:00:00Z (the candle overlapping place_at) to 2026-12-28T09:00:00Z,
11 candles, step 1h (`outcome_candles.csv`, Aster fapi 1h klines fetched 2026-12-28T09:17:48Z —
CREATED this run, the folder had none; the 09:00Z bar was still forming at fetch, close 780.07 is
the last print, not a final close). 1m detail fetched 09:17:49Z (588 bars since 23:30Z).

## Venue state this run (read-only, 09:17Z)

- Entry orderId 3045943463: status NEW, executedQty 0, avgPrice 0 — UNFILLED (get_order 09:17:54Z).
  openOrders ZECUSDT = exactly that one entry (09:17:53Z); its updateTime reads 1798441202650 =
  07:00:02.650Z with status still NEW / executedQty 0 — a timestamp update with NO fill (userTrades
  [] confirms); the cause of the updateTime advance is not diagnosed here.
- get_strategy_open_order(OTOCO, 40103034): strategyStatus WORKING; entry sub1 NEW; TP sub2 + SL
  sub3 PENDING, orderId 0. The PENDING exits are spawn-on-fill BY DESIGN — the entry never filled,
  so nothing was due to spawn. This is NOT a missing-protective-leg defect.
- userTrades ZECUSDT since 23:00Z = [] (09:17:55Z); positionRisk ZEC flat. No fill of any kind.

## The miss-condition judgment (delegated to this stage 0 by s4_falsifier)

The pre-committed condition: "if 787.14 breaks BEFORE any bounce to 810, the offer misses while
the move runs — next stage 0 EXPIRES the resting order naming the break (bare EXPIRED, no %)."
Walked the 1m tape since the 23:33Z break:

1. 787.14 broke at 23:33Z (1m low 785.55, O 790.00 C 788.15) BEFORE any bounce to 810. NO 1m bar
   >= 810 anywhere since placement — max high since the break = 799.44 at 01:06Z, 1.31% below the
   offer. (The 22:16Z bounce to 811.68 predates the ticket.)
2. The break was RECLAIMED 23:34–23:36Z (1m closes 787.76 / 790.11 / 792.00). As of last cycle the
   move had NOT run — which is why the judgment was correctly deferred to this stage 0.
3. Since then the reclaim FAILED: max bounce 799.44 (01:06Z) / 798.40 (03:00Z bar high) — never
   near the 808–814 supply, let alone 810. The 02:00Z hourly close 786.01 printed BELOW the floor;
   05:00Z close 784.39; then the move RAN: 06:00Z low 773.28, 07:00Z low 766.44 (1m 07:48Z) =
   2.63% below the floor, 5.38% below the offer, through the thin 770–787 book the forecast named.
   SIX hourly closes below 787.14 since 02:00Z (02:00Z 786.01, then 05:00Z–09:00Z five in a row:
   784.39/778.77/775.68/781.01/780.07 forming); the 03:00Z/04:00Z relief bounces (closes
   797.00/788.16, highs 798.40/796.94) stayed far below 810. Last 779.37 (ticker closeTime
   09:17:46.950Z).

The forecast's bounce-to-810-by-02:00Z leg NEVER occurred; its break-by-07:00Z leg occurred EARLY
(02:00Z close). The condition is SATISFIED: the offer missed while the move ran. EXPIRE the resting
order, bare EXPIRED, naming the 23:33Z break of 787.14 (785.55) and the run to 766.44 (07:48Z).

This is NOT a falsifier-stop: the primary falsifier (1h close above 836.22) never printed; the
direction was RIGHT — price is 30.63 below the offer at expiry, and a fill would be +3.78% open at
779.37. The miss is the ENTRY SEQUENCE, not the read. It is exactly the priced miss the director
accepted in s4_dissent ("a miss is mandate-permitted absence — the live BTC short already carries
the risk-off bet, so a missed ZEC fill is not a lost edge, it is the fund staying out at a bad
price"), and the 14 Dec / 28 Oct pattern stage 3 named.

## Execution flag (this desk cancels NOTHING — non-goal)

Cancel entry orderId 3045943463 / strategyId 40103034 (clientStrategyId ZEC-20261227T2239Z, OTOCO
WORKING). TP/SL sub-orders are PENDING (orderId 0); cancelling the entry should dissolve the OTOCO.
Execution desk to verify post-cancel: openOrders ZECUSDT = [] and strategy no longer WORKING
(get_strategy_history_order). Flagged in docs/runs/2026-12-28T0913Z/book_review.md. The offer now
rests 3.9% above market; a later bounce to 810 would fill it inside possibly-reclaimed structure —
the stale-trigger risk the 18 Dec / 16 Dec lessons name.

- 2026-12-27T23:37:14Z ticket written; 23:50:48.200Z placed (OTOCO 40103034); IDEA -> PENDING.
- 2026-12-27T23:33Z 787.14 broke (785.55), reclaimed 23:34–23:36Z — judgment deferred to this stage 0.
- 2026-12-28T02:00Z hourly close 786.01 below floor; 07:48Z low 766.44 — the move ran, no bounce to 810.
- 2026-12-28T09:20Z stage 0 applied the miss condition -> PENDING -> EXPIRED (bare). trade.toml
  UNCHANGED (no fill_price — never filled). review.md + recap.md written; cancel flagged for execution.
