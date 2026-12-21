# Recap — LOSS-1.57%_2026-12-20T0917Z_BNBUSDT
**TL;DR** LOSS · The 447.0 shelf held 20h and the trade was +2.08% in its fill candle, then the 21 Dec sell-off that killed ETH and SOL took it out.

`BNBUSDT 1h · LONG LIMIT 447.0 · TP 458.5 (+2.57%) / SL 440.0 (−1.57%) · RR 1.64 · 30.1h · JEV p=0.57 of 4`

## Plan / predicted
Buy the 20 Dec high-volume flush low 447.04, 0.98% under spot 451.44, with the 7d higher-low ladder (416.40 → 429.28 → 428.70 → 442.98 → 447.04). SL 440.0 under the 442.98 higher low, 1.4x ATR1h clear; TP 458.5, 0.16% above the double-tested 19 Dec high 457.75.

## Why (chart input)
HTF: a 13-16 Dec slide 460.08 → 416.40 then three days up, higher highs 448.15 → 448.49 → 457.75. LTF: 18h coil in a 447.04–457.75 box (2.4% wide). Pos 0.80, ATR1h 2.18 (0.48%), RSI 4h 72.3 / 1h 44.8, funding +0.0248%/8h, Binance coin OI -2.3% over 4 days.

## What happened
LIMIT filled at 447.0 on the 20 Dec 14:00Z candle (low 445.57), 4.4h after placement. MFE +2.08% (456.30) inside the fill candle; after that the best print was 454.89 (20 Dec 20:00Z, +1.77%), 0.8% under TP. Then 21 Dec: 442.83 (02:00Z), 441.38 (08:00Z), SL 440.0 touched on the 11:00Z candle (low 439.91), 21.4h after the fill. MAE −2.59% (435.42); last close 438.90.

## Right / wrong
Right: the shelf — 447.0 filled on the retest and price never traded below it until 21 Dec 08:00Z. Wrong: the box was read as accumulation while 4h RSI was 72 and coin OI was falling; the +2.08% spike was the box's last up-thrust and 447.04 became resistance from 21 Dec 08:00Z.

## Right trade
Hypothetical, from `outcome_candles.csv`: SHORT the 20 Dec 14:00Z high 456.30 to the 21 Dec 13:00Z low 435.42 = +4.6%.

## Lesson
1. A TP 0.16% above a twice-tested high (457.75) needs a breakout the tape never gave; the window max was 456.30, printed in the fill candle. Falsifiable: how often does a TP parked just above a twice-tested high print before the box floor breaks?
2. 4h RSI 72 with falling coin OI (short covering, not accumulation) was the against-case, and it resolved down 21.4h after the fill.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
