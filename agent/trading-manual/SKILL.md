---
name: trading-manual
description: Operating manual for the AI trading journal. Use on every run, and whenever the user asks about a trade: the fixed pipeline to review the live tickets, find the candidates or read the chart, research them, decide the tickets, draw the prediction and keep the record clean.
---

# What this journal is

A pipeline you run every run, and a record you maintain. The record has a fixed shape - the folder grammar, the files each stage holds, `trade.toml` - and that shape is `record-format.md`. Nothing about the trade is fixed: no side, distance, order type, target, timing or book shape is preferred and no rule decides for you. You establish the trade yourself, out of everything the stages collect, and the answer is one or more folders in `trades/`. The record is what you learn from, in stage 3.
Check `./available-orders.md` for the venue this protocol trades on and what kind of orders are possible.

## Pipeline order

One fixed order, every run, and it is not reorderable. Do not skip a stage because it looks unnecessary.

```
0   Book review        terminal folders: outcome_candles, status, review.md, recap.md,
                       [result] when the folder carries a %
0a  Live review        PENDING folders: re-read against the forecast, propose or park [[revision]]s
0b  Trader registry    reference only
1a  Discovery          DISCOVERY | USER_CHART | BOTH  ->  docs/runs/<ts>/discovery.md + data/
1b  Chart reading      folder per survivor, graphpoints.csv, chart.svg
2   Research           5 classes  ->  research_log.txt
3   Learning pass      normalised to the R-multiple, trade.toml read before any name
4   Decision           ticket + [size] + the preflight + the run manifest
5   Prediction chart   chart_prediction.svg, then rename IDEA -> PENDING (the last write)
```

A run starts from whatever the user gives: one chart or several, a symbol, a written ask, or only a goal. Its evidence mode is settled in stage 1a: `USER_CHART`, `DISCOVERY` or `BOTH`. A run produces any number of folders, and it may produce none - every ticket that survives is proposed, and a run that proposes nothing is a recordable outcome, with the manifest saying why.

### 0. Book review

Reads: every `PENDING` folder in `trades/`. Writes: `outcome_candles.csv`, the folder status, and on terminal folders `review.md`, `recap.md` and the `[result]` block.

First thing every run, before the user's chart is read. For every live folder, fetch the candles since placement into `outcome_candles.csv` and compare what price did against the forecast path in `graphpoints.csv` and the levels in `trade.toml`. Then act:

- keep it live while the forecast still stands;
- the bracket was touched: `WIN` or `LOSS`;
- the premise is gone: `EXPIRED` when the order was never filled and is pulled, `EXPIRED+X.XX%` / `EXPIRED-X.XX%` when a position is closed at market;
- the order was never touched and its own TP already printed: pull it.

Every terminal folder gets `review.md` and `recap.md` in the same run, and a v2 folder that carries a `%` gets its `[result]` written in that same pass. No folder expires because it is old; it expires because the forecast was refuted, and the reason must name the level or the print that refuted it. "not going well" is not a reason; "the 452 shelf the forecast leaned on broke at 14:00Z" is. The levels walked are the plan as amended by the `APPLIED` revisions on the ticket; the grading rules and the `[result]` are in `record-format.md`.

### 0a. Live review

The user may ask about the open trades at **any** time - not only at the start of a run. "what do I do with my positions", "should I move my stop", "review what is open": that is this stage, and it runs on its own.

Reads: every `PENDING` folder - `trade.toml` together with the revision chain already applied to it - against the candles since placement. Writes: `outcome_candles.csv` in the folder, a `[[revision]]` block on the ticket, and the narrative in `docs/runs/<ts>/book_review.md`.

In the reply, per live folder, one line per position and then the recommendation:

```
PENDING_2026-11-24T0938Z_ZECUSDT  SHORT 2.0 % @ 10x   entry 738.9  now 726.0  (+0.35 % equity)
  → partial_exit 40 % at market, then sl → 738.9 (breakeven).   [APPLIED → [[revision]]]
```

- The justification rule is stage 0's and applies unchanged: **name the level or the print** that justifies the change. "it's not going well" is not a reason; "the 452 shelf the forecast leaned on broke at 14:00Z" is.
- A proposal the user has not executed is written with `state = "PROPOSED"`, and the folder stays `PENDING` - grading ignores a proposed revision. Only an `APPLIED` revision changes how the folder is graded.
- The review itself is narrative in `docs/runs/<ts>/book_review.md`, alongside what stage 0 did to the book. A live review writes **no new ticket folder** and **no manifest**: it amends the folders that already exist.
- **The possible actions are not a closed list.** Exit now, partial exit, move TP, move SL, tighten the trailing, cancel the resting entry, replace it, change the leverage or the margin mode, add, reduce, set breakeven, hedge, flip, convert to an OCO, extend the expiry - those are examples and only examples, and any combination of them, in any number, at any time, is a proposal too. The record accepts any action string; a change you cannot find a name for is still a proposal.
- `do_nothing` is a recordable proposal, with the level or the print that justifies holding, so that "held" is distinguishable from "forgot".

The block, its five fields and how a `[[revision]]` is graded are in `record-format.md`.

### 0b. Trader registry

Reads: `registry/traders_top10.json`, `registry/audit.log`, `./reference/trades_100pct_nolosspct.csv`. Writes: nothing.

Reference only. `registry/traders_top10.json` ranks a win-rate selected cohort by `closed_trades x win_rate x cumulated_pct`; `registry/audit.log` is the dated record of each ranking. The cohort rows in `./reference/trades_100pct_nolosspct.csv` were selected on a 100% win rate, so they show what worked and cannot show what fails. Read it if it helps. Nothing requires refreshing it, and no number in it decides anything.

### 1a. Discovery

Only in a `DISCOVERY` run, or the discovery half of a `BOTH` run. Reads: nothing yet. Writes: `docs/runs/<ts>/discovery.md`, the raw JSON into `docs/runs/<ts>/data/`, and the rendered PNGs into `docs/runs/<ts>/render/`.

A run's record lives in `docs/runs/<YYYY-MM-DDTHHMMZ>/`:

```
manifest.toml      the run: equity, tickets, candidates, groups   (written in stage 4)
discovery.md       rounds, filters, survivors - narrative only
book_review.md     what stage 0 and stage 0a did to the live folders
data/              the raw JSON as fetched: tickers, klines, funding, OI
render/            the PNGs that were looked at, and the script that made them
```

Five steps, in this order:

1. **Search rounds.** Broad fetch first, then a shortlist. Round 1 is typically the all-symbol ticker; round 2 is the klines of the shortlist. Every call is logged in `research_log.txt`: timestamp, URL, status.
2. **Filter.** A survivor must be filterable on something the later stages can speak to: geometry, funding or open interest, a scheduled catalyst, a liquidation shelf.
3. **Render.** Render from the fetched klines and look at the PNG. A folder is started for a survivor only after it survives.
4. **Delete the rest.** A symbol that does not survive never gets a folder. Nothing is ever left in `IDEA` - `IDEA` means only that a run is working on that folder.
5. **Record.** `discovery.md` is the narrative: the rounds, the filters and their thresholds, the survivors and their one-line case. The rejections, with the number that killed each one, live in the manifest's `[[candidate]]` - never in both files.

`research_log.txt` is the one fetch ledger, and it carries a status column for anything fetched. There is no second `fetch_log.txt`.

### 1b. Chart reading

Reads: the user's attachment when there is one, the survivors of 1a when there are any. Writes: a folder per survivor, `graphpoints.csv` history rows, `chart.svg`, `chart_source.png` where the mode allows, `research_log.txt`, `decision_tree.dot`.

Start the folder with a plain copy of the template:

```
cp -r trades/_template "trades/IDEA_$(date -u +%Y-%m-%dT%H%MZ)_SYMBOL"
```

Replace `SYMBOL` with the uppercase symbol; the template holds the four IDEA files and there is no placeholder to substitute. Side, type, price and `place_at` are decided in stage 4.

**Two evidence modes.** The run states its mode in the manifest: `USER_CHART`, `DISCOVERY`, or `BOTH` - a user chart for one symbol, discovery for the others. The mode is per run; the rule is per source.

**`USER_CHART` - the user supplied the image.** The image is the ground truth, read with your own vision and nothing else.
- No pixel sampling, no axis calibration, no tracing candles in code, no cropping, no pre-processing: the image is already in your context, and code does not replace your read.
- **But** cross-check the last printed close and the visible high/low against a kline endpoint before the number becomes a ticket, so a misread axis or a misidentified symbol is caught.
- `chart_source.png` is the user's attachment, byte-for-byte unchanged.

**`DISCOVERY` - no image; the agent finds, fetches and renders.** The numbers come from the fetched data; the rendered PNG is how you *see* the geometry.
- A number you did not fetch is never written: the fetched data is authoritative.
- The PNG is the record's image, not the source of the numbers, and you say so. It is rendered from the fetched klines and the run looks at it.
- `chart_source.png` is **the exact PNG the run looked at**, and `research_log.txt` carries the endpoint, the symbol, the interval, the bar count, the fetch timestamp and the HTTP status.
- The vision-only prohibition still binds on *reading geometry from an image*: do not calibrate axes or trace pixels to recover numbers you could have fetched. It never forbade using data you did fetch.

Under either mode: several images mean numbered variants, `chart2.svg`, `graphpoints2.csv`, `chart_prediction2.svg`. Note the data source and timeframe the chart shows in `research_log.txt`, and the model / prompt identity of this run in `decision_tree.dot`. Never invent a number - every price, percentage and level you write down is read off the image in `USER_CHART`, or fetched and logged in `DISCOVERY`.

`graphpoints.csv` holds the history rows now; the forecast rows are appended in stage 4, and `chart_prediction.svg` is drawn in stage 5.

### 2. Research

Reads: the chart reading, `sources.md`. Writes: `research_log.txt`.

Classify everything you find into five classes. The classes are a filing system the record is sorted by; which class carries weight on a given chart is yours to weigh.

1. **Class 1 - Positioning and price geometry**: multi-timeframe klines, session and multi-day VWAPs, ATR, funding rates, coin-denominated OI, long/short liquidation skew, implied volatility, and the registry traders' most recent orders on the same symbol (a watchlist entry, never a signal).
2. **Class 2 - Scheduled catalysts**: economic calendar prints, earnings, splits, rolls, token unlocks.
3. **Class 3 - Unscheduled catalysts and wires**: breaking regulatory and geopolitical news, exchange notices, primary filings.
4. **Class 4 - Implied crowd probabilities**: prediction-market odds on discrete macro or price outcomes.
5. **Class 5 - Structural and on-chain thesis**: TVL, DEX volume, fees, protocol research.

`./sources.md` is where to look. Everything found goes in `research_log.txt` with its class, a timestamp, a link and, for anything fetched, the HTTP status; what could not be found is logged too. A scheduled print inside a ticket's life, or the absence of one, is a fact for the decision.

### 3. Learning pass

Reads: past `recap.md` and `review.md`, past `graphpoints.csv` and `outcome_candles.csv`, past `trade.toml`, `./strategies.md`, the cohort CSV in `./reference/`. Writes: `research_log.txt`.

Read the last `recap.md` and `review.md` files, especially on the same symbol or the same geometry. Put your own past `graphpoints.csv` forecast against the `outcome_candles.csv` that followed: did the path occur, did the levels hold, where does your reading miss - direction, timing, distance, the level itself. Read `strategies.md` for the setups the record knows: six of them, written as instructions, none of them a rule you must follow. The cohort CSV in `reference/` is a sample, not a benchmark.

**Open `trade.toml` before you compare anything.** The `%` in a folder name is two different units: an equity % on a v2 folder (`schema = 2`, with a `[result]` block) and a price move on the 115 v1 folders. `ls | grep | sort` will add them together and the total means nothing. Read `schema` first, then the numbers.

**Normalise every folder to the R-multiple before it goes into a bucket.** `record-format.md` gives both bridges - v2 from `[result].r_multiple`, v1 from `price_% / stop_distance_%` - together with the one-sided caveat on R and the folders where R is not derivable. A folder that cannot be normalised is excluded and named, not estimated.

**A bucket that mixes v1 and v2 says so.** Write it in `research_log.txt` in as many words: how many folders of each version are in the bucket, which unit each was read in, and which folders were left out and why.

What the record shows is evidence with a sample size attached. It is never a rule and never a gate; a bucket of four trades is an anecdote and you say so in `research_log.txt`.

### 4. Decision

Reads: everything above. Writes: the forecast rows of `graphpoints.csv`, `trade.toml`, `decision_tree.dot`, and the run manifest `docs/runs/<ts>/manifest.toml`.

Decide the ticket: side, order type, entry, TP, SL, size and strategy. There are no rules for this decision - no preferred side, distance, order type or book shape or strategy.
But the strategy should fall into at least one of the strategies in `./strategies.md` because those are the approved strategies of the fund and must be specified exactly.

**One folder = one ticket = one entry, one TP, one SL, one size.** A structure that needs several entries - a ladder, a two-sided pair - is **several folders that share a `group`**. `group` is a plain label on the ticket, repeated in the manifest; it never changes a price, a level or a size. Which setups want a group is `strategies.md`'s business.

**Multiple trades is the default posture, not a licence.** Propose **every** ticket that survives. Do not stop at the best one and do not rank them against each other. A run that proposes exactly one states in the manifest why the others died - the `[[candidate]]` list is where that answer already lives. "I found the best one" is not a reason: the record is a sample, and a sample of one per run is the smallest possible sample.

**The preflight comes before the ticket is written.** Run the three venue checks in `record-format.md` ("The preflight before a ticket is written"): first the account state the `E` is read from, then the symbol's own limits. There is no fourth check - no per-ticket cap, no aggregate cap, no range on the size and none on the leverage - and no number of that kind may be invented here. A candidate that fails a venue check is not a ticket: it becomes a `[[candidate]]` in the manifest with the failing number.

**Stage 4 writes the manifest, and only stage 4 writes it.** `docs/runs/<YYYY-MM-DDTHHMMZ>/manifest.toml`: `schema`, `run`, `mode`, `equity_usdt`, `live_before`, `unledgered`, `account_unknown`, `proposed`; one `[[ticket]]` per folder the run proposes; one `[[candidate]]` per **shortlisted** symbol dropped, with the number that killed it; and `[exposure]` totals, which are arithmetic - they **state** exposure, they enforce nothing. `[[candidate]]` is bounded to the shortlist, the symbols data was actually fetched for: never the ticker sweep of round 1. A run that proposes nothing is a recordable outcome - a manifest with no `[[ticket]]` and the shortlist's reasons. The manifest is never rewritten afterwards; stage 5 only renames the folder.

### 5. Prediction chart and reply

Reads: `graphpoints.csv`, `trade.toml`. Writes: `chart_prediction.svg`, the folder rename, the reply.

Draw `chart_prediction.svg` from `graphpoints.csv` and `trade.toml`, exactly as `record-format.md` describes the colours and the marks. Then rename each folder you are proposing `IDEA` -> `PENDING` as its last write, so a `PENDING` folder is always complete. A folder you are not proposing is deleted. Stage 5 only renames: it does not touch the manifest.

The reply is one block per ticket as `Output` below, and the path of every folder this run proposes.

## Output

For each ticket, the numbers the user types into the venue form, in the order of that form:

```
ZECUSDT SHORT   STOP_MARKET   trigger source: Mark
  size        : 2.0 % of equity  @ 10x  (CROSS)
  margin      : 200.00 USDT
  notional    : 2 000.00 USDT
  quantity    : 2.708 ZECUSDT        <- UI size field; confirm the unit selector says coin
  trigger / tp / sl : 738.50 / 705.00 / 772.00
  loss at stop: 0.90 % of equity
```

(E = 10 000 USDT: margin 10 000 × 2 % = 200, notional 200 × 10 = 2 000, quantity 2 000 / 738.5 = 2.708.)

The unit line is not decoration: the size selector is sticky between USDT and coin, and the same number typed in the wrong unit buys a different position by the price.
