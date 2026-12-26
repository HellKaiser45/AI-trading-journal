# Trading techniques

Six setups. Each one is written as instructions: what the position is, where the
orders go, what tells you to send them, what must be true first, and how it ends.
No instrument is fixed, no side is fixed, no operator is fixed.

Knowledge, not a playbook. A setup is how one trader reads a market, not a shape
your ticket has to take: follow one, adapt one, combine two, or ignore all six and
build the trade yourself — what the record needs is the ticket, and the ticket is
always one entry, one TP and one SL. Where a setup rests several clips, takes
partial exits, names no stop or fixes no target, it is telling you how that trader
thought about the position; the numbers your ticket carries are yours to establish.
A setup that needs two live legs or two venues is two tickets, never one ticket
pretending to be both.

---

## 1. Exhaustion ladder

**Structure** — a position built from many clips, all on the same side, each placed
further away from the market than the last, held for hours to days, closed with a
wide target.

**Entry** — rest a ladder of limit orders in the direction of the move you expect to
reverse. Place each clip progressively further from the market, so that the average
entry improves as the price moves against you. The ladder only fills if the price
travels; you never chase it. Clip count and spacing are fixed before the trade.

**Trigger** — a condition on the instrument, checked continuously: the price has
already moved far enough and fast enough to be stretched (a set distance in a set
window), and it sits close to its recent extreme. Support it with depth or funding
only if you have those feeds; a distance-and-speed test is enough to define the
setup.

**Preconditions** — you need a genuine stretch, not a drift. Require the move to be
large relative to the instrument's normal range, the price to be near an extreme
of its recent range rather than mid-range, and enough depth that the ladder will
fill without you becoming the move. Confirm the venue's funding schedule and
liquidation rules before starting: this setup carries size through days.

**Exit** — a target placed far enough to capture most of the stretch, measured from
average entry, not from the market. Take nothing off at the first favourable tick.
Exit with a passive order on the other side; if the stretch reverses, the exit order
sits and waits.

**No fixed stop in the setup.** The setup hands you no level and the ticket still
carries one. Where it sits is yours to decide — closer, a normal retracement takes
you out of a position you were right about; further, a filled ladder has room to
keep filling.

The protection the setup itself relies on is sizing, and it needs the venue's
funding schedule and liquidation rules checked first: this setup carries size
through days.

**Breaks when** — the move you are fading does not exhaust. The instrument keeps
going in the same direction, the ladder keeps filling, and the position grows into
a trend. Losses here are account-sized, not trade-sized.

---

## 2. Session-aligned hourly profile

**Structure** — one position per instrument, opened on the hour, closed at an exact
target, with a wide standing protective order. Built from a small number of clips at
regular intervals.

**Entry** — work in at the open of the hourly window: place the first clip, then add
the next clips at a fixed spacing below the last, so the average entry improves if
the market dips inside the hour. Clips are passive. Number of clips and spacing are
parameters, decided before the trade.

**Trigger** — the top of the hour. Nothing else starts a position.

**Preconditions** — the instrument must trade continuously through your window.
If it has a session, the open and the close of that session are the risk, not the
hour: gaps are the reason this setup can be stopped straight through. Check for
scheduled events, and check the depth over the whole window rather than at the
moment of entry. The target here is smaller than the fee-and-spread noise of an
illiquid instrument — only instruments with tight spreads qualify.

**Exit** — exact fixed return on average entry, set once and never moved, placed as a
reduce-only limit as soon as the position exists. Alongside it, a reduce-only
trigger order resting some distance beyond the entry, far enough to survive the
instrument's normal intra-window range. That order is a disaster exit, not a
position stop: it exists so that a gap does not become a wipeout.

**Breaks when** — the instrument gaps or drifts through the standing order, or the
session it depends on is closed and the price no longer reverts to its recent average
inside the hour. A target this small also dies quietly from spread widening.

---

## 3. Discretionary multi-asset trader

**Structure** — one trader, many instruments, positions taken on judgement, exits
partial, no fixed target and no clock.

**Entry** — marketable or near-market orders, sized on conviction at the moment of
the decision. Not a ladder, not a resting quote. A position may be added later if it
moves away and the reason still holds.

**Trigger** — a decision. This is the only setup whose trigger is not mechanical, and
the only one that cannot be reproduced from order flow alone: the signal lives in
the trader's head.

**Preconditions** — if you are doing this yourself: a written reason for the trade,
a level that invalidates it, and a maximum loss accepted before entry. If you are
reading someone else's trades: only the decision is visible, never its reason, so
the copy is of the position, not of the thesis.

**Exit** — partial exits at consecutive levels, a large runner left behind, and the
tail of the runner cut by hand. There is no fixed target and no clock: the trader
decides when to take what. A ticket cannot hold that, so the TP and SL it carries
are one reading of it, taken where you judge the trade to be done and to be wrong.

**Breaks when** — the reason disappears. There is no mechanical protection: this
setup's worst trades are not small stops, they are carried positions. If you copy it,
you inherit decisions you cannot see.

---

## 4. Two-ladder variant

Two resting ladders, one on each side of the same market, both live at once, so
that a move in either direction fills one of them.

**Structure** — two resting ladders live at once, one on each side of the market.
Each has its own target, fixed when it is placed.

**Entry** — place both ladders by hand: one set of passive limits stepping away from
the market on the near side, another stepping away on the far side, so that whichever
way the price travels, one of them fills. Set each ladder's target at placement and
leave it. Because both are live, decide before sending whether an unfilled ladder is
cancelled once the other fills, or kept as a pair — the two outcomes are different
trades.

**Trigger** — the price reaching a ladder. The only decision left is when to place the
next pair.

**Preconditions** — do not place both ladders if the instrument is trending; the
ladder against the trend fills and does not return. Both ladders must be at
distances that are fresh relative to where the price is now, not relative to where it
was when you last looked. Size the pair together, since both can fill.

**Exit** — a fixed target per ladder, reduce-only limit at average entry × (1 +
target), placed with the entry.

**Breaks when** — the placement is late, or the trend picks a ladder. A pair placed
at stale levels is a pair at the wrong distance from market.

Both ladders live at once is two positions, so it is two tickets — one folder per
ladder, each named for the side it takes — or one ladder and one ticket. A single
ticket cannot represent a pair.

---

## 5. Cross-venue funding spread

**Structure** — the same instrument held on several venues, read side by side: what
each venue charges to hold it, what each venue's oracle or index price says, what
each venue's pool looks like. When the user's venue is out of line with the others,
that dislocation is the edge. The trade itself is not a hedge — it is placed on the
user's venue only, one leg, one entry, one TP, one SL.

**Entry** — one position on the user's venue, taken on the side the dislocation
favours: the side the venue's rate pays, or the side its price is out of line on.
The other venues are not filled. They are the comparison that says the user's venue
is the wrong price, or the wrong rate, to be holding on that side.

**Trigger** — the gap between the user's venue and the others, over the intended
holding window, after subtracting the fee to open and close, the spread, and the
cost of collateral. The trigger is a computed number, not a rate level. A high rate
on one venue is not a signal; only the difference is.

**Preconditions** —

- both venues must carry the same instrument, and their depth must be comparable
  enough that the comparison means something;
- the payment clocks must be compared before comparing the numbers: a venue that
  settles every hour against one that settles every eighth hour differs by that
  factor in weight;
- know what the rate is charged on. It is the notional at the venue's own oracle
  price, not your fill price, so two venues' rates can disagree because their
  notional disagrees;
- know the cap and its direction. A capped rate cannot widen further on that side,
  and a spike gets clipped before it pays you;
- know where the user's venue sits relative to the others, and relative to spot: the
  dislocation you are reading is only an edge if the user's venue is the one out of
  line, and only tradeable in the direction its own liquidation price allows.

**Exit** — close the position on the user's venue when the dislocation closes or
flips. Close for the spread, never for a price: price is not the trade. The TP and
SL on the ticket are yours to place, taken where the read is done and where it is
wrong.

**Breaks when** — the gap widens before it narrows, and the user's venue is the one
carrying it. Basis can move against you by more than the rate you are collecting,
and a venue you cannot reach or a margin that is short is the failure mode that
hurts. It also breaks on a fee change, on the cap, and on venues that disagree
about what the underlying is. Per-venue liquidation is the whole risk: the position
is margined on the user's venue alone, so nothing elsewhere covers it.

---

## 6. Liquidation wick catch — filtered by the book

One technique, two halves: catching the spike is the entry; reading the wall is the
filter that says whether to take it.

**Structure** — one position per event, opened during a violent spike, closed on the
reversion, with a fixed maximum loss and a small size. Small size, many attempts:
the shape is a few large wins against many small losses.

**Entry** — a resting limit ladder placed in advance at the levels where forced
positions sit, so the fill happens into the panic rather than after it. Never chase
the spike once it has turned.

**Trigger** — the cascade, not the level: price travelling a set distance in a very
brief window into a zone where leveraged positions are forced to close, on a move no
scheduled event explains. The same level without the cascade is just a level that
may break.

**Preconditions** — the book read, and only then the trade. Cover the display so the
rest can be seen: if one large quantity is sitting at the front and hides the depth
behind it, the visible book is a tip, not a depth.

*The wall*

- large resting size at one price that stays while trades print into it and does not
  shrink — someone is absorbing there. Real.
- large resting size that disappears as price approaches, or reappears one tick away
  — a display. If it vanishes, cancel the plan.
- the same size reappearing at the same price after each print is an iceberg: a
  hidden order behind a visible tip. Only the tip is in the book; true depth is
  several times it, so size the ladder for the tip and assume the rest is there.
- size filling repeatedly at one price is a level being defended; a wall pulled is a
  trap. Read which one you have before the ladder goes in.

*The book around the event*

- thin depth on the far side means the reversion must travel further than the spike
  did — that gap is the trade;
- depth that stays put through the spike means someone large is absorbing, and the
  cascade ends there;
- nothing behind the spike means nothing stops it. Skip.

**Exit** — the target is the retracement, not a new extreme. Take part at the
midpoint of the spike and the rest at its origin; the fast part of a reversion is
the whole edge. Hard stop beyond the lowest forced level, or a fixed distance
outside the entry — never inside the spike's own range, and never absent: if the
cascade becomes a repricing, there is no natural floor. Size so that three full
stops are one win.

**Breaks when** — the spike is not forced closure but information: the cascade keeps
going past your ladder because the price was right and the liquidation was the
first move of a repricing. Same failure as catching any falling knife. It also
breaks when the wick is a sweep by a large participant rather than a liquidation:
the reversal is partial, the levels are engineered, and the wall you read was bait.
