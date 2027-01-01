# Review — PENDING_2027-01-01T1210Z_FFUSDT → EXPIRED

**Outcome: EXPIRED (bare). Rung 1 withdrawn on the user's drop decision; never placed, never filled; no %.**

Window walked: 2027-01-01T12:10Z → 12:45Z. The forming 12:00Z 1h bar overlaps (O 0.02401 H 0.02410 L 0.02339 C 0.02339, vol 16186 as of the 12:39Z fetch). 5m detail: 12:05Z printed 0.02409, 12:15Z 0.02389, 12:20Z low 0.02351 (3 trades), 12:25Z 0.02339 — the tape crossed the 0.02392 entry inside 15 minutes of the ticket being written.

Why it ended: Halden's mandate — "Rung 1 is dead... DROP IT." The order was never on the venue: Duval enumerates exactly 5 open orders (none FF), and Avbl 1948 ≈ E 2062 − 114.57 (the existing book's margin) leaves no room for a filled FF position (would reserve 7.22). So the Aoki fork resolves to "GTX rejects": a post-only buy at 0.02392 is now 2.1% above the market and would be refused. Even had it placed at 12:10Z, the rung's RR was 0.74 — the 10% triggerProtect floor forces TP ≥ 10% while the structural SL sits 18.48% away; the top rung of this ladder cannot pay. The $37.7k bid wall at 0.02391/0.02397 the rung front-ran broke instead of holding.

cancel_entry APPLIED by USER at 12:45Z; bare EXPIRED, no [result]. Rungs 2 (0.02330) and 3 (0.02260) carry the group ff-exhaustion-0101, each as its own OTOCO with quantity-bearing reduceOnly legs.