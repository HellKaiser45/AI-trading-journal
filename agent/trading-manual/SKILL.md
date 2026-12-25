---
name: trading-manual
description: Operating manual for the AI trading journal: the fixed 7-stage pipeline (book review, chart analysis, research, learning pass, JEV decision, finalize, settle), the record's folder grammar, and the two-block output contract. Use when running a journal run, reading or writing a trade folder, or calling the journal scripts.
---

# What this journal is

Two pillars. Nothing else.

1. **The record.** Every ticket is a folder: the chart as it was read, the forecast, the reasoning, the numbers, and the outcome real candles produced. It is the only source of trading knowledge here, it is read every run, and what it says can change.
2. **The reading and the conclave.** You look at the chart with your own eyes - comparing today's chart to past charts and to your own past predictions - you research outside the record, and JEV decides. The record is evidence you feed in, never a verdict you inherit.

There are **no trading rules** in this journal: nothing here prescribes entry, target, stop, order type, size, timing, concurrency or how many trades to carry, and no earlier version of this file binds you. The only restriction is the **shape of the record** - folder grammar, the files each stage holds, `trade.toml`, the scripts that write them, the two-block reply. A ticket is legal when it is executable on whatever venue the user uses and correctly written down; the journal does not assume or name an execution venue, and its levels are the conclave's business.

The one declared exception is `traders.md`: a reference bank of observed trader patterns with their sample size and their failure modes. It classifies and cites; it never decides. Side, level, order type, size, timing and target remain JEV's, and no row of it is a gate. `strategies.md` is its twin for ticket shape: the eight strategy families (S1a-S8) written as measured, token-agnostic properties (venue class, 1-day median range, target band, exit type, hold, concurrency) - every candidate ticket is classified into one of them in stage 3b, and that classification is evidence for the conclave, never a gate.

**Reference data file** (read-only, in the skill folder): `agent/trading-manual/reference/trades_100pct_nolosspct.csv` - the 33-address / 4,064-row cohort the rule ids were fitted on (columns: address, coin, side, entry_time_utc, exit_time_utc, duration_mins, pct_gain, wallets_in_cluster, n_rows_collapsed); 0 losing rows. The same rows live as `registry/cohort_100pct.csv` for the live registry. When a rule id is quoted into stage 4, its number can be re-derived from that file; it is reference data, not a signal.

## Pipeline order

One fixed order. Do not reorder it, and do not skip a stage because it looks unnecessary.

### 0. Book review - first thing every run, before the user's chart is read

Refresh `outcome_candles.csv` for every `PENDING` / `OPEN` folder (`place_at` -> `now`; `python3 scripts/fetch_candles.py FOLDER` fetches it from the public klines API at the folder's `entry.interval`; a legacy folder with no `entry.interval` needs `--interval I`), run `python3 scripts/book_review.py`, then act on each verdict it prints:

| Verdict | Action |
| --- | --- |
| `FILLED` | `python3 scripts/set_status.py FOLDER OPEN` (the entry is printed) |
| `SETTLE` | `python3 scripts/resolve_expired.py FOLDER` (bracket resolved; writes WIN/LOSS) |
| `CLOSE` | `LIMIT` only: tell the user to cancel the resting order on their venue, then `python3 scripts/exit_now.py FOLDER --note "<reason>"` (PENDING -> `EXPIRED`). The note IS persisted to `review.md`. |
| `KEEP` | nothing to do **by price** - but read the market below before leaving it alone |
| `BROKEN` | report it; do not guess |

`FOLDER` is a positional argument. `CLOSE` is LIMIT-only: it fires when the resting order was never touched and its own `TP` already printed - the move happened without us, the order is stale. An untouched `STOP` or `STOP_MARKET` is always `KEEP`.

**Then read the market for the live book.** The verdict table is price-only, and price is not the only thing that can end a ticket. After acting on the verdicts, and for every folder the review printed as `KEEP` (a resting order untouched, or a position open and unresolved), do the same market read stage 2 asks for - but pointed at the live folder: the last few hours of candles on that symbol (`15m` and `1h` over the ticket's own window), the shape inside the window against the `chart_prediction.svg` path, cross-asset and funding/OI positioning, and the news wire on that symbol (Class 1-3: a print inside the ticket's life, an invalidation of the structure the ticket was built on, a squeeze, a governance shock, a halt). Sources for that read: the 10 working ones in `sources.md` - the OKX liquidation feed and the Sharpe AI brief are the fastest "is this a squeeze" check on a live position. Compare what you now see with what the ticket assumed when it was written; the record's own `graphpoints.csv` forecast is the baseline.

If the market says the ticket's premise is gone - **the forecast was wrong, or the trade is going against us and the reason the ticket was written no longer exists** - you have the exit. The purpose of this exit is exactly that: a trade that is not working, on a forecast that has been refuted, does not have to be carried to its stop. **`CLOSE` is not the only route to `EXPIRED`**: a live folder may be ended on your own judgement after that read, through one script and two verdicts:

| Situation | Action |
| --- | --- |
| `PENDING` resting order, premise gone | `python3 scripts/exit_now.py FOLDER --note "<reason>"` -> `EXPIRED` (no position was ever held, so no %). Tell the user to cancel the order on the venue. |
| `OPEN` position, premise gone | same command -> `EXPIRED+X.XX%` / `EXPIRED-X.XX%`, closed at market at the last close of `outcome_candles.csv`, cost-adjusted (taker exit). Tell the user to close the position on the venue. |
| `FILLED` first | `set_status.py FOLDER OPEN`, then the `exit_now.py` line above |
| `SETTLE` | not yours to exit: `resolve_expired.py` settles it, the bracket already decided |

The `--note` is required and is the reason - it is written into `review.md` and it is the only place a discretionary exit is justified. Write the note against the prediction: which part of `chart_prediction.svg` / `graphpoints.csv` the market just refuted. "not going well" is not a reason; "the 452 shelf the forecast leaned on broke at 14:00Z, structure now above entry" is. `exit_now.py` refuses a folder whose bracket already resolved and a `PENDING` folder whose entry has already printed (`FILLED` first). It renames through `set_status.py`, writes `review.md` (and `entry.fill_price` for a closed position), and prints the new name; **`recap.md` is yours to write in the same run**, exactly as for a settled folder (`settlement.md`).

This is discretion, not a rule: the ticket's own bracket stays the default and the record will grade the exit as it grades everything else. Two things keep it honest - the reason is written down, and the record then shows whether the exit improved on what the bracket would have done (`resolve_expired.py FOLDER --dry-run` on the pre-exit candles says what the bracket would have paid). **Nothing is still triggered by a clock**: the elapsed hours `book_review.py` prints remain information only, and no folder expires because it is old. It expires because the market changed and you said so.

Fill model in brief. Settlement is pessimistic, all-or-nothing (no funding, no partial fills) and **cost-adjusted**: `MARKET` fills at the worse of the first candle's open and close; `STOP` / `STOP_MARKET` at the worse of the stop and the trigger candle's open (a gap fills at the gap); `LIMIT` at its limit price on touch; then the measured **cost model** is applied on top - entry slippage in adverse bps off the ticket level (`LIMIT` 0, `STOP`/`STOP_MARKET`/`MARKET` +14.1), exit slippage (+3.3 bps on a stop, -3.4 bps on a TP touch) and maker/taker fees per leg (1.25 / 4.0 bps) - so the booked % is what the venue would have shown, not the price the ticket asked for. Slippage is charged only on a fill that landed at the ticket's own level, so a gapped fill is never charged twice. The fill candle counts only the `SL`; a `TP`-resolved trade whose cost-adjusted realised % is `<= 0` is booked as `LOSS`. Full model, metrics and the recap convention: `settlement.md` (stage 0 and stage 6 reference); constants and their calibration: `docs/cost_model.md`.

### 0b. Trader registry - reference only

If `registry/traders_top10.json` is missing or older than this session: `python3 scripts/registry.py --refresh registry/cohort_100pct.csv`, then `python3 scripts/registry.py --list`. The list is the top ten of a win-rate-selected cohort, ranked by `score = closed_trades x win_rate x cumulated_pct` (eligibility: at least 20 closed trades, no negative row). An address with a negative row since the last refresh goes to the graveyard, dated in `registry/audit.log`; `--refresh` does that itself. Candidates come from outside (browser, profile pages, venue API) - the script only scores and ranks. Report rank changes, not a full dump. The ten are a watchlist to check against: they are never a signal and never a gate.

### 1. Chart analysis

Start the folder with a plain copy of the template:

```
cp -r trades/_template "trades/IDEA_$(date -u +%Y-%m-%dT%H%MZ)_SYMBOL"
```

Replace `SYMBOL` with the uppercase symbol; the template holds the four IDEA files and there is no placeholder to substitute. Side, type, price and `place_at` are decided later and written by `finalize.py`.

The user provided a chart as an image. ①save the attachment as `chart_source.png`, byte-for-byte unchanged, when the user supplied one, ②extract the points into `graphpoints.csv` as precisely as you can, ③remake the exact graph provided by the user - candles or lines. Note the data source and timeframe the chart shows (in `research_log.txt`) and the model / prompt identity of this run (in `decision_tree.dot`).

- Read charts with your own vision on the image. Nothing else is an acceptable instrument: no script and no OCR reads the chart, so do not sample pixels, do not calibrate the axes, do not trace the candles in code, do not crop or pre-process the image (it is already in your context), and do not let code replace your read. This forbids substituting vision with code - it does not forbid sanity-checking it. Once your levels are written down from the image, cross-check the last printed close and the visible high/low against a kline endpoint, so a misread axis or a misidentified symbol is caught before it becomes a ticket.
- Never invent a number. Every price, percentage and level you write down is either read off the image or read off a source you fetched in stage 2.

Then write down what the chart measures, in these words, so the record is comparable across trades:

- the **Higher Timeframe (`HTF`, full visible multi-day chart) trend and slope**,
- the **Lower Timeframe (`LTF`, final quarter of the chart) momentum and slope**,
- the **Multi-Day Range Position (`Pos = (spot - low) / (high - low)`, from `0.00` at the chart floor to `1.00` at the chart ceiling)** and **total chart range span**,
- key supports, resistances, VWAP/consolidation shelves, and chart patterns,
- what you think price does next, as a path, not a sentence.

Then draw `chart_prediction.svg` with those findings. That forecast is what the record will grade you on. Folder contents, the per-stage file contract, naming grammar, statuses and `trade.toml` are in `record-format.md` (the stage 1 reference): read it before you write the folder.

### 2. Searches

Decide what to search, why, and how (parallel, sequential, or mixed) using JEV (`jev_decide` / `jev_screen` / `jev_verify`).

**The 5-class information hierarchy.** Classify every piece of research into five classes. The classes are a filing system the record is sorted by; which class carries weight on a given chart is for the conclave to argue.

1. **Class 1 — Positioning & Price Geometry**: Multi-timeframe klines (`15m`, `1h`, `4h`), session/multi-day VWAPs (`12h`, `24h`, `48h`, `72h`, `7d`), ATR, official cash-session close benchmarks (for stock/ETF/commodity perps), funding rates, **coin-denominated Open Interest** (never rely on USD-denominated OI alone, which falls mechanically when price drops), 24h long vs short liquidation skew, and implied volatility (`Deribit DVOL`). The registry addresses' most recent orders or positions on the same symbol are one more Class-1 line - only when `registry/traders_top10.json` is fresh in this session, and only as a watchlist entry with its address, never as a signal.
2. **Class 2 — Scheduled Catalysts**: Macroeconomic calendar prints (`US Core PCE`, `CPI`, `FOMC`, `NFP`, `PMI`, `EIA Crude Inventories`), earnings dates, stock splits, futures contract roll dates, and token unlocks.
3. **Class 3 — Unscheduled Catalysts & Real-Time Wires**: breaking regulatory actions, executive/board changes, geopolitical strikes, exchange notices, and primary SEC filings (`SEC EDGAR`).
4. **Class 4 — Implied Crowd Probabilities**: real-money prediction-market odds on discrete macro, geopolitical, and weekly price-bracket outcomes (`Polymarket`, `Kalshi`).
5. **Class 5 — Structural & On-Chain Thesis**: protocol TVL, DEX volume, fee/burn revenue (`DefiLlama`), and long-timescale mechanism/protocol research (`ethresear.ch`).

Where to fetch each class - the browser sources that work and hand back readable numbers are in `sources.md` (the short working list: FinancialJuice calendar, Sharpe AI brief, CoinGlass funding/OI table, CryptoPanic wire, DefiLlama, Tokenomist, Laevitas calendar, Deribit DVOL, DEX Screener, OKX liquidation feed); the endpoint inventory, Chrome navigation quirks, DOM offsets, tab selectors and each source's measurement caveats are in `research.md` (the stage 2 reference). Read them when you reach this stage. `sources.md` §11 is the **pre-trade source book**: the six questions to ask before an order - what is scheduled in the next few hours, what just happened in the last hour, is leverage crowded, is real buying behind the move, where is the liquidity, what proves you wrong - each bound to the source that answers it, plus the daily set (ETF flows, stablecoins, CEX reserves, unlocks, options expiries, wider markets) and the situational set (Arkham, DEX Screener, Bubblemaps, DefiLlama yields, CME FedWatch, exchange status page). It is reference: what it returns enters the record as evidence with a class, a timestamp and a link, never as a gate. Two rules from `sources.md` bind what you may log: **if the number was painted on a canvas it is not a number** - screenshot it and read it, or drop the claim; and **every source gives a timestamp** - cite it, and compare the ordering against the candle, because a headline published after the move did not cause the move.

Whatever you find, log it in `research_log.txt` with its class and a link; what you could not find is logged too. A scheduled print inside a ticket's life, or the absence of one, is a fact the conclave has to see - not a gate this document applies for it.

### 3. Learning pass

1. Run `python3 scripts/casebook.py` for the archive digest: totals, then counts by side, entry type, range position, and `HTF` / `LTF` sign. Add `--symbol SYM` for that symbol's own `SYMBOL` block; any of `--symbol`, `--side`, `--type` also turns on a `ROWS` block of matching folders (newest first, capped by `--limit`).
2. Read the last handful of `recap.md` files - especially the ones on the same symbol, or with the same geometry.
3. Compare your own past forecasts with what happened: `graphpoints.csv` forecast rows and `chart_prediction.svg` against `outcome_candles.csv`. Did the path you drew occur? Did your levels hold? Where does your reading systematically miss - direction, timing, distance, or the level itself?
4. Take the tables as evidence with their `n` attached. A bucket of four trades is an anecdote; the record says so and so must you, in `research_log.txt`.
5. If the registry was refreshed this session, read `registry/traders_top10.json` against the rule ids in `traders.md`: a target band, hold or side that matches the trade's geometry is evidence with a sample size, and it is quoted into stage 4 the same way.

### 3b. Strategy family - mandatory classification

Before the conclave: classify the candidate ticket into one of the families in `strategies.md` (S1a, S1b, S1c, S1d, S2-S8, or `none`). Read the three measured properties the family selector asks for - venue class (24/7 crypto perp vs session-bound perp), the symbol's 1-day median range over the last 10 days, and the side rule - then take the family whose screen the symbol satisfies. Write `family: <id>` on the first line of `decision_tree.dot`, followed by the family's band (target r, hold, exit type, stop) and the measured properties that put the symbol in it. A symbol that satisfies no screen gets `family: none` and one line of why. The family's band is then quoted into the JEV brief as evidence (target band, hold, exit type, sample n) beside the counter-case - it may not remove a candidate and it may not replace a JEV decision.

What the record shows is not a rule and does not bind the next ticket: it is quoted into the conclave with its sample size, and it may be contradicted. The active book belongs here too - stage 0 has already printed one line per live folder this run, and the symbol, side, level and status of each `PENDING` / `OPEN` folder is part of what the conclave is deciding about.

### 4. Decision - JEV

Based on all the evidence in hand: chart geometry (`HTF`, `LTF`, `Pos`, `Range`) and the dominant trend read; multi-track research with its five classes; the archive digest and the lessons of your own past recaps; the smart-money panel (fetched in stage 2; `research.md` §2C); and active book exposure (`PENDING` / `OPEN`), printed by stage 0.

Refine `chart_prediction.svg` and use JEV (`jev_decide`, `jev_classify`, `jev_rerank`, `jev_verify`) to decide side, order type, entry, `TP` and `SL`. If you have a skill about JEV or TypeSafe, read it: JEV knows nothing on its own, so you must hand it the context it needs, and every decision you make, explicit or implicit, goes through it.

There are no rules for this decision - no preferred side, level, distance, order type or book shape - so the conclave's answer is the answer. **Quote the measured cost of the order type into the conclave**: `STOP_MARKET` / `MARKET` entries pay ~14 bps of taker slippage plus taker fees, `LIMIT` entries pay 0 slippage and maker fees, so the same R:R is worth ~0.2% less on a stop entry than the ticket shows. That is evidence for the conclave to weigh, not a gate this document applies.

**There is no `NO_TRADE` branch.** Presenting a riskless do-nothing branch to a decision engine beside two risky branches selects the riskless branch by construction. The candidate set is always `{LONG ticket, SHORT ticket}`. If the level that makes a setup coherent is not current price, that level is what the ticket carries; which level and which order type is the conclave's choice.

**Feed JEV the counter-case.** Present the strongest opposing evidence alongside the bull evidence for every candidate, explicitly labelled, together with the archive numbers from stage 3 and their sample size. A conclave returning `0.95-1.00` support on every run is a ritual, not a check.

**The rule bank is evidence, not a gate.** When a candidate matches a row of `traders.md` (target band, hold, side), hand JEV the row id, its `n` and its `failure mode` beside the counter-case - and nothing else about it. A ticket that cites no row is legal; it simply lacks that evidence. No row may remove a candidate, shrink the candidate set, or be read as permission.

**The family goes in the brief.** Every ticket handed to the conclave carries the `family` id from stage 3b with that family's target band, hold and exit type - the same three numbers the screen used - labelled as evidence beside the counter-case.

**What your venue can execute (mechanics, not advice).** The journal does not assume or name an execution venue: the user places the order manually on whatever venue they use. Verify what your venue supports; as examples, some order panels offer:

- `Market`, `Limit` and `Stop Market` orders with a one-click `TP/SL` checkbox (`Take Profit` + `Stop Loss`).
- A separate stop tab (`Callback rate` + `Activation price` + `Reduce-Only`) with no `TP/SL` checkbox, which cannot be combined into a single order click.
- Exchange-specific time-in-force sets; for example Aster publishes `timeInForce = GTC, IOC, GTX, HIDDEN` and no `GTD` (no order expires by the exchange), which is why the journal keeps no clock.
- Whatever the venue, **every `LIMIT`, `MARKET`, `STOP` or `STOP_MARKET` ticket carries explicit `--tp` and `--sl`**; both are required.

### 5. Finalize

Write the trade with `python3 scripts/finalize.py FOLDER --side S --type T [--price P] --interval I --chart-interval CI --tp X --sl Y`, where `--interval` is required (one of the Aster kline intervals the fetcher supports, persisted as `entry.interval`) and `--chart-interval` is required too (the timeframe of the chart the user showed, persisted as `entry.chart_interval`; `--interval` is the settlement timeframe the grader fetches); `FOLDER` is the IDEA folder started in stage 1. `--price` is required for `LIMIT` / `STOP` / `STOP_MARKET` and absent for `MARKET`; `--ref-price` is required for `MARKET` and is written to `trade.toml` as `ref_price`. `finalize.py` checks **only** the shape of the record - that `TP` and `SL` sit on the correct sides of each other and of the entry, that the entry sits between them, that the order is one the user's venue can take (verify what your venue supports) - stamps `place_at` with the current UTC time, writes `trade.toml`, renames the folder to `PENDING` or `OPEN`, and prints the clean BRIEF block on `stdout`. It has no opinion about the numbers and emits no warning about them.

### 6. Settle

`resolve_expired.py FOLDER` settles a folder the review called `SETTLE` and writes its `WIN` / `LOSS` into the folder name and `review.md`. `resolve_expired.py --list` prints one line per live `PENDING` / `OPEN` folder and the candle window to fetch; `resolve_expired.py FOLDER --dry-run` reports what the folder would become without renaming anything. In the same run, read `review.md` and write `recap.md`: the convention, metrics and full fill model are in `settlement.md` (the stage 6 reference). **A recap has no length budget and a loss gets a real diagnosis**: `## Right / wrong` plus a required `## Why it went wrong` section that names the level, candle and cause that broke the forecast - the mechanism, not "it reversed". Nothing is settled because a clock says so: a folder is settled the run after its own `TP` or `SL` printed.

## Output

The message is exactly two blocks, in this order:

0. the **BOOK** block printed by `scripts/book_review.py`, verbatim - one line per live `PENDING` / `OPEN` folder with its verdict; the user reads it and acts on what it says;
1. the **trade block** from `scripts/finalize.py` for the chart the user just gave.

No explanations, no commentary, no narratives, no tables beyond those two blocks.

## Scripts

All scripts are stdlib-only Python 3.8+. Run them from the repository root; `--root` means the repository root (so `--root .` works) or a trades directory, and defaults to the repository root.

```
python3 scripts/book_review.py     [--root ROOT] [--now T]
python3 scripts/finalize.py        [--root ROOT] FOLDER --side LONG|SHORT --type MARKET|LIMIT|STOP|STOP_MARKET [--price P] [--ref-price R] --interval I --chart-interval CI --tp X --sl Y  # --price for LIMIT/STOP/STOP_MARKET, --ref-price for MARKET, --interval and --chart-interval required
python3 scripts/fetch_candles.py   [--root ROOT] FOLDER [--now T] [--interval I]  # interval read from entry.interval; --interval required for legacy folders
python3 scripts/set_status.py      [--root ROOT] FOLDER NEW_STATUS [--note TEXT] [--force]
python3 scripts/exit_now.py        [--root ROOT] FOLDER --note TEXT [--now T] [--dry-run]  # stage 0 discretionary exit: PENDING -> EXPIRED, OPEN -> EXPIRED+-X.XX%
python3 scripts/resolve_expired.py [--root ROOT] [FOLDER] [--list] [--now T] [--dry-run] [--force]
python3 scripts/casebook.py        [--root ROOT] [--symbol SYM] [--side LONG|SHORT] [--type TYPE] [--limit N] [--check]
python3 scripts/registry.py        [--root ROOT] [--refresh CSV] [--list] [--check ADDRESS]   # trader registry, reference only
```

- `scripts/journal.py` is a shared module imported by every script (folder grammar, `trade.toml` reader, state machine, predicates). It is not a CLI.
- `FOLDER` and `NEW_STATUS` are positional. `NEW_STATUS` carries the percentage itself (e.g. `WIN+5.32%`); there is no `--folder`, `--to` or `--pct`.
- `set_status.py --note TEXT` appends the note to `review.md`; it is where a `CLOSE` reason is persisted.
- `exit_now.py` is the discretionary exit of stage 0 and it takes the reason with `--note` (required). It is the only thing besides `resolve_expired.py` that can grade a folder: `EXPIRED` for a pulled order, `EXPIRED±X.XX%` for a position closed at market. Do not call `set_status.py` to reach either - the result statuses are refused without the grading scripts.
- `casebook.py` prints the archive digest plus, optionally, the filtered ROWS; `--check` verifies the per-stage file contract.
- Do not reimplement, wrap, or bypass any of these. Do not pass them flags this manual does not describe.
