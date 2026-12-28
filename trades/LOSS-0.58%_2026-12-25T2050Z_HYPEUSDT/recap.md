# Recap: LOSS-0.58%_2026-12-25T2050Z_HYPEUSDT

## Did the price follow the forecast path?

The forecast (`graphpoints.csv`): fill the 68.70 flush-low bid by 26 Dec 08:00Z, base, then
return to the 70.93 double top — 69.60 by 26 Dec 14:00Z, 70.40 by 26 Dec 20:00Z, TP 70.90 by
27 Dec 04:00Z. Against the tape (`outcome_candles.csv`):

- Fill: ~4h EARLY — 26 Dec 04:07Z vs the 08:00Z row.
- 26 Dec 14:00Z leg: close 69.860 vs 69.60 — landed, slightly ahead.
- 26 Dec 20:00Z leg: close 69.729 vs 70.40 — missed; the tape stalled.
- TP-by-27-Dec-04:00Z: missed (close 69.249 vs 70.90).
- The SHAPE (flush -> base -> return to the top) DID occur, ~15h late: the fourth test of the top
  printed 70.65 at 27 Dec 19:00Z, 0.25 short of the 70.90 target, then rejected.
- After that the path diverged for good: the higher-low ladder broke overnight
  (68.561 -> 68.168 -> 67.194) and the stop took the leg at 05:17Z.

So the read was right about the geometry for a day — the flush low held, the base built, the top
was retested — and wrong about the resolution: the double top held a FOURTH time (70.65 < 70.93)
and the ladder that the whole thesis leaned on gave way with the broad market. MFE +2.84%
(68.70 -> 70.65) round-tripped to a −0.58% stop. The forecast's endpoint (the top) was the right
level to aim at and the wrong level to expect to break.

## The two grades, separately

**Was the decision good?** Yes. The claim was checkable (bid the 68.612 flush low, let the
higher-low ladder carry it back to the 70.93 top); the evidence was sourced (klines, the exact
double top, coin-OI showing covering); the falsifier was real (hourly close < 67.18, or the top
rejected a third time with a lower high < 69.95); the stop was trailed to 68.30 under the 68.506
higher low the read stood on — a management decision the 26 Dec read argued explicitly. The size
(7.27, ~499 notional) matched the others. The same call would be made again from the same
information. The trail was the best thing done on this ticket.

**Was the outcome good?** No — the market did not do what the claim said. The top held, the
ladder broke, the stop fired. −0.58% gross, −3.335 USDT net with taker fees and slippage.

## Quadrant

**Wrong with a good process.** A falsifier-adjacent structure (the ladder) broke and the fund's
own stop respected it; the evidence was good and the market disagreed. Nothing to fix in the
method. Do not change a method because a good call lost — and specifically, do NOT undo the trail
that turned a −2.04% loss into −0.58%.

## What would have made it better

Concrete, pointed at something the fund controlled: the target. The TP 70.90 sat 0.03 under a
double top (70.93) that had already rejected twice and then a third and fourth time. The
26 Dec trail read itself named this — "the 70.90 target is 0.6% from a level that has already
rejected twice; a third rejection pays nothing if the stop is still 3.3% away." A target INSIDE
the rejection zone (e.g. the 70.4–70.65 shelf the tape actually reached) would have banked the
+2.5–2.8% excursion instead of round-tripping it. That is the same "exit at the shelf, not above
it" lesson the fund's own 25 Dec ZEC long recap named. The trail was right; the target was one
shelf too high — the record's recurring "final forecast step one shelf too far" signature.

## What the fund will do differently

On this geometry (a long aiming at a multiply-defended top): price the target at the shelf the
tape can reach, not at the top it keeps rejecting — or take the excursion when the top rejects
again. Evidence with its sample size: HYPEUSDT is now n=5, 2W/3L, +3.65% gross — an anecdote.
The trail lesson points at this ticket and is validated by the counterfactual (−2.04% untrailed
vs −0.58% trailed); the target lesson points at this ticket and the 25 Dec ZEC recap. The
discretionary 68.50-close line never fired ahead of the stop here — it was a backstop that the
bracket beat by ~43 minutes; keep it as a backstop, not a substitute for the stop.
