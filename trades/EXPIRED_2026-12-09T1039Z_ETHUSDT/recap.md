# Recap — EXPIRED_2026-12-09T1039Z_ETHUSDT
**TL;DR** EXPIRED $0 · Cancelled unfilled post-FOMC: the triangle ceiling broke UPWARD to 1540.91, SL 1478 fell inside the day envelope, crowd 1400-dip odds halved — the $0 asymmetry worked.

`ETHUSDT 1h · SHORT STOP_MARKET 1398 · TP 1318 (+5.72%) / SL 1478 (−5.72%) · RR 1.00 · 09T10:45Z→cancelled 09T21:10Z (expiry was 11T10:00Z) · P(fill) 0.00`

## Plan / predicted
Breakdown short 3.95 under the 4-touch descending-triangle floor (1401.80/1410.29/1406.65/1401.95), SL above the lower-high ladder + 168h VWAP, TP interior 0.72x of the 1517.82→1401.95 swing; 48h window spanning FOMC + CPI.

## Why (chart input)
HTF120 −7.18%, descending ceiling, 17-day ETF outflow streak, DVOL compressing into the prints; the Nov-21 passive-short loss prescribed exactly this stop-trigger fix.

## What happened
Unfilled 10h25m: lowest low 1439.21, never within 2.9% of the trigger. At 15:30Z the high 1540.91 broke ABOVE the Dec 7 lower high 1517.82 — the ceiling premise died. The 19:00Z FOMC dump (1474.69 → 1463.29) was bought back to 1511.28 by 21:00Z. Cancelled 21:10Z at $0 (jev_decide keep_cl_cancel_eth 0.97, all 3 requirements supported).

## Right / wrong
Right: the trigger-only design cost $0 through a +7% squeeze day — the Nov-21 passive short in the same state lost −2.51% in 60m. Wrong to keep it armed after FOMC: SL 1478 sat inside the 1540.91 day wick (Lever #4 breach), Polymarket dip-to-1400 fell 0.7155→0.364, and the 12h defended-base decay rule (SOL/BNB) was about to bind.

## Right trade
Counterfactual, same candles: the LONG side paid — 1439.21 → 1540.91 = +7.07% intraday; a LONG STOP_MARKET above 1517.82 fills ~14:45Z. Not a result.

## Lesson
1. Re-audit unfilled triggers after every tier-1 catalyst: a ceiling broken upward + SL inside the new day envelope = cancel, not "still armed".
2. $0 is a designed outcome: the same chart state lost −2.51% passively on Nov 21 and $0 with the trigger on Dec 9.

Evidence: `trade.toml` `decision_tree.dot` `outcome_candles.csv`
