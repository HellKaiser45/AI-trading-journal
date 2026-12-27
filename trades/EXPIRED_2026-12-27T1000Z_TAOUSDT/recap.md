# Recap — EXPIRED_2026-12-27T1000Z_TAOUSDT

**TL;DR** EXPIRED, no % · A buy limit at 179.7 waited for a dip that never came; price
rallied straight to 189.35 (just under the 189.5 TP) without filling, then chopped, and
the order was pulled with the venue flat.

Forecast path (graphpoints.csv, drawn in chart_prediction.svg): drift down to 179.7 by
2026-12-27T17:00Z (the fill), then rally to 189.5 by 2026-12-28T08:00Z.

## What happened

From `outcome_candles.csv` (11 × 1h): from 184.75 at 10:00Z price rose, not fell —
186.17 (11:00Z), 187.34 (12:00Z), and a high of 189.35 at 13:00Z, just 0.15 below the
189.5 TP, which was never reached. It then stalled and chopped between 183.70 and 188.32
for the rest of the session, never revisiting 179.7 (low 183.70 at 15:00Z). The entry
was never filled and all orders were cancelled ~19:00Z.

## Right / wrong

Right: the eventual upside impulse to ~189 was real — price got within 0.08% of the TP.
Wrong: the sequence was inverted. The forecast wanted a dip to 179.7 first, then the
rally; the market rallied first and never gave the pullback. The limit sat ~2.6% below
spot and the move left it behind.

## Lesson

1. A resting buy limit set well below a market that is already turning up will miss the
   move entirely; here the forecast's own bullish leg ran before the entry could fill.
   If the thesis is a rally to 189.5, the dip-to-179.7 fill is in tension with it — the
   two paths cannot both be waited for without paying up or missing out.
2. Price printing 0.15 shy of the TP without ever filling the entry is the clearest
   version of the adverse-selection cost of a far passive limit.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv` `graphpoints.csv`
