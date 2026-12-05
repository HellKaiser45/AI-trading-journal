# Recap — LOSS-4.83%_2026-11-28T1127Z_HYPEUSDT
**TL;DR** LOSS-4.83% · The breakdown trigger fired two hours after the sibling long bought the same floor — a two-sided straddle that paid +6.22% on one leg and gave back 78% of it on the other.

`HYPEUSDT 1h · SHORT STOP_MARKET 62.10 · TP 57.75 (+6.99%) / SL 65.10 (−4.83%) · RR 1.45 · 2026-11-28T11:27Z→2026-11-30T11:40Z · P(fill) 0.83 planned · P(TP|fill) 0.00 realised`

## Plan / predicted
`SHORT STOP_MARKET 62.10`, armed 0.51% under the failed Nov 28 floors (62.147/62.657), on the thesis that the 56.09 → 59.45 → 62.657 higher-low ladder had broken and four days of 4h lower highs (69.743 → 66.840 → 66.757 → 66.550 → 65.026 → 64.724) formed a descending-triangle ceiling. If the floor held, it never fills.

## Why (chart input)
Pos 0.464 of the 56.11–69.74 120h range, every VWAP 12h–168h overhead, ATR14 1.20%, RSI14 38.2 (not oversold), coin-denominated OI with no washout.

## What happened
Triggered at 62.10 on 2026-11-28T17:45Z. MFE only +1.93% (low 60.901, 2026-11-29T10:20Z, fifteen hours later), then a squeeze to SL 65.10 at 2026-11-29T16:15Z, MAE −4.91%. Window high 67.761 the next morning.

## Right / wrong
Right: the trigger architecture — a 0.51%-below-spot stop order cannot lose if the level holds. Wrong: the direction. The 60.90 low that gave the short +1.93% was the exact MAE point of the sibling long, and the 62.5–63.5 block was absorption, not distribution. Arming a breakdown inside 1% of a shelf a 13.7M-volume block defended made the two legs a coin flip, not a hedge.

## Right trade
The long side of the same candles paid: `LONG LIMIT 62.70 → 66.60` = +6.22%, and holding to 67.761 = +8.07%. A `LONG STOP_MARKET` reclaim at 63.80 above the failing triangle ceiling would also have cleared.

## Lesson
1. Never arm a breakdown trigger within 1% of a shelf a multi-million-volume block absorbed twice; here the short lost −4.83% while the long earned +6.22%.
2. Dual-leg straddles on one chart need each SL outside the *other* leg's TP (65.10 vs 66.60); otherwise the group can only ever bank the smaller side.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`