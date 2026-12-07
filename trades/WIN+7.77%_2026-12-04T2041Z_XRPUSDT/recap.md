# Recap — WIN+7.77%_2026-12-04T2041Z_XRPUSDT
**TL;DR** WIN +7.77% · A `SHORT STOP_MARKET` under a fresh 400-day low paid the cascade in 5 candles; the trigger, not the limit, is what made the fill safe.

`XRPUSDT 1h · SHORT STOP_MARKET 0.759 · TP 0.70 (+7.77%) / SL 0.788 (−3.82%) · RR 2.03 · 04T21:00Z→06T21:00Z · P(fill) 1.00 · P(TP|fill) 1.00`

## Plan / predicted
Sell the failure of the 0.7608 floor (the lowest print in a 400-day window, made that day) with a trigger just under it and a stop above the 0.7878 rejection shelf. No support existed beneath the floor, so a break had air below it.

## Why (chart input)
HTF −11.6% and LTF −15.9% over 192h, every VWAP (12h to 72h) above price, `Pos 0.06`. A long flush ($462M long vs $139M short liquidations) with no coin-OI washout ruled out the knife-catch longs.

## What happened
From `outcome_candles.csv` (576 × 5m): trigger 0.759 filled at 22:40Z Dec 4, five minutes after placement. The next candle low 0.6967 took TP 0.70 at 22:45Z. MFE 0.6454 (+14.9%) at 23:05Z; MAE never above 0.7620 on the fill candle. Price then recovered to 0.7854 by Dec 6 16:20Z, back through the entry level.

## Right / wrong
Right: the floor gave way within five minutes and the whole move completed in 25 minutes. Right: the interior TP (0.72× of the structural magnet) was hit before the violent mean reversion back to 0.7854; a TP at 0.6454 would have given the gain back. Wrong: the stop at 0.788 sat inside the 12h wick extreme 0.8017, the one envelope concession logged at placement; it was not tested.

## Right trade
Counterfactual from the same candles: a `MARKET` short at 0.7743 with the same 0.70 target would have banked +9.6% instead of +7.77%, but with 3.8% of adverse selection risk before the break. The trigger was the correct trade for the information available.

## Lesson
1. When a floor is a fresh multi-month low with no support beneath it, a `STOP_MARKET` 0.24% below it fills within minutes of the break and the cascade completes inside 30 minutes: use an interior TP, not the outer wick.
2. The bounce after such a cascade retraced to 0.7854 (through the entry) within 36h; holding past the interior target would have turned a +14.9% excursion into a round trip.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
