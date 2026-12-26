# Record format reference (stage 1)

Stage 1 reference. Read it when you create the trade folder and write the chart reading
down; it is the shape of the record only, never a rule about the trade.

## Folder contents

One folder per trade, named by the grammar below. A folder's files depend on its stage:

| File | What it is | Present at |
| --- | --- | --- |
| `chart_source.png` | Optional, strongly recommended: the user's original screenshot, preserved byte-for-byte; when present it is the ground truth the reconstruction was drawn from. | IDEA onward |
| `chart.svg` | SVG replica of each chart image, original series in blue. | IDEA onward |
| `graphpoints.csv` | `timestamp,close_price`, UTC. Rows up to the folder time are read from the chart image; rows after it are the forecast path. | IDEA onward |
| `research_log.txt` | Dated findings that bear on the forecast, with links and classes; what could not be found. Append-only. | IDEA onward |
| `decision_tree.dot` | Free-form reasoning record (Graphviz). First line is the stage-3b classification `family: S1a`…`S8` or `none` (see `strategies.md`). | IDEA onward |
| `chart_prediction.svg` | The chart completed with the forecast: history blue, prediction orange/magenta from a "now" line, entry yellow, TP green, SL red, support bands light green, resistance bands light red, invalidation dashed grey. | PENDING / OPEN onward |
| `trade.toml` | Trade. | PENDING / OPEN onward |
| `outcome_candles.csv` | Candles for settlement (`time,open,high,low,close`, UTC). | PENDING / OPEN onward |
| `review.md` | outcome, fill, exit, window, and the reason line. | terminal only |
| `recap.md` | Written by the agent on every terminal folder. | terminal only |

Every folder starts from `trades/_template/`; `chart.svg` has numbered variants for extra
images supplied: `chart2.svg`, `graphpoints2.csv`, `chart_prediction2.svg`. Do not add any
other file. `chart_source.png` is the one optional extra: not in the template, copied
unchanged from the user's attachment, and optional in the contract below - it is neither
required nor an error.

The folder also records, inside the existing stage files: the **data source and timeframe**
the chart shows (in `research_log.txt`, with the class and link of anything fetched) and the
**model / prompt identity** of the run that produced the reading (in `decision_tree.dot`). `research_log.txt` is append-only: never rewrite an earlier line, add a new one
with a timestamp. `research-logs/` run folders from research tools are git-ignored and must
not be relied on.

## Per-stage file contract

- `IDEA`: the four files `trades/_template/` holds - `chart.svg`, `graphpoints.csv`,
  `research_log.txt`, `decision_tree.dot` (`chart_source.png` is allowed, never required).
- `PENDING` / `OPEN`: those four plus `chart_prediction.svg`, `trade.toml`,
  `outcome_candles.csv` (7 files).
- terminal `WIN` / `LOSS` / `EXPIRED` (including legacy `EXPIRED±%`): the seven above plus
  `review.md`, `recap.md` (9 files).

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
  `WIN` and `LOSS`; `EXPIRED` is bare;
- a colliding rename gets `-2`, `-3`, ... .

## Statuses and state machine

| Status | Meaning |
| --- | --- |
| `IDEA` | exists only while a run is in progress |
| `PENDING` | order placed, not filled (`LIMIT`, `STOP`, `STOP_MARKET`) |
| `WIN+X.XX%` | TP hit |
| `LOSS-X.XX%` | SL hit |
| `EXPIRED` | the resting order was pulled , reason in `review.md`; carries no % |
| `EXPIRED+X.XX%` / `EXPIRED-X.XX%` | a counted result, like `WIN` / `LOSS` |

```
IDEA    -> PENDING ->  WIN+x% | LOSS-x%
PENDING -> EXPIRED         (agent-closed at stage 0: a pulled order)
PENDING -> EXPIRED+x% | EXPIRED-x%   (agent-closed at stage 0: closed at market)
```

## trade.toml

Its fields are exactly `symbol`, `side`, an
`[entry]` table with `type`, `interval` and `chart_interval` (plus `price` for a resting order, `ref_price` for `MARKET`), an
`[exit]` table with `tp` and `sl`, and a `[schedule]` table with `place_at`:

```
symbol     "BTCUSDT"
side       LONG | SHORT
[entry]    type = MARKET | LIMIT | STOP | STOP_MARKET ; interval = candle interval used for settlement (e.g. 1m, 5m, 15m, 1h, 4h, 1d) ; chart_interval = candle interval of the chart the user showed ; price required for LIMIT / STOP / STOP_MARKET and absent for MARKET; ref_price required for MARKET, absent otherwise
[exit]     tp, sl - both required, one-click TP/SL bracket on the user's venue
[schedule] place_at = 2026-10-19T09:00:00Z - the moment the ticket was given, the only schedule field
```

`interval` and `chart_interval` are two different things: `interval` is the candle size the
settlement engine walks when grading the trade, `chart_interval` is the timeframe of the
chart the user showed and read.
`entry.fill_price` is the
simulated execution price the settlement engine records in `trade.toml` after a `WIN` /
`LOSS` settlement (the actual fill, which for a `MARKET` can differ from `entry.ref_price` if possible check the real position).
The ticket format has no size field: one ticket is one full position, never a half or fractional size.
