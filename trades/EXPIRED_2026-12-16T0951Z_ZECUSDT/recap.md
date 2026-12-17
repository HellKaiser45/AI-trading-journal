# Recap — EXPIRED_2026-12-16T0951Z_ZECUSDT
**TL;DR** EXPIRED (cancelled by the per-run review) · The ticket's own `SL 623` printed 2h15m after placement while the order was untouched — the setup was void, and the entry never filled afterwards.

`ZECUSDT 1h · SHORT STOP_MARKET 592 · TP 558 (+5.85%) / SL 623 (−5.14%) · RR 1.14 · 2026-12-16T10:15Z→ — · P(fill) 0.80 · P(TP|fill) 0.50`

## Plan / predicted
Sell the breakdown of `592` into the `558` magnet; invalidation at `623`.

## Why (chart input)
`ZECUSDT` was rolling over from the `672` bounce under a falling HTF slope, with the `592` shelf as the trigger.

## What happened
The order never filled. The `SL 623` level printed at `2026-12-16T12:30Z`, 2h15m after placement, and the run's **book review** (`book_review.py`) marked the folder `CANCEL` on that price event; the folder was closed as `EXPIRED`. The window low afterwards was `593.69` — the entry was never touched, so the cancel cost nothing.

## Right / wrong
Right: the review rule acted on the level that invalidates the setup instead of on a clock. On the archive, an untouched order whose `SL` has printed filled later and lost 6 times out of 8 (`−5.77R`), while untouched orders whose `SL` never printed filled later and won 3 out of 4 (`+4.68R`).

## Right trade
No trade was the right trade here: the level that would have killed the thesis printed first, and the move never came.

## Lesson
1. Close a resting order on a **price event** (`SL` printed), never on a time event: that is what the per-run review replaced the lost `cancel_at` clock with.
2. An order resting for days on a dead setup is not free: it is the adverse-selection fill waiting to happen.
Evidence: `review.md` `trade.toml` `outcome_candles.csv`
