# Recap — EXPIRED_2026-12-26T2025Z_TAOUSDT

**TL;DR** EXPIRED, nothing held · the read was right a second time and the bid was 0.77%
too deep a second time. The market did exactly what the ticket wanted — it retraced from
190.57 — and stopped at 179.58, one and a half points above the 178.2 bid, then went back
up to 184.94. The forecast path (178.2 at 00:00Z 27 Dec, 189.5 by 15:00Z) was wrong in
shape: the market skipped the dip and is running the second half of the curve without the
entry.

`TAOUSDT 1h · LONG LIMIT 178.2 · TP 189.5 (+6.34%) / SL 174.3 (−2.19%) · R:R 2.90 ·
placed 2026-12-26T20:25Z → pulled 2026-12-27T10:00Z · P(fill) did not realise`

## Plan / predicted
`184.75 → 182.90 → 181.20 → 179.80 → 178.20 (fill, 27 Dec 00:00Z) → 177.60 → 178.10 →
179.00 → 180.20 → 181.60 → 182.90 → 184.00 → 185.20 → 186.10 → 186.90 → 187.60 → 188.20
→ 188.80 → 189.20 → 189.50 (27 Dec 15:00Z)`. A four-hour drift into the 61.8% retrace,
then a fifteen-hour climb to the supply top.

## Why (chart input)
The 26 Dec breakout hour (19:00Z, 181.99 -> 190.57 on 923 contracts, the largest hour of
the day) took out both the 19 Dec high 182.81 and the six-week ceiling 190.25 and then
gave part of it back. The bid at 178.2 was the 61.8% retrace of the day's leg and the
inside of the 177.18-179.52 afternoon shelf the breakout launched from; the stop at 174.3
sat 1.0 x ATR14(1h) below that shelf floor; the target at 189.5 just under the supply.

## What happened
The dip came — closes 186.63, 184.32, 186.87, 185.28, 184.73, 182.85, 182.18, 181.61,
180.94, 180.35 — and stopped at **179.58** in the 2026-12-27T06:00Z candle, 0.77% above
the bid. Then the 07:00Z hour closed 182.66, the next 183.10, the next 184.94: a higher
low against the 26 Dec afternoon shelf and a re-test of the 185s. The forecast's second
half was being delivered while the order that was supposed to be holding it was still
waiting for a price that never came — the 08:00Z row of the forecast said 185.20 and the
market printed 184.94. Neither terminal printed: the highest print in the ticket's life
was 189.01 (0.26% under the target) and the lowest hourly close was 180.35 (1.8% above
the invalidation).

## Right / wrong
Right: the structure. The shelf held, the breakout held, the 177.18 invalidation was never
close, and the direction of the next leg was up as written.
Wrong: the depth, again. 179.58 is 1.38 points above 178.2. This is the third consecutive
deep bid in this book that missed by less than one and a half per cent while the read was
correct: AVAXUSDT 24 Dec (bid 5.79, low 5.868, 1.35% too deep), TAOUSDT 16:00Z 26 Dec (bid
175.5, low 177.18, 0.96% too deep), and this one (bid 178.2, low 179.58, 0.77% too deep).
Three in twenty hours, all with the same signature: a retracement bid placed at a
fibonacci confluence instead of at the level the retracement actually respects.

## Right trade
Hypothetical, same candles: LONG LIMIT 179.7 (the 27 Dec low print plus a tick) → filled
in the 06:00Z candle → mark 184.94 at 09:55Z = **+2.9%** in four hours, with the 189.5
target untouched and the same 174.3 stop available. That is essentially the ticket this
run has now placed: the same idea, one and a half points higher.

## Lesson
1. **Bid the level the tape makes, not the confluence you calculated.** Three near-misses
   in a row put the fill 0.8-1.4% below the actual retracement low. Falsifiable: for the
   next five retracement bids, place the bid at (last swing low + 0.25 ATR) instead of the
   fibonacci level, and count fills and outcomes against this three-ticket bucket.
2. **A bid that misses while the target prints is the same loss as a stopped-out trade,
   with none of the evidence.** Two TAO tickets in fourteen hours have produced a 190.57
   print and a 0.77% near-miss, and zero P&L. If a third does the same, the conclusion is
   not "bid deeper" or "bid shallower" — it is that this instrument at this volatility
   does not offer a retracement entry, and the entry shape (not the depth) has to change.
3. The run walked the path honestly and the path was still wrong: the market skipped the
   first two rows of the forecast and joined it in the middle. Recorded so a later recap
   on this symbol does not read a second-half path match as a ticket that worked.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
`graphpoints.csv` `chart_prediction.svg`
