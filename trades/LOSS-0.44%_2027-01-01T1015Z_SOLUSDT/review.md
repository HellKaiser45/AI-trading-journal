# Review — SOLUSDT LONG, LOSS-0.44%

**Outcome: LOSS-0.44% equity (R -1.29 against the plan's 0.34% declared risk).** Filled 60.10 at 2027-01-01T14:30Z; the APPLIED stop 57.90 was touched at 2027-01-02T00:10Z and the position closed flat.

## What was walked
The window runs from `place_at` 2027-01-01T10:15Z to the stop exit 2027-01-02T00:10Z on 1h candles (`outcome_candles.csv`). The resting LIMIT LONG 60.10 (order 5612747269) was untouched for the first hours (since-placement low 60.57 at 10:00Z), then the 14:00Z finalized bar printed L 60.02 (5m 14:30Z 60.03 n380) through the limit — FILLED 60.10 at 14:30Z per the LIMIT touch rule. The 12:45Z venue read (Duval) showed the order naked (zero exit legs); the 15:04Z `confirm_entry_filled_arm_exits` revision proposed arming TP 63.00 / SL 57.90 MARK_PRICE closePosition.

The stop that fired was 57.90, the level moved to by the 10:33Z `move_sl` (APPLIED 12:45Z) because the original plan SL 58.40 was inside SOL's triggerProtect 3% floor (58.297) and would have been refused at go-live. 57.90 sat below the 200h low 58.03 — structurally honest.

## Why it ended
The overnight Iran-driven crash (US/Israel strikes Jan 1→2, Hormuz risk; crypto the only open risk market with Wall Street closed) took SOL from 60.10 down through 58.03. The 21:00Z Jan 1 bar broke down (L 58.93), 22:00Z L 58.53, 23:00Z L 58.30, and the 00:00Z Jan 2 bar printed L 57.16 — through the 57.90 stop at 00:10Z. SL fills at its level 57.90. TP 63.00 was never approached (post-fill high 61.06).

## The numbers
- entry 60.10, exit 57.90 → price move (57.90-60.10)/60.10 = **-3.66%**.
- s=1.5, L=8 → equity_pct = 1.5 × 8 × (-0.036606) = **-0.44%**.
- planned_risk_pct = the PLAN's declared risk (original SL 58.40): d = 1.70/60.10 = 2.829%, 1.5 × 8 × 0.028286 = **0.34%**.
- r_multiple = -0.44 / 0.34 = **-1.29**. The R is worse than -1.00 because the APPLIED stop move widened the live stop (57.90) beyond the plan's 58.40 to clear triggerProtect — the plan/outcome gap is the lesson, and R is measured against the plan's declared risk, never the moved stop.

## Caveat named
The exit legs' venue arming was PROPOSED, not independently confirmed (account endpoints 401). The user's full-book report confirms the loss realized at ~-0.44%, consistent with the 57.90 stop firing. Graded on that confirmation.