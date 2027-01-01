# Review — PENDING_2027-01-01T1210Z_ZEREBROUSDT → EXPIRED

**Outcome: EXPIRED (bare). Rung 1 withdrawn on the user's drop decision; never placed, never filled; no %.**

Window walked: 2027-01-01T12:10Z → 12:45Z. The forming 12:00Z 1h bar overlaps (O/H/L/C all 0.022036, vol 916 as of the 12:39Z fetch — one trade at 12:10Z moved the mark from 0.021823 and it froze there). Entry 0.02280 untouched, 3.5% above the flat tape.

Why it ended: Halden's mandate — "Decision: Drop rung 1." Two independent failures: (1) venue — TP 0.02030 is 7.88% below the placement mark 0.022036, inside the 10% triggerProtect floor, so the OTOCO TP leg is refused at submission (Aoki's table, reproduced on fresh data); arming post-fill was the only legal path and carries an unprotected window. (2) Geometry — RR 0.68 on this rung, group RR 0.998 across both rungs: no edge before slippage on a 1.3–1.8% spread. The funding carry (+0.0569%/8h fresh print, ~$0.09–0.13 over 48h on the group's notional) is real but garnish, not the thesis — the mandate says so in as many words.

Never placed: Duval enumerates exactly 5 open orders (none ZEREBRO) and the Avbl arithmetic shows no new-batch margin. cancel_entry APPLIED by USER at 12:45Z; bare EXPIRED, no [result]. Rung 2 (0.02340, TP 0.01950 = 11.508% from mark — placement-legal) carries the group zerebro-stack-0101 as a single-rung fade of the 200h high 0.023678.