# Recap — EXPIRED+2.63%_2026-11-27T1358Z_ETHUSDT
**TL;DR** EXPIRED +2.63% · ETH breakdown short filled at the window high with only −0.29% MAE, but a −6.89% target never came within 1.31% of the MFE.

`ETHUSDT 1h · SHORT STOP_MARKET 1698.00 · TP 1581.00 (+6.89%) / SL 1766.00 (−4.00%) · RR 1.72 · 2026-11-27T13:58Z→2026-11-29T14:00Z`

## Plan / predicted
Trigger short on the ETH breakdown through 1698.00 targeting the interior magnet at 1581.00, stop above the envelope at 1766.00.

## Why (chart input)
The ETH index perp sat on a fragile support shelf in a declining HTF structure, so the breakdown trigger was preferred over a passive bid; 1766.00 sat outside the multi-session overshoot block.

## What happened
Filled 2026-11-27T14:30Z at 1698.00 (32m after placement). MAE −0.29% (1702.85). MFE 1601.90 = −5.66%, which is 1.31% short of the 1581.00 target. Neither level printed. Expiry close 1653.95 → **+2.63%**.

## Right / wrong
Right: entry selection (fill effectively at the window high) and the wide structural stop, which was never in play. Wrong: the target — 1581.00 required −6.89% from a floor break inside 48h while the printed excursion was 5.66%.

## Right trade
Counterfactual, same candles: the identical SHORT STOP_MARKET with the interior-scaled TP at ~1615 (+5.0%, inside the 70–75% band of the 1601.90 extreme) prints and banks a WIN of roughly +5.0% instead of a +2.63% expiry.

## Lesson
1. The 70–75% interior rule would have converted this expiry into a WIN: TP at ~1615 versus the 1581 outer target.
2. Direction quality and geometry quality are separate ledger entries: a −0.29% MAE with a missed target is still a geometry loss.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`