# Review — PENDING_2027-01-01T1120Z_TRUSTUSDT → EXPIRED

**Outcome: EXPIRED (bare). The resting GTX bid 0.05884 was pulled; never filled; no position, no %.**

Window walked: 2027-01-01T11:20Z → 12:45Z. Two 1h bars overlap (11:00Z O 0.06396 H 0.06409 L 0.06362 C 0.06390 vol 100965; 12:00Z forming O 0.06400 H 0.06464 L 0.06400 C 0.06434). Entry 0.05884 untouched — the since-placement low 0.06362 sits 8.1% above it. The cascade-retest the bid was posted for never came.

Why it ended: the 11:41Z audit (Aoki, independent) found the leg unplaceable-as-bracketed and structurally inferior to the SHORT: TP 0.0660 = +12.17% from fill outside the PERCENT_PRICE 1.10 ceiling at acceptance; SL 0.0529 cleared the 10% triggerProtect floor by 5.6 ticks only; a two-sided same-symbol book nets one-way and breaks reduce-only brackets; worst legal stop fill 0.04761 = 1.9× declared risk. The 11:41Z jev_decide chose short_only (P=0.66). This mandate's Duval enumeration of ALL open orders (exactly 5) omits the bid, and Avbl 1948 ≈ E 2062 − 114.57 (the five-ticket book margin) confirms it off the book — the cancel is executed, confirmed APPLIED by USER at 12:45Z. Its tp_trigger_source = CONTRACT_PRICE also violated the mandate's Mark-only rule; it must not be revived as written.

The SHORT leg (PENDING_2027-01-01T1120Z_TRUSTUSDT-2) carries the group's thesis into the Jan 5 unlock.