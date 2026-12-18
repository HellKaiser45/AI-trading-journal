# Recap — EXPIRED_2026-12-14T1129Z_TRXUSDT
**TL;DR** EXPIRED (ungraded: user closed at market) · A real breakout on an instrument too slow for its own target — the 81 h after the fill spanned 2.45%, short of the 3.04% the TP needed.

`TRXUSDT market-scan, no chart · LONG STOP_MARKET 0.2795 · TP 0.2880 (+3.04%) / SL 0.2630 (−5.90%) · RR 0.51 · 2026-12-14T11:45Z→2026-12-18T10:24Z · P(fill) n/a · P(TP|fill) n/a`

## Plan / predicted
Break the 10-day range ceiling 0.27825 with a STOP_MARKET at 0.2795 and run to the 0.2880 shelf inside 96 h; 0.2630 invalidates.

## Why (chart input)
Pos 0.98 against the 10-day high, all timeframes UP (+8.9%/10d), green on a red tape, coin OI flat, 9 short wallets resting above spot as squeeze fuel.

## What happened
Filled 2026-12-15T02:00Z at 0.2795, 14.2 h after placement. MFE +1.25% (0.28300, 12-16T08:00Z), MAE −1.20% (0.27614, 12-15T08:00Z); the planned half-ladder at 0.2838 was never touched. Neither 0.2880 nor 0.2630 printed in 81 h. The user closed at market 2026-12-18T10:24Z at spot 0.28084 = +0.48% paper. Grading is TP/SL-touch only, so the folder is terminal but ungraded and adds nothing to the sums.

## Right / wrong
Right: the break was real — price held the entry and never came within 4.7% of the stop. Wrong: the distance; a 0.00686 (2.45%) three-day range cannot deliver a 3.04% target.

## Right trade
Hypothetical from `outcome_candles.csv`: buy the 0.27614 coil low, sell the 0.28300 high = +2.45%.

## Lesson
1. The TP needed +3.04% while the 81 h after the fill spanned 0.00686 = 2.45% of entry: size the target to the instrument's multi-day range, not to the shelf.
2. At RR 0.51 break-even needs a 66.2% hit rate (1/(1+0.51)); the archive's 73 settled trades ran 44.4% (research_log 12-14), so a 0.51 RR long has no slack for waiting.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
