# Review — PREDICTUSDT LONG, LOSS-0.25%

**Outcome: LOSS-0.25% equity (R -1.00), graded at the user-mandated qty 198.3.** Filled 0.7260 at 2027-01-01T15:45Z; the ~0.7000 trailing stop was pierced at 2027-01-02T00:25Z; closed flat.

## Size ambiguity — disclosed, not hidden
Two PROPOSED designs carried the same levels (entry 0.7260 / TP 0.7770 / trail ~0.7000) but different quantities:
- 14:38Z `replace_entry_resize_trail_tp_limit`: the USER's explicit mandate "0.25% equity risk" → qty **198.3**, s=2.3273, 3x, margin 47.99, notional 143.97.
- 15:04Z `resize_cap_cascade_tail_audit_corrections`: an AGENT audit recommendation → qty **74.7**, s=0.877, margin 18.08, notional 54.23, to cap the absolute cascade tail at 0.50% equity.

Neither was confirmed APPLIED. The fill (15:45Z) came after both. The user's full-book report confirms the LEVELS were executed (their mandate) but states no quantity. `jev_decide grade_1983 P=1.0` (10:06Z): grade at the user-mandated 198.3 — the design whose levels the user confirmed, over an unconfirmed agent resize. **If venue Trade History shows 74.7, the realized number is -0.09% and this grading overstates the loss; the correction is a new line per I2 ([result] is not rewritten).**

## What was walked
Window: `place_at` 2027-01-01T12:10Z → trail exit 2027-01-02T00:25Z. The GTX LONG 0.7260 filled in the 15:00Z finalized bar (L 0.7186 through 0.7260) at 15:45Z. The trail (callback 3.6%, initial stop ≈ arm_mark × 0.964 ≈ 0.699864 at fill 0.7260) ratchets up only; price never rallied enough to lift it far. The 22:00Z Jan 1 bar broke down (L 0.7040), 00:00Z Jan 2 printed L 0.6994 through the ~0.7000 trail at 00:25Z. TP 0.7770 never approached (post-fill high 0.7331).

## The numbers (at 198.3)
- entry 0.7260, exit ~0.7000 → price move (0.7000-0.7260)/0.7260 = **-3.58%**.
- s=2.3273, L=3 → equity_pct = 2.3273 × 3 × (-0.035813) = **-0.25%**.
- planned_risk_pct = the declared 0.25% (the user-mandated design risk). r_multiple = **-1.00**.
- At the unconfirmed 74.7 alternative: equity_pct = 0.877 × 3 × (-0.035813) = -0.094% → -0.09%, R -1.00.

## Why it ended
The breakout-continuation bet (TP 0.7770 above the 0.76-0.77 triple top) never broke out; the Iran-driven cascade took PREDICT down through the reclaimed 0.72 shelf and the ~0.7000 trail. The trail did its job — it capped the loss near the declared risk instead of letting the position ride to the 0.6530 floor.