# Recap — EXPIRED_2026-12-13T1047Z_ASTERUSDT
**TL;DR** EXPIRED · a 0.3% below-spot passive limit missed a clean winning breakdown; the whole planned move to TP ran past it unfilled — classic limit adverse selection against a downtrend.

`ASTERUSDT 1h · SHORT LIMIT 0.4055 · TP 0.3935 (−2.96%) / SL 0.4135 (+1.97%) · RR 1.50 · placed 2026-12-13T11:15Z → expired 2026-12-15T11:15Z · P(fill) low · P(TP|fill) n/a`

## Plan / predicted
Rest a passive short limit 0.4055 near the bid edge on a downtrend continuation, TP 0.3935 at an interior magnet, SL 0.4135 above the local shelf, cancel at 24h.

## Why (chart input)
HTF downtrend with price pressing below a consolidating shelf; the limit assumed price would retrace into 0.4055 before continuing lower.

## What happened
Window candles show the first-hour high at 0.4014 — the entry 0.4055 was never touched in the entire resting window (288 candles). After cancel_at the decline accelerated: low 0.3698 on 2026-12-15T06:55Z. TP 0.3935 was passed through roughly six hours after cancellation and price ran ~8% beyond it.

## Right / wrong
The direction read was right; the execution instrument was wrong. Waiting for a retracement into a distant passive limit in an outright downtrend meant the winning state never paid: every candle moved away from the entry, none through it.

## Right trade
Counterfactual from the same candles: filling at 0.4055 on placement (MARKET or near-spot limit) would have banked TP 0.3935 for +2.96% within hours; holding to the post-cancel low 0.3698 equals +8.80% (≈4.4R). counterfactual_r = +1.50R on the planned TP leg alone, with the move continuing far past it.

## Lesson
1. In an aligned HTF downtrend with spot within ~0.8% of the intended entry, prefer MARKET/near-market execution: the passive distance here (0.3%) bought nothing and cost the entire planned +1.5R.
2. Post-cancel continuation is the signature of adverse selection on limits — when the unfilled order's thesis keeps running without touching it, book the counterfactual, not a neutral "no event".
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`