# Review: WIN+3.26%_2026-12-25T2050Z_SOLUSDT

Outcome: WIN+3.26% — the take-profit at 59.45 was touched. The ticket was a SHORT, so the
booked move is the fall from the 61.45 fill to the 59.45 exit.

Ticket as written: SHORT LIMIT 61.45, TP 59.45, SL 62.70, placed 2026-12-25T20:53:29Z.
The venue's protective stop had been trailed 62.70 -> 61.90 at 2026-12-26T20:45Z (see the
2026-12-26T2025Z book-review run); the trail was never written back into this folder's
trade.toml, which still carries the original 62.70. The exit was the TP, so the grade is
unaffected either way, and the discrepancy is recorded here rather than edited away.

Window: 2026-12-25T20:00:00Z to 2026-12-27T09:00:00Z, 38 candles, step 1:00:00
(`outcome_candles.csv`, Aster fapi 1h klines, fetched 2026-12-27T09:55Z). Interval 1h.

Fill: the 61.45 limit was touched in the 2026-12-25T22:00Z candle — five hours before the
forecast expected it, in a bar that ran up into the bid and closed 61.05.

Exit: TP 59.45 touched in the 2026-12-27T02:00Z candle (low 59.38), the target printed
for the second time to the tick in the 03:00Z candle (low 59.45 exactly). Graded per the
rules as a fill at the TP level.

Booked: (61.45 - 59.45) / 61.45 = +3.26% gross on one unit. On the venue's 8.13 SOL that
is 8.13 x 2.00 = +16.26 USDT before fees.

The stop: the highest print after the fill was 61.83, in the 2026-12-25T22:00-23:00Z bars.
The original 62.70 stop was never in danger (1.9% above the highest print of the trade);
the trailed 61.90 stop that replaced it at 20:45Z on 26 Dec sat 0.07 above that print and
was never touched.

Sequence observed, hour by hour (Aster, close): 60.98 -> 61.05 -> 59.70 -> 59.80 -> 60.02
-> 60.29 -> 59.92 -> 59.95 -> 59.70 -> 59.53 (low 59.38) -> 59.80 … The market spent 22
of the 28 hours between the fill and the exit inside 59.6-60.6 and delivered the whole
3.26% in the final two hours.

Orphan order: the venue stop at 61.90 (orderId 5570537758, STOP_MARKET BUY reduce-only
8.13) cannot be filled by the TP — it is a separate order and stayed in the book with no
position behind it. Cancelled at 2026-12-27T10:00Z. A reduce-only stop on a flat position
cannot open one, so the orphan was harmless; it is still a hole in the book that the next
read would have had to explain.

- 2026-12-25T20:53:29Z IDEA -> PENDING: limit order placed on the venue.
- 2026-12-25T22:00:00Z fill 61.45 (candle overlapping the fill; the TP of the fill candle
  does not count and none printed).
- 2026-12-27T02:00:00Z TP 59.45 touched -> PENDING -> WIN+3.26%.
