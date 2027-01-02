# Recap — TRUSTUSDT SHORT 0.06908, EXPIRED

## Did the price follow the forecast?
The decay direction was right (price dipped to 0.05972, printing the 0.0610 TP) but the entry path was wrong: the forecast expected a rally to the 0.06908 fade level to fill the short, then decay. Price never rallied to 0.06908 (high 0.06696); it dipped first, printed the TP unfilled, then bounced +12%. The ticket missed both the fill and the move.

## What was right
- No chase, no fill = no loss (EXPIRED bare).
- The resize to 0.4% (halving the cascade tail to 0.264%) was correct risk process.
- The unlock thesis was real (Jan 5, ~11% of float).

## What was wrong
- The entry was a fade ABOVE market on a dust book (median ~$9). Strategy 8 (take-bound band) harvests taker/liquidation flow inside marketTakeBound — but a $12M-cap token with an effectively empty book has no flow to harvest. The "walls" were $1.0k/$3.5k dust, not institutional. The strategy was applied to a venue where its premise does not hold.
- The fade level 0.06908 was above a market that dipped-then-bounced; a resting ask above a bouncing market never fills. The +12% bounce off 0.05972 (reclaiming 0.06672/0.06552 swing highs) was the opposite of the decay entry.
- The unlock sizing was wrong in the original thesis (1.8% of supply vs the correct ~11% of circulating) — corrected this run.

## Lesson (with sample size)
n=1. Strategy 8 needs a book with real taker flow; on dust books it is a non-trade. The TRUST archive (Dec 31 ANT/EXPIRED cluster) shows the band approach repeatedly failing to fill on thin names. Filter: require a minimum median-level notional and 24h quoteVolume before applying a take-bound band. The replacement set this run avoids dust books (NEAR deepest $34k median, ZEC $11.9k, ENA $1.2k with a real $80.7k wall) and dropped BTW ($225 median) for thinness.

## Quadrant
Right thesis direction, wrong venue/flow for the strategy, no cost. The lesson is strategy-to-venue fit (band needs flow) and entry mechanism (fade above a bouncing market misses).