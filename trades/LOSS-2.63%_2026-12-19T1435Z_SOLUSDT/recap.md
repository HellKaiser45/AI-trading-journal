# Recap — LOSS-2.63%_2026-12-19T1435Z_SOLUSDT
**TL;DR** LOSS · Filled 0.05 under the level, ran +4.50% in 10h, then gave it back in the same hour the book's other longs topped.

`SOLUSDT 1h · LONG LIMIT 58.90 · TP 62.95 (+6.88%) / SL 57.35 (−2.63%) · RR 2.62 · 48.8h · JEV p=0.84 of 4`

## Plan / predicted
Buy the retest of the broken 58.65/58.67 double ceiling, coincident with the 24h VWAP 58.83, 0.1% under spot 60.26. SL 57.35 under the 18 Dec 19:00/21:00 lows; TP 62.95 at the 6 Dec swing high. Forecast: the 9h box 59.58–60.64 resolves up through 60.64, then 62.95.

## Why (chart input)
LTF: a vertical +11.0% in 19h (54.64 → 60.64) out of a 7d base at 52.96, ceiling broken 19 Dec 00:00Z; HTF still a 6-week downtrend 74.23 → 51.87. Pos7 0.96, ATR1h 0.88%, funding at the +0.0100%/8h cap (longs paying), coin OI 1.54M SOL.

## What happened
LIMIT filled at 58.90 on the 20 Dec 03:00Z candle (low 58.85). MFE +4.50% (61.55, 20 Dec 13:00Z, 10h after fill), 2.3% short of TP — nothing in the window exceeded 61.55. The 20 Dec 14:00Z candle turned (61.28 → 59.51) and the tape slid; SL 57.35 touched on the 21 Dec 14:00Z candle (low 57.25). MAE −2.80%; last close 57.53.

## Right / wrong
Right: the level and stop distance — 58.90 filled on a 0.05-point wick and paid at once, and the 3x-ATR stop survived 33h of chop back through the entry. Wrong: reading the 9h box as continuation. 61.55 was the window high, in the hour ETH printed 1583.35 and one hour before BNB printed 456.30.

## Right trade
Hypothetical, from `outcome_candles.csv`: SHORT the 20 Dec 13:00Z high 61.55 to the 21 Dec 14:00Z low 57.25 = +7.0%; or exit at the 20 Dec 13:00Z close 61.28 = +4.04%.

## Lesson
1. The book's three live longs topped in consecutive hours — ETH 1583.35 and SOL 61.55 at 20 Dec 13:00Z, BNB 456.30 at 14:00Z — and all three hit SL within 30h. Falsifiable: when every live long prints its high in the same 1-2 hours, is that hour the top?
2. Funding at the cap on a 0.88%-ATR asset caps continuation: the TP 2.3% above the window max needed a new high the crowded long side could not buy.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
