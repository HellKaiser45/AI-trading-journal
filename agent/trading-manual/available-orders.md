# Orders Available

Two markets: **futures** (leveraged) and **spot** (buy the coin outright).
They do not offer the same set of orders.

## Simple orders

| Order | What it does |
|---|---|
| **Limit** | Buy or sell at the price you name. Waits until the market comes to you. |
| **Market** | Buy or sell right now at whatever price is available. |
| **Stop** | Hidden until price reaches your trigger, then becomes a limit order at your price. |
| **Stop market** | Hidden until price reaches your trigger, then sells immediately at market. |
| **Take profit** | Same as Stop, but meant for locking in profit: triggers above (long) or below (short). Comes in both flavours: limit and market. |
| **Trailing stop** | Follows the price as it moves in your favour and exits if it turns back by a set percentage. |

Spot offers: Limit, Market, Stop, Stop market, Take profit. **Spot has no trailing stop.**

## Combined orders (futures only)

| Order | What it does |
|---|---|
| **Bracket — entry + TP** | Entry order plus a take-profit. The take-profit goes live only once the entry fills. |
| **Bracket — entry + SL** | Entry order plus a stop-loss, same idea. |
| **Bracket — entry + TP + SL** | The usual setup: entry, take-profit and stop-loss. When one exit fills, the other is cancelled. |
| **OCO** | Two exits, no entry. Whichever one triggers first cancels the other. Used to put a take-profit and a stop-loss around a position you already hold. |

Combined orders are not available on spot.

## Mixing and matching

The two exit legs can be different kinds of order. For example: a take-profit that is a
plain limit order (sits resting at your price, fills on any touch) plus a stop-loss that
is a stop-market (gets you out immediately when broken). Both are allowed inside the
same bracket.

## Also available

- Change the price of a resting limit order without cancelling it.
- Cancel one order, several at once, or every open order.
- An automatic cancel timer: if nothing happens within the set time, everything is cancelled.
- Place or cancel many orders in one go.
- Chase orders: follow the best bid/offer instead of sitting at a fixed price.

## Not available

- Spot: no trailing stops, no brackets, no OCO.
- No "fill or kill" and no "good till date" time options. Orders are good till cancelled,
  immediate-or-cancel, or hidden.
