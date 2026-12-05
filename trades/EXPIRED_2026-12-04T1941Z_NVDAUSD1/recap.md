# Recap — EXPIRED_2026-12-04T1941Z_NVDAUSD1
**TL;DR** EXPIRED · The 4.02%-away fade limit never filled while the thesis played out anyway — the overridden guardrail #2 warning was the load-bearing one.

`NVDAUSD1 1h · SHORT LIMIT 144.90 · TP 130.70 (−9.80%) / SL 149.90 (+3.45%) · RR 2.84 · placed→cancelled 12-04T20:00Z→20:45Z · P(fill) est. 0.50 · P(TP|fill) untested`

## Plan / predicted
Sell the first counter-bounce into the 144.86–145.71 shelf inside a 4H lower-high sequence, not chase a −14.9% three-session fall. Alternatives priced first: MARKET 139.62 RR 1.11, breakdown STOP_MARKET RR 0.80; only the fade cleared 2:1.

## Why (chart input)
Spot 139.30 sat below every VWAP from 12h (141.01) to 168h (149.36), Pos 0.112 of the 136.84–160.78 window. The 12-04T13:00Z rejection high 144.86 marked the shelf; the 5.00-pt envelope cleared the 3.59-pt floor and 2.60× ATR1h.

## What happened
`finalize.py` warned the entry sat 4.02% from spot and that far limits missed ~44% of winning trend moves; the warning was accepted deliberately with a logged counter-argument. The counter-bounce never came: the post-placement high was 139.59, 3.8% under the limit, and price fell monotonically to 131.80 at 12-05T01:00Z.

## Right / wrong
Right: direction, the lower-high read, envelope sizing, and refusing to chase a spent breakdown.
Wrong: the execution slot. The exact guardrail overridden decided the outcome — a near-market entry at 139.30 would have captured the +5.3% the limit watched from 4% away.

## Right trade
Counterfactual from the same candles: SHORT MARKET 139.16 at 20:00Z, low 131.80 at 12-05T01:00Z = +5.29%. The 0.717× target 130.70 was still not reached — the low stopped 0.84% above it — so even a fill settles as a give-back, not a WIN.

## Lesson
1. A limit >4% from spot in a one-way tape is not a better price, it is a different trade: it converted +5.29% MFE into 0.00%. Quote the fade on the bid/ask edge, or take the STOP_MARKET.
2. The 0.717× target missed the measured low by 0.84%. On a −15% impulse in 48h, scale to 0.65×–0.70×.
Evidence: `trade.toml` `graphpoints.csv` `research_log.txt` `decision_tree.dot` (cancelled before `resolve_expired.py`, no candles)