# Recap — REJECTED_2026-12-07T1129Z_XAUUSD1
**TL;DR** REJECTED · The XAU long was priced twice (11:29Z and 12:00Z) and both times the envelope/R:R test failed.

`XAUUSD1 1h · XAUUSD1 · LONG STOP_MARKET 3816.50 (prior day's ticket, cancelled) · never placed · evaluated 2026-12-07T12:00Z`

## Plan / predicted
Spot 3765 sat 0.4% under its 72h VWAP (3779) and 1.7% under a 3831 ceiling that had already rejected price on 12-06; the honest stop sat below 3759, which left RR < 1 from a 3816 trigger. The 12:00Z conclave scored the XAU long 0.02 against QQQ 0.44 and crude 0.91.

## What happened
Nothing was placed. Gold chopped 3759-3831 through the Asian and London sessions and printed 3772 at 12:00Z, between the two levels.

## Right / wrong
Right: refusing to manufacture R:R by tightening the stop into the 3759-3831 noise band. Wrong: none on the decision; the error was bookkeeping (two empty folders).

## Right trade
No clean counterfactual: the 3759 floor and 3831 ceiling both held, so neither a long nor a short paid from 12:00Z to the NY open.

## Lesson
1. 1. When spot sits between the shelf and the ceiling, the trade is a breakout trigger, not a fade, and if the trigger-to-stop geometry fails R:R the answer is NO_TRADE.
2. 2. Re-pricing the same ticket an hour later with no new information is process waste: one conclave, one verdict.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`
