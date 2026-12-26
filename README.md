# AI trading journal

A trading journal where an AI reads your chart screenshot, predicts where the price might go, and writes down the ticket it decided, so you can see later whether it was right.

The tickets are intended to be placed manually by the user on whatever venue they use. The journal itself never sends an order or connects to an account: it records each ticket in a folder and grades it on paper against real market candles. Nothing here is financial advice, and the recorded percentages are a paper record, not a proven track record.

This README is only an introduction. `agent/trading-manual/SKILL.md` is the source of truth for the pipeline, and `agent/trading-manual/record-format.md` is the source of truth for the shape of the record.

![How it works](docs/assets/hero-flow.svg)

You take a screenshot, the AI reads it and makes a call, the trade is written into a folder, and later the real market prices decide whether it worked.

## What it is

This is a journal, not a trading bot. You give an AI a picture of a chart, and it reads the prices and levels with its own eyes and sketches where it thinks the price will go. The run ends with one ticket recorded in a folder with everything it thought along the way. When the real price reaches a take-profit or stop-loss, the ticket is graded against what actually happened. It is a way to test how well you (and the AI) read charts and make decisions. It is not a money printer, and a good result here is a sign of clear thinking, nothing more.

The journal keeps no house rules about where to put an order — no preferred entry distance, no target multiple, no stop band, no default order type. Its only advantage is the record it builds: every ticket is written down with its forecast, graded against real prices, and read back before the next decision. What is fixed is the format, not the strategy.

## See it

![A prediction](docs/assets/chart-prediction.svg)

The AI draws its forecast on a second chart, so you can compare its guess with what the price really did.

![A trade folder](docs/assets/trade-folder.svg)

Every trade is its own folder, named after its status, with the chart, the numbers, the notes and the outcome inside.

## Try it in five minutes

You do not need to install anything or know any commands. You need a chart picture and an AI that can see images.

1. **Get a chart picture.** Open TradingView or any other charting site, pick a coin or a stock, and take a screenshot of the chart. Note the timeframe (for example one hour, or one day) so you can tell the AI.

2. **Point the AI at the manual.** Open an AI agent that can look at images and write files — Claude Code and Codex CLI are two everyday examples. Give it the file `agent/trading-manual/SKILL.md`. It is a plain markdown file that comes with the repository, not a plugin and nothing to install, and it tells the AI exactly how to keep this journal. Paste the starter prompt below with your screenshot attached.

3. **Look at the result.** The AI creates a folder under `trades/` holding the chart redrawn, the points it read off it, its forecast in a second chart, its research notes and its decision. Later runs re-read that folder against the candles that followed, and the ticket ends as a win, a loss, or expired.

Copy this starter prompt, attach your screenshot, and send it:

```text
Read the file agent/trading-manual/SKILL.md and follow it exactly.
The chart image attached to this message is my screenshot for a new trade.
Read the chart yourself and note the symbol, the timeframe, and every level you can actually see.
Research it and decide one ticket: where the price is likely to go, your entry, your take-profit and your stop-loss. Create the trade folder under trades/ and fill in every file the manual asks for.
```

## What you get back

- The chart redrawn by the AI, so you can see whether it looked at the same picture you did.
- The numbers it read off the axes, written down as it saw them.
- Its forecast, drawn on a second chart over the first, so the guess is visible rather than hidden in words.
- Its reasoning record: the research notes and the decision tree that led to the call.
- The trade itself, stored in a folder whose name states the status, for example `PENDING_2026-10-19T0900Z_BTCUSDT` while it is live and `WIN+5.32%_2026-10-19T0900Z_BTCUSDT` after it is settled.
- A written post-mortem once the real price has been checked, so each trade ends with a lesson.

## How the grading works

- A ticket is graded on a conservative fill model. A `MARKET` entry fills at the worse of the first candle's open and close; a `STOP` / `STOP_MARKET` entry fills at the worse of its stop price and the candle's open, so a gap fills at the gap; a `LIMIT` fills at its limit price when the price touches it.
- Take-profit and stop-loss fill at their level when the price touches them. A single candle that touches both take-profit and stop-loss counts as a loss. The candle the trade fills in counts only the stop-loss, for every entry type.
- The booked percentage is the price move on one unit, gross: no fees, no funding, no partial fills, no compounding, measured from the fill to the exit.
- The state machine is short: `IDEA` exists only while a run is in progress, then `PENDING` while the ticket is live, then `WIN+X.XX%` or `LOSS-X.XX%`. A `PENDING` ticket is never closed because time passed — it ends when the price touches a level, or when a later run pulls it. A resting order that was never filled and is pulled is `EXPIRED` and carries no percentage at all; a position closed at market is `EXPIRED±X.XX%`.
- A win does not prove the thinking was good, and a loss does not prove it was bad. Luck is real, especially on a single trade.

## FAQ

### Is this real money?

The journal itself does not touch real money: it never sends an order to any exchange or venue. The tickets are intended to be placed manually by you on whatever venue you use if you choose to; the journal only writes them into folders on your computer and grades them on paper. It is not financial advice, and the recorded percentages are a paper record, not a proven track record.

### Do I need to know how to code?

No. If you can take a screenshot and paste a message to an AI, you can use this. There is nothing to install and nothing to run: the AI does every step of the journal itself.

### My AI says the skill is "not assigned" — is something broken?

No. The manual is an ordinary markdown file in the repository, not a plugin your AI has to be granted access to. Some AI tools reserve the word "skill" for things they manage themselves, and then look for the manual in the wrong place. Tell it: "read the file `agent/trading-manual/SKILL.md` directly with cat" and it will carry on.

### Do I need a paid API key?

No. The AI does the chart reading itself and looks the market up on the free sources named in the manual. Nothing has to be installed.

### Which charts can I use?

Any chart you can screenshot: crypto, stocks, forex, any market and any timeframe. Just tell the AI what you are showing it. The journal names no venue — the only requirement is that the ticket is one your own venue can take.

### How do I know the AI is not cheating or making the numbers up?

By rule, the AI reads charts with its eyes only. It is not allowed to trace the image in code, read the text off it with OCR, or adjust its numbers to match market data afterwards. If real market data later shows a level was read slightly wrong, the correction has to go into the log with both values visible side by side, so you can always see what changed and when.

### What if the AI cannot read a level precisely?

Then it has to say so: give a zone rather than a single number, or admit it cannot tell. A vague number presented as exact is a mistake, not a reading.

## Under the hood

<details>
<summary>For developers and the curious</summary>

The AI works through the same stages every time, in the same order:

0. Book review: look at every live folder, compare what the price did against the forecast, and act on it.
0b. Trader registry: reference only. The record of top traders is there to read, and nothing in it decides anything.
1. Chart reading: read the screenshot with vision only and write the chart reading down.
2. Research: research the chart with the five research classes, logging everything found.
3. Learning pass: read what the record shows — past recaps and reviews, forecast against outcome.
4. Decision: the ticket — side, order type, entry, take-profit and stop-loss — plus the forecast path.
5. Prediction chart and reply: the forecast is drawn on the second chart, the folder is renamed to `PENDING` last, and the reply is two blocks.

A trade folder holds nine files: `chart.svg`, `graphpoints.csv`, `chart_prediction.svg`, `research_log.txt`, `decision_tree.dot`, `trade.toml`, `outcome_candles.csv`, `review.md` and `recap.md`. It may also carry the optional `chart_source.png`, the user's original screenshot preserved byte-for-byte. `review.md` and `recap.md` are free-form reflection, not forms. Older folders that predate a change may be missing a file or two.

- `agent/trading-manual/SKILL.md` is the operating manual. It is the spine; the reference files it names are read at the stage that names them.
- `agent/trading-manual/record-format.md` is the shape of the record: the files per stage, the naming grammar, the statuses and `trade.toml`.
- `agent/system_prompt.md` sets out the analyst's stance. It is optional, and only shapes tone and scepticism.

</details>

## Contributing

Ideas, chart-reading improvements and clearer wording are all welcome. Open an issue or a pull request and explain what you tried.

## Licence

Apache 2.0.
