# Recap — BANUSDT rung 3 (group ban-takebound-0102)

The first ask — 0.13363, 4 % over mark, post-only — was the half of the band the day's tape most argued for: BAN spent five hours being pushed 4-8 % in both directions inside minutes, and after a 75 % round trip a post-only offer 4 % above the mark is the counterparty to the second leg of that wick. Target 0.11500 (far band edge), stop 0.14726, R 1.37.

It never rested: **-5018, `remainingOpenableNotionalValue "0"`**, the same refusal as the other three legs.

**The lesson.** This is a purely mechanical strategy — no view, no timing, no thesis that can be wrong. Its only failure mode was supposed to be "the wick does not come". It has a second one that the ticket's own preflight does not cover: the symbol may have **no capacity to open notional at all**. `marketTakeBound`, `triggerProtect` and `PERCENT_PRICE` were each read per symbol and are all clean on BANUSDT; `OPENABLE_NOTIONAL` was not read, and it read zero. A band is new notional by construction, so this read is not optional for strategy 8 — it belongs in the preflight, ahead of the rungs. Flagged for a human; the manual is not edited here.

One more thing worth keeping: the four folders were created, written and renamed `PENDING` before the venue answered. The refusal came at placement, which means the record will carry four folders whose trade never existed. The cost is four folders of prose, not capital — but a preflight that read the venue's openable notional first would have priced the whole group as "cannot be placed".

No cost: no fill, no fee, no funding, no `[result]`. The book went into the refusal with HYPE alone and came out the same way.
