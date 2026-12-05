# Recap — LOSS-4.05%_2026-11-29T0932Z_AVAXUSDT
**TL;DR** LOSS-4.05% · A correctly-built bottom-decile short still lost, because every crypto reversed off the same low — the passive limit only filled once the tape was already turning up.

`AVAXUSDT 1h · SHORT LIMIT 6.420 · TP 5.880 (+8.41%) / SL 6.680 (−4.05%) · RR 2.08 · 2026-11-29T09:32Z→2026-12-01T09:32Z · P(fill) 1.00 realised · P(TP|fill) 0.00 realised`

## Plan / predicted
`SHORT LIMIT 6.420` at the confluence of the broken Nov 28 low shelf (6.412) and the 24h VWAP (6.4173); SL 6.680 above the Nov 28 high (6.658) and 5d VWAP; TP 5.880 = 0.731× of the 6.420 → 5.681 June low. Thesis: third-weakest large-cap in a broad risk-off tape, below all six VWAPs, retail long accounts rising.

## Why (chart input)
HTF −34% one-way decline 9.16 → 6.01, LTF aligned (lower highs 7.229 → 6.822 → 6.658 → 6.532), Pos 0.10, coin-denominated OI +4.3% while price fell −2.8% (fresh shorts, no washout), ATR14 0.58%.

## What happened
Filled 6.420 on 2026-11-29T13:20Z. MFE +2.73% (low 6.2450, 2026-11-29T23:05Z); SL 6.680 touched 2026-12-01T02:20Z, MAE −4.07%. Window close 6.654.

## Right / wrong
Right: the structure read (lower-high ladder, every VWAP overhead, no OI washout to fade) and the 2.08 R:R with the stop above the Nov 28 high. Wrong: the regime — expecting a fifth down-leg while BTC +3.2%, ETH +3.5%, SOL +3.05% and ANT +8.7% all reversed the same day.

## Right trade
The 6.245 flush at 2026-11-29T23:05Z was the window low: a reclaim bid there ran to 6.708, +7.4% (labelled counterfactual). Those candles paid the reversal, not the continuation.

## Lesson
1. A bottom-decile short with aligned HTF/LTF still lost −4.05% once the correlated complex turned; check the other majors' daily sign before adding a fifth same-direction crypto ticket.
2. The passive 6.420 limit filled 3.8% above the eventual low for only +2.73% MFE; a `STOP_MARKET` breakdown at 6.30 would have filled later, nearer the flush, or never.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`