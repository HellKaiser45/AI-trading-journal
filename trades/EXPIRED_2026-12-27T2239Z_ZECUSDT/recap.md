# Recap: EXPIRED_2026-12-27T2239Z_ZECUSDT

## Did the price follow the forecast path?

The forecast (`graphpoints.csv`, stage-4): bounce ~796.8 -> 810.00 fill by 28 Dec 02:00Z (retest of
the 808–814 supply), rejection, break 787.14 by 28 Dec 07:00Z, acceleration through the thin
770–787 book with a relief bounce, TP 743.80 by 29 Dec 08:00Z (~32h). Against the tape
(`outcome_candles.csv`):

- Bounce-to-810 fill leg: MISSED outright. Max high since the break = 799.44 (01:06Z), 1.31% below
  the offer; the 02:00Z fill deadline passed with price at 786.01, not 810. The offer never filled.
- Break-787.14-by-07:00Z leg: occurred EARLY — the 02:00Z hourly close 786.01 already below the
  floor, ~5h ahead of the forecast row.
- Acceleration-through-the-thin-book leg: PRINTED — 06:00Z low 773.28, 07:48Z low 766.44 vs the
  forecast 09:00Z row 770.0. Close to the path, slightly early.
- TP 743.80 by 29 Dec 08:00Z: NOT yet printed at expiry (last 779.37, 4.6% above target). The
  endpoint forecast is still live in the market — but the ticket is dead by its own miss condition.

So the DIRECTION and the breakdown geometry were right (the floor broke and the move ran through
the thin book, roughly on the forecast's timing), and the ENTRY SEQUENCE was wrong: the bounce to
810 that the offer needed never came. The market fell without us. This is the record's
"deep-offer miss" signature, not a direction failure.

## The two grades, separately

**Was the decision good?** Yes, with a priced dissent. The claim was checkable (fade the
836.22/835.57 double top, short a bounce to the 808–814 supply, target the 738–743 demand); the
evidence was sourced (the double top, the one-hour high-volume rejection, the four-touch coil
floor, the VWAP answer on two venues, the calendar, the wires); the falsifier was real (1h close
> 836.22); the SL 848 sat 1.006 ATR above the falsification print, sweep-proof; the TP was interior
on fetched structure. The size (0.500, ~405 notional) was argued as ONE macro exposure with the
live BTC short (r 0.935, beta 1.56), not two independent edges. The director FOLLOWED the risk
manager's wall-anchored 810 over stage 3's fill-band warning, and PRICED the miss explicitly:
"a miss is mandate-permitted absence." The decision was good AND the dissent was recorded, not
smoothed — the thesis contract working as intended.

**Was the outcome good?** For the account, neutral — no fill, no PnL, mandate-permitted absence.
For the read, the direction was right and the entry missed: a fill would be +3.78% open at expiry.
The fund stayed out at a bad price while the market moved — which is exactly what the priced
dissent said would happen, and exactly what the mandate permits.

## Quadrant

**Right for the right reason, with a priced miss.** The thesis was right (the breakdown ran) and
the process was right (sourced, falsifiable, sized as one macro bet, dissent recorded). The offer
not filling is not a process failure — it is the entry-shape risk the director knowingly took and
priced. It is NOT "right by luck": nothing was banked, and the miss was anticipated. The honest
label is a good-process ticket whose entry sequence missed while its direction worked — the fund
stayed out, as the mandate allows, rather than chasing.

## What would have made it better

Concrete, pointed at something the fund controlled: the entry price. Stage 3's fill-band evidence
was right — 810 is +1.66% above the placement mark, in the >1.5% deep-offer band that fills 4/10,
and ZEC's own deep offers went 0/2 (now 0/3) while the market fell without us. A <=1%-from-spot
offer (~803–811, the 95%-fill band) would likely have filled and banked the breakdown — but it
sits inside the coil, the 23 Nov inside-coil shape that got swept to 902.40, and needs the
sweep-proof envelope. The tension is real and was priced: the wall-anchored 810 is sweep-safe but
misses; the near-market offer fills but is the swept shape. The record does not resolve it cleanly;
the director chose absence over a bad price, and the tape validated that the miss was the likely
outcome. A breakdown STOP_MARKET under 787.14 (the 24 Nov / 23 Nov counterfactual shape) would
have caught the move — at taker cost and the late-trigger decay risk the 18 Dec lesson names.

## What the fund will do differently

Nothing forced — the miss was priced and the mandate permits absence; do not chase a fill by
moving the offer into the swept coil. Carry the evidence with its sample size: ZEC SHORT is now
n=11, 4W/2L/1 EXPIRED+1.14%/4 bare EXPIRED; ZEC's own deep offers (>1.5% above spot) are 0/3 while
the market fell without us (28 Oct +1.15%, 14 Dec +2.62%, 27 Dec +1.66%) — n=3, an anecdote, but
the sign is uniform and it is the THIRD time this exact geometry has missed. The transferable
lesson, pointing at this ticket and the 14 Dec / 28 Oct EXPIRED folders: when the level is 2%+ from
spot and the LTF is not bouncing, the same geometry exists at the near side — price the entry where
the tape can reach it, or accept the absence openly. The freshness lesson (18 Dec / 16 Dec) is
applied here by expiring the stale offer rather than letting it rest 3.9% above market to fill on
some later break inside invalidated structure. The execution desk must cancel orderId 3045943463 /
strategy 40103034 and verify the OTOCO dissolved — flagged, not done by this desk.
