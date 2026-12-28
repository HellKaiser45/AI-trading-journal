# Review: WIN+3.21%_2026-12-25T2050Z_BTCUSDT

Outcome: WIN+3.21% — the take-profit at 48,300 was touched and filled on the venue. The ticket
was a SHORT, so the booked move is the fall from the 49,900 fill to the 48,300 exit:
(49,900 − 48,300) / 49,900 = +3.2064% gross on one unit, rounded +3.21%.

Ticket as written: SHORT LIMIT 49,900, TP 48,300, SL 50,720, place_at 2026-12-25T20:53:32Z,
interval 1h. Entry orderId 35587827053 placed on the venue 2026-12-25T21:05:33.678Z (+12m02s
after place_at), maker fill 2026-12-25T21:38:24.200Z @ 49,900, trade id 152822254, commission 0.
fill_price 49,900 matches the venue to the tick.

Window walked: 2026-12-25T20:00:00Z (the candle overlapping place_at) to 2026-12-28T09:00:00Z,
62 candles, step 1h (`outcome_candles.csv`, Aster fapi 1h klines fetched 2026-12-28T09:17:47Z;
the 09:00Z bar was still forming at fetch — its close 48,201.7 is the last print, not a final
close). 1m detail fetched 09:17:49Z for the touch minute.

Fill: the 49,900 limit was first touched in the 25 Dec 21:00Z candle (high 50,060.0). The fill
candle counts SL only: 50,060.0 < 50,720, no stop; TP not printed in it either (low 49,373.1).

Exit: TP 48,300 first touched in the 28 Dec 04:00Z candle (low 48,225.4). The first 1m bar at or
below 48,300 is 04:09Z (O 48,468.9 H 48,468.9 L 48,267.0 C 48,404.8) — the touch minute and the
fill minute are the same. Venue receipt: TP orderId 35589290072 (BUY LIMIT 48,300, reduceOnly,
CONTRACT_PRICE, priceProtect=false) status FILLED, executedQty 0.010, avgPrice 48,300.0000,
updateTime 1798430971150 = 2026-12-28T04:09:31.150Z; trade id 152918482, maker=true, commission 0,
realizedPnl +16.00000000 USDT (income tranId 90031152918482). No earlier candle touched 48,300
(02:00Z low 48,426.0; 03:00Z low 48,415.1). Graded per the rules as a fill at the TP level; the
venue fill equals that level exactly.

The stop: the highest print of the whole walk was 50,409.2 (27 Dec 17:00Z), 0.61% under the
50,720 stop — never touched. No candle touches both TP and SL. The SL leg 35589290073 (BUY
STOP_MARKET 50,720, reduceOnly=true) shows status EXPIRED, executedQty 0, updateTime
1798430971150 — the SAME millisecond as the TP fill. The venue auto-expired the reduce-only stop
when the position closed. openOrders BTCUSDT = [] at 09:17:52Z; positionRisk BTCUSDT flat. There
is no orphan leg and nothing to cancel: the run brief's concern (a leftover non-reduce-only BUY
STOP above market that could later open a long) is refuted by the venue's own answer — the leg
was reduceOnly=true and is EXPIRED.

Falsifiers, as written at placement: "an hourly close above 50,666.6, or a reclaim of 49,900
that holds." The 50,666.6 close never printed (highest completed hourly close 50,183.7, 27 Dec
18:00Z). The 49,900 reclaim fired twice and failed twice (25–26 Dec, four closes; 27 Dec
17:00–19:00Z, three closes), and the third attempt — the 27 Dec 22:16Z wick 49,906.2 — failed on
the 22:00Z close 49,547.7. That failed third reclaim was the number the director's 23:37Z KEEP
decision named; the TP printed ~4.5h later. The premise was wounded twice, never refuted, and
paid.

Funding while held (this window): +0.01575829 USDT received at the 28 Dec 00:00Z settle (income
tranId 897193629762319660). Venue net on the position: +16.00 realized, zero commissions (maker
on both legs).

Sequence: fill 25 Dec 21:38Z → two reclaim wounds 25–27 Dec → higher high 50,409.2 against the
short 27 Dec 17:00Z → third reclaim fails 22:00Z close 49,547.7 → slide 23:00Z onward (close
49,245.4) → TP 28 Dec 04:09:31Z. Post-exit the tape ran to 47,659.2 (28 Dec 07:45Z 1m low),
1.33% below the exit — the forecast ended at TP; the market gave more.

- 2026-12-25T20:53:32Z ticket written; 21:05:33.678Z placed; IDEA -> PENDING.
- 2026-12-25T21:38:24.200Z fill 49,900.
- 2026-12-28T04:09:31.150Z TP 48,300 filled -> PENDING -> WIN+3.21%. SL leg auto-EXPIRED same ms.
- 2026-12-28T09:20Z stage 0 graded, folder renamed, review.md + recap.md written (run 2026-12-28T0913Z).
