# Recap — EXPIRED-3.82%_2026-12-08T1004Z_BNBUSDT
**TL;DR** EXPIRED−3.82% · Breakdown fired into a defended base during a BTC squeeze; the 13:12Z close-now decision (−3.2%) was not executed and expiry booked −3.82%.

`BNBUSDT 1h · SHORT STOP_MARKET 443.6 · TP 411.2 (+7.31%) / SL 471.3 (−6.24%) · RR 1.17 · 08T10:22Z→09T19:00Z · P(fill) 1.00 · P(TP|fill) 0.00`

## Plan / predicted
Trigger short below the twice-tested 444.55/444.57 floor, TP 411.2 interior 0.72x toward the 398.55 flush low, SL above the 468.93 bounce high and 48h VWAP, expiry one hour before FOMC. Study H32 EV +1.29, median fill 12h.

## Why (chart input)
Descending 48h compression under lower highs, coin OI −4.3% from the bounce top, retail 69% / top traders 73.5% long — squeeze fuel judged to be on the downside.

## What happened
Filled 14:45Z at 443.6 (4h23m). MFE +1.46% (437.11, Dec 8 16:04Z). Then the market-wide bid took BNB to 467.32 (Dec 9 15:36Z): MAE −5.35%, SL 471.3 survived by 3.98. Neither level printed; expiry close 460.56 → −3.82%. A 13:12Z JEV close-now decision (0.96) at mark 457.73 (−3.19%) was advised but not executed.

## Right / wrong
Right: the envelope held — SL was never swept, and the trigger only filled on a real break. Wrong: gate (h) materialized — BTC +5.4%/24h squeeze made the "fragile floor" a defended base; TP sat −10% away, unreachable in the remaining window.

## Right trade
Counterfactual, same candles: executing the 13:12Z close at ~457.7 saves 0.64pp. The candles actually paid the LONG side: 437.11 → 460.56 expiry close = +5.4%.

## Lesson
1. Third confirmation of the SOL/BNB rule: a breakdown short against a market-wide squeeze is adverse selection — gate floor-break triggers on the BTC compass (BTC was already +4.5% at the 13:05Z audit).
2. A close-now decision is only worth its price if executed: advisory −3.19% vs booked −3.82%; the journal has no early-close edge, so the manual close must happen on the UI.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
