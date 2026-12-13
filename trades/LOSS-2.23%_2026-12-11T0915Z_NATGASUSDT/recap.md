# Recap — LOSS-2.23%_2026-12-11T0915Z_NATGASUSDT
**TL;DR** LOSS -2.23% · A near-market long limit at a V-reversal shelf was filled by the first wave of the breakdown and stopped 20 minutes later; the perp's -1.38% discount to index was the warning.

`NATGASUSDT 1h · LONG LIMIT 3.498 · TP 3.66 (+4.63%) / SL 3.42 (−2.23%) · RR 2.08 · 11T09:30Z→13T09:30Z (stopped 11T12:10Z) · P(fill) 1.00 · P(TP|fill) 0.00`

## Plan / predicted
Buy the 3.498 shelf of a commodity V-reversal (all VWAP slopes positive, spot above the 24h–336h VWAPs) as a dispersion long against the open XMR short; TP 3.66, SL 3.42 under the shelf.

## Why (chart input)
The structure was a V off 3.33 with price 0.57% under the 12h VWAP; the perp marked 3.509 against an index of 3.558 (-1.38%), i.e. the perp was already being sold below fair value while the plan read it as a dip to buy.

## What happened
From `outcome_candles.csv` (576 × 5m): filled 11T11:50Z on a five-minute drop 3.529 → 3.488. SL 3.42 printed 11T12:10Z, 20 minutes after the fill; post-fill MFE 0.00%. Window low 3.353 (12T07:15Z), close 3.381; a bounce to 3.526 came 25 hours after the stop.

## Right / wrong
Right: the stop sat under the shelf and capped the move at −2.23% (the window ran −4.1%). Wrong: the read. A long limit just below spot in a perp at a 1.4% discount is not a dip buy; it is the bid the breakdown fills first (limit adverse selection, near-market edition).

## Right trade
Counterfactual, same candles: short 3.45 on the 12:00Z break of the 3.48 shelf, cover 3.36 = +2.6%. A LONG STOP_MARKET above 3.53 would have triggered only on the 13T13:40Z reclaim.

## Lesson
1. Treat a perp discount to index above 1% as a veto on passive long limits at the shelf: the fill came from the sell side, 20 minutes before the stop.
2. A near-market limit at a V-shelf still needs a trigger: when the LTF has not yet printed a higher low after the bounce, use a LONG STOP_MARKET above the last lower high instead of bidding the shelf.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
