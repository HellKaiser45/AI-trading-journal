# Recap — WIN+2.60%_2026-12-13T1615Z_BTCUSDT
**TL;DR** WIN +2.60% · a momentum-confirming STOP_MARKET beyond the pivot filled exactly on the breakdown and banked the interior target in 21h — the MTF re-alignment trigger did its job.

`BTCUSDT 1h · SHORT STOP_MARKET 47330 · TP 46100 (−2.60%) / SL 48780 (+3.06%) · RR 0.85 · placed 2026-12-13T16:20Z → expired 2026-12-15T13:00Z · P(fill) high · P(TP|fill) won`

## Plan / predicted
Rest a short stop-market just below the fragile support pivot so the order only fills when the LTF floor gives way and re-aligns with the HTF downtrend; TP at an interior magnet, SL beyond the invalidating pivot.

## Why (chart input)
HTF downtrend, price pressing a repeatedly tested floor; a passive limit would have been catching a possible knife, so the trigger was placed beyond the pivot instead.

## What happened
Triggered at 47330 on 2026-12-14T01:45Z when the floor broke, TP 46100 hit at 2026-12-14T22:30Z (+2.60%). Within the window price printed a low of 43664.5 on 2026-12-15T06:50Z — the breakdown ran ~5.6% past the stop price before any meaningful bounce.

## Right / wrong
The trigger geometry worked exactly as designed: no premature fill, momentum confirmation at the break, and the interior target banked well inside the window while the move continued far beyond it. The one structural weakness visible in hindsight: TP was conservative relative to the cascade depth.

## Right trade
Same-candles counterfactual: a runner held past TP toward 43664.5 would have paid ≈+7.75% (≈2.5R); the half-size-at-+50%-distance profit ladder would have banked half early and trailed the rest, which is the journal's proven architecture for exactly this cascade profile.

## Lesson
1. STOP_MARKET beyond a fragile floor in an HTF downtrend filled on the break and never on the knife — zero-cost stand-aside when wrong, momentum entry when right; keep using it instead of passive bids on tested floors.
2. When a breakdown is accompanied by accelerating sell volume, the interior TP at ~2.6% still leaves cascade value on the table; the 50% TP + breakeven-stop runner is the standard fix (planned RR here was 0.85, below the 1.5 arming threshold — noted, not applied).
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`