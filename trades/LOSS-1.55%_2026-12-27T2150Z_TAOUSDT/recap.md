# Recap: LOSS-1.55%_2026-12-27T2150Z_TAOUSDT

## Did the price follow the forecast path?

The forecast (`graphpoints.csv`): drift 182.67 -> 181.20 over 27 Dec 22:00Z – 28 Dec 00:00Z (fill
in the 00:00Z row), then a climb to 190.00 by 28 Dec 12:00Z. Against the tape (`outcome_candles.csv`):

- The DRIFT leg LANDED, ~49 min early: the 181.2 bid was touched at 23:11Z (vs the 00:00Z row).
  The "bid above the retest low" fix worked — for the first time on TAO the bid FILLED.
- The CLIMB leg FAILED outright: max post-fill high 182.90 (00:00Z) vs the 190 target; price never
  got within 7 points of TP. Instead it rolled over with the market — 04:00Z low 177.69 took the
  178.40 stop, and the tape ran to 174.00 (07:00Z low). The 190@28-Dec-12:00Z endpoint was
  unreachable at exit (last 175.44).

So the entry-timing forecast was right (the pullback came, the bid filled), and the direction
forecast was wrong (the breakout did not continue; it failed). This is the mirror image of the
three prior TAO tickets: those had the direction RIGHT and the entry too deep (never filled);
this one fixed the entry (filled) and got the direction WRONG. The geometry fix and the direction
call are separate skills, and this ticket separates them cleanly.

## The two grades, separately

**Was the decision good?** Yes. The claim was checkable (a pullback into the 180.8–181.5 breakout
shelf fills a bid, then continuation to the 190 supply high); the evidence was sourced (the 26 Dec
expansion on the largest 4h volume since 4 Dec, the 179.58 retest holding the 179.77 shelf, funding
below norm, the burn); the falsifier was real and specific (1h close < 179.5); the bid was the
record's own fix for 4 near-misses (3 TAO + AVAX 24 Dec, all bids too deep), priced ABOVE the
retest low. The director's paper mechanism was disciplined: fill_price added on the touch, levels
NOT amended after the fill, the 0.44-ATR cushion kept as written so the grade answers the defect
honestly, and a pre-committed 00:00Z gate. The same call would be made again from the same
information. The gate was applied ~9h13m late by this desk — named, not hidden — but with the
pre-committed print, so the answer is unchanged.

**Was the outcome good?** No — the breakout failed, the stop fired, −1.55% paper. No venue PnL
(the bid was never placed); the loss is the record's, not the account's.

## Quadrant

**Wrong with a good process.** The entry fix was right and validated (the bid filled); the
direction call was wrong and the fund's own stop respected it. Nothing to fix in the method — and
specifically, do NOT undo the "bid above the retest low" fix because this ticket lost: the fix did
its job (it filled), the market then disagreed. The paper mechanism worked exactly as designed: it
answered the cushion question honestly without venue risk.

## What would have made it better

Concrete, pointed at something the fund controlled: the direction premise was a breakout
continuation in a market that was about to roll over (BTC −3% overnight). The ticket's own
market-wide falsifier was the live BTC short's reclaim — and BTC DID roll, taking TAO with it. A
beta-aware filter (the book was net long alts with one BTC short as the only hedge; TAO is
high-beta) would have flagged that a long here is a leveraged bet on the same risk-on tape the BTC
short was fading. The cushion debate (0.44 ATR vs 1.0 ATR) turned out to be second-order: the
counterfactual SL 174.70 would have lost MORE (−3.59% vs −1.55%), because the direction failure
ran past both stops. The thing to fix is not the cushion — it is taking a high-beta alt long into
a tape the fund's own macro leg was fading.

## What the fund will do differently

On a high-beta alt long: weigh the book's net exposure and the macro leg's direction before
adding correlated risk-on — this ticket is the evidence (it died with BTC's roll, not on its own
geometry). Evidence with its sample size: TAOUSDT is now n=4, 0W/1L/3 bare EXPIRED — the first TAO
fill in the journal, and it lost; an anecdote. The "bids too deep" miss pattern is FIXED (the bid
filled) — that lesson points at the three prior TAO EXPIRED folders and is validated here; the
new lesson (direction/beta) points at this ticket. The cushion question is answered for THIS
geometry by the counterfactual (tight lost less because direction dominated) — one instance, not
a rule; do not generalize it into "tight stops are fine." The paper-fill + pre-committed-gate
mechanism is validated and should be reused whenever the venue cannot take a ticket the record
wants to grade.
