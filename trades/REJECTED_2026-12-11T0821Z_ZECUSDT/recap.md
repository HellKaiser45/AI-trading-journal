# Recap — REJECTED_2026-12-11T0821Z_ZECUSDT
**TL;DR** REJECTED · The fragile-floor breakdown short was right on the chart but already triggered 8h before evaluation; chasing at Pos 0.02 with the next floor 3% away is negative expectancy.

`ZECUSDT 1h · NO TRADE · best candidate SHORT LIMIT 726 TP 695 / SL 752 (RR 1.19) · evaluated 12-11T08:21Z · JEV none 0.98`

## Plan / predicted
Chart (12-10T23:56Z, 747.88) showed ZEC pressing the fragile 740-744 floor in a one-way HTF downtrend from the 960-983 double top — a Setup B breakdown SHORT below ~738 targeting the 683 flush origin. No ticket placed; the orange path is a counterfactual, not an order.

## Why (chart input)
HTF down, LTF rolling over, lower highs 860→845→830→810→800, repeatedly tested 740-744 shelf, Dec 3 wick 683 as magnet. On the chart alone the breakdown short was correct.

## What happened
By 08:16Z the move had paid: 01:00Z broke 740-744, 04:15Z bounce stalled 750.58, 07:00Z broke 722-731 to a fresh 706.52 (close 709.67, -9.64% 24h). Pos 0.021, -8.1% below 48h VWAP 772, next floor 683 only 3.2% away. All structures failed RR>=2 with envelope SL: STOP 704 RR 0.29, retest 726 RR 1.19, near-market RR 0.63, knife LONG RR 0.90 (no washout/climax: vol 415.9 vs 3597 max). Catalysts (governance divide, ETF outflows $4.85M, French privacy bill) confirmed the regime but could not fix geometry.

## Right / wrong
Right: reading the fragile floor and refusing to chase after the fact. Wrong (avoided): shorting 709 sells the range bottom with 3% room to the next floor and 6-9% envelope risk — the mirror of the forbidden top-buy.

## Right trade
Counterfactual: the same short triggered ~738 on the 01:00Z break, covered 706, paid ~+4.3%. That window closed before the chart reached me; arm the trigger when the chart is live, not after the cascade.

## Lesson
1. A chart snapshot is stale once its predicted breakdown has printed: re-measure Pos and distance-to-next-floor on live klines; at Pos<0.05 with the next floor <1 ATR-day away, stand down.
2. Re-arm ZEC only on a retest of 740-750 with RR>=2 or a fresh coil — not on the cascade.

Evidence: `decision_tree.dot` `graphpoints.csv` `research_log.txt`
