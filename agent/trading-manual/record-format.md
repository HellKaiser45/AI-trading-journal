# Record format reference

The shape of the record only, never a rule about the trade. Read it when you create the
trade folder and write the chart reading down, and again whenever a stage has to
grade, rename or close a folder.

Two ticket shapes live in `trades/`. The **v1** ticket is the shape of the 115 folders already
recorded - no `schema` field, no size block. The **v2** ticket is the shape of every new folder:
it carries `schema = 2` and a `[size]` block, and a terminal v2 folder that carries a `%` -
`WIN`, `LOSS` or `EXPIRED±%` - carries a `[result]` block inside the same file. A bare `EXPIRED`
carries no `[result]`. Old folders are never rewritten: the v1 era stays exactly as recorded.

## Folder contents

One folder per trade, named by the grammar below. A folder's files depend on its stage:

| File | What it is | Present at |
| --- | --- | --- |
| `chart_source.png` | Optional, strongly recommended: the user's original screenshot, preserved byte-for-byte; when present it is the ground truth the reconstruction was drawn from. | IDEA onward |
| `chart.svg` | SVG replica of each chart image, original series in blue. | IDEA onward |
| `graphpoints.csv` | `timestamp,close_price`, UTC. Rows up to the folder time are read off the chart; rows after it are the forecast path, appended in stage 4 - the close path only, never a candle. | IDEA onward |
| `research_log.txt` | Dated findings that bear on the forecast, with links and classes; what could not be found. Carries a status column for anything fetched. Append-only. | IDEA onward |
| `decision_tree.dot` | Free-form reasoning record (Graphviz). | IDEA onward |
| `chart_prediction.svg` | The chart completed with the forecast: history blue, prediction orange/magenta from a "now" line, entry yellow, TP green, SL red, support bands light green, resistance bands light red, invalidation dashed grey. Drawn in stage 5. | PENDING onward |
| `trade.toml` | The ticket. Written in stage 4, amended in place only by appending a `[[revision]]` block, and closed by stage 0 with a `[result]` block when the folder carries a `%` (a bare `EXPIRED` gets none). | PENDING onward |
| `outcome_candles.csv` | The candles walked to grade or monitor the ticket (the venue's OHLC candles with a `time` column, UTC). Written at each stage 0 read, required on terminal folders. | PENDING onward |
| `review.md` | What happened to this ticket. Free-form, no template. | terminal only |
| `recap.md` | The reflection. Free-form, no template. | terminal only |

Every folder starts from `trades/_template/`; `chart.svg` has numbered variants for extra
images supplied: `chart2.svg`, `graphpoints2.csv`, `chart_prediction2.svg`. Do not add any
other file. `chart_source.png` is the one optional extra: not in the template, copied
unchanged from the user's attachment, and optional in the contract below - it is neither
required nor an error.

The folder also records, inside the existing stage files: the **data source and timeframe**
the chart shows (in `research_log.txt`, with the class and link of anything fetched) and the
**model / prompt identity** of the run that produced the reading (in `decision_tree.dot`).

`graphpoints.csv` is the close path, read off the image by your own vision and written down as numbers so a forecast can be compared with what followed. It is not OHLC and cannot rebuild a candle: the candles in `chart.svg` and in `chart_prediction.svg` are drawn from the image you read, not from the CSV.

`research_log.txt` is append-only: never rewrite an earlier line, add a new one with a
timestamp. `research-logs/` run folders from research tools are git-ignored and must not be
relied on. It is the one fetch ledger: there is no second `fetch_log.txt`.

## Per-stage file contract

- `IDEA`: the four files `trades/_template/` holds - `chart.svg`, `graphpoints.csv`,
  `research_log.txt`, `decision_tree.dot` (`chart_source.png` is allowed, never required).
- `PENDING`: those four plus `chart_prediction.svg` and `trade.toml` (6 files).
- terminal `WIN` / `LOSS` / `EXPIRED` / `EXPIRED±%`: those six plus `outcome_candles.csv`,
  `review.md`, `recap.md` (9 files).

A `PENDING` folder is always complete: the rename out of `IDEA` is the last write of a run,
after `chart_prediction.svg` has been drawn.

A terminal v2 folder that carries a `%` also carries `[result]` - but inside its `trade.toml`, not
as a tenth file. A bare `EXPIRED` carries none. The file count above does not change.

## Naming grammar

Every trade folder is `STATUS_YYYY-MM-DDTHHMMZ_SYMBOL`:

```
PENDING_2026-10-19T0900Z_BTCUSDT
WIN+5.32%_2026-10-19T0900Z_BTCUSDT
EXPIRED_2026-10-19T0900Z_BTCUSDT
```

- status is uppercase; the date-time is UTC, is the first evaluation moment and never
  changes across renames;
- no colons, brackets or spaces; percentages have two decimals and an explicit sign for
  `WIN`, `LOSS` and `EXPIRED±%`; bare `EXPIRED` carries no percentage;
- a colliding rename gets `-2`, `-3`, ... .

The grammar is unchanged by v2, and the folder name keeps its `%` - no R-multiple in a name, no
new status. What the `%` *means* has changed; read "The percent in a folder name" below.

## Statuses and state machine

| Status | Meaning |
| --- | --- |
| `IDEA` | a run is in progress |
| `PENDING` | the ticket is live: the order rests or the position is running |
| `WIN+X.XX%` | TP hit |
| `LOSS-X.XX%` | SL hit |
| `EXPIRED` | the order was pulled; carries no % |
| `EXPIRED+X.XX%` / `EXPIRED-X.XX%` | a position closed at market, reason in `review.md` |

There is no `OPEN` state. A filled position and a resting order are both `PENDING`; which of the two it is shows in `trade.toml` - `fill_price` present means the position is filled. Nothing is left in `IDEA`: a folder the run does not propose is deleted.

```
IDEA    -> PENDING -> WIN+x% | LOSS-x%
PENDING -> EXPIRED                    (stage 0: the resting order was pulled)
PENDING -> EXPIRED+x% | EXPIRED-x%    (stage 0: the position was closed at market)
```

A partial exit adds no status. A trade that was partially closed and is now finished is still a
`WIN` or a `LOSS`, carrying the realised `equity_pct` over its exit fills (see `[result]`).

## The numbers in a ticket

Defined once, used everywhere in this file and in the stages:

```
E   account equity in USDT, read from the venue at decision time   (never invented)
s   size.pct_equity   percent of E committed as MARGIN
L   size.leverage

d   stop distance, a FRACTION   d = |entry - sl| / entry
p   price move,    a FRACTION   p = side_sign * (exit - entry) / entry     LONG +1, SHORT -1

margin    = E * s / 100
notional  = margin * L
quantity  = notional / ref_price

equity_pct       = s * L * p          signed, in percent
loss_at_stop_pct = s * L * d          magnitude, in percent
r_multiple       = p / d              signed;  -1.00 at the stop
stop_distance_%  = d * 100            the v1 bridge denominator
```

`entry` is `[entry].fill_price` when the position is known filled, else `[entry].price`, else
`[entry].ref_price`. One of the three always exists (see "What each entry type requires").

**The signs are locked.** `equity_pct` and `r_multiple` are **signed** (+ win, - loss).
`loss_at_stop_pct` is a **magnitude, always written positive** - it is a loss size, and a signed
term would make a sum of them silent about direction.

Worked check, mandatory next to the formula: `s = 2, L = 10, p = +0.05` ->
`2 * 10 * 0.05 = +1.00 %` of equity. A 5 % price move at 2 % of equity and 10x is 1 % of equity.
The sign and the two factors are the easiest thing in the whole protocol to get wrong.

**No bounds are applied.** `s` and `L` are the agent's call: no floor, no ceiling, no per-ticket
cap, no portfolio cap, and no ratio demanded between them. The only ceiling is the venue's own
maximum leverage for the symbol (`exchangeInfo`), which is a fact about the exchange and not a
rule of this protocol. The ledger still records the totals; it does not gate on them.

## trade.toml

Two ticket shapes, one field set. **`schema = 2` is the only discriminator between a v1 and a v2
ticket, never the presence of `[size]` - a commented-out block in a sloppy copy would flip the
meaning.** A v1 ticket is the 115 folders already recorded; a v2 ticket is every new folder, and
`[size]` is required on it.

The allowed fields are exactly these and nothing else - do not add a field:

| Field | Required | What it holds |
| --- | --- | --- |
| `schema` | required on a v2 ticket | the integer `2`. Absent on the 115 v1 tickets. |
| `symbol` | required | uppercase, as the venue spells it, e.g. `ZECUSDT` |
| `side` | required | `LONG` \| `SHORT` |
| `group` | optional | a plain string. Two folders share a value to mean they are one idea - a ladder or a paired leg. Absent or empty when the ticket stands alone. |

**`[entry]`** - how the position is opened, and the price everything is measured from.

| Field | Required | What it holds |
| --- | --- | --- |
| `type` | required | `LIMIT` \| `MARKET` \| `STOP` \| `STOP_MARKET` \| `TAKE_PROFIT` \| `TAKE_PROFIT_MARKET` \| `TRAILING_STOP_MARKET` |
| `price` | per type | the resting price for `LIMIT`; the **trigger** price for a conditional entry; **absent** for `MARKET` and `TRAILING_STOP_MARKET` |
| `ref_price` | required whenever `price` is absent | the price the sizing was computed on: the mark or last at decision time, written with the timestamp it was read at |
| `interval` | required on a new ticket | the candle size the trade is graded on |
| `chart_interval` | required on a new ticket | the timeframe of the chart that was read |
| `fill_price` | required the moment the position is known filled | the price the position actually filled at, which for a `MARKET` may differ from the level the ticket was written at |
| `limit_price` | required for `STOP` / `TAKE_PROFIT` | the price the order rests at once triggered |
| `trigger_source` | required on any conditional entry | `MARK_PRICE` \| `CONTRACT_PRICE` - the UI's Mark / Last. Every conditional leg carries its own. |
| `time_in_force` | required for `LIMIT` | `GTC` \| `IOC` \| `GTX` \| `HIDDEN`. Entry only. |
| `reduce_only` | optional | `true` \| `false` - the order can only shrink a position, never open one |
| `callback_rate` | required for `TRAILING_STOP_MARKET` | the retrace, in percent, that exits the position |
| `activation_price` | optional, trailing only | the price at which the trail starts. BUY activates below the market, SELL above. |

**`[exit]`** - the plan. Levels, not orders.

| Field | Required | What it holds |
| --- | --- | --- |
| `tp` | required | the take-profit level |
| `sl` | required | the stop level |
| `tp_trigger_source` | required | `MARK_PRICE` \| `CONTRACT_PRICE` for the TP leg |
| `sl_trigger_source` | required | `MARK_PRICE` \| `CONTRACT_PRICE` for the SL leg |

**`[size]`** - required on every v2 ticket.

| Field | Required | What it holds |
| --- | --- | --- |
| `pct_equity` | required | `s`: percent of `E` committed as margin |
| `leverage` | required | `L`: the leverage on that margin |
| `margin_mode` | required | `CROSS` \| `ISOLATED` - a per-symbol setting on the venue, not per order |

**`[schedule]`**

| Field | Required | What it holds |
| --- | --- | --- |
| `place_at` | required | the moment the ticket was given to the user |
| `expire_at` | optional | the moment the idea is dead and a resting order is pulled; when it is written down, stage 0 respects it |

**`[[revision]]`** - append-only, one block per live change. See "Live changes: the revision log".

| Field | Required | What it holds |
| --- | --- | --- |
| `at` | required | UTC, the moment of the change - not the moment of writing it down |
| `action` | required | a **free string**. There is no enum, no whitelist, no validation table. |
| `by` | required | `AGENT` \| `USER` - who proposed it |
| `state` | required | `APPLIED` \| `PROPOSED` |
| `why` | required | one line naming the level or the print that justifies it |
| `[revision.detail]` | required | any keys at all - the numbers the user types on the venue |

**`[result]`** - required on a terminal v2 folder that carries a `%` (`WIN`, `LOSS`, `EXPIRED±%`),
written by stage 0. A bare `EXPIRED` has none. See "`[result]`: the outcome, machine-readable".

| Field | Required | What it holds |
| --- | --- | --- |
| `equity_pct` | required | the realised equity %, signed - the number restated in the folder name |
| `price_pct` | required | the price move entry -> last exit, so v1 and v2 stay comparable |
| `r_multiple` | required | `equity_pct / planned_risk_pct` |
| `planned_risk_pct` | required | `loss_at_stop_pct` of the **plan** - the R denominator |
| `exit_at` | required | the moment of the last exit fill |

**`[[result.exit]]`** - one block per exit fill, inside `[result]`.

| Field | Required | What it holds |
| --- | --- | --- |
| `at` | required | the moment of that fill |
| `price` | required | the price of that fill |
| `qty_pct` | required | the percent of the position closed at that fill; the fills sum to 100 on a terminal folder |
| `equity_pct` | required | that fill's contribution: `s * L * p_i * (qty_pct_i / 100)` |

### The complete v2 ticket

Write it in this order. Everything from `# ---- append-only` down is appended to, never edited.

```toml
schema = 2
symbol = "ZECUSDT"
side   = "SHORT"
group  = "g1"                    # optional: ties folders into a ladder or a paired leg

[entry]
type           = "STOP_MARKET"
price          = 738.5          # conditional entry: the TRIGGER price
ref_price      = 738.5          # the price sizing was computed on (required when `price` is absent)
interval       = "1h"           # candle size the trade is graded on
chart_interval = "1h"           # timeframe of the chart that was read
trigger_source = "MARK_PRICE"   # MARK_PRICE | CONTRACT_PRICE   (the UI's Mark / Last)
time_in_force  = "GTC"          # ENTRY only: GTC | IOC | GTX | HIDDEN
reduce_only    = false
# limit_price = 739.0           # STOP / TAKE_PROFIT only - the price the order rests at once triggered
# callback_rate = 1.0           # TRAILING_STOP_MARKET only - the retrace that exits; activation_price optional
# fill_price = 738.9            # added, and required, the moment the position is known filled

[exit]                          # the PLAN. levels, not orders - the venue's TP/SL object implements them
tp = 705.0
sl = 772.0
tp_trigger_source = "MARK_PRICE"
sl_trigger_source = "MARK_PRICE"

[size]                          # REQUIRED on every v2 ticket
pct_equity  = 2.0
leverage    = 10
margin_mode = "CROSS"           # CROSS | ISOLATED - a per-symbol setting on the venue

[schedule]
place_at  = 2026-11-24T09:38:00Z
expire_at = 2026-11-26T09:38:00Z

# ---- append-only from here down ----

[[revision]]
at     = 2026-11-24T12:10:00Z
action = "partial_exit"
by     = "AGENT"
state  = "APPLIED"
why    = "first target printed at 728.0; trend intact"
[revision.detail]
price      = 728.0
qty_pct    = 40

[[revision]]
at     = 2026-11-24T13:02:00Z
action = "move_sl"
by     = "AGENT"
state  = "APPLIED"
why    = "40 % banked - stop to breakeven removes the risk"
[revision.detail]
sl = 738.9

[result]                        # REQUIRED on a terminal v2 folder that carries a %, written by stage 0
equity_pct = 0.67               # the number in the folder name, restated, signed, realized
price_pct  = 4.59               # so v1 and v2 stay comparable (entry -> last exit)
r_multiple = 0.75               # equity_pct / planned_risk_pct
planned_risk_pct = 0.90         # loss_at_stop_pct of the PLAN - the R denominator
exit_at    = 2026-11-24T21:40:00Z

[[result.exit]]                 # one per exit fill; qty_pct sums to 100 on a terminal folder
at         = 2026-11-24T12:10:00Z
price      = 728.0
qty_pct    = 40
equity_pct = 0.12

[[result.exit]]
at         = 2026-11-24T21:40:00Z
price      = 705.0
qty_pct    = 60
equity_pct = 0.55
```

Note what is **not** in that ticket: there is no `venue` field. This protocol is Aster only, and
it says so once, protocol-level, in `available-orders.md`. A per-ticket field that can only ever
hold one value is noise. If the venue ever changes, the protocol version changes with it.

`interval` and `chart_interval` are two different things: `interval` is the candle size the trade
is graded on, `chart_interval` is the timeframe of the chart you read. Records written before v2
may be missing `interval`, `chart_interval` or `fill_price`; those gaps are history and no reason
to leave a field out of a new ticket.

### The v1 ticket (the 115 folders already recorded)

No `schema` field, no `[size]` block, no `[result]` - and no rewriting of any of them:

```toml
symbol   = "ASTERUSDT"
side     = "SHORT"

[entry]
type     = "LIMIT"
price    = 0.715

[exit]
tp       = 0.706
sl       = 0.72

[schedule]
place_at  = 2026-10-27T10:45:00Z
expire_at = 2026-10-28T22:30:00Z
```

That is `WIN+1.26%_2026-10-27T0919Z_ASTERUSDT`, and its `1.26 %` is a **price** move - see "The
percent in a folder name".

### Field notes

- `[exit]` holds **levels**, not orders. Time-in-force, quantity and `closePosition` are the
  venue's business, not the ticket's - which is why `GTE_GTC` and `closePosition: true` never
  appear here.
- `time_in_force` applies to the entry only.
- `price` on a conditional entry is the **trigger** price, matching the 37 existing
  `STOP_MARKET` folders.
- `[exit]` is the **plan as written**. A stop that was moved is a `[[revision]]`, never an edit of
  `sl` - the plan stays readable forever, and the difference between plan and outcome is the
  lesson.
- `[[revision]]` and `[result]` are **append-only**: no stage ever rewrites one.
- Notes that belong to a pair of trades, or to an old cancel moment, live in `decision_tree.dot`,
  not in `trade.toml`.

## What each entry type requires

| `[entry].type` | `price` | also required |
| --- | --- | --- |
| `LIMIT` | the resting price | `time_in_force` |
| `MARKET` | **absent** | `ref_price`; the fill is `fill_price` |
| `STOP` / `TAKE_PROFIT` | the **trigger** price | `limit_price`, `trigger_source` |
| `STOP_MARKET` / `TAKE_PROFIT_MARKET` | the **trigger** price | `trigger_source` |
| `TRAILING_STOP_MARKET` | **absent** | `ref_price`, `callback_rate`, optional `activation_price` |

- `price` on a conditional entry is the **trigger**, not the fill: the order does not exist until
  the trigger prints. The 37 existing `STOP_MARKET` folders are written that way already.
- `limit_price` is where the order sits once triggered - it is what makes a `STOP` different from
  a `STOP_MARKET`, which fills at market once triggered.
- **`ref_price` is required whenever `price` is absent.** It is what makes a `MARKET` or trailing
  ticket sizeable: without an entry price there is no `quantity`, no `loss_at_stop_pct` and no
  preflight. It is the mark or last at decision time, written down with the timestamp it was read
  at.
- `trigger_source` is `MARK_PRICE` or `CONTRACT_PRICE` - the UI's Mark / Last. Every conditional
  leg carries its own, entry and exit alike.
- `callback_rate` bounds are the venue's, not policy: `0.1` to `5.0` on a standalone
  `TRAILING_STOP_MARKET`, `0.1` to `4.0` inside a batch. Read the venue's own bounds rather than
  assuming one of the two.

## The preflight before a ticket is written

Run in stage 4, before the folder is renamed out of `IDEA`. Three checks, all of them **venue
facts**, and the ticket is not written unless all three pass. There is no fourth check: v2 applies
no risk cap.

0. **Read the account state, not the record**: available balance, open orders and open positions,
   on the venue. This is not a guardrail - `E` is read from here and every number in "The numbers
   in a ticket" depends on it, and the record is not the book: an order placed outside the journal
   is invisible to it (the page signs with a session signer, the MCP with an API key - same
   account, different client id). Record the count of what the record does not know about in the
   manifest.
1. `notional >= MIN_NOTIONAL` for the symbol, read from `exchangeInfo`.
2. `quantity` rounded to `stepSize`, and `>= minQty`.
3. `leverage <=` the symbol's maximum, read from `exchangeInfo`.

If a candidate fails one of them it is not a ticket: it becomes a `[[candidate]]` in the run
manifest **with the failing number** - "notional 4.20 USDT below MIN_NOTIONAL 5", not "too small".

**What v2 deliberately does not check.** No per-ticket loss cap, no aggregate exposure cap, no `s`
range, no `L` range. If a run finds itself wanting to refuse a ticket because the position is
"too big", that is not this protocol - write the ticket and let the user decide. The manifest
still totals `sum_pct_equity` and `sum_loss_at_stop_pct` so the exposure is **stated**; it is
never **enforced**. There is no budget to fail, no verdict for a ticket that would have exceeded
one, and no rule that a ticket may be trimmed to fit - because there is nothing to fit.

**An `unledgered` v1 folder.** A v1 `PENDING` folder has no `[size]` and cannot be expressed in
equity %; the run names it in the manifest under `unledgered` so the exposure is declared rather
than ignored. (There are 0 `PENDING` folders today.) It is never written as `pct_equity = 100`,
which would misstate history.

## `[result]`: the outcome, machine-readable

`[result]` is **required on a terminal v2 folder that carries a `%`** - that is `WIN`, `LOSS` and
`EXPIRED±%`. A bare `EXPIRED` carries **no `[result]`**: it never filled, so it has no fill price,
no `equity_pct` and no `%` to record - its story lives in `review.md` and the `[[revision]]` log.
Stage 0 writes `[result]` when it closes a v2 folder that carries a `%`.
It is not decoration: it is the only machine-readable outcome in the record (before it, stage 3
read prose out of `review.md`), and it is what the v1/v2 bridge reads instead of parsing a
filename.

- `equity_pct` is the realised equity %, signed, and it is the number restated in the folder name.
- `price_pct` is the price move from entry to the **last** exit, so a v2 folder can still be read
  against the 115.
- `planned_risk_pct` is `loss_at_stop_pct` of the **plan** - the risk the ticket declared.
- `r_multiple = equity_pct / planned_risk_pct`, never `equity_pct / (some stop that was moved)`.
  R is measured against the risk the ticket **declared**, which is what makes a moved stop and a
  partial comparable with a straight trade.
- `[[result.exit]]` is one block per exit fill. `qty_pct` sums to 100 on a terminal folder.

```
equity_pct = sum_i  s * L * p_i * (qty_pct_i / 100)      p_i = side_sign * (x_i - entry) / entry
r_multiple = equity_pct / planned_risk_pct
```

### Worked example - one exit

`ETHUSDT` LONG, `s = 2`, `L = 10`, entry `3250.0`, plan `tp 3412.5`, plan `sl 3185.0`, one exit at
the target:

```
d                = |3250.0 - 3185.0| / 3250.0          = 0.020000    stop_distance_% = 2.00
loss_at_stop_pct = 2 * 10 * 0.020000                   = 0.40 %      planned_risk_pct
p                = +1 * (3412.5 - 3250.0) / 3250.0     = +0.05
equity_pct       = 2 * 10 * 0.05                       = +1.00 %     signed: a win
price_pct        = +1 * (3412.5 - 3250.0) / 3250.0     = +5.00
r_multiple       = +1.00 / 0.40                        = +2.50       (= p / d)
```

```toml
[result]
equity_pct       = 1.00
price_pct        = 5.00
r_multiple       = 2.50
planned_risk_pct = 0.40
exit_at          = 2026-11-02T14:20:00Z

[[result.exit]]
at         = 2026-11-02T14:20:00Z
price      = 3412.5
qty_pct    = 100
equity_pct = 1.00
```

The folder is `WIN+1.00%_<date>_ETHUSDT`.

### Worked example - a partial exit

The `ZECUSDT` ticket printed above: SHORT, `s = 2`, `L = 10`, entry (its `fill_price`) `738.9`,
plan `tp 705.0`, plan `sl 772.0`, exits `728.0` at `40 %` and `705.0` at `60 %`.

```
d                = |738.9 - 772.0| / 738.9             = 0.044796    stop_distance_% = 4.4796 (4.48)
loss_at_stop_pct = 2 * 10 * 0.044796                   = 0.8959 %    -> 0.90   planned_risk_pct

leg 1   p1 = -1 * (728.0 - 738.9) / 738.9              = 0.014752
        s * L * p1 * (40 / 100) = 2 * 10 * 0.014752 * 0.40 = 0.1180  -> 0.12
leg 2   p2 = -1 * (705.0 - 738.9) / 738.9              = 0.045879
        s * L * p2 * (60 / 100) = 2 * 10 * 0.045879 * 0.60 = 0.5505  -> 0.55

equity_pct = 0.1180 + 0.5505 = 0.6686                  -> 0.67 %     the realised number in the name
price_pct  = -1 * (705.0 - 738.9) / 738.9 = 4.5879     -> 4.59       (entry -> the last exit)
r_multiple = 0.67 / 0.90 = 0.75                        (0.746 before rounding)
```

`qty_pct` is `40 + 60 = 100`. `r_multiple` divides by `0.90`, the **plan's** risk - never by the
`738.9` stop the second revision moved the trade to. The two fills are the two `[[result.exit]]`
blocks in the ticket above. The folder is `WIN+0.67%_<date>_ZECUSDT`: what was realised, not what
the plan hoped.

## One folder, one ticket

The ticket carries one position, and it carries its own size.

**One folder = one ticket = one entry, one TP, one SL, one size.** A structure that needs several
entries - a ladder, a two-sided pair - is **several folders that share a `group`**. Nothing caps
the number of tickets in a run, and nothing caps exposure either; the only thing that limits a run
is how many candidates survive its own filters.

- `group` is a plain string. Two folders share a value to mean they are one idea; it is written in
  `trade.toml` (so a folder is readable on its own) and repeated in the manifest for the run-level
  view.
- Tickets in a group are expected to share the `sl` they were reasoned with; if one leg is
  stopped, the group is re-read in the same run.
- A `group` never changes a price, a level or a size. It is a label.
- A leg is a separate thing on the venue - placed, filled and closed separately - so one folder
  per leg is how the trade actually behaves.

One entry, one TP, one SL, one size - mandatory, with no exemption for any setup: the levels are
yours to establish.

## The plan is single-target

`[exit]` declares **one** `tp` and **one** `sl` - no planned partial targets, no scale-out ladder
in the plan itself. That is what keeps the state machine gradeable: one level to touch, one
outcome.

That is a statement about the **plan**, not a cage on the **trade**. Once a ticket is `PENDING`
the position may be changed in any way that helps, and every change is a `[[revision]]`. A
**partial exit is a revision, not a plan field**.

**There is no `WIN_PARTIAL` status** and no new status: the terminal outcome is still `WIN` /
`LOSS` / `EXPIRED` / `EXPIRED±%`, carrying the **realised** `equity_pct` computed from the exit
fills in `[result]`.

## Live changes: the revision log

The user may ask, at any time and outside any run, what to do with an open trade. Stage 0a
answers it, and `[[revision]]` is how the answer is recorded. Modifying a live ticket is a
first-class right of the pipeline, not an exception.

### The block

```toml
[[revision]]
at     = 2026-11-24T12:10:00Z
action = "partial_exit"        # free string, never validated against a list
by     = "AGENT"               # AGENT | USER - who proposed it
state  = "APPLIED"             # APPLIED | PROPOSED
why    = "first target printed at 728.0; trend intact"
[revision.detail]              # any keys; the numbers the user types on the venue
price      = 728.0
qty_pct    = 40
```

Five fields plus `[revision.detail]`: `at`, `action`, `by`, `state`, `why`.

- **`action` is a free string and `[revision.detail]` accepts any keys.** There is no enum, no
  whitelist, no validation table, and this file does not print one: the moment a list exists, the
  agent will believe it is exhaustive and refuse a change that was obviously right.
  Examples, and they are **only examples** - not a closed set: `exit_now`, `partial_exit`,
  `move_tp`, `move_sl`, `tighten_trailing`, `cancel_entry`, `replace_entry`, `change_leverage`,
  `change_margin_mode`, `add_to_position`, `reduce_position`, `set_breakeven`, `hedge`, `flip`,
  `convert_to_oco`, `extend_expire`, `do_nothing` - and any combination of them, in any number, at
  any time. An invented action string is a valid action string.
- **`state = APPLIED` means the user confirmed it was done, and only `APPLIED` revisions change
  how the folder is graded.** `PROPOSED` is a parked recommendation: grading ignores it and the
  folder stays `PENDING` until the user confirms or declines.
- **Append-only.** A revision is never edited or deleted; a revision that supersedes an earlier
  one is simply a later revision. The chain reads as the history of the idea.
- `at` is UTC and is the moment of the change, not the moment of writing it down.
- `why` names the level or the print that justifies it. "it's not going well" is not a reason;
  "the 452 shelf the forecast leaned on broke at 14:00Z" is.
- **`[exit]` stays the plan.** A moved stop never rewrites `sl`; it is a revision with
  `action = "move_sl"`. The plan/outcome gap is the lesson and stays readable.
- **`do_nothing` is a recordable proposal**, so that "held" is distinguishable from "forgot".

### How grading follows the applied chain

Grading walks the candles against the levels **as amended by the `APPLIED` revisions** - the
latest `move_tp` / `move_sl` in force at each candle. A stop moved to breakeven makes a candle
touching the old `sl` a non-event, and a candle touching the moved level a `LOSS` at 0.00 R; the
folder's name says what was actually realised, not what the plan hoped.

- A partial exit **adds an exit fill rather than ending the walk**: the remaining quantity is
  graded onward, each fill is one `[[result.exit]]`, and `qty_pct` sums to 100 when the folder is
  terminal.
- `r_multiple = equity_pct / planned_risk_pct` - against the **plan's** risk, always.
- A `cancel_entry` on a ticket that never filled is `EXPIRED` (no position ever opened). It is not
  a loss and carries no `%`.
- A `reduce_position` / `add_to_position` that changes the size is recorded with the size it
  produced in `detail`; `equity_pct` still divides by the **same `E`** the ticket was sized on, so
  the number stays comparable within the folder.
- `PROPOSED` revisions are ignored by all of the above.

## How a trade is graded

You are the grader: there is no script behind this, so the rules are written down here and
you apply them by hand.

- A `MARKET` entry fills at the worse of the first candle's open and close; a `STOP` /
  `STOP_MARKET` entry fills at the worse of its stop price and the candle's open, so a gap
  fills at the gap; a `LIMIT` fills at its limit price when the price touches it.
- TP and SL fill at their level when the price touches them; a candle that touches both is
  a `LOSS`.
- The levels being walked are the plan as amended by the `APPLIED` revisions - the latest
  `move_tp` / `move_sl` in force at each candle.
- The candle the trade fills in counts only the SL: a TP printed in the fill candle is
  ignored, for every entry type.
- The walk starts at the candle overlapping `place_at` and runs to the last candle
  available, or to `expire_at` when one is written down.
- The booked % is gross - no fees, no funding, no compounding. On a v1 folder it is the price move
  on one unit, measured from the fill to the exit. On a v2 folder it is the realised `equity_pct`:
  `s * L * p`, and with more than one exit the sum over the fills weighted by `qty_pct` - a
  partial exit adds an exit fill rather than ending the walk.
- A ticket that never filled and was pulled is `EXPIRED` and carries no % at all.
- A `PENDING` folder whose bracket has not been touched stays `PENDING`; it is never
  closed because time passed.

## The percent in a folder name

The naming rule in one sentence: `STATUS_YYYY-MM-DDTHHMMZ_SYMBOL`, a colliding rename gets `-2` /
`-3`, and the status - with its `%` - is the same in v1 and in v2.

**The one silent break.** For a v2 folder the `X.XX%` is **equity %** (`s * L * p`). For the 115
v1 folders it is **price %**, because those trades were all sized on one unit - a price move,
needing no `s` and no `L` to exist at all. A v1 and a v2 folder can carry a byte-identical name
shape (`WIN+5.01%_...`) with two different meanings.

**Open `trade.toml` first.** The folder name alone is not a comparable unit, and `ls | grep |
sort` will happily add the two units together. Any aggregate that crosses versions - in stage 3,
in a README table, in `registry/` - **must open `trade.toml` first** and read `schema`. (Verified
so that this is safe: 0 of the 115 tickets contain any of `size`, `sizing`, `leverage`,
`pct_equity` or `group`.)

**The bridge between the two units is the R-multiple.**

- v2: `r = equity_pct / planned_risk_pct` - the ticket declares both (see `[result]`).
- v1: `r = price_% / stop_distance_%`, where `d = |sl - entry| / entry`, on the one unit the
  trade was recorded in.

Worked bridge on a real folder - `WIN+1.26%_2026-10-27T0919Z_ASTERUSDT`, SHORT, `entry 0.715`,
`sl 0.72`, `tp 0.706`: `price_% = (0.715 - 0.706) / 0.715 = +1.26 %`,
`stop_distance_% = |0.72 - 0.715| / 0.715 = 0.70 %`, `r = +1.26 / 0.70 = +1.80`.

**R is a one-sided bridge.** Verified on the 115: 42 of the 44 losses sit at -1.00 R by
construction (spread -0.99 ... -1.09), because a loss *is* the stop. R carries information only on
the win side, where it is the reward:risk the ticket already declared. Do not sell R as "what the
trade did to the account".

**R is not derivable for every v1 folder.** 2 of the 115 - `WIN+3.32%_2026-12-08T1112Z_SNDKUSD1`
and `WIN+3.53%_2026-12-08T0833Z_ZECUSDT` - are `MARKET` with no `price` and no `fill_price`, so
there is no entry price to measure the stop distance from. Record them as `R not derivable` and
exclude them from the bucket; the bridge covers **113 of 115**. The 11 `EXPIRED±` closes are
mark-to-market exits with no stop outcome: they have a `price_%` but no R, and they stay out of
the R bucket too.

**History is never rewritten.** Old folders are never rewritten and the folder name keeps its `%`.
No new status, no R-multiple in a name.

## review.md and recap.md

No template, no required headings, no fixed fields. Both are written in your own words, in
prose, and both are required on every terminal folder.

`review.md` is what happened to this ticket: the outcome in its first line, the fill and the
exit that were actually observed, the window that was walked, and why it ended - TP
touched, SL touched, order pulled, position closed at market.

`recap.md` is the reflection: did the price follow the forecast path written in
`graphpoints.csv` and drawn in `chart_prediction.svg`, what was right, what was wrong and
why, where it diverged, and the lesson.

Write the numbers that were measured, not a form filled in.

## The stages that write the record

The order is fixed and not reorderable:

```
0   Book review        terminal folders: outcome_candles, status, review.md, recap.md,
                       [result] when the folder carries a %
0a  Live review        PENDING folders: outcome_candles.csv, re-read against the forecast,
                       propose or park [[revision]]s
0b  Trader registry    reference only
1a  Discovery          DISCOVERY | USER_CHART | BOTH  ->  docs/runs/<ts>/discovery.md + data/
1b  Chart reading      folder per survivor, graphpoints.csv, chart.svg
2   Research           5 classes  ->  research_log.txt
3   Learning pass      normalised to the R-multiple, trade.toml read before any name
4   Decision           ticket + [size] + the preflight + the run manifest
5   Prediction chart   chart_prediction.svg, then rename IDEA -> PENDING (the last write)
```

- **0a is the stage that makes the revision log work without a new status.** It is the only stage
  that amends a live ticket - it appends `[[revision]]` blocks, while stage 0 reads a `PENDING`
  folder and may close it but never amends its ticket - and 0a writes no new ticket folder and no
  manifest.
- **0 writes `[result]`** onto the terminal folder that carries a `%` (never onto a bare
  `EXPIRED`), and **4 writes the manifest** at
  `docs/runs/<YYYY-MM-DDTHHMMZ>/manifest.toml` - append-only, never rewritten.
- **3 reads `trade.toml` before it reads any folder name**, because the `%` in a name is two
  different units (see "The percent in a folder name").
- **`trades/_template/` stays at four files**: `chart.svg`, `graphpoints.csv`, `research_log.txt`,
  `decision_tree.dot` - and nothing else. Adding a `trade.toml.template` there would put a fifth
  file in every folder and break the file contract; the annotated `trade.toml` examples live in
  this file, not in the template.
