# Recap — EXPIRED_2026-12-05T2044Z_UNIUSDT
**TL;DR** EXPIRED · The 3.685 limit missed the fill by 0.30% and the trade it predicted ran +11.7% without it — far-limit adverse selection in one chart.

`UNIUSDT 1h · LONG LIMIT 3.685 · TP 4.085 (+10.85%) / SL 3.29 (−10.72%) · RR 1.01 · 05T22:05Z→08T22:00Z · P(fill) 0.95 modelled / 0 realised · P(TP|fill) n/a`

## Plan / predicted
Bid the post-capitulation base at 3.685 (0.20 ATR under spot) after a −8.5% coin-OI washout, 15x volume climax and two higher lows; base-rate study said P(up first | broke) = 79%, forward-48h median +1.31%.

## Why (chart input)
HTF −26%/5d, Pos 0.21, spot 5.1% under the 48h VWAP, flat funding, retail longAccount 0.58 — the journal's capitulation_bottom state (jev_classify p=0.99).

## What happened
From `outcome_candles.csv` (863 × 5m): window low **3.696** at 05T23:20Z — the limit at 3.685 was never touched, missing by 0.011 (0.30%). Price then ran to **4.117** at 07T05:25Z, through TP 4.085, and closed the window at 3.857. The forecast path was right; the order never existed.

## Right / wrong
Right: direction, state read, TP level (4.085 printed), stop placement (never approached). Wrong: entry depth — the modelled 95% fill at 0.15–0.30 ATR was the 5% tail, and the whole +10.85% ticket evaporated for 11 tenth-cents.

## Right trade
Counterfactual, same candles: a MARKET long at the 22:05Z open (~3.73) with the same TP banks +9.5%; a limit at 3.70 (0.10 ATR) fills at 23:20Z and banks the full +10.85%.

## Lesson
1. In a confirmed capitulation-bottom state, pay the taker spread or quote ≤0.10 ATR: a 0.30% miss cost the entire +10.85% move (fill 0%, TP touched anyway).
2. The state call can be perfect and the ticket still earn $0 — grade entry mechanics separately from direction.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
