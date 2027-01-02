# Review — BANUSDT LONG rung 2, EXPIRED (bare)

**Outcome: EXPIRED — the venue refused the symbol. The rung was never placed, never filled, never rested on the book. No position, no %, no `[result]`.**

## What happened
Rung 2 of group `ban-takebound-0102` (strategy 8 take-bound band, strategy 2 session lens): LONG GTX LIMIT 0.11821 — 80 % of BANUSDT's 0.10 `marketTakeBound` below the 0.12849092 mark (bid) — TP 0.14198 (the opposite band edge), SL 0.10615 (10.2 % beyond its own fill), s 0.30, 3x CROSS, qty 157 BAN, margin 6.18, notional 18.56.

At 2027-01-02T17:00Z the placement report came back refused on all four legs of the group with one error: **-5018 "You've reached the maximum notional value limit for this symbol."** The venue's own `OPENABLE_NOTIONAL` for BANUSDT returns `remainingOpenableNotionalValue "0"`, and the account carries no BANUSDT open order and no BANUSDT position — so the cap is a **symbol-level venue limit**, not a journal filter and not a sizing error. The three preflight checks had all passed (notional 18.56 >= MIN_NOTIONAL 5; qty 157 >= minQty 1 on step 1; leverage 3 <= the 3x ceiling from requiredMarginPercent 33.33). The venue shut the door after them.

## Window walked
2027-01-02T16:40Z (placement) to 2027-01-02T17:00Z (refusal). `outcome_candles.csv` holds the one finalized 15m bar overlapping placement: 16:30Z, O 0.12990 H 0.13227 L 0.12669 C 0.13140, V 374,574 — fetched `/fapi/v1/klines?symbol=BANUSDT&interval=15m&startTime=1798907400000` HTTP 200. The 16:45Z bar was still forming at the venue `serverTime` read (1798908420480 = 16:47:00Z) and is not written.

## Why it ended
Nothing was refuted by a print: 0.11821 was never touched because no order was ever on the book. The premise did not die, the order never existed, and the pull is nominal — the "order pulled, never filled" arm of the state machine. Bare EXPIRED, no `[result]`.
