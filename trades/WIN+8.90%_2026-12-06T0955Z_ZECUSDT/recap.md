# Recap — WIN+8.90%_2026-12-06T0955Z_ZECUSDT
**TL;DR** WIN +8.90% · A near-market short limit at the rejection shelf filled in 10 minutes; the 7.9% envelope survived a +5.2% adverse spike and the interior TP banked before the bounce.

`ZECUSDT 1h · SHORT LIMIT 816.5 · TP 743.8 (+8.90%) / SL 881.0 (−7.90%) · RR 1.13 · 06T12:10Z→08T11:30Z · P(fill) 1.00 · P(TP|fill) 1.00`

## Plan / predicted
Fade the 816.5 bounce shelf in a −12.9%/72h HTF downtrend with the stop above the 881 wick envelope and an interior target at 743.8, expecting the counter-bounce to fail back into the HTF leg.

## Why (chart input)
ZEC was the only major still HTF+LTF down while the complex bounced (72h −12.9%); the 816.5 shelf sat under the prior rejection block, a trend-aligned fade location rather than a knife-catch.

## What happened
From `outcome_candles.csv` (568 × 5m): filled 816.5 at 06T12:20Z, 10 minutes after placement. Adverse spike to **858.93** at 12:45Z (MAE −5.20%) left SL 881 untouched by 2.5%. Low **722.0** at 07T19:00Z (MFE +11.57%); TP 743.8 printed 07T18:40Z, 30h20m after fill. Window close 765.97.

## Right / wrong
Right: near-market execution on an aligned fade (instant fill, no adverse-selection delay); the wide volatility-scaled envelope — a 4% stop would have been swept at 12:45Z; interior TP banked 20 minutes before the low and 21 points above the outer wick.

## Right trade
The chosen ticket was near-optimal: TP at the 722 outer low would have paid +11.57% but only printed 20 minutes before expiry-window chop; holding to expiry gave back to +6.4%.

## Lesson
1. A 7.9% envelope on a −12.9%/72h asset absorbed a +5.2% counter-spike that a template 3–4% stop would have lost; scale SL to the instrument, not a percent template.
2. Interior TP (743.8 vs 722 low) converted the move into a clean WIN 30h in with 17h of window left — no give-back.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
