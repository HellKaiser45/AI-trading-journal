# AI trading journal

A trading journal where an AI reads a chart — one you screenshot, or one it renders from market data it fetched — predicts where the price might go, and writes down the ticket — or tickets — it decided, so you can see later whether it was right.

The tickets are intended to be placed manually by you on Aster USDⓈ-M perpetual futures, through the Aster Pro web interface. The journal itself never sends an order: it reads the account state only to size a ticket and to check the venue's own limits, records each ticket in a folder, and grades it on paper against real market candles. Nothing here is financial advice, and the recorded percentages are a paper record, not a proven track record.

This README is only an introduction. `agent/trading-manual/SKILL.md` is the source of truth for the pipeline, `agent/trading-manual/record-format.md` is the source of truth for the shape of the record, and `agent/trading-manual/available-orders.md` is the statement of the venue and of what it can take.

![How it works](docs/assets/hero-flow.svg)

You hand it a screenshot or ask it to find trades, the AI reads the chart and makes a call, the trade is written into a folder, and later the real market prices decide whether it worked.

## What it is

This is a journal, not a trading bot. You give an AI a picture of a chart, or you ask it to go and find trades and it fetches the market data and draws its own charts; either way it reads the prices and levels and sketches where it thinks the price will go. The ticket is recorded in a folder with everything it thought along the way — and a run can end with several folders, or with none at all if nothing it looked at survived. When the real price reaches a take-profit or stop-loss, the ticket is graded against what actually happened. It is a way to test how well you (and the AI) read charts and make decisions. It is not a money printer, and a good result here is a sign of clear thinking, nothing more.

The journal keeps no house rules about where to put an order — no preferred entry distance, no target multiple, no stop band, no default order type, and no cap on how much of the account a ticket commits. The size and the leverage are the ticket's own numbers and the AI's call. Its only advantage is the record it builds: every ticket is written down with its forecast, graded against real prices, and read back before the next decision. What is fixed is the format, not the strategy.

## Two ways to give it a trade

**You give it a screenshot.** Open a charting site, pick a symbol and a timeframe, screenshot it, and attach the picture to your message. The picture is the ground truth for that run: the AI reads it with its own vision, and nothing is allowed to trace the pixels or read the text off it in code.

**You tell it to find trades.** You name a symbol, or write an ask, or just state a goal, and the AI goes looking: it fetches the tickers and the candles, filters them down to a shortlist, renders its own chart images from the data it fetched, looks at those images, and proposes what survived. In this mode the numbers come from the fetched data, and the rendered image is how it sees the geometry — not where the numbers came from.

A run can do both: one chart from you, and discovery for the rest. The manual calls these two modes `USER_CHART` and `DISCOVERY`, and `BOTH` when a run does both.

## More than one trade

A run can propose any number of tickets. Proposing every ticket that survives is the default posture, not an exception: the AI does not stop at the best one and does not rank them against each other. A run can also legitimately propose nothing at all — and when it does, the reason is written down.

Sometimes one idea needs several entries: a ladder of resting orders, or a paired two-sided leg. That is several folders sharing a `group` label, and each of those folders is still exactly one entry, one take-profit, one stop-loss and its own size.

## Size, leverage and what the % means

Size and leverage are fields of the ticket now, not advice in the chat. A ticket records the size as a percentage of the account equity committed as margin, and the leverage on that margin; it also records the loss it takes at its stop, again as a percentage of equity.

So the `%` in a folder name is what the trade did to the account. `WIN+5.32%` means the account finished 5.32% larger, not that the price moved 5.32%. The arithmetic is the size as a percentage of equity, times the leverage, times the price move — gross of fees and funding. The trade is also graded in `R`: its result divided by the risk the ticket itself declared, so the stop is `-1.00 R` and two trades of different sizes can be put side by side.

One honest note. The 115 trades recorded before this change were written when the `%` meant a price move on one unit, so a new folder and an old folder can carry the same name shape and mean two different things. Any comparison across the old and the new folders has to open the ticket and check which it is.

## Checking on an open trade

You can ask about your open trades at any time, not only at the start of a run: "what do I do with my positions", "should I move my stop", "review what is open". The AI reads the live position against the forecast it wrote, and may propose any change it thinks is right.

Exit now, a partial exit, moving the take-profit, moving the stop, cancelling a resting entry, changing the leverage or the margin mode — those are examples, not a list of what it may propose. Any change, and any combination of them, at any moment, is a proposal the record accepts.

Two rules keep it trustworthy. A proposal has to name the level or the print that justifies it: "the 452 shelf the forecast leaned on broke at 14:00Z" is a reason, "it's not going well" is not. And nothing changes the record until you have actually done it: a proposal you have not executed is written down as a proposal, and the folder stays `PENDING`. Only a change you confirm changes how the trade is graded. "Do nothing" is a recordable answer too, so a trade that was deliberately held is not confused with one that was forgotten.

## See it

![A prediction](docs/assets/chart-prediction.svg)

The AI draws its forecast on a second chart, so you can compare its guess with what the price really did.

![A trade folder](docs/assets/trade-folder.svg)

Every trade is its own folder, named after its status, with the chart, the numbers, the notes and the outcome inside.

## Try it in five minutes

You do not need to install anything or know any commands. You need a chart picture, or a symbol you want looked at, and an AI that can see images and write files.

1. **Get a chart picture.** Open TradingView or any other charting site, pick a coin or a stock, and take a screenshot of the chart. Note the timeframe (for example one hour, or one day) so you can tell the AI.

2. **Point the AI at the manual.** Open an AI agent that can look at images and write files — Claude Code and Codex CLI are two everyday examples. Give it the file `agent/trading-manual/SKILL.md`. It is a plain markdown file that comes with the repository, not a plugin and nothing to install, and it tells the AI exactly how to keep this journal. Paste the starter prompt below with your screenshot attached.

3. **Look at the result.** The AI creates a folder under `trades/` — or several — holding the chart redrawn, the points it read off it, its forecast in a second chart, its research notes and its decision. Later runs re-read that folder against the candles that followed, and the ticket ends as a win, a loss, or expired.

Copy this starter prompt, attach your screenshot, and send it:

```text
Read the file agent/trading-manual/SKILL.md and follow it exactly.
The chart image attached to this message is my screenshot for a new trade.
Read the chart yourself and note the symbol, the timeframe, and every level you can actually see.
Research it and decide the ticket or tickets that survive: where the price is likely to go, your entry, your take-profit and your stop-loss. Create the trade folder under trades/ and fill in every file the manual asks for.
```

Or attach no image, and ask it to go looking instead:

```text
Read the file agent/trading-manual/SKILL.md and follow it exactly.
I am not attaching an image. Find the trades yourself: the symbol I want looked at is <your symbol, or your ask, or your goal>.
Fetch the market data, render your own chart images, and propose the tickets that survive.
Create a trade folder under trades/ for each of them and fill in every file the manual asks for.
```

## What you get back

- The chart redrawn by the AI, so you can see whether it looked at the same picture you did.
- The numbers it read off the axes, written down as it saw them.
- Its forecast, drawn on a second chart over the first, so the guess is visible rather than hidden in words.
- Its reasoning record: the research notes and the decision tree that led to the call.
- The ticket's own numbers: the size as a percentage of your account equity committed as margin, the leverage on it, and the loss at the stop as a percentage of equity — the figures you type into the venue, in the order the venue asks for them.
- The trade itself, stored in a folder whose name states the status, for example `PENDING_2026-10-19T0900Z_BTCUSDT` while it is live and `WIN+5.32%_2026-10-19T0900Z_BTCUSDT` after it is settled. One folder per ticket: a run can leave several folders, and a run that found nothing leaves none.
- A written post-mortem once the real price has been checked, so each trade ends with a lesson.

## How the grading works

- A ticket is graded on a conservative fill model. A `MARKET` entry fills at the worse of the first candle's open and close; a `STOP` / `STOP_MARKET` entry fills at the worse of its stop price and the candle's open, so a gap fills at the gap; a `LIMIT` fills at its limit price when the price touches it.
- Take-profit and stop-loss fill at their level when the price touches them. A single candle that touches both take-profit and stop-loss counts as a loss. The candle the trade fills in counts only the stop-loss, for every entry type.
- The booked percentage is the move on the **account**: the size as a percentage of equity, times the leverage, times the price move, gross of fees and funding, with no compounding. A stop-loss is graded at its level. A partial exit taken mid-trade is handled as a revision of the ticket, with its own exit fill, and the rest of the position is graded on from there.
- What the fill model does not do: a partial fill of an entry is not modelled — the entry fills whole or not at all. A partial exit is a recorded decision, not a fill accident.
- The state machine is short: `IDEA` exists only while a run is in progress, then `PENDING` while the ticket is live, then `WIN+X.XX%` or `LOSS-X.XX%`. A `PENDING` ticket is never closed because time passed — it ends when the price touches a level, or when a later run pulls it. A resting order that was never filled and is pulled is `EXPIRED` and carries no percentage at all; a position closed at market is `EXPIRED±X.XX%`. There is no separate "partial win" status: a partial exit is a revision, and the folder ends as a normal win or loss carrying the realised equity percentage.
- A win does not prove the thinking was good, and a loss does not prove it was bad. Luck is real, especially on a single trade.

## FAQ

### Is this real money?

The journal itself does not touch real money: it never sends an order to any exchange or venue. The tickets are intended to be placed manually by you on Aster USDⓈ-M perpetual futures, through the Aster Pro web interface, if you choose to; the journal only writes them into folders on your computer and grades them on paper. It is not financial advice, and the recorded percentages are a paper record, not a proven track record.

### Do I need to know how to code?

No. If you can take a screenshot or type a sentence to an AI, you can use this. There is nothing to install and nothing to run: the AI does every step of the journal itself.

### My AI says the skill is "not assigned" — is something broken?

No. The manual is an ordinary markdown file in the repository, not a plugin your AI has to be granted access to. Some AI tools reserve the word "skill" for things they manage themselves, and then look for the manual in the wrong place. Tell it: "read the file `agent/trading-manual/SKILL.md` directly with cat" and it will carry on.

### Do I need a paid API key?

No. The AI does the chart reading itself and looks the market up on the free sources named in the manual. Nothing has to be installed.

### Which charts can I use?

Any chart you can screenshot: any symbol, any timeframe. The journal targets Aster USDⓈ-M perpetual futures, placed through the Aster Pro web interface, and there is no venue field on a ticket — the venue is stated once, for the whole protocol. The only requirement is that the ticket is one Aster can take, so the symbol and the order type have to be things the page actually offers. What the page offers, and the traps on it, are written out in `agent/trading-manual/available-orders.md`.

### How do I know the AI is not cheating or making the numbers up?

The rule is about where the numbers come from, and it is different in the two modes. When you supply the image, the image is the ground truth and is read with vision only: no text recognition, no tracing the candles in code, no calibrating the axes. But the last printed close and the high and low you can see on the chart are cross-checked against real candle data before a number becomes a ticket — deliberately, so that a misread axis or a misidentified symbol is caught instead of traded. When the AI goes looking itself, the numbers are fetched and logged and never invented, and the chart it renders is the record's picture of the trade, not the source of the numbers. In neither mode is a number adjusted after the fact to match what the market did: a later correction goes into the log with both values side by side, so you can always see what changed and when.

### What if the AI cannot read a level precisely?

Then it has to say so: give a zone rather than a single number, or admit it cannot tell. A vague number presented as exact is a mistake, not a reading.

## Under the hood

<details>
<summary>For developers and the curious</summary>

The AI works through the same stages every time, in the same order:

0. Book review: look at every live folder, compare what the price did against the forecast, and act on it; a folder that ends this way gets its outcome written into its ticket.
0a. Live review: the stage behind "what do I do with my open trades". It re-reads each live position against its forecast and either applies a change to the ticket or parks the proposal unapplied. It writes no new folder and no new run manifest.
0b. Trader registry: reference only. The record of top traders is there to read, and nothing in it decides anything.
1a. Discovery: only when the run is finding its own trades — the search rounds, the shortlist, the filter, the render, and the reasons the rest were dropped.
1b. Chart reading: read the chart (yours, or the one rendered in 1a) and write the reading down; a folder is started for a survivor, and nothing is left behind in `IDEA`.
2. Research: research the chart with the five research classes, logging everything found.
3. Learning pass: read what the record shows — past recaps and reviews, forecast against outcome — opening `trade.toml` before any folder name, because the `%` means one thing on an old folder and another on a new one.
4. Decision: the ticket — side, order type, entry, take-profit, stop-loss, size and leverage — the venue checks that come before it is written, and the run manifest.
5. Prediction chart and reply: the forecast is drawn on the second chart, the folder is renamed to `PENDING` last, and the reply is one block per ticket.

A run also leaves a record of itself in `docs/runs/<timestamp>/`: `manifest.toml` with the equity reading, the tickets this run proposed and the candidates it dropped, `discovery.md` with the narrative of the search, `book_review.md` with what stages 0 and 0a did to the live folders, `data/` with the raw market data as fetched, and `render/` with the chart images the run looked at. The manifest also totals the run's exposure — the sizes and the losses at the stop — as arithmetic: it states the exposure, it enforces nothing, and there is nothing to fail. Older folders under `docs/runs/` predate this shape and are left as they are.

A trade folder holds nine files: `chart.svg`, `graphpoints.csv`, `chart_prediction.svg`, `research_log.txt`, `decision_tree.dot`, `trade.toml`, `outcome_candles.csv`, `review.md` and `recap.md`. It may also carry the optional `chart_source.png`: your original screenshot in the screenshot mode, or the exact image the run looked at in the discovery mode, preserved byte-for-byte. `review.md` and `recap.md` are free-form reflection, not forms. Older folders that predate a change may be missing a file or two.

- `agent/trading-manual/SKILL.md` is the operating manual. It is the spine; the reference files it names are read at the stage that names them.
- `agent/trading-manual/record-format.md` is the shape of the record: the files per stage, the naming grammar, the statuses, `trade.toml` and the revision log.
- `agent/trading-manual/available-orders.md` is the venue (Aster USDⓈ-M perpetual futures, through Aster Pro web) and the orders it can take.
- `agent/system_prompt.md` sets out the analyst's stance. It is optional, and only shapes tone and scepticism.

</details>

## Contributing

Ideas, chart-reading improvements and clearer wording are all welcome. Open an issue or a pull request and explain what you tried.

## Licence

Apache 2.0.
