# Recap — EXPIRED-1.70%_2026-11-28T0957Z_BNBUSDT
**TL;DR** EXPIRED−1.70% · The laggard trigger sat 24h unfilled then fired into a base, not a breakdown: MAE −3.76% and a +0.31% MFE against TP 514.40.

`BNBUSDT 1h · SHORT STOP_MARKET 542.50 · TP 514.40 (+5.18%) / SL 569.50 (−4.98%) · RR 1.04 · 2026-11-28T09:57Z→2026-11-30T09:57Z`

## Plan / predicted
Trigger short below the fragile BNB base at 542.50, targeting 514.40 with the envelope stop at 569.50.

## Why (chart input)
BNB was pressing a repeatedly tested base while the HTF crypto structure was soft; the base was the fragile boundary, so a breakdown trigger replaced a passive bid at the floor.

## What happened
Nothing for 24h, then filled 2026-11-29T10:00Z at 542.50. MAE was immediately −3.76% (562.91), MFE only +0.31% (540.80). TP 514.40 and SL 569.50 both went untouched. Expiry close 551.96 → **−1.70%**.

## Right / wrong
Right: the envelope stop at 569.50 held and prevented a larger loss while BNB bounced with the whole market (+2.25% BTC, +3.43% ETH) on Nov 30. Wrong: the thesis — a 24h-late trigger fired into a market-wide bid, so the "fragile base" was actually a defended base.

## Right trade
Counterfactual, same candles: with the market reversing up on Nov 30, the trade those candles paid was a `LONG` off the 540.80 defended low, not a continuation short. On the short side, an interior TP at ~528 (0.72x) would still not have printed.

## Lesson
1. A `STOP_MARKET` that sits unfilled for more than a session has already seen its thesis decay — a 24h trigger delay is a veto signal, not just a patience event.
2. Check the correlation-group state before firing: this was one of six crypto shorts against a market that reversed +2.3%/+3.4% on BTC/ETH.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`