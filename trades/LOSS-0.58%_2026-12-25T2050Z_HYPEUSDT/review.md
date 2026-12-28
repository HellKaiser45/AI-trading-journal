# Review: LOSS-0.58%_2026-12-25T2050Z_HYPEUSDT

Outcome: LOSS-0.58% — the stop-loss at 68.30 was touched and filled on the venue. The ticket was
a LONG, so the booked move is the fall from the 68.70 fill to the 68.30 exit:
(68.30 − 68.70) / 68.70 = −0.5822% gross on one unit, rounded −0.58%.

Ticket as written: LONG LIMIT 68.70, TP 70.90, SL 68.30, place_at 2026-12-25T20:53:27Z,
interval 1h. The SL was trailed 67.30 -> 68.30 on the venue at 2026-12-26T20:25:14.269Z (new leg
2946406531) / 20:25:16.400Z (old leg 2945264683 canceled); trade.toml was corrected to 68.30 in
the 2026-12-27T1000Z run. Entry orderId 2943837290 placed 2026-12-25T21:05:31.276Z (+12m04s after
place_at), maker fill 2026-12-26T04:07:20.700Z @ 68.70, trade id 24475868, commission 0.
fill_price 68.70 matches the venue exactly.

Window walked: 2026-12-25T20:00:00Z (the candle overlapping place_at) to 2026-12-28T09:00:00Z,
62 candles, step 1h (`outcome_candles.csv`, Aster fapi 1h klines fetched 2026-12-28T09:17:47Z;
the 09:00Z bar was still forming at fetch — close 67.856 is the last print, not a final close).
1m detail fetched 09:20:42Z for the touch minute.

Fill: the 68.70 limit was first touched in the 26 Dec 04:00Z candle (low 68.506). The fill candle
counts SL only: 68.506 is above both the then-standing 67.30 and the later trailed 68.30 — no
stop under either version; TP not printed in it (high 68.910).

Exit: SL 68.30 first touched in the 28 Dec 05:00Z candle (low 68.168). The first 1m bar at or
below 68.30 is 05:17Z (O 68.547 H 68.556 L 68.252 C 68.298) — touch minute = fill minute. Venue
receipt: SL orderId 2946406531 (SELL STOP_MARKET 68.30, CONTRACT_PRICE, priceProtect=false,
reduceOnly=true) triggered 2026-12-28T05:17:55.150Z; 10 taker fills 68.30000 -> 68.25200, total
qty 7.27, quote 496.31244, VWAP 68.268561, realizedPnl −3.13656, commission 0.19852494, net
−3.33508494 USDT (income tranIds 9437024501483–92). Graded per the rules at the SL LEVEL 68.30
(−0.58%); the venue's actual exit VWAP 68.268561 is −0.6280% from the fill — slippage 0.0314
(0.046%) below the stop, and with taker fees the net is −3.335 USDT. Both numbers are recorded;
the booked grade is the level, the venue fact sits beside it.

The TP: the highest print of the whole walk was 70.65 (27 Dec 19:00Z), 0.25 (0.35%) under the
70.90 target — never touched. No candle touches both TP and SL. The TP leg 2945264682 (SELL
LIMIT 70.90, reduceOnly=true) shows status EXPIRED, executedQty 0, updateTime 1798435075150 —
the SAME millisecond as the SL fill. The venue auto-expired the resting TP when the position
closed. openOrders HYPEUSDT = [] at 09:17:53Z; positionRisk HYPEUSDT flat. No orphan leg.

The discretionary line: the 2026-12-27T09:55Z read set "an hourly close below 68.50 exits at
market ahead of the 68.30 stop." It never got ahead of the stop — the last completed close before
the trigger was 68.742 (04:00Z); the 05:00Z close 68.442 printed at 06:00Z, AFTER the 05:17:55
exit. The read's own falsifier "hourly close below 67.18" never printed even post-exit (07:00Z
low 67.194, close 67.909). The stop, not the discretionary line and not the falsifier, did the
exit — exactly as the director's 23:37Z keep specified ("a 68.50 close or the 68.3 stop exits").

Funding while held (this window): +0.00424768 USDT at the 28 Dec 00:00Z settle and +0.01573610
at 04:00Z (income tranIds 897193631691696920 / 897797610544951920).

Trail counterfactual: under the ORIGINAL 67.30 stop, the 07:00Z bar (low 67.194) would have
taken it out at (67.30 − 68.70)/68.70 = −2.04%. The 26 Dec trail converted a −2.04% loss into
−0.58% and exited ~2h earlier. The trail is the thing that worked.

- 2026-12-25T20:53:27Z ticket written; 21:05:31.276Z placed; IDEA -> PENDING.
- 2026-12-26T04:07:20.700Z fill 68.70.
- 2026-12-26T20:25:14.269Z SL trailed 67.30 -> 68.30.
- 2026-12-28T05:17:55.150Z SL 68.30 filled -> PENDING -> LOSS-0.58%. TP leg auto-EXPIRED same ms.
- 2026-12-28T09:20Z stage 0 graded, folder renamed, review.md + recap.md written (run 2026-12-28T0913Z).
