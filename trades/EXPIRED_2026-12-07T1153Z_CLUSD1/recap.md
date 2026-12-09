# Recap — EXPIRED_2026-12-07T1153Z_CLUSD1
**TL;DR** EXPIRED · The 85.0 breakout trigger sat 1.7% over spot in a fading tape and never fired; crude slid to 80.72 instead. $0 — the trigger did its job.

`CLUSD1 1h · LONG STOP_MARKET 85.0 · TP 87.5 (+2.94%) / SL 82.4 (−3.06%) · RR 0.96 · 07T12:40Z→08T21:00Z · P(fill) 0.00 realised · P(TP|fill) n/a`

## Plan / predicted
Buy a confirmed break of the 84.83 24h-high at the NY open, funding −0.028% (shorts pay longs), expecting the 81.76–88.16 range to resolve upward toward the 87.5 interior magnet.

## Why (chart input)
Pos 0.22 in a 5d 81.76–88.16 range, HTF range-down, LTF flat; the trigger was the only long structure allowed above a mid-range spot.

## What happened
From `outcome_candles.csv` (388 × 5m): window high **83.62** at 07T13:35Z — the NY open popped 0.6% then failed, 1.65% short of the trigger. Low **80.72** at 08T01:05Z broke the 5d floor 81.76; close 81.94. The order never triggered.

## Right / wrong
Right: refusing a passive/near-market long — a MARKET entry at 12:40Z (~83.2) would have been stopped at 82.4 for −1.0% and the floor break ran to 80.72. Wrong: the directional lean. Range-down HTF plus a failed NY-open pop was a breakdown state, not a breakout state.

## Right trade
Counterfactual, same candles: a SHORT STOP_MARKET below the 81.76 floor (~81.6) would have filled 08T00:xx and paid ~1.1% to the 80.72 low — thin, pre-FOMC drift, barely worth a ticket.

## Lesson
1. In an HTF range-down with spot mid-range, the fragile boundary is the floor, not the ceiling; the journal's flip rule pointed SHORT here and the long trigger was the wrong side of it.
2. Pre-FOMC commodity ranges compress: a 2.94% target 30h before the Fed with no supply catalyst had no engine.

Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
