# Recap — ZEREBROUSDT SHORT 0.02340, EXPIRED

## Did the price follow the forecast?
There was no path to compare — the tape froze. The forecast expected taker/liquidation flow to reach the 0.02340 fade ask inside the take-bound band, then decay to 0.01950. Instead ZEREBRO printed 5 zero-volume hours and 1 trade in the 09:00Z hour. Price drifted to 0.020769 (below the entry, toward the TP) but with no volume — the move was a placeholder print, not a tradeable path. The entry never filled.

## What was right
- No fill = no loss (EXPIRED bare).
- The cancel decision (jev_decide cancel_expired P=0.77) correctly recognized that a frozen tape refutes the band premise — reachability CONTRADICTED for keep_resting.

## What was wrong
- Strategy 8 (take-bound band) was applied to a sub-$3k/day name with no flow. The band harvests takers and liquidation orders that "have no better place to go" — but on a dead tape there are no takers. The funding outlier (+0.000565, longs paying) was a garnish, not a flow signal.
- The group was already reduced to a single rung (rung 1 dropped: TP 7.88% from mark refused at placement). A one-rung "band" is not a band; it is a naked fade on a dead name.

## Lesson (with sample size)
n=1 this rung; the ZEREBRO group (2 rungs) both failed to fill. Combined with TRUST this run, the pattern is clear: **strategy 8 requires a minimum live flow** (median-level notional + 24h quoteVolume + trades/hour). On dust/frozen books it is a non-trade and should be filtered out at discovery, not placed and cancelled. The replacement set this run applies that filter: dropped BTW ($225 median, thin), avoided ZEREBRO/TRUST dust, and chose names with real books (NEAR $34k median, ZEC $11.9k, ENA $80.7k wall, AVNT ~$1k/side MM quote, HYPE $4k median).

## Quadrant
Wrong venue/flow for the strategy, no cost. The lesson is a discovery filter: no take-bound band without live flow.