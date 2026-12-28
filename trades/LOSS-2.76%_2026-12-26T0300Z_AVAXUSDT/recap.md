# Recap: LOSS-2.76%_2026-12-26T0300Z_AVAXUSDT

## Did the price follow the forecast path?

The forecast (`graphpoints.csv`, the ladder appended at the 27 Dec 10:00Z backfill): a converging
base under 6.06 and above 5.63 resolves upward — 5.875 by 27 Dec 16:00Z, 5.92 by 20:00Z, 5.945 by
22:00Z, then 5.970 / 5.995 / 6.020 / 6.040 / 6.060 (TP) by 28 Dec 08:00Z. Against the tape
(`outcome_candles.csv`):

- Every ladder row MISSED. Actual closes: 27 Dec 16:00Z 5.756 (vs 5.875), 20:00Z 5.757 (vs 5.92),
  22:00Z 5.732 (vs 5.945); 28 Dec 00:00Z 5.704 (vs 5.970), 02:00Z 5.635 (vs 5.995), 04:00Z 5.615
  (vs 6.020), 06:00Z 5.583 (vs 6.040), 08:00Z 5.544 (vs 6.060).
- The best print since the fill was 5.836 (27 Dec 18:00Z) — it never even reached the first ladder
  rung, and it rejected.
- The base the thesis leaned on (the 5.648 higher low) BROKE: the 02:00Z close 5.635 printed below
  it, and price ran to 5.508 (07:00Z low). Direction WRONG from 27 Dec 20:00Z onward.

This is not a timing miss or a one-shelf-too-far endpoint — the whole upward resolution failed.
The 27 Dec 22:28Z read's "behind schedule, not refuted; a stall is not a refutation" was an honest
call on the evidence then (the 5.648 line had not printed, the higher-low ladder was intact), but
the tape resolved it against the thesis within ~4h. The stop, not the passed horizon, is what
closed the ticket.

## The two grades, separately

**Was the decision good?** Mixed, and the origin is the problem. The leg was OPENED ON THE VENUE
WITH NO WRITTEN REASON — no thesis, no falsifier, no size argument at placement. That is a process
failure the backfill itself names ("the leg was opened with no written reason... the defect this
file repairs"). The reconstructed thesis (27 Dec) was checkable and its invalidation (5.648) real,
and the management SINCE the backfill was sound: the 69->35 halving removed half the dollar risk
from a net-long book, the bracket was venue-standard (MARK_PRICE + priceProtect, the safer wick
setting), and the discretionary 5.648 line was written. But a reconstructed thesis is not a
decision made with a falsifier in hand. Judged on what was knowable AT PLACEMENT, the process was
wrong — there was no written claim to check.

**Was the outcome good?** No — the base broke, the stop fired, −2.76% gross on the remainder
(−5.9907 USDT net), −7.92 USDT net across the whole 69->35 history.

## Quadrant

**Wrong with a bad process** at the origin (no written reason at placement), with sound damage
control afterward. The loss is the origin defect's price; the halving and the bracket capped it.
This is the expensive quadrant in the ordinary way — but the part to fix is the origin, not the
management, which behaved correctly once the record existed.

## What would have made it better

Concrete, pointed at something the fund controlled:
1. A written thesis BEFORE placement. The single biggest defect — a position the record cannot
   see is a position the record cannot learn from (the line the last two runs flagged). This
   ticket is that defect realized as a loss.
2. The entry was the "bids too deep" pattern again: the parent ticket (EXPIRED_2026-12-24T0935Z)
   bid 5.79 and missed by 1.35% while the target printed; this fill came only because the market
   flushed down to the bid. A bid that fills because the market is falling INTO it, in a base that
   then breaks, is a bid catching a falling knife — the same geometry as the TAO near-misses, but
   here it filled and lost.
3. The halving was right and should be repeated when a leg is the only loser in a net-long book;
   it cut the realized damage roughly in half.

## What the fund will do differently

No position opens without a written, falsifiable thesis and a size argument — this ticket is the
evidence for that rule, not a preference. Evidence with its sample size: AVAXUSDT is now n=4,
0W/2L/2 bare EXPIRED, −6.81% gross — an anecdote, and the pattern is "bids too deep" plus the
no-written-reason origin. The management lessons (halve the only loser in a net-long book; keep
MARK_PRICE + priceProtect on a thin book; the discretionary close line is a backstop the bracket
can beat) point at this ticket and are validated by the sequence here. Do not change the bracket
or the halving because the thesis lost — fix the origin.
