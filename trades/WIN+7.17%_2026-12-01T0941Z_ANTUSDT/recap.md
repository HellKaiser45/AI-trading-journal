# Recap — WIN+7.17%_2026-12-01T0941Z_ANTUSDT
**TL;DR** WIN+7.17% · The breakout trigger filled 1h55m after placement and the interior TP printed 5h25m later, while the window ran on to +13.44% — interior scaling paid its premium here.

`ANTUSDT 1h · SHORT→LONG STOP_MARKET 104.60 · TP 112.10 (+7.17%) / SL 99.60 (−4.78%) · RR 1.50 · placed 2026-12-01T10:20Z, expired 2026-12-03T10:15Z`

## Plan / predicted
Trigger long on a breakout above 104.60 in an HTF uptrend, take profit at the interior 112.10 shelf, stop below the 99.60 base.

## Why (chart input)
ANT had broken out of a multi-day base and was extending; the entry was a momentum-confirming `STOP_MARKET` above the consolidation ceiling rather than a passive bid, so the order could only fill if the breakout was real.

## What happened
Filled at 104.60 on 2026-12-01T12:15Z, 1h55m after placement. MAE −2.93% at 101.54 (2026-12-01T14:35Z) — a 2h dip that stayed 1.85% clear of the 99.60 stop. TP 112.10 printed 2026-12-01T17:40Z, 5h25m after the fill. The window then continued to a 118.66 high on 2026-12-03T08:35Z (+13.44% MFE), 5.85% beyond the booked TP.

## Right / wrong
Right: the `STOP_MARKET` entry — it waited out the pre-breakout chop and filled only once momentum confirmed, then never came close to the stop. Right: the stop envelope at 99.60 survived the −2.93% early dip that a tighter stop would have eaten.

Wrong: nothing fatal, but the interior TP left 5.85% on the table. Unlike the XMR precedent where interior scaling rescued a trade, here the outer target would also have printed inside the window.

## Right trade
The executed ticket was correct on risk. The counterfactual that paid more: an outer TP at 118.00 (+12.80%) would also have filled on 2026-12-03T08:35Z inside the 48h window — labelled counterfactual, not a result.

## Lesson
1. A breakout `STOP_MARKET` in an aligned HTF trend absorbed a −2.93% adverse dip 2h after fill without approaching its stop; the 4.78% envelope was the reason, so do not tighten it.
2. Interior TP scaling is insurance with a real premium: it cost 5.85% here and saved the XMR trade 4.36%. Judge it across the sample, not per trade.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`