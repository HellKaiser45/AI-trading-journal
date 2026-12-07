# Recap — REJECTED_2026-12-07T1153Z_XAUUSD1
**TL;DR** REJECTED · Same XAU verdict at 12:00Z as at 11:29Z: envelope and R:R both fail between the 3759 floor and the 3831 ceiling.

`XAUUSD1 1h · XAUUSD1 · LONG STOP_MARKET 3816.50 (prior ticket, cancelled) · never placed · evaluated 2026-12-07T12:00Z`

## Plan / predicted
Spot 3765 was 0.4% below the 72h VWAP (3779) and the 3831 ceiling had already rejected price; with the honest stop below 3759 the geometry left RR < 1. The conclave scored XAU 0.02 against QQQ 0.44 and crude 0.91.

## What happened
Nothing was placed. Gold held the 3759-3831 band and traded 3772 at 12:00Z.

## Right / wrong
Right: refusing the manufactured stop. Wrong: re-running the same instrument twice in one run.

## Right trade
No clean counterfactual: both levels held, so neither side paid before the NY open.

## Lesson
1. 1. Between a defended floor and a rejected ceiling there is no fade; only a breakout trigger, and only if trigger-to-stop R:R clears 1.
2. 2. A ticket priced twice with no new data must resolve to the same verdict: record it once and move on.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv`
