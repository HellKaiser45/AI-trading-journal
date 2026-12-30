# Recap — BTCUSDT EXPIRED (2026-12-29, never filled)

**TL;DR** Direction right, entry never triggered: the 48800 offer waited for a bounce that never came while price broke straight down to 47715 (TP 47900 printed without a fill). Pulled, no %.

## Did the price follow the forecast?
The forecast was a failed-retest breakdown: lower highs 50666→50409→49282, a bounce into 48800–48830 supply to fade, then 47900. The tape delivered the **endpoint** (47900 printed 18:00Z, overshot to 47715.2 by 19:00Z) but skipped the **entry leg** — there was no bounce to 48800 (max high 48629.8 at 14:00Z). So the breakdown-continuation read was correct; the "bounce first, then fade" path was wrong. Again the record's signature: the endpoint is the forecast, the path is usually wrong (BTC 25-Dec WIN recap, ZEC/SOL learning pass).

## Right / wrong
- **Right:** the breakdown read (failed 49245 retest, sell-side taker flow, long-crowded top book, flat coin-OI = covering not accumulation). The discipline not to chase the low. The ±2%-band-resolved geometry (TP 47900 above the spawn floor) was clean — it just never got to spawn.
- **Wrong:** the entry type for this read. A passive SHORT LIMIT above a market that is actively breaking down assumes a retest bounce; when the read is "breakdown continues," the bounce is the thing that may not come. The 12-25 BTC WIN filled because a bounce DID come; this successor assumed the same shape and got a straight-line breakdown instead.

## Lesson (sample size attached)
1. BTCUSDT n=7, 2W/4L + 1 unfilled-expired. Still an anecdote. But the pattern across the two BTC breakdown tickets: when the market is already making new lows, a STOP_MARKET continuation entry fills on the break (ASTER 03-Dec WIN+15.70% lesson: "keep STOP_MARKET for floor failures"), whereas a passive offer above it waits for a bounce that a true breakdown denies.
2. An unfilled offer whose TP prints is a missed move, not a loss — pull it, don't let it fill later on a recovery that kills the thesis. The "never touched + own TP printed → pull" rule did its job.
3. Do not convert a missed passive entry into a chase. The next ticket should decide entry type from the read (continuation vs retest-fade), not default to a limit.

Evidence: review.md, trade.toml, outcome_candles.csv, graphpoints.csv; contrast WIN+3.21%_2026-12-25T2050Z_BTCUSDT and WIN+15.70%_2026-12-03T0929Z_ASTERUSDT.