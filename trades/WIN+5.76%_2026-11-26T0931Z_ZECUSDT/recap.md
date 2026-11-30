# Recap — WIN+5.76%_2026-11-26T0931Z_ZECUSDT
**TL;DR** WIN+5.76% · Near-market SHORT LIMIT filled in 9 min (MAE −0.59%) and banked the 0.73x interior TP in 5h05m, before the Nov 26 788.78 squeeze.

`ZECUSDT 1h · SHORT LIMIT 746.00 · TP 703.00 (+5.76%) / SL 789.00 (−5.76%) · RR 1.00 · 2026-11-26T09:31Z→2026-11-28T09:31Z · P(fill) 0.95 · P(TP|fill) 0.68`

## Plan / predicted
Near-market SHORT LIMIT 746.00 (+0.24% over the 744.24 chart close) inside the 72h–120h VWAP block (743.47–753.72), TP 703.00 (0.73x interior), SL 789.00 above the 788.78 Nov 26 wick and the 168h VWAP 785.82.

## Why (chart input)
Post-breakdown distribution: 1,372 → 828, a 768–804 coil, a flush to 674.36–692.00, then a lower high of 776.00 (wick 788.78) rejected under the broken coil. HTF −40.17%, LTF −14.26%, Pos 0.08.

## What happened
Filled 746.00 at 09:40Z (9 min after placement). Pre-TP MAE only 747.08 (−0.59%). TP 703.00 hit at 14:45Z (low 701.19) for +5.76% after 5h05m. Window high 765.83 never came within 23 pts of SL; window low 662.49; expiry 733.24.

## Right / wrong
All three levers held: near-market entry filled instead of missing the move, SL outside the 788.78 wick (worst excursion 0.59%), TP scaled inside the 674.36–692.00 floor so it banked before the floor retested.

## Right trade
Executed ticket was near-optimal — the window MFE was +6.01%, so only 0.25% was forgone. A runner to 662.49 is a +11.2% labelled counterfactual, but it required holding through the 765.83 retest.

## Lesson
1. A LIMIT quoted 0.2%–0.3% from spot at a stalled lower-high shelf fills in minutes and keeps MAE under 0.6%.
2. Interior 0.73x targets convert a trend leg into a booked WIN in 5h instead of an EXPIRED± give-back.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`