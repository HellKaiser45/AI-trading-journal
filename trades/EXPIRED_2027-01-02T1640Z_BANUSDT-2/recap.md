# Recap — BANUSDT rung 2 (group ban-takebound-0102)

The second bid — 0.11821, the 80 % rung, the one sized for a full 8 % wick — was the deepest and the highest-reward leg of the band (R 1.97, target 0.14198, stop 0.10615). It died in the same refusal as the other three: **-5018, `remainingOpenableNotionalValue "0"`**.

The geometry is worth recording because it was never disproved: on a name that printed a 75 % round trip between 06:30Z and 09:20Z and 42 of 200 5m bars beyond ±4 %, a post-only bid 8 % under mark with a 10.2 % stop and a target at the far band edge is the exact shape strategy 8 describes — the counterparty to a taker who is allowed to reach 10 % from mark and to a liquidation order that has no better place to go. The venue's take-bound cap was real and generous; the **notional** capacity behind it was zero.

**The lesson.** A take-bound band needs three venue facts, not two: the band (`marketTakeBound`), the stop guard (`triggerProtect`), and the capacity to open notional on the symbol at all (`OPENABLE_NOTIONAL`). The first two were read and cleared; the third was not read, and it was the binding one. All four rungs were written, renamed `PENDING` and only then refused — the read belongs ahead of the rungs. Flagged for a human; the manual is not edited here.

Second note, about the ladder itself: the 60 % rungs were dropped to respect `MAX_NUM_ALGO_ORDERS` 10 (4 rungs × 2 exit legs = 8). That budget was spent on a symbol that would have refused a single rung. A venue cap read first would have saved the whole structure.

No cost: no fill, no fee, no funding, no `[result]`. The book is unchanged by this group — HYPE 0.273 % at stop before, 0.273 % after.
