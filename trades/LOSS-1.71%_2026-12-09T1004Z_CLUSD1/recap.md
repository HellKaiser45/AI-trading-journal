# Recap — LOSS-1.71%_2026-12-09T1004Z_CLUSD1
**TL;DR** LOSS-1.71% · Envelope SL below the defended wick floor capped a regime break at -1.71% vs -5.33%; an in-line CPI cannot save a demand-side long when USD reprices hawkish.

`CLUSD1 1h · LONG LIMIT 81.8 · TP 84.2 (+2.93%) / SL 80.4 (−1.71%) · RR 1.71 · placed 12-09T10:30Z → expiry 12-11T10:00Z (settled 12-11T01:06Z) · P(fill) 1.0 · P(TP|fill) ~0.35`

## Plan / predicted
FOMC+CPI dispersion long: buy the 80.72/80.74 double bottom at 81.8, hold through both prints, mean-revert to the 84.2 interior magnet; SL 80.4 below the 5d wick floor. Paired with the MU short.

## Why (chart input)
Crude defended 80.72/80.74 twice and sat above its VWAP cluster pre-FOMC; invalidation was a break of the multi-session wick floor, so the envelope stop sat at 80.4, outside noise.

## What happened
Filled 12-09T10:30Z at 81.8. MFE 82.92 (+1.37%) 12-09T14:40Z pre-FOMC. Held through FOMC (+25bp, dots +50bp 2027) and CPI (MoM -0.1% in line). Overnight the floor failed: 00:33Z low 80.45 (MAE -1.65%), 01:06Z low 80.32 → SL, -1.71%. TP never touched. Post-stop cascade to 77.44 (-5.33%) by 08:12Z; bounce high only 80.65.

## Right / wrong
Right: stop placement — MAE 80.45 never swept 80.4 early; it broke only when the floor genuinely failed, saving 3.62pp. Wrong: the long thesis. This was demand-repricing (USD strongest since Mar 2025, "AI concerns and rate fears fuel global selloff", crude at multi-month lows), not supply-side mean reversion; in-line CPI did not help.

## Right trade
Counterfactual: a SHORT on the 80.72 break (stop-short ~80.6 at 01:06Z, cover 77.5) paid ~+3.8%. The floor that invalidated the long was itself the breakdown trigger.

## Lesson
1. Double bottoms are regime-dependent: in demand-side risk-off the floor breaks regardless of an in-line CPI — prefer the breakdown flip over the fade.
2. Envelope SL below the defended wick floor converts a regime break into -1.71% instead of -5.33%; never tighten it into the noise above the floor.

Evidence: `trade.toml` `decision_tree.dot` `outcome_candles.csv`
