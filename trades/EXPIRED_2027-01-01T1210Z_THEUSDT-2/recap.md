# Recap — PENDING_2027-01-01T1210Z_THEUSDT-2 (EXPIRED bare)

The forecast for this rung: a deeper retest into mid-base 0.01950 fills the GTX bid, then the same group bounce pays 0.02180. What printed: THE froze at 0.02035 — no retest, no bounce, 0–3 trades per 5m bar. The rung never came within 4.2% of filling.

What was right: dropping it with the group. This rung was the clearest case in the ladder — as-written RR 0.852, and under the Aoki fix its TP 0.02182 is only 7.601% from the placement mark, inside the 10% triggerProtect floor: the bracket cannot even be submitted as an OTOCO today. A rung that is both breakeven-after-fix and unplaceable-at-placement is two independent reasons to not trade.

What was wrong: the ladder design assumed a shared SL could be tightened to the lowest rung's legal maximum (0.01719) and lift every rung to RR ≥ 1. It lifts rung 3 to 1.20 and rungs 1/2 to exactly 1.00 — the geometry of a venue floor, not an edge. Mid-base rungs inherit the deepest rung's stop distance while keeping shallower targets; on a 10%-floor venue the middle of a ladder is where RR goes to die.

Lesson (n=1, anecdote, same lesson as the group folder): size the ladder from the invalidation up, and drop any rung whose fixed RR is ≤ 1 before proposing it. The flow filter (rising trade counts) was real in the morning and gone by afternoon — flow is a timing lens (strategy 2), never the setup itself. v2 bare EXPIRED: no [result], no R.