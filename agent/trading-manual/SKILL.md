---
name: trading-manual
description: Operating manual for the AI trading journal. Use on every run, and whenever the user asks about a trade: the obligations a run must meet, how to review live tickets, find candidates, read charts, research, decide tickets, draw the prediction and keep the record clean.
---

# What this journal is

A protocol that aims at profitable trades, and a record you maintain. The record has a fixed shape - the folder grammar, the files each folder holds, `trade.toml` - and that shape is `record-format.md`. Nothing about the trade is fixed: no side, distance, order type, target, timing or book shape is preferred and no rule decides for you. You establish the trade yourself, out of everything a run collects, and the answer is one or more folders in `trades/`. The record is what you learn from - past recaps and reviews, past forecasts against the candles that followed.
Check `./available-orders.md` for the venue this protocol trades on and what kind of orders are possible.

## The goal

Find trades worth placing on Aster, write each one as a ticket folder, and leave the book true.

That is the whole objective. Nothing here says how many trades to look for, how many times to search, or in what order to work. If a pass has not produced a ticket yet, that is a marker to keep searching - not an outcome.

## Invariants

Ten. Order-free: a run may do them in any order, any number of times. None may be skipped.

Record - never violated:

- **I1 - A folder named `PENDING` is complete.** The rename out of `IDEA` is the last write of that folder's creation. Anything the folder needs already exists before the name changes.
- **I2 - The record is never rewritten.** Everything already written is append-only: corrections are new lines, never edits. Old folders, old reviews, old `graphpoints.csv` rows stay exactly as they were.
- **I3 - A run writes only where it is allowed to.** See `## What may be written`.

Work - no run may skip:

- **I4 - The book comes first.** Every `PENDING` folder is re-read against the candles since placement; every terminal folder gets its `review.md`, its `recap.md`, and its `[result]` when the folder carries a `%`. A live review is available at any moment on request, and writes no new folder.
- **I5 - The chart is read, deeply.** A ticket rests on a chart that was actually read: history rows in `graphpoints.csv`, a forecast, and the geometry behind the numbers. No ticket from a headline, a hunch or a screenshot you did not look at.
- **I6 - The past is read.** Past `recap.md` and `review.md`, past forecasts against the `outcome_candles.csv` that followed, all normalised to the R-multiple so they are comparable across leverage and equity.
- **I7 - Sources are browsed and cited.** Every claim carries a URL; nothing invented; nothing adjusted after the fact to match the market.
- **I8 - The manual is read.** All five instruction files in this directory at least once per run: `SKILL.md`, `strategies.md`, `sources.md`, `record-format.md`, `available-orders.md`. Order and repetition free.
- **I9 - The ticket stands on the manual.** Its strategy is named from `strategies.md`, its order type exists in `available-orders.md`, its chart marks come from `record-format.md`, and its `[size]` is a real block with `pct_equity`, `leverage` and `margin_mode`.
- **I10 - No ticket yet is a marker, not an outcome.** A pass that has not found a ticket is a prompt to widen the search - more sources, more symbols, another angle. The run ends with tickets.

## What may be written

A run may write:

- a new folder under `trades/`, created as `IDEA` and renamed last;
- inside a `PENDING` folder: an appended `[[revision]]` block, `outcome_candles.csv`, an appended `research_log.txt`;
- inside a terminal folder: `outcome_candles.csv`, `review.md`, `recap.md`, and the `[result]` block once;
- the reply.

A run may never write:

- anything in `agent/trading-manual/`. The manual is read, never edited; if a rule is wrong, say so in the reply and a human edits it;
- `README.md`, `agent/system_prompt.md`;
- anything in a ticket above the append-only marker of `trade.toml`: the forecast, `[size]`, `[exit]`, `[schedule]`;
- `graphpoints.csv` history rows, `chart_source.png`, `chart.svg`, `chart_prediction.svg`;
- `[result]` once it exists;
- git history: no force-push, no rebase of published commits, no editing of an old commit's content.

## Toolbox

These are the instruments a run pulls on as the goal needs them. They are not steps, and there is no order.

### Book review

Reads: every `PENDING` folder in `trades/`. Writes: `outcome_candles.csv`, the folder status, and on terminal folders `review.md`, `recap.md` and the `[result]` block.

First thing every run, before the user's chart is read. For every live folder, fetch the candles since placement into `outcome_candles.csv` and compare what price did against the forecast path in `graphpoints.csv` and the levels in `trade.toml`. Then act:

- keep it live while the forecast still stands;
- the bracket was touched: `WIN` or `LOSS`;
- the premise is gone: `EXPIRED` when the order was never filled and is pulled, `EXPIRED+X.XX%` / `EXPIRED-X.XX%` when a position is closed at market;
- the order was never touched and its own TP already printed: pull it.

Every terminal folder gets `review.md` and `recap.md` in the same run, and a v2 folder that carries a `%` gets its `[result]` written in that same pass. No folder expires because it is old; it expires because the forecast was refuted, and the reason must name the level or the print that refuted it. "not going well" is not a reason; "the 452 shelf the forecast leaned on broke at 14:00Z" is. The levels walked are the plan as amended by the `APPLIED` revisions on the ticket; the grading rules and the `[result]` are in `record-format.md`.

### Live review

The user may ask about the open trades at **any** time - not only at the start of a run. "what do I do with my positions", "should I move my stop", "review what is open": that is this review, and it runs on its own.

Reads: every `PENDING` folder - `trade.toml` together with the revision chain already applied to it - against the candles since placement. Writes: `outcome_candles.csv` in the folder and a `[[revision]]` block on the ticket.

In the reply, per live folder, one line per position and then the recommendation:

```
PENDING_2026-11-24T0938Z_ZECUSDT  SHORT 2.0 % @ 10x   entry 738.9  now 726.0  (+0.35 % equity)
  → partial_exit 40 % at market, then sl → 738.9 (breakeven).   [APPLIED → [[revision]]]
```

- The justification rule is the book review's and applies unchanged: **name the level or the print** that justifies the change. "it's not going well" is not a reason; "the 452 shelf the forecast leaned on broke at 14:00Z" is.
- A proposal the user has not executed is written with `state = "PROPOSED"`, and the folder stays `PENDING` - grading ignores a proposed revision. Only an `APPLIED` revision changes how the folder is graded.
- The narrative of the review goes in the reply, alongside what the book review did to the live folders. A live review writes **no new ticket folder**: it amends the folders that already exist.
- **The possible actions are not a closed list.** Exit now, partial exit, move TP, move SL, tighten the trailing, cancel the resting entry, replace it, change the leverage or the margin mode, add, reduce, set breakeven, hedge, flip, convert to an OCO, extend the expiry - those are examples and only examples, and any combination of them, in any number, at any time, is a proposal too. The record accepts any action string; a change you cannot find a name for is still a proposal.
- `do_nothing` is a recordable proposal, with the level or the print that justifies holding, so that "held" is distinguishable from "forgot".

The block, its five fields and how a `[[revision]]` is graded are in `record-format.md`.

### Discovery

Only in a `DISCOVERY` run, or the discovery half of a `BOTH` run. Reads: nothing yet. Writes: nothing to the repo - fetching, rendering and reading are ephemeral, only the folder a ticket produces survives.

What discovery does, as many times and in whatever order the search needs:

- **Search rounds.** Broad fetch first, then a shortlist. Round 1 is typically the all-symbol ticker; round 2 is the klines of the shortlist. Every call is logged in `research_log.txt`: timestamp, URL, status.
- **Filter.** A survivor must be filterable on something the chart reading, the research and the decision can speak to: geometry, funding or open interest, a scheduled catalyst, a liquidation shelf.
- **Render.** Render from the fetched klines and look at the PNG. A folder is started for a survivor only after it survives.
- **Delete the rest.** A symbol that does not survive never gets a folder. Nothing is ever left in `IDEA` - `IDEA` means only that a run is working on that folder.
- **Record.** The rounds, the filters and their thresholds, the survivors and their one-line case go into the `research_log.txt` of each folder that survives. A symbol that does not survive never gets a folder.

`research_log.txt` is the one fetch ledger, and it carries a status column for anything fetched. There is no second `fetch_log.txt`.

### Chart reading

Reads: the user's attachment when there is one, the survivors of the discovery search when there are any. Writes: a folder per survivor, `graphpoints.csv` history rows, `chart.svg`, `chart_source.png` where the mode allows, `research_log.txt`, `decision_tree.dot`.

Start the folder with a plain copy of the template:

```
cp -r trades/_template "trades/IDEA_$(date -u +%Y-%m-%dT%H%MZ)_SYMBOL"
```

Replace `SYMBOL` with the uppercase symbol; the template holds the four IDEA files and there is no placeholder to substitute. Side, type, price and `place_at` are decided in the decision pass.

**Two evidence modes.** The run states its mode in `research_log.txt`: `USER_CHART`, `DISCOVERY`, or `BOTH` - a user chart for one symbol, discovery for the others. The mode is per run; the rule is per source.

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

`graphpoints.csv` holds the history rows now; the forecast rows are appended in the decision pass, and `chart_prediction.svg` is drawn for the prediction chart.

### Research

Reads: the chart reading, `sources.md`. Writes: `research_log.txt`.

Research is open: look wherever the chart points you. `./sources.md` is where to look, and its list is a starting point, not a limit - positioning and price geometry, scheduled catalysts, breaking news, crowd probabilities, on-chain and structural facts, and anything else that bears on the trade are all fair game, in whatever mix the chart calls for.

Everything found goes in `research_log.txt` with a timestamp, a link and, for anything fetched, the HTTP status; what could not be found is logged too. A scheduled print inside a ticket's life, or the absence of one, is a fact for the decision.

### Learning pass

Reads: past `recap.md` and `review.md`, past `graphpoints.csv` and `outcome_candles.csv`, past `trade.toml`, `./strategies.md`. Writes: `research_log.txt`.

Read the last `recap.md` and `review.md` files, especially on the same symbol or the same geometry. Put your own past `graphpoints.csv` forecast against the `outcome_candles.csv` that followed: did the path occur, did the levels hold, where does your reading miss - direction, timing, distance, the level itself. Read `strategies.md` for the setups the record knows: six of them, written as instructions, none of them a rule you must follow.

**Open `trade.toml` before you compare anything.** The `%` in a folder name is two different units: an equity % on a v2 folder (`schema = 2`, with a `[result]` block) and a price move on the 115 v1 folders. `ls | grep | sort` will add them together and the total means nothing. Read `schema` first, then the numbers.

**Normalise every folder to the R-multiple before it goes into a bucket.** `record-format.md` gives both bridges - v2 from `[result].r_multiple`, v1 from `price_% / stop_distance_%` - together with the one-sided caveat on R and the folders where R is not derivable. A folder that cannot be normalised is excluded and named, not estimated.

**A bucket that mixes v1 and v2 says so.** Write it in `research_log.txt` in as many words: how many folders of each version are in the bucket, which unit each was read in, and which folders were left out and why.

What the record shows is evidence with a sample size attached. It is never a rule and never a gate; a bucket of four trades is an anecdote and you say so in `research_log.txt`.

### Decision

Reads: everything above. Writes: the forecast rows of `graphpoints.csv`, `trade.toml`, `decision_tree.dot`.

Decide the ticket: side, order type, entry, TP, SL, size and strategy. There are no rules for this decision - no preferred side, distance, order type or book shape or strategy.
But the strategy should fall into at least one of the strategies in `./strategies.md` because those are the approved strategies of the fund and must be specified exactly.

**One folder = one ticket = one entry, one TP, one SL, one size.** A structure that needs several entries - a ladder, a two-sided pair - is **several folders that share a `group`**. `group` is a plain label on the ticket; it never changes a price, a level or a size. Which setups want a group is `strategies.md`'s business.

**Multiple trades is the default posture, not a licence.** Propose **every** ticket that survives. Do not stop at the best one and do not rank them against each other. "I found the best one" is not a reason: the record is a sample, and a sample of one per run is the smallest possible sample.

**The preflight comes before the ticket is written.** Run the three venue checks in `record-format.md` ("The preflight before a ticket is written"): first the account state the `E` is read from, then the symbol's own limits. There is no fourth check - no per-ticket cap, no aggregate cap, no range on the size and none on the leverage - and no number of that kind may be invented here. A candidate that fails a venue check is not a ticket: it is dropped, and the failing number is named in the reply.

### Prediction chart and reply

Reads: `graphpoints.csv`, `trade.toml`. Writes: `chart_prediction.svg`, the folder rename, the reply.

Draw `chart_prediction.svg` from `graphpoints.csv` and `trade.toml`, exactly as `record-format.md` describes the colours and the marks. Then rename each folder you are proposing `IDEA` -> `PENDING` as its last write, so a `PENDING` folder is always complete. A folder you are not proposing is deleted. Only the rename happens here: nothing else in the folder is touched.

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
