# Recap — EXPIRED-0.12%_2026-12-06T2012Z_SOLUSDT
**TL;DR** EXPIRED−0.12% · The 59.9 trigger fired 14h55m late into a defended base: +2.25% MFE, −2.04% MAE, no level printed. Thesis decay, not a stop-out.

`SOLUSDT 1h · SHORT STOP_MARKET 59.9 · TP 54.2 (+9.52%) / SL 63.6 (−6.18%) · RR 1.54 · 07T02:00Z→09T02:00Z · P(fill) 1.00 · P(TP|fill) 0.00`

## Plan / predicted
Sell the failure of the 60.13 higher-low pivot in a −10.2%/120h HTF downtrend, on the read that a +10.9%/24h bounce with $149M short liquidations vs $60M long was a squeeze rather than a trend change.

## Why (chart input)
Lower-high staircase 73.71→70.87→62.95, LTF +4.6% counter-bounce, spot 4.8% over the 72h VWAP, Pos 0.469, corr(SOL,BTC) +0.85.

## What happened
From `outcome_candles.csv` (576 × 5m): pre-fill high **62.92** (07T09:15Z) — 0.68 under the stop. Filled 59.9 at **07T16:55Z**, 14h55m after placement. Post-fill MFE only **+2.25%** (58.55, 08T15:25Z), MAE **−2.04%** (61.12, 08T18:45Z). TP 54.2 and SL 63.6 both untouched; expiry close 59.97 → −0.12%.

## Right / wrong
Right: the envelope stop (63.6) was never threatened and the trigger avoided the 62.92 pre-fill spike. Wrong: the base at 59.9 was defended, not fragile — the same failure the BNB Nov-28 recap logged. A trigger that waits 15h has already lost its catalyst.

## Right trade
Counterfactual, same candles: neither direction paid inside this window (range 58.55–61.12 post-fill, 4.4%). The trade those candles paid was no trade — pre-FOMC compression.

## Lesson
1. Second confirmation of the BNB rule: a STOP_MARKET unfilled for >1 session (>12h here) fires into a base, not a breakdown — MFE 2.25% vs a 9.52% target.
2. Two days before FOMC the crypto complex compresses; a 9.5% continuation target needs a catalyst inside the window, and this one had none.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
