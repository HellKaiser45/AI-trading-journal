# Review — PENDING_2026-12-31T2330Z_ANTUSDT-1 → EXPIRED

**Outcome: EXPIRED (bare). Withdrawn before placement; never filled; no position, no %.**

Window walked: place_at 2026-12-31T23:30Z → 23:40Z withdrawal. The only candle overlapping the window is the forming 23:00Z 1h bar (O 143.89 H 143.92 L 143.37 C 143.37, outcome_candles.csv). Entry 141.8 was never touched (bar low 143.37 > 141.8). The order was never placed on the venue — the batch sat in Duval's placement queue.

Why it ended, named numbers (book review, fresh exchangeInfo 23:30:48Z HTTP 200):
1. Preflight #3 FAIL: ANTUSDT requiredMarginPercent 33.33 → max leverage 3.0x; ticket declared 5x. The venue would reject it.
2. underlyingSubType ["STOCK"], tags Anthropic — an equity token. Ticket life Dec 31 23:30Z → Jan 3 23:30Z sits entirely inside the US cash-market closure (Jan 1 2027 Friday holiday, Jan 2–3 weekend; computed). The same gap/liquidity condition that filtered QQQ/TSLA/SOXL in the discovery pass.
3. Rung-1 RR 1.03 (TP 151.5 / SL 132.4 from 141.8) is EV-negative at the record's 40.5% win rate (break-even 49%).

Withdrawn by the 23:40Z book review alongside rungs 2–3 (group ant-exhaustion-nye). No replacement ANT ticket was issued: at the legal 3x the ladder's risk shrinks but the closure and rung-1 EV problems remain, and the record's ANT edge (5W/2L, all wins long) does not overcome a weekend of cash-market gap risk. JEV verify: verdict verified (review-flagged on compound evidence); jev_decide refined_book P=0.89 excluded ANT.
