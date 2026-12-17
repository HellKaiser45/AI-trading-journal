# Recap — WIN+7.23%_2026-12-13T2248Z_ATOMUSDT
**TL;DR** WIN+7.23% · A `STOP_MARKET` on a fragile floor filled 21h45m after placement, printed `MAE −1.03%`, then reached the interior `TP 0.898` in 42h with no clock involved.

`ATOMUSDT 4h · SHORT STOP_MARKET 0.968 · TP 0.898 (+7.23%) / SL 1.034 (−6.82%) · RR 1.06 · 2026-12-13T23:00Z→ — · P(fill) 0.85 · P(TP|fill) 0.55`

## Plan / predicted
Sell the breakdown of the fragile `0.968` shelf in an HTF downtrend; target the interior demand magnet at `0.898`; invalidation above `1.034` (`+6.82%`, beyond the last lower-high).

## Why (chart input)
Price had lost the multi-day shelf and was pressing a repeatedly tested floor with the HTF slope down — a floor to sell through, not to bid.

## What happened
`STOP_MARKET 0.968` triggered `2026-12-14T20:45Z`, 21h45m after placement. The fill candle's wick to `0.978` was the whole adverse excursion (`MAE −1.03%`). Price then slid to `0.898` and the `TP` printed `2026-12-16T14:45Z` — 42h after the fill, 65h after placement, i.e. **inside the old `expire_at` but well outside the 24h `cancel_at`**. Window MFE ran on to `+8.16%` at `16:00Z` before a bounce.

## Right / wrong
Right: the resting-window problem was solved by the order type, not by a clock — a stop that is not triggered costs nothing, and it was still live at hour 21 when the floor gave way. Right: `SL` kept out of the fill-candle noise (`−1.03%` MAE against a `−6.82%` stop).

## Right trade
The executed bracket paid `+7.23%`. Anything that cancelled the order at `+24h` would have booked `EXPIRED 0.00%` − the entire move was in the second day.

## Lesson
1. Resting `STOP_MARKET` orders fill late and still pay: this one filled at hour 21.7 and won; an unfilled stop costs `$0` forever, so there is nothing to cancel.
2. Deleting `cancel_at` is worth real money on this class: a 24h cancel clock would have deleted this `+7.23%` winner.
Evidence: `review.md` `trade.toml` `outcome_candles.csv`
