# Review — PENDING_2027-01-01T1210Z_THEUSDT-2 → EXPIRED

**Outcome: EXPIRED (bare). Rung 2 withdrawn with the whole THE group; never placed, never filled; no %.**

Window walked: 2027-01-01T12:10Z → 12:45Z, the forming 12:00Z 1h bar (flat 0.02035, vol 2.4). Entry 0.01950 untouched, 4.2% below the print.

Why it ended: the group decision (jev_decide 12:45Z drop_group P=0.48; both fix variants contradicted the 48h TP-reachability requirement; as-written group RR 0.88 negative edge). This rung carries a second, independent venue failure: under Aoki's fix its TP 0.02182 is 7.601% from the placement mark 0.02027871 — inside the 10% triggerProtect floor, so the OTOCO TP leg is refused at submission. Only post-fill arming could place it, leaving an unprotected window on a rung whose fixed RR is exactly 1.00 (breakeven before fees on a 0.148%-spread name). As written its RR was 0.852.

Never placed (Duval's 5-order enumeration; Avbl arithmetic). withdraw_ticket APPLIED by AGENT at 12:45Z; bare EXPIRED, no [result]. See the group folder (THEUSDT) for the full decision record and the group's margin/risk accounting.