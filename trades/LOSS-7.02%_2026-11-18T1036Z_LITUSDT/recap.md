# Recap — LOSS-7.02%_2026-11-18T1036Z_LITUSDT
**TL;DR** LOSS-7.02% · Counter-trend LONG LIMIT @ 2.83237 stalled at 2.9895 (+5.55% MFE, 0.28% shy of TP 2.99802) before a −24.16% HTF bear flush swept SL 2.63359.

`LITUSDT 1h · LONG LIMIT 2.83237 · TP 2.99802 (+5.85%) / SL 2.63359 (−7.02%) · RR 0.83 · 2026-11-18T10:40Z→2026-11-25T10:40Z · P(fill) 0.96 · P(TP|fill) 0.64`

## Plan / predicted
Enter an oversold mean-reversion `LONG LIMIT @ 2.83237` targeting the upper rebound shelf at `2.99802` (`+5.85%`) with a `3.0× ATR` stop at `2.63359` (`-7.02%`) over a 7-day window.

## Why (chart input)
After a `>15%` 120h drawdown and `+8%` bounce inside a synchronized bear trend (`median -30.4%` from 720h highs), the setup bet on a secondary mean-reversion leg toward `3.00`.

## What happened
Filled at `2.83237` on `2026-11-18T11:00Z` (20m after placement). Price rallied to a pre-exit MFE of `2.9895` (`+5.55%`, just `0.28%` below `TP 2.99802`) at `2026-11-19T14:15Z`, then rolled over with the Nov 20–21 crypto selloff, hitting `SL 2.63359` (`-7.02%`) at `2026-11-20T02:30Z` on its way to a window low of `2.1481` (`-24.16%` MAE at `21T04:00Z`) and expiry close of `2.3077`.

## Right / wrong
Right: the immediate bounce from `2.83237` to `2.9895` (`+5.55%`) materialized as forecast. Wrong: placing `TP` at the outer `2.99802` wick (`1.00×` target) instead of scaling `TP` inward to `0.70×–0.75×` (`~2.952`) turned a `+5.55%` move into a `-7.02%` stop-out once the HTF bear trend resumed.

## Right trade
Counterfactual, same candles: an interior `TP` at `2.9550` (`+4.33%`, `0.74×` of the outer target) would have banked a `+4.33%` `WIN` on `2026-11-19T13:30Z`; a trend-aligned `SHORT` from `2.9895` to `2.1481` paid `+28.15%`.

## Lesson
1. Scale `TP` to `0.70×–0.75×` of the outer structure: `2.9895` missed `2.99802` by `0.28%` before reversing `-24.16%`.
2. Counter-trend longs in a synchronized bear market (`RR 0.83`) face severe left-tail continuation risk (`-24.16%` MAE); trade with the dominant HTF trend.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
