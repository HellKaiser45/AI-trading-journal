# Recap — LOSS-3.40%_2026-11-23T1054Z_ZECUSDT
**TL;DR** LOSS-3.40% · SHORT LIMIT @ 795.00 was swept by a 2h stop-hunt squeeze to 902.40 (SL 822.00 hit at 13:55Z) before price collapsed to 704.82 (+11.34% window MFE).

`ZECUSDT 1h · SHORT LIMIT 795.00 · TP 765.00 (+3.77%) / SL 822.00 (−3.40%) · RR 1.11 · 2026-11-23T10:54Z→2026-11-25T10:54Z · P(fill) 0.93 · P(TP|fill) 0.69`

## Plan / predicted
Enter `SHORT LIMIT @ 795.00` inside the 44h `772–804` post-flush coil in an HTF downtrend (`-34.46%`), targeting the interior 72h VWAP at `765.00` (`+3.77%`) with `SL` at `822.00` (`-3.40%`, above the morning `816.00` wick).

## Why (chart input)
After flushing from `1,238` to `690` on Nov 21, `ZECUSDT` compressed for 44h inside `772–804` with falling coin OI (`-4.16%`) and a rejection from `816.00` at `09:00Z`.

## What happened
Filled at `795.00` on `2026-11-23T11:35Z`, dipped to a pre-exit MFE of `783.68` (`+1.42%`) at `12:45Z`, then hit a 2h short-squeeze wick to `902.40` (5d/7d VWAP `828–853` sweep) that triggered `SL 822.00` (`-3.40%`) at `13:55Z`. Immediately after peaking at `902.40` at `14:25Z`, price reversed straight down through `765.00` at `24T01:40Z` to a window low of `704.82` (`+11.34%` from entry) and closed at `724.08`.

## Right / wrong
Right: the HTF bearish thesis played out within 14h (`795.00 -> 704.82`). Wrong: selling a `LIMIT` inside a 44h coil (`795.00`) with `SL 822.00` below the 5d/7d VWAP shelf (`828–853`) left the trade exposed to an upper-wick stop hunt before the breakdown.

## Right trade
Counterfactual, same candles: Runner-up C2 (`SHORT STOP_MARKET @ 775.00` below the `772–804` coil floor, `TP 738.00`, `SL 804.00`) avoided the `902.40` upper wick and triggered on the breakdown for a `+4.77%` `WIN`.

## Lesson
1. Never place a `SHORT LIMIT` inside a coil with `SL` below the 5d/7d VWAP shelf (`828–853`); upper-boundary sweeps tag `<4%` stops before breaking down.
2. In a post-flush coil, use a breakdown `SHORT STOP_MARKET` below the coil floor (`775.00`) so upper-wick stop hunts never fill you.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
