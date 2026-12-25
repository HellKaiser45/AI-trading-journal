# Recap — EXPIRED_2026-12-24T0935Z_AVAXUSDT
**TL;DR** EXPIRED (order pulled, nothing held) · the bracket paid its TP 5.2h after placement while the 5.79 bid was never touched (low 5.868, 1.35% above), so the read was right on direction and wrong on sequence — the failure mode of a deep limit is missing the move, not losing.

`AVAXUSDT 1h · LONG LIMIT 5.79 · TP 6.06 (+4.66%) / SL 5.63 (−2.76%) · RR 1.69 · placed 24 Dec 09:46Z → pulled 25 Dec 15:31Z · P(fill) medium · P(TP|fill) high`

## Plan / predicted
5.94 → 5.93 → 5.90 → 5.87 → 5.84 → 5.81 → fill 5.79 in the 24 Dec 15:00Z candle → 5.80 → 5.83 → 5.86 → … → 6.06 by 25 Dec 08:00Z; invalidated by an hourly close below 5.648 (the 23 Dec 16:00Z higher low).

## Why (chart input)
A three-week converging base 4.94-6.33 — lower highs 6.708 (1 Dec) → 6.204 (19 Dec) against higher lows 4.94 (4 Dec) → 5.414 → 5.540 (22 Dec) — plus a fresh higher-low ladder 5.576 → 5.648 → 5.812 with spot 5.94 above all six VWAPs and coin OI building for six consecutive hours. The entry 5.79 was the v48 5.7449 / v72 5.7381 / v24 5.7875 confluence and the 5.710-5.776 shelf holding 34% of the last 90 bars' volume; the stop 5.63 sat 0.32% under the higher low the ladder would be falsified by.

## What happened
Never filled. Over the 31-candle window the lowest print was **5.868** (24 Dec 20:00Z), 1.35% above the limit. TP 6.06 printed first, in the 24 Dec 15:00Z candle (high 6.116, close 6.068) — 5.2h after placement — and price then gave back to 5.868, made a second, lower high of 6.072 on 25 Dec 10:00Z, and closed 5.896 at 15:00Z. No hourly close below 5.648 ever printed (window low 5.868), so the ticket's named invalidation was never reached: the thesis was not refuted, only mis-sequenced. At the 25 Dec 15:31Z review the tape had rolled over with the complex — Sharpe brief 15:09Z showed 23 of 71 perps up / 46 down (against 68/70 up on 24 Dec), BTC 49,246 off its 10:00Z high 50,666, 24h liquidations $86.37M long vs $82.32M short — so the order was pulled: a fill would have needed another 1.8% drop into a falling tape.

## Right / wrong
Right: direction and structure. The higher-low ladder held — the pullback bottomed at 5.868, above the 5.812 higher low — and the up-leg to the 6.06 area came twice (6.116, then 6.072) on the tape the ticket read (coin OI building, breadth 68/70 up, shorts liquidated 1.34:1).
Wrong: the sequence, which for a LIMIT bid is the entire ticket. The forecast had the pullback before the leg; the market delivered the leg first and then a pullback 1.35% too shallow to reach the bid. Nothing was risked and nothing was earned — the record's LIMIT bucket showed 12 unfilled of 60 before this ticket, and this is the 13th.

## Right trade
Hypothetical, same candles: LONG LIMIT 5.868 (the 24 Dec 20:00Z low) → TP 6.072 = **+3.48%**; or a bid on the v168 5.8400 / 5.85 shelf, filled 20:00Z and paid +3.6% into the 25 Dec 10:00Z high. Both sit above the 5.812 higher low that the ticket's own structure read was anchored on.

## Lesson
1. A bid 2.5% under spot into a tape where 68 of 70 perps were up did not fill in 29.7h while its TP printed in 5.2h: the deep-limit failure mode is non-participation, not loss. Falsifiable: split the LIMIT bucket by distance from spot (>2% vs <1% at placement) and compare fill rate and mean outcome.
2. The entry level was 1.35% too deep. The actual pullback low 5.868 landed on the v168 5.8400 and above the 5.812 higher low, i.e. the shallow shelf was the one that had to be tested. Falsifiable on the next higher-low-ladder ticket: bid at the last higher low + 0.5 ATR instead of the VWAP confluence, and count the fills.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
