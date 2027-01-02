# Review — ZEREBROUSDT SHORT, EXPIRED (bare)

**Outcome: EXPIRED — the resting short never filled; the tape froze and the order was cancelled. No position, no %, no [result].**

## What happened
The ticket was the single surviving rung of group `zerebro-stack-0101` (strategy 8 take-bound band + 2): SHORT LIMIT GTX 0.02340, qty 1189, s=0.45%, 3x, TP 0.01950 / SL 0.02650. It rested above the market as a fade 1.2% under the 200h high 0.023678. Since placement the highest print was 0.02208 (Jan 1 17:00Z) — below 0.02340, so it NEVER filled.

The tape then froze: 5 consecutive zero-volume hourly bars (04:00–08:00Z Jan 2, flat 0.021004), and the 09:00Z bar printed 1 trade (0.020769, vol 284). 24h quoteVolume $2498, 219 trades. A dead tape cannot fill a fade entry. `jev_decide cancel_expired P=0.77` (prep run; keep_resting reachability CONTRADICTED, reprice_lower 0.13). The user's full-book report confirms "being cancelled."

## Why it ended
The premise (fade the 200h high inside the take-bound band) requires taker/liquidation flow to reach the resting ask. ZEREBRO's flow vanished — the funding outlier (+0.000565, 11× the norm, longs paying) did not produce tradeable volume. The order was pulled because the tape refuted the strategy's premise (no flow), not because a level broke. EXPIRED bare, no cost.

## Process note
This is the second ZEREBRO rung cancelled (rung 1 dropped earlier, TP 7.88% from mark refused at placement). The take-bound band on a sub-$3k/day name is a non-trade — same lesson as TRUST this run. Strategy 8's own manual note warns "the average trade is tens of dollars, so a flow-matched rung is small"; here there was no flow at all.