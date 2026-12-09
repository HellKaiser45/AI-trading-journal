# Recap — EXPIRED_2026-12-06T2007Z_NVDAUSD1
**TL;DR** EXPIRED · The 145.8 breakout trigger sat 8.6% over cash-reconciling spot and never fired; the weekend premium collapsed instead of breaking out. $0.

`NVDAUSD1 1h · LONG STOP_MARKET 145.8 · TP 153.6 (+5.35%) / SL 138.9 (−4.73%) · RR 1.13 · 07T02:00Z→09T02:00Z · P(fill) 0.00 realised · P(TP|fill) n/a`

## Plan / predicted
Buy a confirmed break of the 144.86–145.71 Dec-4 rejection block at the 23/5 overnight open, on the thesis that the +2.14% weekend basis over cash and the DOJ clearing headline would carry the semis premium into a 151.36 interior magnet.

## Why (chart input)
HTF −0.6% flat, LTF +7.5% with higher lows 133.89/139.64/139.75/140.21, Pos 0.487, spot 3.3% over the 72h VWAP; funding +0.131%/8h (longs pay ~143% APR).

## What happened
From `outcome_candles.csv` (576 × 5m): the window's **high was 138.66 in the very first candle** (07T02:00Z) — the overnight open marked down ~4% from the 143.85 weekend print and never recovered. Low **127.36** at 07T14:35Z (the cash open), close 130.43. Trigger 145.8 was never within 5.1%.

## Right / wrong
Right: using a trigger rather than a near-market long — a MARKET entry at the 02:00Z open would have lost ~7.9% to the close and been stopped at 138.9. Wrong: the thesis. The +2.14% basis was a weekend liquidity artifact, not demand; the 23/5 open reconciled it downward, and +143% APR long carry was the tell.

## Right trade
Counterfactual, same candles: the trade those candles paid was a SHORT from the 138.66 open toward 127.36 (+8.2%), i.e. fading the premium, not buying its breakout.

## Lesson
1. A tokenized-equity perp quoting >2% over the last cash close with longs paying >100% APR is a premium to fade, not a breakout to buy; the 23/5 open marked −4% instantly.
2. Veto any equity-perp breakout trigger whose entry sits above the last cash-session close block until cash has actually traded through it.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
