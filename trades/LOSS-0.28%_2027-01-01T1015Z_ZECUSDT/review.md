# Review — ZECUSDT LONG, LOSS-0.28%

**Outcome: LOSS-0.28% equity (R -1.00).** Filled 1005 at 2027-01-01T21:15Z; SL 949 touched at 2027-01-02T02:50Z; closed flat.

## What was walked
Window: `place_at` 2027-01-01T10:15Z → stop exit 2027-01-02T02:50Z, 1h candles. The resting LIMIT LONG 1005 (order 3067680253) was untouched for hours (since-placement low 1021.58 at 11:00Z, then 1006.13 at 14:00Z — 1.13 above the entry). The 21:00Z Jan 1 bar printed L 996.84 through 1005 — FILLED 1005 at 21:15Z on the breakdown catch. The 12:45Z Duval read showed the order naked; the APPLIED plan carried TP 1085 (moved from 1080 by the 10:33Z `move_tp` to clear triggerProtect 5% robustly) / SL 949.

## Why it ended
The fill was a breakdown catch into the Iran-driven cascade. Post-fill the price never rallied: 22:00Z L 986.33, 23:00Z L 988.46, 00:00Z L 979.72, 01:00Z L 971.57, and the 02:00Z Jan 2 bar printed L 947.43 through the 949 stop at 02:50Z. SL fills at 949. TP 1085 never approached (post-fill high 1007.20). ZEC continued to 881.78 (07:00Z) after the exit — the cascade was not over at the stop.

## The numbers
- entry 1005, exit 949 → price move (949-1005)/1005 = **-5.57%**.
- s=1.0, L=5 → equity_pct = 1.0 × 5 × (-0.055721) = **-0.28%**.
- planned_risk_pct = 1.0 × 5 × (1005-949)/1005 = **0.28%** (SL unchanged from plan).
- r_multiple = -0.28 / 0.28 = **-1.00** (a clean stop loss).

## Caveat named
Exit-leg venue arming was PROPOSED (account 401); the user's full-book report confirms the loss realized at ~-0.28%, consistent with the 949 stop firing. The TP move to 1085 was APPLIED but irrelevant to the outcome (never approached). Graded on the user confirmation.