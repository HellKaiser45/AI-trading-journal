Recap — the deep rung of the ladder, and what a ladder is worth when the venue collapses it.

The forecast in `graphpoints.csv` for this rung was the same shape as rung 2's, one notch more ambitious: 0.0226 at 22:00Z Jan 1 climbing through 0.0238 / 0.0252 / 0.0272 / 0.0284 to 0.0304 at 22:00Z Jan 2 and 0.0310 at 02:00Z Jan 3. The price went the other way: never above 0.02331 after the fill, and 0.02119 at the exit.

What was right. The rung did its smoothing job. Rung 2 caught 0.02330 and rung 3 caught 0.02260, giving a blended 0.0228749 instead of 0.02330 — 1.6% better on the whole position. The shared wide stop at 0.01950 was never threatened by any wick in 28 hours. The rung-3-only arithmetic was the best of the ladder: at the aligned 0.02840 it carried 0.577% of equity for 0.309% of risk, R 1.87.

What was wrong. Three things, in order of cost:

1. A ladder that the venue forces into one `closePosition` bracket is not a ladder. The moment rung 2 filled and rung 3 filled behind it, the "increased size on the deeper rung" smoothing stopped being additive risk management and became one concentrated position of 3,379 units at 3x — the whole size now depended on the same single SL. The strategy-1 sizing (0.5 / 0.75 of equity) was chosen to make the group's risk 0.553% in the abstract; in the event the venue gave no way to keep the rungs independent.
2. Rung 3's own target (0.03040) was never reachable and had to be aligned down to rung 2's on Jan 1. The forecast for this rung should have been written at the level the group could actually reach, not at its own rung's arithmetic.
3. The exhaustion premise was a bet on a book that does not trade. 24h quote volume 4.4k-17.6k USDT over 500-1,200 trades — 9 to 15 USDT per trade — and the last 45 minutes before the exit printed eight empty 5m bars. That is a fact that was fetched, was in `research_log.txt`, and was treated as a footnote rather than as a veto.

The lesson. In a 10%-triggerProtect name the exit plan is immutable (any new SL must be ≥10% below mark, any new TP ≥10% above), so the only two outcomes are "the plan level prints" and "exit at market in whatever book exists". Both of those have to be checked against the tape before the ticket is written, not after. A share of equity risked is not the only constraint: the position also has to be exitable, and in a name that prints 9 USDT a trade, it was not.

Recorded numbers: equity_pct −0.140% (name −0.14%), price_pct −6.24%, planned_risk_pct 0.309%, R −0.454. Group with rung 2: −0.276% equity, −5.69 USDT.
