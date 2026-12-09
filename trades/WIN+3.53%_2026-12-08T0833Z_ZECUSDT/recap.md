# Recap — WIN+3.53%_2026-12-08T0833Z_ZECUSDT
**TL;DR** WIN+3.53% · State-study MARKET long with an 11.7% envelope absorbed a −4.9% shakeout; interior TP banked 7h17m before expiry, then the tape gave back to −2.47%.

`ZECUSDT 1h · LONG MARKET fill 764.69 · TP 791.7 (+3.53%) / SL 675 (−11.73%) · RR 0.30 · 08T09:37Z→09T20:00Z · P(fill) 1.00 · P(TP|fill) 1.00`

## Plan / predicted
MARKET long at the 754 bounce-rollover, TP 791.7 interior at the 48h VWAP block near edge, SL 675 under the defended 683.06 chart floor (26% of the 302.6 7d span), expiry 20:00Z Dec 9 — one hour before FOMC.

## Why (chart input)
In this exact state (≥4% above the 120h low, below the 48h VWAP, red rolling candle) all 32 short ticket shapes were empirically negative; the wide-stop MARKET long with a +5% interior TP won 80.6% of 79 deduplicated episodes, EV +1.80%/fill.

## What happened
Filled 09:38Z at 764.69. MAE −4.88% (727.41, Dec 8 15:26Z) stayed inside the envelope. MFE +4.56% (799.55, Dec 9 13:26Z). TP 791.7 printed 12:43Z (H 791.96), 27h05m after fill and 7h17m before expiry. Post-TP low 729.99; expiry close 745.80 — holding to expiry would have given back to −2.47%.

## Right / wrong
Right: MARKET entry (no adverse selection), the instrument-scaled envelope survived the −4.9% shakeout that a 5% template stop would have lost, and the interior TP banked before the give-back. The state study correctly overrode the generic counter-HTF veto. Wrong: nothing structural; RR 0.30 is only viable at the study's ~80% win rate.

## Right trade
The chosen ticket was near-optimal. Counterfactual: an outer TP at 799.55 would have paid +4.56% but printed 43 minutes after the interior TP — marginal upside for real miss risk.

## Lesson
1. Scale SL to the instrument: an 11.7% envelope on a 40%-range asset absorbed MAE −4.88%; a 5% stop loses this same win.
2. Interior TP converts MFE into a banked WIN: +3.53% locked vs −2.47% had the position been held to the expiry close (post-TP low 729.99).

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
