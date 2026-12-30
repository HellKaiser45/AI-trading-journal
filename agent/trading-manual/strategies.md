# Trading techniques

Here is the list of approved trading Strategies. You must always apply 2.
But 2. is not sufficient on itself and must be combined with one or several other Strategy of the list.
Most of these techniques could be cumulated together or combined to increase the profit.

---

## 1. Exhaustion ladder

Based on your researches, when the market is exhausted in a direction, so after the one sided push slows down (for reason you have to determine).
Instead of guessing the right entry point you recommend post only limit orders progressively more extreme to smooth your entry point and make sure you at least have some position in it. 3 to 5 with increased size.
All these orders must have the same SL at invalidation zone.

---

## 2. Session-aligned hourly profile (always apply no matter the Strategy)

Shape every trade around the clock, the day of the week, and the calendar instead of using static rules 24/7. You anticipate what liquidity and volatility are coming next and pre-position accordingly.
For example, you might set resting stop-limit orders ahead of announcements to catch big moves, anticipate funding-fee or mechanical wicks around the hour, hunt oversized wicks when orderbooks thin out, or fade quiet ranges during calm sessions and adapt around Wall Street opens.
The core principle is simple: time and events dictate the entire order—not just the entry type, but also your position size, TP/SL, and how long the order stays valid.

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

---

## 4. Two-ladder variant

When you expect one big price soon but you can't determine the direction. Then you could place orders in both sides either to catch the movement or the wick .
So either 2 stop-limits, or resting limits linked with oco.
And you should evaluate your tp and sl according to the intelligence you gathered.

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

---

## 6. Liquidation wick catch — filtered by the book

One technique, two halves: catching the spike is the entry.
This one is one of the most profitable technique.
The difficulty is to identify precisely the liquidations zones.
It it is rather simple:
identify liquidation zones and big resting orders clusters and place orders accordingly so either stop limit just at the begining of the zone to catch the movement of the liquidation cascade or a limit orders outside the liquidation cascade zone to get the reversal and basically both could be cumulated for even higher profits.
for stop-limits orders tp is quite easy tp directly before the outside of the zone . SL should be at invalidation level .
It can be cumulated nicely with strategy 1 by anticipating the Exhaustion.

There are some traps you should clear as much as possible before appliying such a Strategy:

- Large resting orders inside the liquiditation zone that could counter or stop the cascade before hitting the tp.
- Spoofing orders must be studied, spotted and condidered
- Spotting iceberg and hidden whales orders
- size filling at one price which means repeatedly bought at this price in the liquidation zone needs to be considered for tp order.
- on big cascade a stop-limit could sit unfilled so consider the tradeoff between paying fees and entering worse vs not being filled
- be carefull on identifying liquidation on mark price and try to consider as well cross-margin collateral, hedged positions, or off-venue hedges.
