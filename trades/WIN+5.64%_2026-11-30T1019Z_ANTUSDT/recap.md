# Recap — WIN+5.64%_2026-11-30T1019Z_ANTUSDT
**TL;DR** WIN · A momentum-confirmed STOP_MARKET above the 7d high banked the trade in 6.4h with MAE only −3.55%; the interior TP was right on risk but ~10 points early on reward.

`ANTUSDT 1h · LONG STOP_MARKET 97.60 · TP 103.10 (+5.64%) / SL 90.40 (−7.38%) · RR 0.76 · placed 11-30T10:45Z → expired 12-02T10:45Z · P(fill) 0.885 · P(TP|fill) 0.552`

## Plan / predicted
`STOP_MARKET 97.60` above the 7d high 97.11 and the Nov 19 supply pool; `TP 103.10` = 0.705× of the 97.60→105.40 swing; `SL 90.40` below the 72h VWAP 90.54 and the Nov 28 floor 90.79. Forecast: a grind 96.45 → 98 → 101 → 103 over 48h.

## Why (chart input)
HTF crash-then-V-recovery, LTF +11.4% on rising higher lows (91.18/91.96/92.29/94.40), spot on the 0.715 retrace of 105.4→74.0. Momentum through the supply block, not a passive bid, was the only coherent entry.

## What happened
Filled 97.60 in the 10:50Z candle, five minutes after placement. MAE 94.14 (−3.55%); `TP 103.10` printed 11-30T17:15Z, 6.42h post-fill. Tape kept going: 105.40 and 108.00 same session, 110.00 at 12-01T15:45Z, peak 113.12 at 12-01T19:30Z (+15.92%). Then retraced to 106.67; window closed 106.94.

## Right / wrong
Right: direction, the STOP_MARKET architecture (zero exposure before confirmation, filled on the first push), and the scaled SL — the −3.55% MAE used under half the 7.38% envelope. Wrong: the target was calibrated for a mid-range move, not a trend day; the 0.705× rule protected the WIN but banked 65% of the move the same candles offered.

## Right trade
Counterfactual from the same candles: same entry with `TP 110.00` (+12.70%) hit 12-01T15:45Z, or a 3% trailing stop off the 113.12 peak exiting ≈109.73 (+12.43%). A half-at-target / half-trailed split ≈ +9.0% on the same SL. Counterfactuals, not trade results.

## Lesson
1. When a `STOP_MARKET` fills in the first candle after placement and MAE stays under 0.5× the SL distance (3.55% vs 7.38%), the leg is intact — split the exit: half at the interior 0.70× target, half on a 3% trail.
2. Interior TP scaling is a risk tool, not a reward maximiser: with RR 0.76 it banked 0.46× what a trail paid on identical risk.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`