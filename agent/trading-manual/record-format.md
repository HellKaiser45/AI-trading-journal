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
| `decision_tree.dot` | Free-form reasoning record (Graphviz); no script reads it. First line is the stage-3b classification `family: S1a`…`S8` or `none` (see `strategies.md`). | IDEA onward |
| `chart_prediction.svg` | The chart completed with the forecast: history blue, prediction orange/magenta from a "now" line, entry yellow, TP green, SL red, support bands light green, resistance bands light red, invalidation dashed grey. | PENDING / OPEN onward |
| `trade.toml` | Written by `finalize.py`. | PENDING / OPEN onward |
| `outcome_candles.csv` | Candles for settlement (`time,open,high,low,close`, UTC). | PENDING / OPEN onward |
| `review.md` | Written by `resolve_expired.py` or `set_status.py --note`: outcome, fill, exit, window, and the reason line. | terminal only |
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

`python3 scripts/casebook.py --check` verifies the contract and sorts each folder:

- `IDEA`: the four files `trades/_template/` holds - `chart.svg`, `graphpoints.csv`,
  `research_log.txt`, `decision_tree.dot` (`chart_source.png` is allowed, never required).
- `PENDING` / `OPEN`: those four plus `chart_prediction.svg`, `trade.toml`,
  `outcome_candles.csv` (7 files).
- terminal `WIN` / `LOSS` / `EXPIRED` (including legacy `EXPIRED±%`): the seven above plus
  `review.md`, `recap.md` (9 files).

The check distinguishes four outcomes:

- `IDEA <folder>: still IDEA` - a leftover IDEA folder; exit 1.
- `BROKEN <folder>: <reason>` - unparseable `trade.toml` or a folder name that breaks the
  grammar; exit 1.
- `MISSING <folder>: <files>` - a non-legacy folder short of its stage's files; exit 1.
- `LEGACY <folder>: <files>` - a frozen pre-cutover folder short of files; reported, does
  not fail.

A folder is `LEGACY` when its `trade.toml` carries any pre-cutover key. Legacy folders are
frozen valuable history and must not be topped up; their missing files are expected.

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

Renaming happens only through `set_status.py`, which keeps the folder name and `trade.toml`
in agreement. `finalize.py` calls it for you.

## Statuses and state machine

| Status | Meaning |
| --- | --- |
| `IDEA` | exists only while a run is in progress |
| `PENDING` | order placed, not filled (`LIMIT`, `STOP`, `STOP_MARKET`) |
| `OPEN` | position live (`MARKET` goes straight here) |
| `WIN+X.XX%` | TP hit |
| `LOSS-X.XX%` | SL hit |
| `EXPIRED` | the resting order was pulled (stage 0 `CLOSE` or `exit_now.py`), reason in `review.md`; carries no % |
| `EXPIRED+X.XX%` / `EXPIRED-X.XX%` | an OPEN position closed at market by stage 0 judgement (`exit_now.py`); a counted result, like `WIN` / `LOSS` |

```
IDEA    -> PENDING -> OPEN -> WIN+x% | LOSS-x%
IDEA    -> OPEN            (MARKET fills at placement)
PENDING -> EXPIRED         (agent-closed at stage 0: a pulled order)
PENDING -> OPEN -> EXPIRED+x% | EXPIRED-x%   (agent-closed at stage 0: closed at market)
```

`set_status.py` is the only thing that renames a folder; `IDEA` to `PENDING` needs a
`LIMIT`, `STOP` or `STOP_MARKET` ticket, `IDEA` to `OPEN` needs `MARKET`. Terminal folders
(`WIN*`, `LOSS*`, `EXPIRED`) are frozen: only `review.md` and `recap.md` may be added.

## trade.toml

Written only by `finalize.py`, never by hand. Its fields are exactly `symbol`, `side`, an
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
chart the user showed and read. Both are required at `finalize.py` time.

One outcome key is written later, never by `finalize.py`: `entry.fill_price` is the
simulated execution price the settlement engine records in `trade.toml` after a `WIN` /
`LOSS` settlement (the actual fill, which for a `MARKET` can differ from `entry.ref_price`).
R multiples in `casebook.py` anchor on `entry.fill_price` first, then `entry.price`, then
`entry.ref_price`; legacy tickets without `fill_price` still parse.

The ticket format has no size field: one ticket is one full position, never a half or fractional size.

`--interval` is required and must be one of the Aster kline intervals the fetcher supports (`1m`, `3m`, `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `6h`, `8h`, `12h`, `1d`, `3d`, `1w`); it is persisted as `entry.interval` and `fetch_candles.py` reads it (legacy folders without `entry.interval` must pass `--interval` explicitly, and settlement falls back to `1h` with an explicit note).
`--chart-interval` is separately required, validated against the same interval grammar, and
persisted as `entry.chart_interval`; it records the timeframe of the chart the user showed.
`--price` is required for `LIMIT`, `STOP` and `STOP_MARKET` and is not passed for `MARKET`;
`--ref-price` is required for `MARKET` - it is the market price the levels are checked
against and it is persisted as `entry.ref_price`, a fallback reference when no simulated fill
(`entry.fill_price`) has been recorded - and is not passed otherwise; `--tp` and `--sl` are both required. Datetimes look like `2026-10-19T09:00:00Z`. Pre-trade
geometry is read from `graphpoints.csv` (`journal.read_pretrade_geometry`), never from
`trade.toml`. Legacy folders may still carry `expire_at`, `cancel_at` or `trail` keys or a
`[checkmate]` table and `EXPIRED±x.xx%` statuses; they parse, are ignored, and still count
in the sums.
