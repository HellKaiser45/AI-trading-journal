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
| 7 Listing-window maker | two folders, one per side, sharing one `group` |
| 8 Take-bound band | one folder per rung, all rungs in one `group` |
| 9 Cross-venue funding spread | one folder per name, standing alone, no `group`; the offsetting leg is off-venue |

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

---

## 7. Listing-window maker

Trade the first 72 hours of a new pair while the book is empty, with no directional view: quote both
sides post-only, wide, small, and hedge the net delta on a deeper venue where the same underlying
has a perp.

**When.** A new listing is schedulable in advance. Aster's listing standard (AOS-2) ends with go-live
T+1 after the risk configuration, and the venue publishes a visible `PENDING_TRADING` queue on top
of the trading contracts — the pipeline is readable before the pair trades, not inferred after.

**How.**

- Two-sided post-only (`GTX`) at 2–4× the spread of a comparable aged pair, size 5–10% of the 1%-band
  depth on your side, $300–$1,000 per side.
- Net inventory cap small (a few thousand USD), and the net delta hedged on the deeper venue's perp
  for the same underlying.
- Everything expires inside the session (`[schedule].expire_at`) — the day-1 volume is heavily
  front-loaded and does not come back.
- Leverage at most 3×.

**Recorded as** two folders, one per side, sharing **one `group`** — this is the same idea played both
ways, so it takes the same shape as strategy 4 with a single `group` and opposite `side`. Each folder
carries its own `[entry]` (`LIMIT` + `time_in_force = "GTX"`), its own `[exit].tp` / `[exit].sl`, its
own `[size].pct_equity` and `leverage`. The hedge leg sits on another venue and cannot be a folder:
it is written in `decision_tree.dot` under the shared `group`, with the same-underlying match
recorded next to it.

**Traps.**

- **Same ticker is not the same token.** Symbol-matched hedging across venues collides (two pairs
  matched by ticker show absurd "basis"). Match the underlying before the hedge leg exists.
- **The drawdown after the spike is the norm, not the exception.** Across recent listings the median
  day-1 return is flat, the median 30-day return is negative, and the median move from the day-1 high
  to the subsequent low is about −50%. Inventory that does not roll off fast is the loss.
- **New listings often carry negative funding** — a short pays while it waits, so "fade the spike"
  is not free.
- **The 5× selector is a ~3.3% stop-out** if the maintenance requirement is the 16.66% used on most
  symbols. Cap at 3×.
- **Hedge coverage is partial**: a minority of the very thinnest pairs have a perp elsewhere, while
  most recent listings do. If there is no hedge, cut the size instead of dropping the rule.
- **Delistings are routine** (dozens of contracts in settlement at any time). Know the settlement
  sequence before quoting a name that is already flagged.
- On exchange-partnered pairs, modifying or taking can be delayed by a couple hundred milliseconds
  while post-only placement and cancels stay immediate — requote by cancel-and-place, never by modify.

---

## 8. Take-bound band

Aster-specific and purely mechanical: the venue caps how far a market order may legally clear from
mark, and on the thinnest pairs that cap is wide. Rest post-only orders inside that band and you are
the counterparty to takers and to liquidation orders that have no better place to go.

**Why it is Aster-shaped.** The market-order price cap (`marketTakeBound`) is 0.10 — a market order may
clear 10% away from mark — on roughly three quarters of the pairs under $10k/day, and 0.05 on most of
the rest. Liquidation orders are IOC into the same book. The band is therefore not a guess about
where price might go; it is where a taker is *allowed* to reach.

**How.**

- Symmetric ladders: post-only bids at −8 / −12 / −16% and asks at +8 / +12 / +16% from mark, a few
  hundred dollars per rung, each side capped at a quarter of the 1%-band depth.
- No leverage on the position (or ≤3×): the buffer must exceed your first rung.
- No directional view. This is not strategy 1 — strategy 1 is a *directional* entry after a one-sided
  push; this is a two-sided band that harvests the cap. They cumulate: the exhaustion ladder's rungs
  can sit inside the same band.
- Size each rung against the *trade* size, not the depth: on the busiest thin names the average trade
  is tens of dollars, so a flow-matched rung is small; a large rung only fills on a wick.

**Recorded as** one folder per rung, all rungs in **one `group`** — the same shape as strategy 1, and
if both sides are quoted, the same `group` covers both (each folder carries its own `side`). Each
folder has its own `[entry]` at that rung's price, its own `[exit].tp` and `[exit].sl`, its own
`[size].pct_equity`. There is no shared size field and no shared exit, so nothing about the band is
written once for all rungs.

**Traps.**

- **The legal band can be much wider than the cap you are trading.** A separate price filter allows
  up to ±20% on some symbols. Check both filters per symbol; a ±20% band is a different trade.
- **Check the maintenance requirement per symbol**, not the max-leverage badge. A 5× selection on a
  16.66% maintenance symbol leaves roughly a 3% buffer — inside the first rung.
- **Wicks cluster.** Most wick hours are shared with other pairs, and a few dozen pairs can move in
  the same hour (usually with BTC). Keep the per-side depth cap and keep the book at 30–40 names:
  beyond that, added names add order-rate cost, not safety.
- **Order-rate is the real cap.** Cancel-plus-place counts twice and cancels count too, so the number
  of requoted rungs per minute is the binding constraint on how many pairs can be quoted at once.
- **The cap cuts both ways.** The same band bounds your own stop-market. Use stop-market only where
  the exit level is well inside the band, or exit post-only.

---

## 9. Cross-venue funding spread

The funding rate on a thin Aster pair is derived from that pair's *own* impact bid/ask, so an empty
book produces funding that has nothing to do with the asset. Where the same underlying has a deep
perp elsewhere, the differential is a carry.

**How.**

- Screen for same-underlying pairs with an annualised funding differential above ~100 points and a
  small mark-to-mark basis, and enough depth to hold the notional twice over.
- Short the paying side on Aster, long the other venue (or the reverse), a modest size per name
  across several names.
- The trade is the *differential*, not the level: enter only when the basis is quiet, and stop on a
  basis move rather than on a PnL number.
- Both legs are closed together; a funding position left with one leg is a naked thin-book position.

**Recorded as** one folder per name, standing alone — **no `group`**, because each name is its own
thesis. The Aster leg is the folder: `[entry]`, `[exit].tp` (the basis target) and `[exit].sl` (the
basis invalidation), `[size].pct_equity`. The offsetting leg is off-venue and is recorded in
`decision_tree.dot` with the funding interval checked, since the interval decides how fast the carry
accrues.

**Traps.**

- **The rate is an artifact of the book.** Depth changes reprice it, sometimes within the funding
  interval.
- **Intervals differ by symbol** and are not all 8h; a rate quoted per interval is not comparable
  until it is annualised. There is a per-interval cap.
- **Basis noise dwarfs the carry.** Hourly basis swings on thin names are far larger than a day of
  funding, so the entry filter and the basis stop matter more than the yield.
- **Hedge availability is the screen.** Only a minority of the sub-$10k pairs have a perp elsewhere;
  the strategy is over the intersection, not over the thin tail.
- Auto-deleveraging can close the profitable leg of a hedge while the thin leg stays open, and ticker
  collisions can make a "hedge" that is a different asset.
- Round-trip cost is small in absolute terms, so the break-even holding time is short — which means
  the trade is usually exited on the basis, not held for funding.

---

## Note applying to 7, 8 and 9

Strategy **2 (session-aligned hourly profile)** still applies to every folder these produce, and it is
where the timing actually lives: the go-live hour for 7, the hour-of-day and funding-boundary hours
for 8, the funding interval for 9 — each landing in `[schedule].place_at`, `[schedule].expire_at`,
`[size].pct_equity` and `[exit]`.

Numbers quoted in 7–9 are measured on Aster's public API and the live terminal, snapshot 31 Dec 2026
(579 trading contracts, ~45% under $10k/day). Re-verify before applying — they are venue state, not
constants.
