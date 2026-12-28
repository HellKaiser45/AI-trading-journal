# Recap: WIN+3.21%_2026-12-25T2050Z_BTCUSDT

## Did the price follow the forecast path?

The forecast (`graphpoints.csv`, drawn in `chart_prediction.svg`) was: fill the 49,900 bid by
26 Dec 06:00Z, then 49,300 by 26 Dec 12:00Z, 48,800 by 26 Dec 18:00Z, and TP 48,300 by
27 Dec 00:00Z. Against the tape that followed (`outcome_candles.csv`):

- Fill: ~9h EARLY — 25 Dec 21:38Z vs the 26 Dec 06:00Z row. The bid was taken on the first push.
- 26 Dec 12:00Z leg: LANDED — close 49,229.9 vs 49,300 forecast (−0.14%).
- 26 Dec 18:00Z leg: MISSED — close 49,609.6 vs 48,800 (+1.66%); the tape bounced instead.
- TP-by-27-Dec-00:00Z: MISSED by ~28h — close then 49,211.6; TP actually printed 28 Dec 04:09Z.
- Endpoint level: DELIVERED — 48,300 touched, and the market overshot to 47,659.2 by 07:45Z.

Direction right from the fill; the intermediate timing and one leg's distance were wrong; the
target level was right and arrived a day late. This is the record's recurring signature (the
ZEC/SOL learning pass, run 2026-12-27T2220Z): levels anchored to fetched structure mostly hold,
the path's timing is the usual miss, and "the endpoint is the forecast." The bracket — not the
path — is what banked the money: it survived two 49,900 reclaims and a higher high (50,409.2)
that the path never drew.

## The two grades, separately

**Was the decision good?** Yes, on what was knowable at placement. The claim was checkable
(short a bounce into the 49,918 vwap12 / 50,000 round number, target the 48,280 vwap72); the
evidence was sourced (Aster klines, CoinGlass, Binance coin-OI showing the rally was covering,
Sharpe short-heavy liquidations); the falsifier was real and specific (hourly close > 50,666.6
or a 49,900 reclaim that holds); the stop 50,720 sat above the falsification print, not inside
the noise; the size (0.010, ~499 notional, 5x) was argued against a book that was net long alts.
The same call would be made again from the same information. One honest caveat: the entry was a
LIMIT that filled on the first touch — good — but the forecast's TP timing (27 Dec 00:00Z) was
over-confident by a day; that is a path-honesty note, not a decision defect.

**Was the outcome good?** Yes — the market did what the claim said: the supply shelf capped the
reclaims and price fell to the target. +3.21% gross, +16.00 USDT net (maker both legs).

## Quadrant

**Right for the right reason.** The call the fund wants to repeat: a sourced, falsifiable fade
of a covering-rally into a named supply shelf, with a stop above the falsification print and a
target on fetched structure, held through two wounds because the falsifier never fired.

## What would have made it better

Concrete, and pointed at something the fund controlled: the forecast's intermediate legs and TP
timing. The 26 Dec 18:00Z leg (close 48,800) printed ~31h late (28 Dec 01:00Z close 48,777.6 was
the first close under 48,800) and the 27 Dec 00:00Z TP row ~28h late (28 Dec 04:09Z); a path that
drew the bounce-first shape (the 27 Dec 17:00Z higher high) would have matched the tape. Nothing to fix in the bracket or the management — the director's 23:37Z KEEP on the failed
third reclaim was validated ~4.5h later, and the standing stop was never in danger. "Nothing" is
the answer on execution; the timing miss is logged so the next forecast draws the bounce, not a
straight line.

## What the fund will do differently

Nothing on this setup — do not change a method because a good call won. Carry the evidence with
its sample size: BTCUSDT is now n=6, 2W/4L, −1.53% gross — still an anecdote, not a bucket to
size by. The transferable lessons, each pointing at a ticket: (1) a stop above the falsification
print survives the wounds that a tight stop would have taken (this ticket; contrast the BNB
23 Dec sub-ATR stop, LOSS-2.34%); (2) flat coin-OI through a spike says covering happened, not
that it is finished — the 23 Dec recap's line, re-confirmed here; (3) the endpoint is the
forecast, the path is usually wrong (ZEC/SOL learning pass). The orphan-leg worry the brief
raised did not materialize: the venue auto-expired the reduce-only SL at the TP fill — a venue
behavior worth remembering, not a hole in this book.
