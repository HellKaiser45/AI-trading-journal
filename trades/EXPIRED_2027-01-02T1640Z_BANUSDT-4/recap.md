# Recap — BANUSDT rung 4 (group ban-takebound-0102)

The deepest ask — 0.13877, 8 % over mark, stop 0.15293, target 0.11500 — was the highest-reward leg of the short side (R 1.68) and the one that only fills on a full-size wick. It never rested: **-5018, `remainingOpenableNotionalValue "0"`**.

The band it was built for was real. `marketTakeBound` 0.10 is the widest cap the venue runs (365 of 552 TRADING perps sit at 0.10 on this snapshot), BANUSDT's 1 %-band depth of 16.6k/19.1k is enough that an 18.6 USDT notional rung is invisible in it, and the day's tape had already printed the 4-8 % wicks the rungs were sitting in. Nothing about the geometry was wrong — the venue holds a per-symbol notional budget and it was zero.

**The lesson, restated from the other side of the group.** The take-bound band's premise is "you are the resting counterparty to a taker with nowhere else to go". That premise is a statement about a book that is *open*. A symbol can be listed, TRADING, its filters clean, its band wide and its book deep, and still refuse every new order with -5018. The read that tells you which is `OPENABLE_NOTIONAL`, and this run did not make it before writing four folders. Add it to the preflight ahead of the rungs; and if the group is ever re-quoted on BANUSDT, that read comes first, not the levels.

No cost: the account went into the refusal at wallet -10.62 with HYPE the only position, and came out the same — no BANUSDT order existed at any point, so there is no fill, no fee, no funding and no `[result]` in this folder.
