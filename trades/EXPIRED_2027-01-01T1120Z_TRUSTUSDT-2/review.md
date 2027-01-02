# Review — TRUSTUSDT SHORT, EXPIRED (bare)

**Outcome: EXPIRED — the resting short never filled and was pulled. No position, no %, no [result].**

## What happened
The ticket was rung 2 of group `trust-band-0101` (strategy 8 take-bound band + 2 session lens): SHORT LIMIT GTX 0.06908, resized to qty 358 (s=0.4%, 3x) by the APPLIED 12:45Z `confirm_resize_executed` (order 553018401). It rested above the market as a fade of the 200h high 0.06908 zone, betting the Jan 5 unlock decay. Since placement the highest print was 0.06696 (Jan 2 09:00Z) — below 0.06908, so it NEVER filled.

The pull rule fired: TP 0.0610 PRINTED at 2027-01-02T01:00Z (L 0.06053) and 03:00Z (L 0.05972) while the entry was unfilled. The decay move happened without us. Price then bounced +12% off 0.05972 to 0.06696 — the short would have been profitable had it filled at 0.06908, but the entry never triggered. User full-book report confirms EXPIRED.

## Identity / thesis correction
TRUST = **Intuition** (not Trust Wallet/TWT). CoinGecko: $0.067299, +3.04% 24h, -16.1% 7d, mcap $12.09M, circ 179.6M/1B. The Jan 5 unlock is 19.45M TRUST ≈ 1.9% of total supply but **≈10.8% of circulating** (~$1.37M) — an ~11% float event for a $12M-cap token, not the 1.8% the original thesis cited. The decay thesis was directionally plausible but the entry (a fade at 0.06908) never triggered before the move.

## Why it ended
Not a refutation — the unlock decay is real and Jan 5 is still ahead. It ended because the ENTRY never filled: price dipped to 0.05972 (TP printed) without ever rallying to the 0.06908 ask. A resting fade above a market that dips-then-bounces can miss both the fill and the move. EXPIRED bare, no cost.

## Process note
The book is effectively empty (median level ~$9 notional); the "walls" flagged (bid 0.06677 x14,976 ≈$1.0k, ask 0.06712 x29,909 ≈$3.5k) are dust, not institutional. A take-bound band on a dust book is a non-trade — the strategy-8 premise (harvest taker/liquidation flow inside marketTakeBound) needs real flow. Logged for the learning pass.