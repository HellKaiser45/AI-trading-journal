# Review — BTCUSDT SHORT, EXPIRED (bare)

**Outcome: EXPIRED — the resting short never filled and was pulled. No position opened, no %, no [result].**

## What happened
The ticket was a SHORT LIMIT, originally 50150, replaced to 49800 by the APPLIED 12:45Z `confirm_executed_replace_entry` (order 35882067809, qty 0.003, 5x). It rested above the market waiting for a bounce. Since placement the highest print was 49635.2 (Jan 1 11:00Z) — below the 49800 entry, so it NEVER filled.

The pull rule fired: TP 48300 PRINTED at 2027-01-01T21:00Z (the 21:00Z bar L 47410.9, on the Iran-driven breakdown) while the entry was still unfilled. "The order was never touched and its own TP already printed: pull it." The move the ticket wanted happened without it. The user's full-book report confirms EXPIRED (never filled, TP printed unfilled).

## The window walked
`place_at` 2026-12-31T23:40Z → the pull. The tape ranged 49049.6–49635.2 through Jan 1 daytime (no bounce to 49800), then broke down 21:00Z onward: 47410.9 → 47118 → 46973.4 → 46381.4 (Jan 2 00:00Z low). The short would have profited had it filled, but a resting limit above a market that never bounces is a non-trade. The crash to 46381 occurred AFTER the TP print, unfilled.

## Why it ended
Not a refutation of the bearish thesis (the macro was right — Fed hike 91-93%, Iran risk-off, the crash came). It ended because the ENTRY never triggered: the bounce to 49800 never came before the breakdown. The pull rule (TP printed unfilled) is the honest closure — the idea expressed itself without us. EXPIRED bare carries no % because no fill price exists.

## Process note
The 12:45Z `rebuild_as_otoco` was PROPOSED (cancel + re-place as OTOCO with MARK_PRICE exits); the order remained a naked resting limit. The pull-rule miss at 21:00Z Jan 1 (no run active between 15:04Z and the 09:35Z prep) is the same process gap named on HYPE — a resting order whose TP prints unfilled should be pulled promptly. Logged for the learning pass.