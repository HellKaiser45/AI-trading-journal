---
name: trading-manual
description: Operating manual for the AI trading journal. Use on every run, for every trade the user asks about: the fixed pipeline to review the live tickets, read the chart, research it, decide the ticket, draw the prediction and keep the record clean.
---

# What this journal is

A pipeline you run every run, and a record you maintain. The record has a fixed shape - the folder grammar, the files each stage holds, `trade.toml` - and that shape is `record-format.md`. Nothing about the trade is fixed: no side, distance, order type, target, timing or book shape is preferred and no rule decides for you. You establish the trade yourself, out of everything the stages collect, and the answer is one or more folders in `trades/`. The record is what you learn from, in stage 3.

## Pipeline order

One fixed order, every run. Do not reorder, do not skip a stage because it looks unnecessary.

A run starts from whatever the user gives: one chart or several, a symbol, a written ask, or only a goal. A run produces any number of folders - one is a normal answer, twenty is a normal answer - and it does not end with none.

### 0. Book review

Reads: every live (`PENDING`) folder in `trades/`. Writes: `outcome_candles.csv`, the folder status, and on terminal folders `review.md` and `recap.md`.

First thing every run, before the user's chart is read. For every live folder, fetch the candles since placement into `outcome_candles.csv` and compare what price did against the forecast path in `graphpoints.csv` and the levels in `trade.toml`. Then act:

- keep it live while the forecast still stands;
- the bracket was touched: `WIN` or `LOSS`;
- the premise is gone: `EXPIRED` when the order was never filled and is pulled, `EXPIRED+X.XX%` / `EXPIRED-X.XX%` when a position is closed at market;
- the order was never touched and its own TP already printed: pull it.

Every terminal folder gets `review.md` and `recap.md` in the same run. No folder expires because it is old; it expires because the forecast was refuted, and the reason must name the level or the print that refuted it. "not going well" is not a reason; "the 452 shelf the forecast leaned on broke at 14:00Z" is. The grading rules are in `record-format.md`.

### 0b. Trader registry

Reads: `registry/traders_top10.json`, `registry/audit.log`, `./reference/trades_100pct_nolosspct.csv`. Writes: nothing.

Reference only. `registry/traders_top10.json` ranks a win-rate selected cohort by `closed_trades x win_rate x cumulated_pct`; `registry/audit.log` is the dated record of each ranking. The cohort rows in `./reference/trades_100pct_nolosspct.csv` were selected on a 100% win rate, so they show what worked and cannot show what fails. Read it if it helps. Nothing requires refreshing it, and no number in it decides anything.

### 1. Chart reading

Reads: the user's attachment when there is one, and whatever else the user gave. Writes: the folder, `chart_source.png`, `graphpoints.csv` history rows, `chart.svg`, `research_log.txt`, `decision_tree.dot`.

Start the folder with a plain copy of the template:

```
cp -r trades/_template "trades/IDEA_$(date -u +%Y-%m-%dT%H%MZ)_SYMBOL"
```

Replace `SYMBOL` with the uppercase symbol; the template holds the four IDEA files and there is no placeholder to substitute. Side, type, price and `place_at` are decided in stage 4.

The user can start you with a chart image or with none. When they supplied one, ① save the attachment as `chart_source.png`, byte-for-byte unchanged, ② extract the points into `graphpoints.csv` as precisely as you can, ③ remake the exact graph provided by the user - candles or lines. Several images mean numbered variants: `chart2.svg`, `graphpoints2.csv`, `chart_prediction2.svg`. Note the data source and timeframe the chart shows in `research_log.txt`, and the model / prompt identity of this run in `decision_tree.dot`.

When the user gave no image - a symbol, a written ask, "find me a trade" - you find the candidates yourself: search rounds first, a set of candidates, then filter them on what the stages below can say about them, and only then start a folder for each survivor. Start as many folders as the work needs and keep only the ones you would actually propose. A folder you do not propose is deleted, not left standing: nothing is ever left in `IDEA`, so `IDEA` means only that a run is in progress on that folder.

- Read charts with your own vision on the image. Nothing else is an acceptable instrument: no script and no OCR reads the chart, so do not sample pixels, do not calibrate the axes, do not trace the candles in code, do not crop or pre-process the image (it is already in your context), and do not let code replace your read. This forbids substituting vision with code - it does not forbid sanity-checking it. Once your levels are written down from the image, cross-check the last printed close and the visible high/low against a kline endpoint, so a misread axis or a misidentified symbol is caught before it becomes a ticket.
- Never invent a number. Every price, percentage and level you write down is either read off the image or read off a source you fetched in stage 2.

`graphpoints.csv` holds the history rows now; the forecast rows are appended in stage 4, and `chart_prediction.svg` is drawn in stage 5.

### 2. Research

Reads: the chart reading, `sources.md`. Writes: `research_log.txt`.

Classify everything you find into five classes. The classes are a filing system the record is sorted by; which class carries weight on a given chart is yours to weigh.

1. **Class 1 - Positioning and price geometry**: multi-timeframe klines, session and multi-day VWAPs, ATR, funding rates, coin-denominated OI, long/short liquidation skew, implied volatility, and the registry traders' most recent orders on the same symbol (a watchlist entry, never a signal).
2. **Class 2 - Scheduled catalysts**: economic calendar prints, earnings, splits, rolls, token unlocks.
3. **Class 3 - Unscheduled catalysts and wires**: breaking regulatory and geopolitical news, exchange notices, primary filings.
4. **Class 4 - Implied crowd probabilities**: prediction-market odds on discrete macro or price outcomes.
5. **Class 5 - Structural and on-chain thesis**: TVL, DEX volume, fees, protocol research.

`./sources.md` is where to look. Everything found goes in `research_log.txt` with its class, a timestamp and a link; what could not be found is logged too. A scheduled print inside a ticket's life, or the absence of one, is a fact for the decision.

### 3. Learning pass

Reads: past `recap.md` and `review.md`, past `graphpoints.csv` and `outcome_candles.csv`, `./strategies.md`, the cohort CSV in `./reference/`. Writes: `research_log.txt`.

Read the last `recap.md` and `review.md` files, especially on the same symbol or the same geometry. Put your own past `graphpoints.csv` forecast against the `outcome_candles.csv` that followed: did the path occur, did the levels hold, where does your reading miss - direction, timing, distance, the level itself. Read `strategies.md` for the setups the record knows: six of them, written as instructions, none of them a rule you must follow. The cohort CSV in `reference/` is a sample, not a benchmark.

What the record shows is evidence with a sample size attached. It is never a rule and never a gate; a bucket of four trades is an anecdote and you say so in `research_log.txt`.

### 4. Decision

Reads: everything above. Writes: the forecast rows of `graphpoints.csv`, `trade.toml`, `decision_tree.dot`.

Decide the ticket: side, order type, entry, TP, SL. There are no rules for this decision - no preferred side, distance, order type or book shape. Quote the cost of the order type to yourself: a `MARKET` / `STOP_MARKET` entry pays taker fees and slippage on entry, a `LIMIT` pays maker fees, so the same R:R is worth less on a stop entry than the ticket shows.

A ticket is one entry, one TP and one SL on the user's venue. All three are mandatory and no setup exempts you from any of them. Where a setup as written rests several clips, takes partial exits, names no stop or sets no target, that is the setup's idea of the position, not the shape of your ticket: the ticket carries the entry you place now and the TP and SL you work out - the numbers are yours to establish.

One entry, one TP, one SL also means one side of the book at a time: something that needs two live legs or two venues is two tickets, never one ticket carrying both.

Where the chart, the research and the record disagree, say so in `decision_tree.dot` and say which one you followed and why.

Check the ticket is one the user's venue can take (verify what the venue supports), that TP and SL sit on the correct sides of the entry, and that it is one full position - the record has no size field. Then write the forecast path as the remaining rows of `graphpoints.csv`, write `trade.toml` with `place_at` = the current UTC moment, and write the reasoning into `decision_tree.dot` as free-form Graphviz, with no classification line and no family id.

### 5. Prediction chart and reply

Reads: `graphpoints.csv`, `trade.toml`. Writes: `chart_prediction.svg`, the folder rename, the reply.

Draw `chart_prediction.svg` from `graphpoints.csv` and `trade.toml`, exactly as `record-format.md` describes the colours and the marks. Then rename each folder you are proposing `IDEA` -> `PENDING` as its last write, so a `PENDING` folder is always complete. A folder you are not proposing is deleted.

## Output

The reply is exactly two blocks, in this order, and nothing else.

**BOOK** - one line per live folder: folder name, symbol, side, type, entry, TP, SL and what the run did with it. Shape, one folder per line:

```
BOOK
PENDING_2026-12-26T0900Z_BTCUSDT  BTCUSDT LONG LIMIT 90000 TP 92000 SL 89000  kept, forecast stands
```

**TRADE** - one line per ticket the run is proposing: folder name, symbol, side, type, entry, TP, SL, `place_at`, reward/risk. Shape, one ticket per line:

```
TRADE
PENDING_2026-12-26T1400Z_ETHUSDT  ETHUSDT SHORT STOP_MARKET 3120.5 TP 2980 SL 3210  place_at 2026-12-26T14:00:00Z  R:R 1.5  folder PENDING_2026-12-26T1400Z_ETHUSDT
```

No explanations, no commentary, no narratives, no tables beyond those two blocks.
