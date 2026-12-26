# Record format reference

The shape of the record only, never a rule about the trade. Read it when you create the
trade folder and write the chart reading down, and again whenever a stage has to
grade, rename or close a folder.

## Folder contents

One folder per trade, named by the grammar below. A folder's files depend on its stage:

| File | What it is | Present at |
| --- | --- | --- |
| `chart_source.png` | Optional, strongly recommended: the user's original screenshot, preserved byte-for-byte; when present it is the ground truth the reconstruction was drawn from. | IDEA onward |
| `chart.svg` | SVG replica of each chart image, original series in blue. | IDEA onward |
| `graphpoints.csv` | `timestamp,close_price`, UTC. Rows up to the folder time are read off the chart; rows after it are the forecast path, appended in stage 4 - the close path only, never a candle. | IDEA onward |
| `research_log.txt` | Dated findings that bear on the forecast, with links and classes; what could not be found. Append-only. | IDEA onward |
| `decision_tree.dot` | Free-form reasoning record (Graphviz). | IDEA onward |
| `chart_prediction.svg` | The chart completed with the forecast: history blue, prediction orange/magenta from a "now" line, entry yellow, TP green, SL red, support bands light green, resistance bands light red, invalidation dashed grey. Drawn in stage 5. | PENDING onward |
| `trade.toml` | The ticket. Written in stage 4. | PENDING onward |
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
relied on.

## Per-stage file contract

- `IDEA`: the four files `trades/_template/` holds - `chart.svg`, `graphpoints.csv`,
  `research_log.txt`, `decision_tree.dot` (`chart_source.png` is allowed, never required).
- `PENDING`: those four plus `chart_prediction.svg` and `trade.toml` (6 files).
- terminal `WIN` / `LOSS` / `EXPIRED` / `EXPIRED±%`: those six plus `outcome_candles.csv`,
  `review.md`, `recap.md` (9 files).

A `PENDING` folder is always complete: the rename out of `IDEA` is the last write of a run,
after `chart_prediction.svg` has been drawn.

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

## trade.toml

The field set is exactly `symbol`, `side`, an `[entry]` table, an `[exit]` table and a
`[schedule]` table:

```
symbol     "BTCUSDT"
side       LONG | SHORT
[entry]    type = MARKET | LIMIT | STOP | STOP_MARKET ; interval = the candle size a trade is graded on ; chart_interval = the timeframe of the chart the user showed ; price required for LIMIT / STOP / STOP_MARKET, absent for MARKET ; fill_price - added, and required, the moment the position is known to be filled, which for a MARKET may differ from the level the ticket was written at, so check the real position when you can
[exit]     tp, sl - both required, one-click TP/SL bracket on the user's venue
[schedule] place_at = 2026-10-19T09:00:00Z (required: the moment the ticket was given) ; expire_at (optional: the moment the idea is dead and a resting order is pulled; when it is written down, stage 0 respects it)
```

There is no other field. `interval` and `chart_interval` are two different things:
`interval` is the candle size the trade is graded on, `chart_interval` is the timeframe of
the chart the user showed and you read. A `MARKET` entry carries no price at all: the fill
is recorded in `fill_price`. The ticket format has no size field: one ticket is one full
position, never a half or fractional size.

One entry, one TP, one SL, one venue - mandatory, with no exemption for any setup: the levels are yours to establish.

Records written before this revision may be missing `interval`, `chart_interval` or
`fill_price`; those gaps are history and no reason to leave a field out of a new ticket. Notes
that belong to a pair of trades, or to an old cancel moment, live in `decision_tree.dot`, not
in `trade.toml`.

## How a trade is graded

You are the grader: there is no script behind this, so the rules are written down here and
you apply them by hand.

- A `MARKET` entry fills at the worse of the first candle's open and close; a `STOP` /
  `STOP_MARKET` entry fills at the worse of its stop price and the candle's open, so a gap
  fills at the gap; a `LIMIT` fills at its limit price when the price touches it.
- TP and SL fill at their level when the price touches them; a candle that touches both is
  a `LOSS`.
- The candle the trade fills in counts only the SL: a TP printed in the fill candle is
  ignored, for every entry type.
- The walk starts at the candle overlapping `place_at` and runs to the last candle
  available, or to `expire_at` when one is written down.
- The booked % is the price move on one unit, gross - no fees, no funding, no partial
  fills, no compounding - measured from the fill to the exit.
- A ticket that never filled and was pulled is `EXPIRED` and carries no % at all.
- A `PENDING` folder whose bracket has not been touched stays `PENDING`; it is never
  closed because time passed.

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
