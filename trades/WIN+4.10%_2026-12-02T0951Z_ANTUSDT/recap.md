# Recap — WIN+4.10%_2026-12-02T0951Z_ANTUSDT
**TL;DR** WIN+4.10% · Filled on the placement candle at the flag floor, TP banked in 4h45m, then the window ran another +12% — a correct trade with a badly premature target.

`ANTUSDT 1h · LONG LIMIT 107.40 · TP 111.80 (+4.10%) / SL 103.90 (−3.26%) · RR 1.26 · placed 2026-12-02T10:05Z, expired 2026-12-04T10:00Z`

## Plan / predicted
Buy a near-market `LONG LIMIT` at 107.40 on the flag floor of a parabolic-but-intact uptrend, take profit at the interior 111.80 shelf, stop below the 103.90 base.

## Why (chart input)
ANT had already printed the 5× run from 84 to 125; the pullback held the 107 shelf and the entry was a near-market limit (not a far bid), so it converted on the placement candle rather than waiting for a pullback the tape never offers.

## What happened
Filled at 107.40 on the placement candle (2026-12-02T10:00Z, low 107.35). MAE −1.68% (low 105.60, 11:00Z) — a 1h dip that stayed 1.6% clear of the 103.90 stop. TP 111.80 printed 2026-12-02T14:50Z, 4h50m after placement. The window then ran to a 125.26 high on 2026-12-04T01:10Z (+16.65% from the fill), and closed at 118.39.

## Right / wrong
Right: the near-market limit and the 3.26% stop envelope — the −1.68% shakeout never threatened it. Right: taking the fill on the placement candle instead of a distant bid.

Wrong: the target. A 1.26 RR target on an instrument whose ATR14(1h) was ~3% and which had just run 5× left 12.5 percentage points on the table. The interior-shelf logic was applied to a momentum instrument where no overhead structure existed.

## Right trade
Holding to the 0.72× interior scaling toward the 125.26 outer extreme (~120.5) would have paid +12.2% at identical risk, and the actual 125.26 print would have paid +16.65% (labelled counterfactual from these candles, not a trade result).

## Lesson
1. On a chart in vertical expansion (ATR1h ≈ 3%, +5× multi-day), a 1.2 RR target is a truncation, not a target: this trade booked 4.10% of an available 16.65% and the book recorded it as a clean WIN, hiding the error.
2. The stop envelope (3.26% vs a 50% chart range) was under-built even though it survived: the MAE was −1.68%, i.e. the trade cleared its own stop by only 1.6 points on a 2.9%-ATR instrument.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`