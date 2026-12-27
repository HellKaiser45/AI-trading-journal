# Recap — EXPIRED_2026-12-26T1600Z_TAOUSDT

**TL;DR** EXPIRED, nothing held · the price direction was right and the endpoint was
right — the forecast had TAO reaching 190.00, and it reached 190.57 — but the path was
wrong in exactly the way a resting LIMIT cannot survive: the market made the target
first and the pullback that was supposed to come before it never came. The bid at
175.5 was never touched (lowest print 177.18, 0.96% above it) and the order was pulled
4h23m after placement.

`TAOUSDT 1h · LONG LIMIT 175.5 · TP 190.00 (+8.26%) / SL 168.30 (−4.10%) · R:R 2.01 ·
placed 2026-12-26T16:02Z → pulled 2026-12-26T20:25Z · P(fill) did not realise`

## Plan / predicted
`178.00 → 177.40 → 176.90 → 176.30 → 175.80 → 175.50 (fill) → 175.90 → 176.60 →
177.40 → 178.30 → 179.20 → 180.30 → 181.60 → 182.90 → 184.00 → 185.50 → 186.90 →
188.00 → 189.20 → 190.00` — a five-hour drift down into the bid, then a nine-session
climb back to the 190 target by 27 Dec 18:00Z. Invalidated by an hourly close below
170.60, the 26 Dec breakout-retest low.

## Why (chart input)
TAO broke the 20-25 Dec base (value area 166.96-172.16, ~42% of the week's volume) at
01:00Z to 180.18, retested 170.60 at 04:00Z and held it, then built a second leg to
179.73 on rising hourly volume. The bid at 175.5 sat on the 50% retrace (175.39) of
that leg and inside the 174.6-176.7 shelf; coin-denominated open interest was building
+9.5% with price up, so the move was new longs rather than short covering. 190.00 was
placed just under the 27 Nov high, the top of the 186.88-190.31 supply band that the
19 Dec high 182.84 had failed into.

## What happened
Never filled. Over the five 1h candles walked (16:00Z → 20:00Z) the closes were
178.24, 177.80, 181.47, 188.66, 184.75 and the lowest print was **177.18** (17:00Z),
0.96% above the bid. Then the 18:00Z candle ran 177.40 → 182.20, and the 19:00Z candle
opened 181.99 and ran to **190.57** on 923.2 contracts — the largest hourly bar of the
day, 4-5x the six hours before it — taking out both the 19 Dec high 182.81 and the
27 Nov high 190.25 in a single hour. The 190.00 target printed at 19:00Z, 2h58m after
placement, with the bid still 6.5% below the market. The 20:00Z hour gave part of it
back (high 189.01, low 184.75, last 185.12). Volume and open interest were the read's
own evidence and they confirmed it; the entry was simply priced for a market that
stopped existing at 18:00Z.

## Right / wrong
Right: the read. The breakout was real, it was driven by new longs as the OI build
said, it took out the six-week ceiling at 190.25, and it printed the 190.00 target
inside three hours. The stop at 168.3 was never in danger and the invalidation at
170.60 was never touched.
Wrong: the sequence — and for a resting LIMIT the sequence is the whole ticket. The
whole ticket was a bet that TAO would retrace 1.6% before it continued; it continued
first. Being right about the level and wrong about the order of events is a
non-participation, not a win: this is the 14th unfilled LIMIT of about 60 in the
record, and the second in this book in 24 hours (AVAXUSDT, whose bid 2.5% under spot
never filled in 29.7h while its TP printed in 5.2h).
Also wrong, and not the market's fault: the ticket rested for four hours with NO
TAKE-PROFIT ORDER. The venue rejects a reduce-only limit TP against a zero position,
the placing run substituted a temporary reduce-only TAKE_PROFIT_MARKET @ 190.0, and
that order is not in the book at the 20:15Z read. Had the entry filled at 18:30Z, the
position would have been long 2.849 TAO into a 190.57 print with only a stop 4.1%
below and no upside exit at all - the exact gap the snapshot flagged.

## Right trade
Same candles: the level was right, the vehicle was wrong. If the read is "the base
breakout continues," the shape that catches it without needing a pullback does not
exist as a LIMIT — but a bid at the 18:00Z breakout bar's own low (177.22) would have
filled at 18:00Z and paid +7.5% into 190.57, and the 61.8% retrace of the finished leg
(178.21) is where the replacement ticket now sits, 3.7% under the market.
Labelled counterfactual; nothing was earned.

## Lesson
1. A limit 1.6% under spot in a market whose volume and open interest are both
   expanding is not a pullback bid, it is a bet against the expansion. The record now
   has two consecutive tickets (AVAX 5.79, TAO 175.5) where the level was right, the
   target printed, and the fill never came. Falsifiable: split the LIMIT bucket by
   "was the leg still expanding at placement" (volume + coin OI rising) against "was
   it stalling", and compare fill rate. If the expanding subset is the miss subset —
   two of two here — the entry shape should change, not the depth.
2. A resting entry is not "protected" by an exit order that only exists until someone
   checks. The bracket for a UNFILLED order has to be verified in the same read that
   verifies the order: entry present, stop present, target present. This ticket sat
   for four hours with no target and it was found by a snapshot, not by the pipeline.
3. The forecast path was a 20-point, 26-hour curve drawn to hit the target exactly on
   the last row. The market delivered the endpoint in 3 hours. A path that needs the
   price to move slowly is a second, unhidden forecast — and it is the one that was
   wrong here.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
`graphpoints.csv` `chart_prediction.svg`
