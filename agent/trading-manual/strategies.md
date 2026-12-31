# Trading techniques

Here is the list of approved trading Strategies. You must always apply 2.
But 2. is not sufficient on itself and must be combined with one or several other Strategy of the list.
Most of these techniques could be cumulated together or combined to increase the profit.

The market logic of the six is unchanged. What is added under each one is **the shape it takes in
the record**: how many folders it needs, and where those folders are tied together.

## How a strategy is recorded

One folder is one ticket - one entry, one `tp`, one `sl`, one `[size]` - and a structure that
needs several entries is **several folders sharing one `group`**. The fields themselves (`group`,
`[size].pct_equity`, `[[revision]]`) are specified in `record-format.md`; this file only says
where each strategy lands in them.

| Strategy | Shape in the record |
| --- | --- |
| 1 Exhaustion ladder | one folder per rung, all rungs in one `group` |
| 2 Session-aligned hourly profile | no folder of its own - it lands in the fields of every folder |
| 3 Multi-Factor Hybrid | one folder, standing alone, no `group` |
| 4 Two-ladder variant | two folders, one folder per side |
| 5 Lead-Lag Maker | one folder, standing alone, no `group` |
| 6 Liquidation wick catch | one folder per leg taken; both legs share one `group` |

Two things hold for all six, and neither is an exception to the other:

- **`[exit]` is the plan, and the plan is single-target** - one `tp`, one `sl`, no planned partial
  targets and no scale-out ladder inside a folder. There is no `WIN_PARTIAL` status.
- **The live ticket is not frozen.** Once a ticket is `PENDING` it may be modified in any way that
  helps, and the modification is recorded as a `[[revision]]` on that ticket. **A partial exit is a
  revision, never a plan structure**: it is not forbidden, it simply is not written in `[exit]`.

---

## 1. Exhaustion ladder

Based on your researches, when the market is exhausted in a direction, so after the one sided push slows down (for reason you have to determine).
Instead of guessing the right entry point you recommend post only limit orders progressively more extreme to smooth your entry point and make sure you at least have some position in it. 3 to 5 with increased size.
All these orders must have the same SL at invalidation zone.

**Recorded as** one folder per rung - a 3 to 5 rung ladder is **3 to 5 folders**, not one ticket
with several orders. Each folder carries its own `[entry]` (that rung's `LIMIT`, its `price` = the
rung), its own `[exit].sl` at the **one** shared invalidation level, and its own `[size]` - the
"increased size" is the per-folder `[size].pct_equity`, and it is written on each folder because
there is no shared size field to write it in. Every folder of the ladder carries the **same
`group`** value, which is the only thing tying the rungs together; nothing else is shared.

The ladder is in the plan, not in the exit: each folder's `[exit]` still declares one `tp` and one
`sl`. Banking part of the ladder later is a `[[revision]]` on that leg's ticket, not a planned
scale-out.

---

## 2. Session-aligned hourly profile (always apply no matter the Strategy)

Shape every trade around the clock, the day of the week, and the calendar instead of using static rules 24/7. You anticipate what liquidity and volatility are coming next and pre-position accordingly.
For example, you might set resting stop-limit orders ahead of announcements to catch big moves, anticipate funding-fee or mechanical wicks around the hour, hunt oversized wicks when orderbooks thin out, or fade quiet ranges during calm sessions and adapt around Wall Street opens.
The core principle is simple: time and events dictate the entire order—not just the entry type, but also your position size, TP/SL, and how long the order stays valid.

**Recorded as** `[size]` is where the session and volatility read lands - specifically
`pct_equity`, which is the size, with `leverage` next to it. The rest of the read lands in the
fields it already shapes: the levels in `[exit]`, the moment in `[schedule].place_at`, the deadline
in `[schedule].expire_at`, and the entry type and timeframe in `[entry]`. It adds **no folder and
no `group`** of its own: it is applied to every folder, whatever strategy produced it.

---

## 3. Multi-Factor Hybrid trade

- Positions taken on judgement

- Entry near-market orders, limit or stop limit sized on conviction at the moment of
the decision. Not a ladder, not a resting quote.

— a decision based on an assimilated whole context. This is the only setup whose trigger is not mechanical, and
the only one that cannot be reproduced from order flow alone: the signal lives in
the trader's head.

- Necessity for clear written reason for the trade,a level that invalidates it.
- TP based on Multi-Factor again eg. (not exhaustive): orders, liquidations, chart structure, psychological levels, ...
- SL placed at reason invalidation level.

**Recorded as** one folder, standing alone - **no `group`**, because there is one leg and one idea.
The conviction size is that folder's `[size].pct_equity`, and the invalidating level is its
`[exit].sl`. Nothing about this setup needs a second folder.

---

## 4. Two-ladder variant

When you expect one big price soon but you can't determine the direction. Then you could place orders in both sides either to catch the movement or the wick .
So either 2 stop-limits, or resting limits linked with oco.
And you should evaluate your tp and sl according to the intelligence you gathered.

**Recorded as** two folders - **one folder per side**, each with its own `[entry]`, its own
`[exit]` and its own `[size].pct_equity`. A folder carries one `side`, so the two sides cannot be
one folder. Where they are grouped:

- **one `group`, opposite `side`** - when both sides are the same idea played both ways: the same
  value in `group` on both folders, `side = "LONG"` on one and `side = "SHORT"` on the other.
- **two `group`s** - when each side is its own thesis with its own levels and its own read: one
  `group` value per side.

**OCO is a venue object, not a folder.** Linking the two resting orders with an OCO on the venue
changes neither the folder count nor the ticket: `trade.toml` has no OCO field, and the linkage is
written in `decision_tree.dot` next to the reasoning for the pair.

---

## 5. Lead-Lag Maker Strategy

Compare the price from the user venue for the said asset and a 3 source consensus (eg. Binance + CoW Swap + KyberSwap)
This is usually quite safe and easy when you spot it in time.

- Core Edge: Exploiting price update latency between fast price-discovery venues and the user venue order book.
- 100% Maker (0% fees) on both entry and exit using Post-Only limit orders. Stop loss stop market to prevent toxic flow. You calculate based the noise, spread, and fair value.
- small ttl in seconds/minutes max
- TP limit just below the Consensus Fair Value to capture the move.
- size based on the liquidity of the pair but basically it should be quite high if the liquidity allows it since the risk is quite low.
- usually swaps quote are higher so an inferior consensus compared to the venue is almost without a doubt a lag and an easy short is possible.

**Recorded as** one folder, standing alone - **no `group`**. The maker entry is `[entry]` with
`type = "LIMIT"` and `time_in_force = "GTX"`, its `price` being the quote; the small ttl is
`[schedule].expire_at`; the levels are `[exit].tp` just below the consensus fair value and
`[exit].sl` at the invalidation level, each with its own trigger source. `[exit]` holds the
levels, not the order types - that the stop is a stop-market and the take-profit a limit on the
venue is the venue's business. The liquidity read sets `[size].pct_equity`.

---

## 6. Liquidation wick catch — filtered by the book

One technique, two halves: catching the spike is the entry.
This one is one of the most profitable technique.
The difficulty is to identify precisely the liquidations zones.
It it is rather simple:
identify liquidation zones and big resting orders clusters and place orders accordingly so either stop limit just at the begining of the zone to catch the movement of the liquidation cascade or a limit orders outside the liquidation cascade zone to get the reversal and basically both could be cumulated for even higher profits.
for stop-limits orders tp is quite easy tp directly before the outside of the zone . SL should be at invalidation level .
It can be cumulated nicely with strategy 1 by anticipating the Exhaustion.

**Recorded as** the two halves are separate entries at separate prices, so they are **one folder
per leg taken** - the stop-limit at the beginning of the zone is one folder, the limit outside the
zone is another. When both halves are taken they carry the **same `group`** value, and if the
strategy is cumulated with strategy 1 the ladder's rungs join that same group: one `group`, one
folder per leg, each folder with its own `[entry]`, its own `[exit]` and its own
`[size].pct_equity`. Taking only one half is one standalone folder with no `group`. No leg of it
is closed to a later change - anything done to a live leg is a `[[revision]]` on that leg.

There are some traps you should clear as much as possible before appliying such a Strategy:

- Large resting orders inside the liquiditation zone that could counter or stop the cascade before hitting the tp.
- Spoofing orders must be studied, spotted and condidered
- Spotting iceberg and hidden whales orders
- size filling at one price which means repeatedly bought at this price in the liquidation zone needs to be considered for tp order.
- on big cascade a stop-limit could sit unfilled so consider the tradeoff between paying fees and entering worse vs not being filled
- be carefull on identifying liquidation on mark price and try to consider as well cross-margin collateral, hedged positions, or off-venue hedges.
