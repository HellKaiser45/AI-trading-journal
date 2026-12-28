# Review: LOSS-2.76%_2026-12-26T0300Z_AVAXUSDT

Outcome: LOSS-2.76% — the stop-loss at 5.63 was touched and filled on the venue. The ticket was
a LONG, so the booked move is the fall from the 5.79 fill to the 5.63 exit:
(5.63 − 5.79) / 5.79 = −2.7634% gross on one unit, rounded −2.76%.

Ticket as written: LONG LIMIT 5.79, TP 6.06, SL 5.63, place_at 2026-12-26T03:00:00Z, interval 1h.
This folder is a BACKFILL (written 2026-12-27T10:00Z): the leg was opened on the venue with no
written reason and no folder; the record was reconstructed from venue data. Entry orderId
1689143389 (BUY LIMIT 5.79, qty 69, clientOrderId web_st_ZlZA1XhY1kWuHIm_x) was PLACED
2026-12-24T10:21:54.681Z and maker-FILLED 69 @ 5.79 on 2026-12-26T03:56:00.150Z, trade id
7279244, commission 0. The position was halved 69 -> 35 at 2026-12-26T20:24:46.950Z (orderId
1692304843, SELL MARKET reduceOnly, avg 5.7355, net −1.9310028 USDT, already journaled). The
remaining 35-unit ticket is what this grade closes; trade.toml has no size field.

Window walked: 2026-12-26T03:00:00Z (the fill/place_at candle) to 2026-12-28T09:00:00Z, 55
candles, step 1h (`outcome_candles.csv`, Aster fapi 1h klines fetched 2026-12-28T09:17:48Z; the
09:00Z bar was still forming at fetch — close 5.536 is the last print, not a final close). 1m
detail fetched 09:20:42Z.

Fill: the 5.79 limit was first touched in the 26 Dec 03:00Z candle (low 5.773). The fill candle
counts SL only: 5.773 > 5.63, no stop; TP not printed in it (high 5.851).

Exit: SL 5.63 first touched in the 28 Dec 02:00Z candle (low 5.621). The first 1m CONTRACT touch
of 5.63 is 02:46Z (low 5.6300 exactly); the leg's workingType is MARK_PRICE with priceProtect=true,
and the trigger fired 2026-12-28T02:51:30.200Z (fill-minute 1m bar O 5.628 H 5.628 L 5.621
C 5.621). The ~5-minute contract-touch -> mark-trigger gap is the MARK_PRICE setting doing what
it says; recorded as fact. Venue receipt: SL orderId 1692305053 (SELL STOP_MARKET 5.63,
MARK_PRICE, priceProtect=true, reduceOnly=true), 2 taker fills — 1 @ 5.6240 + 34 @ 5.6210, qty 35,
quote 196.7380, VWAP 5.621086, realizedPnl −5.91200, commission 0.07869520, net −5.99069520 USDT
(income tranIds 902907281137/138). Graded per the rules at the SL LEVEL 5.63 (−2.76%); the venue's
actual exit VWAP 5.621086 is −2.9173% from the fill; net with taker fees −5.9907 USDT. Both
numbers recorded; the booked grade is the level.

The TP: the highest print since the fill was 5.836 (27 Dec 18:00Z), 3.7% under the 6.06 target —
never touched. No candle touches both TP and SL. The TP leg 1692305023 (SELL TAKE_PROFIT_MARKET
6.06, MARK_PRICE, priceProtect=true, reduceOnly=true) shows status EXPIRED, executedQty 0,
updateTime 1798426290200 — the SAME millisecond as the SL fill. The venue auto-expired the resting
TP when the position closed. openOrders AVAXUSDT = [] at 09:17:53Z; positionRisk AVAXUSDT flat.
No orphan leg.

The 5.648 close line (the reconstructed thesis's invalidation AND the discretionary market-close
line): the first completed hourly close below 5.648 was the 28 Dec 02:00Z close 5.635, printed at
03:00Z — AFTER the 02:51:30 stop exit. The 01:00Z close 5.667 was still above it. The discretionary
line never got ahead of the bracket; the stop did the exit. The premise was being refuted in the
same bar, but the bracket was faster — so the terminal event is the SL touch, not a market close.

The horizon: the forecast ran to 28 Dec 08:00Z (TP 6.06). That moment passed with the 08:00Z
close 5.544. The ladder (5.970@00:00Z, 5.995@02, 6.020@04, 6.040@06, 6.060@08) missed at EVERY
row — actual closes 5.704 / 5.667 / 5.635 / 5.615 / 5.612 / 5.583 / 5.540 / 5.544. The
2026-12-27T22:28Z read called it "behind schedule, not refuted"; the tape answered: the base
broke. A folder never expires for being old — this one ended because its stop was touched.

Whole-position history: 69 units filled 5.79; 34 closed MARKET 5.7355 (net −1.9310028); 35 closed
at the stop (net −5.9906952). Total leg net −7.9216980 USDT, plus funding paid while held (28 Dec
00:00Z settle −0.01997466, income tranId 897193630139804460).

- 2026-12-24T10:21:54.681Z entry placed (venue); 2026-12-26T03:56:00.150Z fill 5.79 (69 units).
- 2026-12-26T20:24:46.950Z halved 69 -> 35 (net −1.9310028, booked).
- 2026-12-27T10:00Z backfill folder written (PENDING), thesis reconstructed.
- 2026-12-28T02:51:30.200Z SL 5.63 filled (35 units) -> PENDING -> LOSS-2.76%. TP leg auto-EXPIRED same ms.
- 2026-12-28T09:20Z stage 0 graded, folder renamed, review.md + recap.md written (run 2026-12-28T0913Z).
