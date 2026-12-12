# Recap — EXPIRED_2026-12-10T0945Z_XMRUSDT
**TL;DR** EXPIRED (unfilled) · Breakdown trigger 339.60 never came close — XMR held 393.8–420.0 for the whole window; $0 risk, correct non-fill.

`XMRUSDT · SHORT STOP_MARKET 339.60 · TP 268.5 (−20.96%) / SL 367.8 (+8.30%) · RR 2.53 · 2026-12-10T10:05Z→2026-12-12T09:50Z · P(fill) 0.00`

## Plan / predicted
Short trigger below the then-recent XMR breakdown shelf at 339.60, targeting a flush to 268.5 with the envelope stop at 367.8, as the FOMC-CPI-20261209 dispersion short leg.

## Why (chart input)
HTF XMR structure was rolling over after the November parabolic run; the trigger sat below the LTF higher-low pivot so the order only filled if the counter-bounce failed.

## What happened
From outcome_candles.csv: the full 47.75h window traded 393.77–420.00 (open 398.06 → close 409.04). The low of the entire window sat 54.2 points (+16.0%) above the 339.60 trigger; neither trigger, TP nor SL ever printed. The stop never fired because XMR kept building a higher base through the Dec 11 crypto washout instead of breaking down.

## Right / wrong
Right: the trigger-only design meant a stale, too-far level cost nothing — exactly the $0-loss property of Setup B. Wrong: the 339.60 pivot was set ~5% below an already-completed flush, i.e. the level was anchored to the November range, not the December base; a trigger that far from spot is dead weight.

## Right trade
Counterfactual, same candles: no trade was the correct expression. The candles paid nothing to either side; a SHORT MARKET at 398 would have expired ≈−2.8%, and a LONG breakout above 420 never printed either.

## Lesson
1. A STOP_MARKET trigger must sit within ~1 ATR of the live structure: if the level is more than ~4% from spot at placement, P(trigger) over a 48h window is near zero and the ticket is dead capital (XMR: 0 fills, window low +16% above trigger).
Evidence: `review.md` (absent — resolved by hand) `trade.toml` `outcome_candles.csv` `graphpoints.csv`
