# Orders Available

## The venue, stated once

**This protocol targets Aster USDⓈ-M perpetual futures**, traded through the **Aster Pro web**
interface. Every order in the vocabulary below is an Aster order, or it is not available here.

There is **no `venue` field in `trade.toml`**. The venue is declared here, once, at protocol level.
If the venue ever changes, the protocol version changes with it.

Two layers, and they answer two different questions.

- **Layer 1 — the vocabulary.** What an order *is*: the names a ticket may use. **A ticket is written
  against Layer 1**, always.
- **Layer 2 — the Aster Pro web profile.** What the user can actually *click* on the page today.

**Precedence, stated once.** The UI wins for **how the user places an order**; the API wins for **what
a ticket may declare**. Where the two disagree, the ticket keeps the API name, and the reply says
which control the user must use instead. A ticket never declares something no client can place: if a
type is not in Layer 2, the reply says so in one line, keeps the API name, and names the control — or
the client — the user must use instead (rule 1).

Facts tagged *(aster-orders)* come from `aster-mcp-better/skills/aster-orders/SKILL.md` — the API
side. Everything in Layer 2 is attributed there.

---

## Layer 1 — the vocabulary

| Group | Order | What it does |
|---|---|---|
| Entry | `LIMIT` | Buy or sell at a named price; rests until the market comes to it. `GTC` or `IOC`. |
| | `MARKET` | Now, at whatever price is available. No price field, and no time in force. |
| | `Post Only` (`GTX`) | A limit that is **refused** rather than allowed to cross the book. Maker only. |
| | `Hidden` (`HIDDEN`) | A limit that is not shown in the book until it trades. |
| | `STOP` / `TAKE_PROFIT` | Trigger → a **limit** order at a named price. `TAKE_PROFIT` is the same mechanism aimed at profit: above the market for a long, below for a short. |
| | `STOP_MARKET` / `TAKE_PROFIT_MARKET` | Trigger → **market**. Fills through a gap. |
| | `TRAILING_STOP_MARKET` | Follows the price in your favour and exits on a `callbackRate` retrace; optional `activationPrice`. |
| Conditional grammar | **trigger source** | `Mark` (mark price — harder to wick) or `Last` (the traded print). **Every conditional leg carries its own**, independently. API: `workingType` = `MARK_PRICE` / `CONTRACT_PRICE`. |
| | **order price type** | On a conditional order, the type the order becomes *after* the trigger fires: `Limit` (rests at a named price) or `Market` (goes to market). |
| | **slippage tolerance** | A cap on a Market order, in percent. It is **not** a market order: it is sent as `LIMIT` + `IOC` at a bounded price, `current × (1 ± n %)`. |
| Exit | `TP/SL for position` — whole position | One control, two legs, each leg its own trigger source. Closes the **whole** position (`closePosition: true`, no quantity). |
| | `TP/SL for position` — partial | The same two legs, sized to cover **part** of the position. |
| Multi-leg | `Scaled` | 2–110 limit orders over a price range, in one of four distributions — `equal`, `random`, `increasing`, `decreasing`. The minimum notional applies **per sub-order**. |
| | `TWAP` | One order sliced over a duration. The minimum notional is large. |
| | `Chase` | Pegged to the best bid/ask, or at a fixed gap from the best bid/ask. |
| | `OCO` / `OTO` / `OTOCO` | Strategy objects: **2 legs, 2 legs, 3 legs**. In an OTO the exit leg is pending and goes live only once the entry fills *(aster-orders)*. |
| Flags | `reduce-only` | The order may only **shrink** a position, never open one. This is a **flag on any order**, not an exit order type. API `reduceOnly`; forbidden in hedge mode *(aster-orders)*. |
| | `close-position` | Closes the whole position and forbids a quantity. Valid only on `STOP_MARKET` / `TAKE_PROFIT_MARKET` *(aster-orders)*. |
| Management | `Modify` | Change a resting limit's price in place. It **resets time priority** *(aster-orders)*. It cannot amend a conditional order — an exit leg is replaced instead *(aster-orders)*. |
| | `Cancel` | One, several, or all. |
| | cancel timer | Cancel everything if nothing has happened by the time it expires. |
| | batch | Several orders in one request, at most 5 per request *(aster-orders)*. |

### Time in force

Futures and spot accept `GTC`, `IOC`, `GTX`, `HIDDEN` *(aster-orders)*.

| | |
|---|---|
| `GTC` | Good till cancelled. |
| `IOC` | Immediate or cancel — fill what you can now, drop the rest. |
| `GTX` | Post only: the Layer 1 `Post Only` flag. |
| `HIDDEN` | Not shown in the book: the Layer 1 `Hidden` flag. |

- `MARKET` takes **no** time in force — omit it *(aster-orders)*.
- `HIDDEN` is valid only on `LIMIT`, and on `STOP` / `TAKE_PROFIT`, on futures *(aster-orders)*.
- `STOP_MARKET`, `TAKE_PROFIT_MARKET` and `TRAILING_STOP_MARKET` accept only `GTC`, if a time in
  force is sent at all *(aster-orders)*.
- Strategy legs accept `GTC`, `GTX`, `HIDDEN` only — **no `IOC`** *(aster-orders)*.

### The two exit legs can differ

One exit can be a plain limit resting at your price and the other a stop-market that gets you out
immediately; nothing forces the pair to match. In a raw strategy object each leg carries its own type,
quantity and price. The bracket shortcut, though, builds only fixed
`TAKE_PROFIT_MARKET` / `STOP_MARKET` exits, applies **one** `workingType` to both legs, and rejects
`priceProtect`; a trailing exit leg cannot be expressed by the shortcut at all and needs raw legs
*(aster-orders)*.

TP/SL are **not** fields on the entry order. They are a **strategy order**: placing the entry with a
take-profit price, a stop-loss price, or both makes an **OTO** (two legs) or an **OTOCO** (three
legs), and the exits the shortcut builds are fixed `TAKE_PROFIT_MARKET` / `STOP_MARKET`. Those legs
are `closePosition: true` by default, or `quantity` + `reduceOnly: true` when an exit quantity is
given, and they start `PENDING` with `orderId: 0`, going live only once the entry fills
*(aster-orders)*. So an entry that has not filled can carry TP and SL — the venue holds them as a
strategy object around the entry, not as fields on it.

### The type split — 7 futures, 6 spot

**Futures — 7 types.** `LIMIT`, `MARKET`, `STOP`, `TAKE_PROFIT`, `STOP_MARKET`,
`TAKE_PROFIT_MARKET`, `TRAILING_STOP_MARKET` *(aster-orders)*.

**Spot — 6 types.** `LIMIT`, `MARKET`, `STOP`, `TAKE_PROFIT`, `STOP_MARKET`, `TAKE_PROFIT_MARKET`
*(aster-orders)*.

Spot has **no** trailing stop and no `TRAILING_STOP_MARKET`, no brackets, no OCO, and no
`reduceOnly`, `closePosition`, `workingType` or `priceProtect` *(aster-orders)*. Spot `LIMIT`
requires a time in force; spot `MARKET` may size with `quoteOrderQty` instead of `quantity`
*(aster-orders)*.

### Not available

- **No `FOK`.** Spot rejects it outright (`-1115 INVALID_TIF`), even though a doc table lists it
  *(aster-orders)*.
- **No `GTD`.** *(aster-orders)*
- **No slippage-tolerance parameter on the API.** The UI feature has no API equivalent; what the API
  has is a `LIMIT` order with `IOC` at the worst price you will accept *(aster-orders)*.
- **No hidden position.** It is not a parameter on any endpoint; it is only the by-product of
  entering with `HIDDEN` on a `LIMIT` *(aster-orders)*.
- **No TWAP on the API.** There is no TWAP endpoint and no MCP tool; TWAP exists on the page only
  *(aster-orders)*.
- **No `reduceOnly` in hedge mode**, and no `closePosition` with a quantity *(aster-orders)*.

---

## Layer 2 — venue profile: ASTER PRO WEB (futures)

**Sources.** The page: `aster-mcp-better/skills/aster-pro-web/SKILL.md`, with `references/ui-map.md`
(where each control lives and its anchor) and `references/ui-wire.md` (what each control sends on the
wire and the bounds it inherits). The API-side limits the page inherits, and what the API cannot
express: `aster-mcp-better/skills/aster-orders/SKILL.md`.

**Dated: 2026-12-30.** This block is a snapshot of a page that changes. If a control is not on the
page as described here, re-read the two sources and re-date the block — do not guess a control into
existence, and do not click something the sources do not name.

### The page, in three areas

| Area | What you do there |
|---|---|
| Left — **order form** | Pick the symbol, choose the order tab, set price / size / flags, submit. |
| Centre — chart and symbol bar | Mark price, last price, your open orders above the chart, the order book. |
| Bottom / right — **portfolio and tabs** | Positions, Open Orders, Order History, Trade History, `TWAP`, `Grid`. |

### The tabs — two are fixed, the third is a memory

Two tabs are always visible: `Market` and `Limit`. **The third tab is a memory** — its label is
whichever module was last chosen, so it is not a fixed `Conditional` tab and must never be read as
one.

The full list sits behind that tab's chevron (`[aria-label="dropdown"]`, scoped to the order-type
tablist — the page has other `dropdown` icons) or by clicking the third tab a second time; then pick
with `role=option`. The list reads: `Conditional`, `Trailing Stop`, `Post Only`, `Scaled Order`,
`TWAP`, `Chase Order` — **and more**. It is an **open** list, not those six. Open the chevron and
read it before typing.

### The click map

| Want | Go to | What to look for |
|---|---|---|
| plain buy or sell now | `Market` | A cap → tick the **Slippage Tolerance** toggle (`#slippage-tolerance` — a button, not a checkbox) and enter a percent. The field's `placeholder` states the range for **this symbol**; out of range is refused on submit. |
| a resting price | `Limit` | Time in force `GTC` or `IOC` in the list next to the price. |
| a hidden order | `Limit` → **Hidden Order** checkbox (`input[name="hiddenOrder"]`) | The time-in-force list greys out while it is ticked. The checkbox is **absent on the `Market` tab**. |
| maker only | `Post Only` | Sends `LIMIT` + `GTX`. |
| an order that may only shrink the position | the **`Reduce-Only`** checkbox (`input[name="reduceOnly"]`) on the order form; the `TWAP` tab offers it too | It is a flag on **any** order — not an exit order type. It cannot be used in hedge mode *(aster-orders)*. |
| stop, take-profit, breakout | `Conditional` → **Order Price Type** `Limit` or `Market` → **Trigger Source** `Mark` or `Last` (a plain button opening a two-option list) → trigger price (and a limit price if `Limit`) | The trigger-type chip in the order row. A slippage percent on a `Market` price type freezes a limit price — see rule 1. |
| a trailing stop | `Trailing Stop` → callback rate % + activation price | Read rule 8 on the activation price. |
| TP and SL on the position | the **Positions** row → `TP/SL for position` (`[data-id="<SYMBOL>_tpslForPosition"]`) for the whole position, or the partial control (`[data-id="<SYMBOL>_partialTpsl"]`) | Two separate `Mark` / `Last` dropdown buttons, one per leg. On accept the row shows small TP and SL tags and two exit orders appear in **Open Orders**. |
| attach TP/SL at submit | the `showTpSl` expander on the order form (`input[name="showTpSl"]`) | — |
| a ladder | `Scaled Order` → count (2–110), total size, price range, distribution | A toast counts the orders accepted; each sub-order shows in **Open Orders** as an ordinary limit. The minimum notional applies **per sub-order**. |
| sliced over time | `TWAP` → total size, duration, Hidden / Reduce-Only options | The `Min` button fills the smallest size the page accepts. Open TWAPs list on the portfolio's `TWAP` panel, **not** on the order-form tab of the same name. |
| something that follows the book | `Chase Order` → size in **USDT** and chase *best bid/ask* or *at a gap* from it (with the gap size) | Hidden is on by default. It appears in **Open Orders** as a chase row and opens as a child limit order; stop it by cancelling that child order from its row. At most 5 active chase orders per trading pair *(aster-orders)*. |
| close a position now | the position row's close action — a **market** close | Sends `MARKET` + `reduceOnly`. |
| change leverage or margin mode | the symbol's own setting, not an order field — **per symbol, never per order**. `[size].margin_mode` records the setting in force. | Neither cited source documents where on the page this control lives, so this file does not tell you where to click for it: set it for the symbol before sizing, and if the page does not expose it the account endpoint does (`set_leverage`, `set_margin_mode`, both of them take a `symbol`). |
| read the book | Positions, Open Orders, Order History, Trade History, `TWAP`, `Grid` | A row that disappears was cancelled or filled — **Trade History** tells you which. |

### Controls a first draft misses

- **`Max`** next to the size box. It is the page's own size-limit calculation, and it reflects **the
  unit currently selected** — re-read it after touching the unit selector.
- **`Avbl`** on the order form. That is the available balance for the **selected margin account**;
  the portfolio summary shows **account-level** figures. Two labels, two quantities (rule 10).
- **the symbol search**. The symbol bar is a search: type the name and pick the result. Confirm the
  symbol in the bar and in the order-form header match before any action — and note that a quote
  currency (USDT vs USD) can be a different market.
- **the open-order row buttons** — `Modify order`, `Chase`, `Cancel`, one set per row. The rows are
  re-ordered after every cancel (rule 5).
- **the `Grid` panel** in the portfolio area.
- **the position row** — its market close, and its `partialTpsl` / `tpslForPosition` controls.
- **the `showTpSl` expander** on the order form.
- **the `Min` button** on the `TWAP` tab.
- **`Enable Trading`** in the submit slot instead of Buy / Sell. The account cannot trade: ask the
  user to enable it, never attempt it.
- **the toast.** It is the only place the page states exact bounds and errors —
  `Minimum Qty is <n> <SYMBOL>`, `Order will be triggered immediately`. Read it; do not dismiss it.

### Limits to read, not assume

| Limit | Where it shows |
|---|---|
| `MIN_NOTIONAL` | The smallest order value. The toast quotes the resulting `Minimum Qty is <n> <SYMBOL>`; a scaled ladder needs it **per sub-order**. |
| `twapMinNotional` | The TWAP `Min` button fills 1.2 × this value in coin units. Below it the page refuses. |
| `marketTakeBound` | The slippage field's `placeholder`, expressed in **percent** — it differs per symbol. Verified live: BTCUSDT (`marketTakeBound` 0.02) shows `0.1 ~ 2`; NATGASUSDT (0.10) shows `0.1 ~ 10`. |
| `triggerProtect` | The distance a stop trigger must keep from the mark price. |
| `PERCENT_PRICE` (`multiplierUp` / `multiplierDown`) | How far a limit price may sit from the last price. |
| `callbackRate` | `0.1`–`5.0` on the single-order endpoint, `0.1`–`4.0` in `batchOrders` *(aster-orders)*. |

**Read them from the page and from the symbol's `exchangeInfo`; never guess a magnitude.** These are
exchange facts, not policy: what the venue will refuse is the only limit there is.

### Things the page has and the API does not

- **TWAP** — no endpoint, no MCP tool; the page only *(aster-orders)*.
- **Market order slippage tolerance** — no such API parameter. The API equivalent is `LIMIT` + `IOC`
  at your worst acceptable price *(aster-orders)*.

The converse — a type the API can send that the page cannot — is handled by the precedence rule: the
ticket keeps the API name, and the reply names the control to use instead. See rule 1.

### `E` on the page

The page never shows the word "equity". `Avbl` on the order form is the available balance for the
selected margin account; the portfolio summary shows account-level figures. **`E` is read from the
portfolio summary**, and the reading is timestamped in `research_log.txt`.

### Before anything is clicked

- Read the account state first — available balance, open orders, open positions — so that your own
  orders are distinguishable from the user's afterwards.
- If the submit slot shows `Enable Trading`, the account cannot trade. Ask the user; never attempt it.
- State the two numbers about to be sent (price and quantity, or notional) and read their units back
  off the page.
- One action at a time, and re-read the screen after every click: the order panel re-renders and the
  rows re-order.
- If the page asks for a wallet signature, that is the user's step — stop and ask.

### The traps — rules, not tips

1. **`STOP_MARKET` and `STOP` (a stop-limit) are both placeable — the two layers spell them
   differently.** The ticket follows the API. On the **exchange API** *(aster-orders)*
   `STOP_MARKET` carries a `quantity`: `stopPrice` is mandatory, a quantity is required unless
   `closePosition: true`, and on a **strategy leg** a `STOP_MARKET` / `TAKE_PROFIT_MARKET` that
   carries a quantity must also send `reduceOnly: true` (otherwise `-1102 Mandatory parameter
   'reduceOnly'`). `closePosition: true` forbids a quantity. `STOP` carries a trigger and a limit
   price.
   The **page** spells it its own way. `TP/SL for position` sends `STOP_MARKET` /
   `TAKE_PROFIT_MARKET` for the **whole** position (`quantity: 0` with `closePosition: true`).
   `Conditional` is sent as `STOP` / `TAKE_PROFIT` with `IOC`, and its limit price is **frozen** at
   the moment you submit (`current × (1 ± n %)`), so it cannot fill through a gap. For a standalone
   conditional with a quantity or a partial exit: place it through the MCP, or on the page as
   `Conditional`, and tell the user the frozen-price caveat applies.
2. **TWAP minimum is not a small-ticket product.** Read `twapMinNotional` and the `Min` button before
   proposing one — the notional is of the order of 1,000 USDT. Never propose a TWAP for a small
   ticket. And a TWAP is placed by hand only: there is no API endpoint for it.
3. **`Hidden Order` is sticky.** It stays ticked across tab switches and is on by default on some
   tabs. Re-read the checkbox before every submit.
4. **The size unit is sticky** (USDT vs coin). Typing the same number in the wrong unit buys a
   different position by the price. Read the unit selector back before typing, and re-read
   `Max`, which reflects the selected unit.
5. **Cancel buttons re-index after every cancel.** Match a row by its text — symbol, type, price —
   never by index. After any cancel, re-read **Open Orders** and confirm the rows you meant to keep
   are still there.
6. **The third tab is a memory.** Its label is whatever module was last chosen. Open the chevron list
   and confirm which module is actually in front of you before typing. The list is **open** — it ends
   in "and more".
7. **The page signs with a session signer, not the MCP API key.** Same account, different client id.
   Size from the account state you read — the account read that feeds `E`, see `record-format.md`'s
   preflight — never from what the MCP last did.
8. **`Order will be triggered immediately.`** (code `90802021`) means the trailing **activation**
   price is on the wrong side of the market: a **BUY** activates **below** the market, a **SELL**
   **above**. It is the page telling you the order would fire at once, not a server fault. Correct
   the activation price and submit.
9. **`Minimum Qty is <n> <SYMBOL>`** means the size is below the per-order minimum — or, on a scaled
   ladder, the **per-sub-order** minimum, or the TWAP minimum. Read the number out of the toast.
10. **A figure belongs to the selected symbol, not to the screen.** Every figure in the order form
    (`Avbl`, `Max`, position size, PnL) belongs to the symbol selected; every figure in the portfolio
    summary belongs to the whole account. Read the label, not the position on screen, and confirm the
    symbol in the symbol bar matches the order-form header.

Two more, from `aster-orders` and not from the page: **`Modify` resets time priority**, and **at most
5 chase orders can be active per trading pair**. Both are API facts; attribute them to
`aster-orders` whenever you state them.
