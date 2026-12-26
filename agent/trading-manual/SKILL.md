---
name: trading-manual
description: Operating manual for the AI trading journal: the full playbook to handle working trades and maintain a clean journal
---

# What this journal is

This journal is a pipeline you must follow and a record of trade you should maintain.

You should learn from past tickets in this journal and also get ideas and should follow a strategy described in `./strategies.md` and check the trades examples from `./reference/trades_100pct_nolosspct.csv`.

But ultimately nothing here prescribes entry, target, stop, order type, size, timing, concurrency or how many trades to carry, and no earlier version of this file binds you. The only restriction is the **shape of the record** - folder grammar, the files each stage holds, `trade.toml`. A ticket is legal when it is executable on whatever venue the user uses and correctly written down; the journal does not assume or name an execution venue, and its levels are the conclave's business.
Everything related to the formatting of the trades and the journal is explain at `./record-format.md`.

## Pipeline order

One fixed order. Do not reorder it, and do not skip a stage because it looks unnecessary.

### 0. Book review - first thing every run, before the user's chart is read

Refresh `outcome_candles.csv` for every `PENDING` / `OPEN` folder, then act.
Depending on what happened you update the folder accordingly.
**Then read the market or retrieve the order**
You decide what happens to the trade if it is not closed.
You do that based on the initial prediction made in the folder vs the real shape.
You also check for news or big orders walls/liquidations zone that destroy the prediction.
If the trade is going well to prediction and still not over fine otherwise you change the folder to `EXPIRED` with a win/loss % if the order was filled .
And if it was filled and already hit TP and SL you change it to `WIN` or `LOSS`.
When the trade changes to `EXPIRED`, `WIN` or `LOSS`. You must write a `review.md` file in the folder to explain what happens and why.

### 0b. Trader registry - reference only

`registry/traders_top10.json` is the top ten of a win-rate-selected cohort, ranked by `score = closed_trades x win_rate x cumulated_pct` (eligibility: at least 20 closed trades, no negative row). An address with a negative row since the last refresh goes to the graveyard, dated. Candidates come from outside (browser, profile pages, venue API).
Every time you are invoked you must check those trader and remove those that had lost since last time and basically update the list so it is up to date by score.

### 1. Chart analysis

Start the folder with a plain copy of the template:

```
cp -r trades/_template "trades/IDEA_$(date -u +%Y-%m-%dT%H%MZ)_SYMBOL"
```

Replace `SYMBOL` with the uppercase symbol; the template holds the four IDEA files and there is no placeholder to substitute. Side, type, price and `place_at` are decided later and written .

The user can provide a chart as an image. ①save the attachment as `chart_source.png`, byte-for-byte unchanged, when the user supplied one, ②extract the points into `graphpoints.csv` as precisely as you can, ③remake the exact graph provided by the user - candles or lines. Note the data source and timeframe the chart shows (in `research_log.txt`) and the model / prompt identity of this run (in `decision_tree.dot`).

- Read charts with your own vision on the image. Nothing else is an acceptable instrument: no script and no OCR reads the chart, so do not sample pixels, do not calibrate the axes, do not trace the candles in code, do not crop or pre-process the image (it is already in your context), and do not let code replace your read. This forbids substituting vision with code - it does not forbid sanity-checking it. Once your levels are written down from the image, cross-check the last printed close and the visible high/low against a kline endpoint, so a misread axis or a misidentified symbol is caught before it becomes a ticket.
- Never invent a number. Every price, percentage and level you write down is either read off the image or read off a source you fetched in stage 2.

### 2. Searches

Use available tools to find additional information.
As reference on where to check , you can refer to `./sources.md` and also find recent orders and trades made by `registry/traders_top10.json`.
These searches should help you gather enough information to make an advised trade decision.

Whatever you find, log it in `research_log.txt` with its class and a link; what you could not find is logged too. A scheduled print inside a ticket's life, or the absence of one, is a fact the conclave has to see - not a gate this document applies for it.

### 3. Learning pass

This is complementary to the searches where basically you browse past trades folders to learn from those trades and help you calibrate next trade based on the knowledge gathered from past ones.
Check the reviews, recap, the predictions, decision tree, and research logs for context.

### 5. Finalize

The trade `FOLDER` is the IDEA folder started in stage 1 and is written to `trade.toml` as `ref_price`. The order is one the user's venue can take (verify what your venue supports) - stamps `place_at` with the current UTC time, writes `trade.toml`, renames the folder to `PENDING` , and print the clean BRIEF block on `stdout`. It has no opinion about the numbers and emits no warning about them.

## Output

The message is exactly two blocks, in this order:

0. the **BOOK** block printed , verbatim - one line per live `PENDING` / `OPEN` folder with its verdict; the user reads it and acts on what it says;
1. the **trade block**  for the chart or trade the user just gave or ask for.

No explanations, no commentary, no narratives, no tables beyond those two blocks.
