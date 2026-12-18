# Recap — LOSS-2.11%_2026-12-17T0927Z_XRPUSDT
**TL;DR** LOSS · A short limit on a 168h-VWAP shelf inside a 100%-short crowd was filled and squeezed 2.7% through its stop in 6h; the shelf never rejected.

`XRPUSDT 1h · SHORT LIMIT 0.7590 · TP 0.7295 (+3.88%) / SL 0.7750 (−2.11%) · RR 1.84 · placed→settled 24.5h · P(fill) 0.64 · P(TP|fill) 0.43`

## Plan / predicted
Fade the 0.7590-0.7618 shelf (17 Dec 08:00Z rejection high + 168h VWAP 0.7608) on the retest of the 16h bounce; invalidated above 0.7618, SL 0.7750, TP 0.7295 (0.70x toward 0.7148). Forecast: 0.759 → 0.7295 in ~48h, nothing above the shelf first.

## Why (chart input)
HTF 8-day downtrend (LH 0.8338/0.8184/0.7932/0.7618; LL 0.7620/0.7315/0.7299/0.7148), LTF +5.8% bounce off 0.7148 stalling at the shelf, Pos 0.35, span 15.7%, ATR14(1h) 0.00532. Hedge evidence: smart-money 12/12 SHORT, one_sidedness 1.000, fresh_share 0.083 → half size; BTC a 4h lower high in a −27% drawdown.

## What happened
Filled at 0.7590 on the 09:00Z candle (high 0.7598). MFE 0.66% (low 0.7540); MAE 2.69% (17:00Z high 0.7808); SL 0.7750 printed at 15:00Z (high 0.7794), 5h20m after fill. TP 0.7295 never printed: post-placement low of the window 0.7536 (18 Dec 10:00Z), last close 0.7544.

## Right / wrong
Wrong on direction and timing. The bounce did not stop at the shelf: 0.7590 broke on the 10:00Z candle and price ran to 0.7920 (17 Dec 21:00Z) — 2.6% above the shelf and above the invalidation pivot. The rejection high was a pause, not resistance. The 8-day downtrend did resume (0.7920 → 0.7536, −4.8%), 6h after the stop was gone. Right: the crowding veto halved size.

## Right trade
Hypothetical, from outcome_candles.csv: LONG 0.7540 → 0.7920 (17 Dec 21:00Z) = +5.0%; or SHORT 0.7920 → 0.7544 (18 Dec 10:00Z) = +4.75%. Neither is a trade result.

## Lesson
1. A 168h VWAP plus one rejection high is not resistance when price arrives with rising LTF lows: the 0.46 JEV P(stop survives a 48h relief bounce) named the risk and the outcome sat inside it.
2. A 100%-short, 8%-fresh crowd making higher hourly lows is squeeze fuel — 0.7920 was the level the bounce actually paid, and the stop was sized to the pivot instead.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
