# AI trading journal

A trading journal where an AI reads your chart screenshot, predicts where the price might go, and writes down the ticket the conclave chose, so you can see later whether it was right.

The tickets are intended to be placed manually by the user on whatever venue they use. The journal itself never sends an order or connects to an account: it records each ticket in a folder and grades it on paper against real market candles. Nothing here is financial advice, and the recorded percentages are a paper record, not a proven track record.

![How it works](docs/assets/hero-flow.svg)

You take a screenshot, the AI reads it and makes a call, the trade is written into a folder, and later the real market prices decide whether it worked.

## What it is

This is a journal, not a trading bot. You give an AI a picture of a chart, and it reads the prices and levels with its own eyes and sketches where it thinks the price will go. The conclave always produces a LONG ticket and a SHORT ticket, JEV picks one, and the run ends with a trade recorded in a folder with everything it thought along the way. When the real price reaches a take-profit or stop-loss, the trade is graded against what actually happened. It is a way to test how well you (and the AI) read charts and make decisions. It is not a money printer, and a good result here is a sign of clear thinking, nothing more.

The journal keeps no house rules about where to put an order — no preferred entry distance, no target multiple, no stop band, no default order type. Its only advantage is the record it builds: every ticket is written down with its forecast, graded against real prices, and read back before the next decision. What is fixed is the format, not the strategy.

## See it

![A prediction](docs/assets/chart-prediction.svg)

The AI draws its forecast on a second chart, so you can compare its guess with what the price really did.

![A trade folder](docs/assets/trade-folder.svg)

Every trade is its own folder, named after its status, with the chart, the numbers, the notes and the outcome inside.

## Try it in five minutes

You do not need to install anything or know any commands. You need a chart picture and an AI that can see images.

1. **Get a chart picture.** Open TradingView or any other charting site, pick a coin or a stock, and take a screenshot of the chart. Note the timeframe (for example one hour, or one day) so you can tell the AI.

2. **Point the AI at the manual.** Open an AI agent that can look at images, write files and run commands — Claude Code and Codex CLI are two everyday examples. Give it the file `agent/trading-manual/SKILL.md`. It is a plain markdown file that comes with the repository, not a plugin and nothing to install, and it tells the AI exactly how to keep this journal. Paste the starter prompt below with your screenshot attached.

3. **Look at the result.** The AI creates a folder under `trades/` holding the chart redrawn, the points it read off it, its forecast in a second chart, its research notes and its decision. When the real price reaches a take-profit or stop-loss, the same folder is graded against the real price.

Copy this starter prompt, attach your screenshot, and send it:

```text
Read the file agent/trading-manual/SKILL.md and follow it exactly.
The chart image attached to this message is my screenshot for a new trade.
Read the chart yourself and note the symbol, the timeframe, and every level you can actually see.
Forecast where the price is likely to go. The conclave always produces a LONG ticket and a SHORT ticket, JEV picks one, and the run ends with a trade: create the trade folder under trades/ and fill in every file the manual asks for.
```

## What you get back

- The chart redrawn by the AI, so you can see whether it looked at the same picture you did.
- The numbers it read off the axes, written down as it saw them.
- Its forecast, drawn on a second chart over the first, so the guess is visible rather than hidden in words.
- Its reasoning record: the research notes and the decision tree that led to the call.
- The trade itself, stored in a folder whose name states the status, for example `PENDING_2026-10-19T0900Z_BTCUSDT` before the outcome and `WIN+5.32%_2026-10-19T0900Z_BTCUSDT` after it.
- A written post-mortem once the real price has been checked, so each trade ends with a lesson.

## How the grading works

- The AI makes the decisions. The scripts only do the measuring.
- Grading is deterministic and independently reproducible: the same candles and the same ticket always give the same outcome, and anyone can re-run it.
- It is not tamper-proof against an agent with shell or filesystem access. The scripts reject manual WIN/LOSS from `set_status.py`, but `resolve_expired.py` bypasses that guard, and an agent that can run commands can edit files.
- A win does not prove the thinking was good, and a loss does not prove it was bad. Luck is real, especially on a single trade.
- Results are the price move on one unit, with no leverage, added up across trades. No compounding, no clever accounting.
- A limit order counts as filled at its level when the price touches it. A market order counts as filled at the worse of the first candle's open and close. A stop order fills at the worse of its stop price and the candle's open — a gap through the stop fills at the gap.
- Take-profit and stop-loss count as filled when the price touches them. If one candle touches both, it counts as a loss. The candle a trade fills in counts only the stop-loss, for every entry type, including a market order.
- A take-profit that closes at zero or worse is booked as a loss, never a negative win.
- The graded outcome is gross of fees: no fees, no funding, no partial fills in the outcome itself. The archive digest prints a separate hypothetical fee-adjusted line; the recorded percentages are a paper record, not a proven track record.

## FAQ

### Is this real money?

The journal itself does not touch real money: it never sends an order to any exchange or venue. The tickets are intended to be placed manually by you on whatever venue you use if you choose to; the journal only writes them into folders on your computer and grades them on paper. It is not financial advice, and the recorded percentages are a paper record, not a proven track record.

### Do I need to know how to code?

No. If you can take a screenshot and paste a message to an AI, you can use this. The scripts run when the AI runs them for you.

### My AI says the skill is "not assigned" — is something broken?

No. The manual is an ordinary markdown file in the repository, not a plugin your AI has to be granted access to. Some AI tools reserve the word "skill" for things they manage themselves, and then look for the manual in the wrong place. Tell it: "read the file `agent/trading-manual/SKILL.md` directly with cat" and it will carry on.

### Do I need a paid API key?

No. The scripts are plain Python 3.8 or newer with nothing extra to install, and the AI does the chart reading itself.

### Which charts can I use?

Any chart you can screenshot: crypto, stocks, forex, any market and any timeframe. Just tell the AI what you are showing it. Note that machine settlement is supported only for instruments listed on Aster Futures: `fetch_candles.py` pulls candles from the Aster public klines API and nothing else. A ticket on a stock, forex pair or another exchange can be recorded and reviewed, but the engine cannot grade it automatically.

### How do I know the AI is not cheating or making the numbers up?

By rule, the AI reads charts with its eyes only. It is not allowed to trace the image in code, read the text off it with OCR, or adjust its numbers to match market data afterwards. If real market data later shows a level was read slightly wrong, the correction has to go into the log with both values visible side by side, so you can always see what changed and when.

### What if the AI cannot read a level precisely?

Then it has to say so: give a zone rather than a single number, or admit it cannot tell. A vague number presented as exact is a mistake, not a reading.

## Under the hood

<details>
<summary>For developers and the curious</summary>

The AI works through the same steps every time:

1. Book review: read the live folders and act on each verdict.
2. Chart analysis: read the screenshot with vision only and write the chart reading down.
3. Searches: research the chart with the five-class hierarchy.
4. Learning pass: read what the record shows.
5. JEV decision: the conclave picks between a LONG and a SHORT ticket.
6. Finalize: write the ticket as a trade folder.
7. Settle: when the real price reaches a take-profit or stop-loss, grade it against real candles and write the review.

The scripts, all plain Python 3.8+ with no dependencies:

| Script | What it does |
| --- | --- |
| `journal.py` | Shared module imported by every script: folder grammar, `trade.toml` reader, state machine, predicates. Not a CLI |
| `set_status.py` | Moves a folder from one status to another, and records a close reason with `--note` |
| `finalize.py` | Turns a finished decision into a recorded trade: it writes the trade record, renames the folder to PENDING or OPEN, and refuses a ticket that is not well formed |
| `resolve_expired.py` | Grades settled trades against real candles and writes the review |
| `fetch_candles.py` | Refreshes a folder's `outcome_candles.csv` from the Aster public klines API |
| `book_review.py` | Looks at every live folder at the start of a run and prints one verdict per folder: keep, filled, settle, close, or broken |
| `casebook.py` | Prints the archive digest — counts by side, entry type and chart geometry, plus filtered rows; `--check` verifies each folder's files |

A trade folder holds nine files: `chart.svg`, `graphpoints.csv`, `chart_prediction.svg`, `research_log.txt`, `decision_tree.dot`, `trade.toml`, `outcome_candles.csv`, `review.md` and `recap.md`. It may also carry the optional `chart_source.png`, the user's original screenshot preserved byte-for-byte. MARKET tickets now require and persist `--ref-price` as `entry.ref_price`. Older folders that predate a change may be missing a file or two; those are frozen historical records and the check reports them without failing.

- `agent/trading-manual/SKILL.md` is the operating manual. It is the spine; the reference files it names are read at the stage that names them.
- `agent/system_prompt.md` sets out the analyst's stance. It is optional, and only shapes tone and scepticism.

</details>

## Contributing

Ideas, chart-reading improvements and clearer wording are all welcome. Open an issue or a pull request and explain what you tried.

## Licence

Apache 2.0.
