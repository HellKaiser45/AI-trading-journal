---
name:trading-manual
description:trading manual guidelines to follow whenever the user gives a chart or a trading related request
---

# What this journal is

Two pillars. Nothing else.

1. **The record.** Every ticket is a folder: the chart as it was read, the forecast, the
   reasoning, the numbers, and the outcome that real candles produced. That record is the
   only source of trading knowledge in this repository. It is read every run. What it
   says can change; nothing is fixed in advance.
2. **The reading and the conclave.** You look at the chart with your own eyes, you research
   outside the record, and JEV decides. The past record is evidence you feed into that
   decision - it is not a rulebook, and the decision is never "because the archive says so".

## There are no trading rules in this journal

The journal contains **no prescription about entries, targets, stops, order types, size,
timing, concurrency, or how many trades to carry**. Nothing in this file may be read as
one, and no earlier version of it binds you. Any sentence here that looks like advice is
a description of what the *record* shows, is labelled as such, and is re-derived each run
from `scripts/casebook.py` rather than remembered.

The only restriction in this repository is the **shape of the record**: folder names, file
names, field names, the scripts that write them, and the two-block reply format. A ticket
is legal when it is executable on the Aster Pro UI and correctly written down. Its levels
are the conclave's business.

## Pipeline order

The journal runs in one fixed order. Do not reorder it, and do not skip a stage because
it looks unnecessary.

0. **Book review (before anything else - before the user's chart is even read).**
   Refresh `outcome_candles.csv` for every `PENDING` / `OPEN` folder (fetch `place_at` ->
   `now`), run `python3 scripts/book_review.py`, and act on its one-word verdicts:
   `SETTLE` -> `resolve_expired.py FOLDER` then `recap.md`; `FILLED` -> the entry printed and
   the folder still says `PENDING`: `set_status.py FOLDER OPEN`; `CANCEL` -> the ticket's own
   `SL` level printed while the order was untouched: `set_status.py FOLDER EXPIRED` plus a
   one-click cancel on the UI; `KEEP` -> nothing.
   There is no clock in the journal - this review is the only thing that ever looks at a
   resting order again, and it acts on a price event, never on a time event.
1. Chart analysis, vision only, as described below.
2. Searches: news, on-chain/protocol data, derivatives positioning, macro catalysts, and recent prices.
3. Learning pass: the archive digest (`casebook.py`), the most recent recaps, and the live book.
4. Decision: JEV conclave. There is no expiry field and no clock to choose; the ticket is
   `side, type, entry, TP, SL`.
5. Finalize: record the trade(s) with `finalize.py`.
6. Settle whatever stage 0 called `SETTLE` and write its `recap.md`.

## Before pipeline
Before starting the pipeline start a new trade folder with `new_trade.py`

## 1. Chart Analysis
The user provided a chart as image, you ①extract the points into graphpoints.csv.
as precisely as you can, ②you remake the exact graph provided by the user it could be candles
or lines .

- Read charts with your own vision on the image. Nothing else is an acceptable
  instrument. See "Reading a chart with your eyes".
  No script and no OCR reads the chart. Do not sample pixels, do not calibrate the axes,
  do not trace the candles in code, and do not let code replace your read.
  This forbids *substituting* vision with code - it does not forbid *sanity-checking* it.
  Once your levels are written down from the image, cross-check the last printed close and
  the visible high/low against a kline endpoint, so a misread axis or a misidentified
  symbol is caught before it becomes a ticket.
- Never invent a number. Every price, percentage and level you write down is either
  read off the image or read off a source you fetched in stage 2.
- do not use commands to crop or else to read the image , it is loaded in your context anyway.
- Just rewrite it from memory

  Then write down what the chart measures, in these words so the record is comparable
  across trades:
  - the **Higher Timeframe (`HTF`, full visible multi-day chart) trend and slope**,
  - the **Lower Timeframe (`LTF`, final quarter of the chart) momentum and slope**,
  - the **Multi-Day Range Position (`Pos = (spot - low) / (high - low)`, from `0.00` at the chart floor to `1.00` at the chart ceiling)** and **total chart range span**,
  - key supports, resistances, VWAP/consolidation shelves, and chart patterns,
  - what you think price does next, as a path, not a sentence.
  Then draw the `chart_prediction.svg` with those findings. That forecast is what the
  record will grade you on: it is the prediction-accuracy column of this journal.

## 2. Searches
Decide what to search, why, and how (parallel, sequential, or mixed) using JEV
(`jev_decide` / `jev_screen` / `jev_verify`).

### 2A. The 5-Class Information Hierarchy
Classify every piece of research into five classes. The classes are a filing system the
record is sorted by; which class carries weight on a given chart is for the conclave to
argue.

1. **Class 1 — Positioning & Price Geometry**: Multi-timeframe klines (`15m`, `1h`, `4h`), session/multi-day VWAPs (`12h`, `24h`, `48h`, `72h`, `7d`), ATR, official cash-session close benchmarks (for stock/ETF/commodity perps), funding rates, **coin-denominated Open Interest** (never rely on USD-denominated OI alone, which falls mechanically when price drops), 24h long vs short liquidation skew, and implied volatility (`Deribit DVOL`).
2. **Class 2 — Scheduled Catalysts**: Macroeconomic calendar prints (`US Core PCE`, `CPI`, `FOMC`, `NFP`, `PMI`, `EIA Crude Inventories`), earnings dates, stock splits, futures contract roll dates, and token unlocks.
3. **Class 3 — Unscheduled Catalysts & Real-Time Wires**: breaking regulatory actions, executive/board changes, geopolitical strikes, exchange notices, and primary SEC filings (`SEC EDGAR`).
4. **Class 4 — Implied Crowd Probabilities**: real-money prediction-market odds on discrete macro, geopolitical, and weekly price-bracket outcomes (`Polymarket`, `Kalshi`).
5. **Class 5 — Structural & On-Chain Thesis**: protocol TVL, DEX volume, fee/burn revenue (`DefiLlama`), and long-horizon mechanism/protocol research (`ethresear.ch`).

Whatever you find, log it in `research_log.txt` with its class and a link; what you could
not find is logged too. A scheduled print inside a ticket's life, or the absence of one, is
a fact the conclave has to see - not a gate this document applies for it.

### 2B. Chrome Browser Research Playbook (Use Real Chrome for JS/Cloudflare-Gated Terminals)
Several high-value terminals (`Sharpe.ai`, `FinancialJuice`, `CryptoPanic`) block raw `curl` requests (`HTTP 403/429`) or serve empty client-rendered JS shells over raw HTTP, but render **100% free without login** inside the real Chrome browser tool. Use the Chrome browser with the following exact navigation and extraction rules alongside primary REST APIs (`fapi.asterdex.com`, `fapi.binance.com`, `api.llama.fi`, `efts.sec.gov`, `www.deribit.com/api/v2/public/get_volatility_index_data`, `api.elections.kalshi.com`):

1. **`Sharpe.ai` (Cross-Venue Derivatives, Liquidations, OI Delta & RWA Stock/Commodity Perps — Natively Tracks `Aster`)**:
   - *Why Chrome*: Raw HTTP gets `429` rate-limited; Chrome renders the full institutional terminal without login.
   - *Navigation quirk*: Sidebar links collapse; always navigate directly via URL (`goto <url>` + `wait 3500`):
     - `https://www.sharpe.ai/` — Cross-exchange funding rate matrix & APR carry table.
     - `https://www.sharpe.ai/market-brief` — Global Crypto + RWA Open Interest, **24h Liquidations split by Longs vs Shorts** (identifies whether the tape is a long flush or a short squeeze), Fear & Greed Index, stablecoin supply delta, and average RSI.
     - `https://www.sharpe.ai/open-interest` — Per-coin and per-exchange (`Aster`, `Binance`, `Bybit`, `Hyperliquid`, etc.) `1h`, `24h`, `7d`, and `30d` Open Interest changes.
     - `https://www.sharpe.ai/rwa-perps` — Cross-venue RWA Stock, Semiconductor, ETF, and Commodity perpetuals (`NVDA`, `SKHYNIX`, `MU`, `SOXL`, `ANT`, `SPCX`, `QQQ`, `XAU`, `CL`) funding, carry APR, and OI comparison across `Aster` and peer venues.
     - `https://www.sharpe.ai/positioning-risk` — Per-asset `0–10` **Short Pressure** and **Pump/Dump Risk** scores.

2. **`FinancialJuice` (Real-Time Macro Squawk Wire & Economic Calendar)**:
   - *URL*: `https://www.financialjuice.com/home` (`goto` + `wait 4000`).
   - *DOM extraction quirk*: The page loads asynchronously. In `document.body.innerText`:
     - **Characters `0–8,800`** contain the **Economic & Catalyst Calendar** (`Actual / Forecast / Previous` and exact UTC timestamps for `Core PCE`, `CPI`, `FOMC`, `GDP`, `PMI`, `EIA Crude`, holidays, and congressional testimonies).
     - **Characters `8,800+`** contain the **Live Real-Time Squawk Wire** (`document.body.innerText.slice(8000, 16000)`).
     - **Category Tab Filtering**: The feed tabs use `href="#"`, so switch tabs via JS `eval`:
       - **Market-Moving Red Headlines Only**: `document.querySelector('a[data-feedid="10"]').click()`
       - **Crypto Squawk Tab**: `document.querySelector('a[data-feedid="8"]').click()`

3. **`Polymarket` (Real-Money Crowd Probabilities on Macro, Geopolitics & Weekly Crypto Levels)**:
   - *Chrome URLs* (`goto` + `wait 3500`) or REST (`https://gamma-api.polymarket.com/events?limit=20&active=true&closed=false`):
     - `https://polymarket.com/economy` — Fed rate decision probabilities (bps hike/cut/hold), inflation/recession odds, and tariff/rate paths.
     - `https://polymarket.com/crypto` — Weekly and monthly BTC/ETH/SOL price-bracket touch probabilities (`↑` upper strike vs `↓` lower strike).
     - `https://polymarket.com/` — Trending cross-market and geopolitical resolution odds (e.g., Strait of Hormuz shipping normalization, corporate/CEO catalysts).

4. **`CryptoPanic` (Real-Time Crypto/Macro Aggregator & Per-Coin News Timeline)**:
   - *Why Chrome*: Public REST API returns `403` without a key and raw HTML is an empty shell; Chrome renders the full live wire and X/Twitter institutional feed (`@solidintel_x`, `@watcherguru`, `@reutersbiz`) without login.
   - *Navigation & Filter Rule*:
     - Global latest wire: `https://cryptopanic.com/` (`wait 3500`).
     - Per-coin dedicated timeline: `https://cryptopanic.com/news/<coin-slug>/` (e.g., `/news/zcash/`, `/news/uniswap/`, `/news/ethereum/`, `/news/solana/`).
     - **Never use `?filter=hot` or `?filter=rising`**, which surface stale viral posts from days or weeks ago instead of today's breaking news.

5. **`Hacker News` (Early Tech, AI & Semiconductor Catalysts)**:
   - *Chrome URL*: `https://news.ycombinator.com/` or Algolia REST API (`https://hn.algolia.com/api/v1/search_by_date?query=<TERM>&tags=story`).
   - *Use case*: Early signal for tech, AI, semiconductor (`NVDA`, `AMD`, `MU`, `SKHYNIX`, `ANT`, `OPENAI`), cybersecurity, or regulatory stories; cross-verify corporate headlines against primary IR/newsrooms or `SEC EDGAR` (`https://efts.sec.gov/LATEST/search-index?q=<TERM>`).

6. **`ethresear.ch` (Structural Ethereum & DeFi Mechanism Thesis)**:
   - *Chrome URL*: `https://ethresear.ch/` or JSON endpoint (`https://ethresear.ch/latest.json`).
   - *Use case*: Class 5 long-horizon protocol/AMM/L2 architecture context.

7. **`DefiLlama` & On-Chain Capital Flow Playbook (Free REST APIs — Zero Key Required)**:
   - **A. Chain Stablecoin Net Inflows/Outflows (Real Dollar Capital Flows — Replaces Paywalled `/bridges`)**:
     - *Endpoint*: `https://stablecoins.llama.fi/stablecoincharts/<Chain>` (where `<Chain>` is `Ethereum`, `Base`, `Arbitrum`, `Optimism`, `BSC`, `Solana`, or `Hyperliquid%20L1`).
     - *Why this metric*: because stablecoins are pegged to `$1.00`, 24h and 7d changes in `totalCirculatingUSD.peggedUSD` measure net dollar inflows and outflows entering or leaving an ecosystem (unlike USD TVL, which fluctuates mechanically with token prices). Note: `bridges.llama.fi/bridges` returns `HTTP 402` (paid tier).
     - *For `HYPEUSDT`*: `stablecoins.llama.fi/stablecoincharts/Hyperliquid%20L1` tracks the USDC margin pool bridged into Hyperliquid.
   - **B. Chain DEX Volume & Ecosystem Aggregation (`ETH Mainnet + L2s` vs `BSC` vs `Solana`)**:
     - *Endpoint*: `https://api.llama.fi/overview/dexs/<Chain>` (`Ethereum`, `Base`, `Arbitrum`, `Optimism`, `BSC`, `Solana`).
     - *ETH + L2 aggregation*: nearly half of Ethereum's DEX volume and DeFi activity executes on Layer-2s (`Base`, `Arbitrum`, `Optimism`), so when evaluating `ETHUSDT` or Ethereum DeFi tokens (`UNIUSDT`, `AAVEUSDT`) sum `Ethereum Mainnet + Base + Arbitrum + Optimism` before comparing against `BSC` (`BNBUSDT`, `CAKEUSDT`, `ASTERUSDT`) and `Solana` (`SOLUSDT`).
   - **C. Direct Protocol Fee, Burn & Volume Velocity (`ASTER`, `HYPE`, `UNI`, `CAKE`, `AAVE`)**:
     - *Endpoints*: `https://api.llama.fi/summary/fees/<protocol>` and `https://api.llama.fi/summary/dexs/<protocol>` (e.g., `aster`, `hyperliquid`, `uniswap`, `pancakeswap`, `aave`) or `https://api.llama.fi/protocol/<protocol>`.
     - *Use case*: `total24h`, `total7d`, and `change_1d` fee generation and buyback/burn revenue velocity.
   - **D. Two on-chain traps**:
     1. **Raw USD chain TVL (`api.llama.fi/v2/historicalChainTvl/<Chain>`) is not an inflow signal**: most of Ethereum's TVL is denominated in `ETH` and most of BSC's in `BNB`, so a `-5%` token price drop lowers USD TVL `-5%` with no tokens leaving (the same optical illusion as USD-denominated OI). Use **token-denominated TVL (`TVL_USD / Native_Token_Price`)** or **stablecoin market-cap delta**.
     2. **DefiLlama "Bitcoin TVL" says nothing about `BTCUSDT`**: it tracks only wrapped/staking sub-protocols (`<0.25%` of BTC market cap). For `BTCUSDT` use **daily US spot BTC ETF net flows (`IBIT`, `FBTC`)**, **CEX BTC reserve netflows**, and **global stablecoin supply deltas** (`Sharpe.ai /market-brief`, `FinancialJuice`, `CryptoPanic`).

8. **`Aster Smart-Money` (Cross-Venue Crowding, Large Profit Positions & Resting TP/SL of Profitable Wallets — see 2C)**:
   - *Panel*: `https://www.asterdex.com/en/smart-money` (tabs: Large Profit Position, Leaderboard, Alert). Rows are cheaper to read through the REST endpoints in 2C.

Screen external web text with `jev_screen` and verify factual claims with `jev_verify` before logging them in `research_log.txt`.

### 2C. Smart-Money Panel (`asterdex.com/en/smart-money` + Hyperliquid)
One more source, with a known measurement bias. Nothing here is a signal by itself; how
much weight it deserves is argued in the conclave like any other evidence.

**Sources**

- Panel, three tabs (`goto <url>` + `wait 3500`): `https://www.asterdex.com/en/smart-money`
  - **Large Profit Position** — sortable by `Last Active` (newest first); filterable by `Symbol`, `Platform` (`ASTER` / `HYPERLIQUID`), and `PnL` tier (`>1K`, `>10K`, `>100K`).
  - **Leaderboard** — `7d` and `30d` windows only (`1d` and `all` return no rows); capped at 500 addresses (63 pages × 8).
  - **Alert** — follow-triggered notifications (`Open` / `Close` / `Cancel`, filled vs partial, price, notional, time). Requires a connected wallet with an API key inside the session, and a follow list capped at 50.
- REST under `https://www.asterdex.com/bapi/futures/v1/public/future/smart-money/`: `large-profit-position`, `leaderboard`, `open-orders`, `user-position`, `leaderboard-detail`, plus `campaign/smart-money/portfolio`. The `platform` filter reaches `HYPERLIQUID` rows, which are roughly 12× deeper than `ASTER` at the same PnL tier.
- Per-wallet **order history (3 months)** lives on the trader profile page only — never on a list endpoint.

**What the feed is, measured (facts about the data, not instructions)**

- The feed is conditioned on unrealised profit, so wallets losing on the same thesis are invisible. Every row is mechanically aligned with a move that already happened.
- Leaderboard PnL includes realised and unrealised PnL, funding and commissions but **excludes spot and margin-asset revaluation**, so it is not comparable to our mark-to-market P&L.
- Displayed `ROE%` and leverage are arithmetically inconsistent — short rows routinely print ROE above the maximum achievable at the stated leverage, and rows of one symbol invert to mutually exclusive marks inside a single snapshot. Treat both fields as decoration and **never back-solve a price from ROE**.
- `Last Active` is the time since the most recent **order activity** on the position (adds, partial closes, `TP` amendments, leverage changes), **not** the position's age. A seconds-old row is normally a trim.
- Privacy / "flexible" mode removes accounts from the feed on request, and the docs state copyable traders earn fee rebates, so visibility is self-selected toward accounts that want to be seen.
- No history is published: `portfolio` returns 7 and 30 daily points only, and `1d` / `90d` / `1M` are empty.
- The same EVM key works on Aster and Hyperliquid (Aster is a Hyperliquid fork), so one address short on Aster and long on Hyperliquid is a **single** hedged bet that the panel counts as **two** profitable directional positions. Aggregate by address across venues before counting anything; identical PnL to the cent plus an identical position value at two ranks is one desk, not two votes.
- `one_sidedness = |L − S| / (L + S)` over every row of a symbol, and `fresh_share` (share of rows active under an hour), are the two summary numbers the record keeps for this source.

**What exists here that exists nowhere else**: `/open-orders` returns the resting reduce-only
`TP` / `SL` prices of large opposing wallets. They emit no notification on placement, only
on trigger, so they have to be polled. A resting order is a level - size - not a forecast,
and yours to weigh in the conclave.

**Logging**: append to `research_log.txt` for each symbol under consideration:
`one_sidedness`, wallet count, `fresh_share`, top-1 and top-4 concentration, and the
clustered open-order level.

## 3. Learning Pass & Active Book Audit
This is a mandatory two-part step. It is how the journal gets better; there is no other
mechanism, and it is never skipped.

### 3A. Read the record
1. Run `python3 scripts/casebook.py` (add `--symbol`, `--side`, `--type`, `--entry`, `--spot`,
   `--pos`, `--htf`, `--ltf` to see the record for the neighbourhood of the ticket you are
   considering). It prints counts: the archive by side, by entry type, by range position, by
   HTF/LTF sign, and the nearest settled trades to your candidate.
2. Read the last handful of `recap.md` files - especially the ones on the same symbol, or
   with the same geometry.
3. Compare your own past forecasts with what happened: `graphpoints.csv` forecast rows and
   `chart_prediction.svg` against `outcome_candles.csv`. Did the path you drew occur? Did
   your levels hold? Where does your reading systematically miss - direction, timing,
   distance, or the level itself?
4. Take the tables as evidence with their `n` attached. A bucket of four trades is an
   anecdote; the record says so and so must you, in `research_log.txt`.

What the record shows is not a rule and does not bind the next ticket. It is quoted into
the conclave with its sample size, and it may be contradicted.

### 3B. Active book audit
Stage 0 has already refreshed the book this run (`book_review.py` printed one line per
folder). Read those lines before finalizing anything new: every `PENDING` / `OPEN` folder is
live exposure the next ticket sits beside, and the symbol, side, level and status of each is
part of what the conclave is deciding about.

## 4. Decision & Conclave (JEV)
Based on all the evidence in hand:
- chart geometry (`HTF`, `LTF`, `Pos`, `Range`) and the dominant trend read
- multi-track research, with its five classes
- the archive digest and the lessons of your own past recaps (3A)
- the smart-money panel (2C)
- active book exposure (`PENDING` and `OPEN` trades)

Refine `chart_prediction.svg` and use JEV (`jev_decide`, `jev_classify`, `jev_rerank`,
`jev_verify`) to decide side, order type, entry, `TP` and `SL`.

### What the exchange can execute (mechanics, not advice)
The user executes manually on the Aster Pro Web UI order panel
(`asterdex.com/en/trade/pro/futures/<SYMBOL>`):
- **`Market`**, **`Limit`** and **`Stop Market`** each have a one-click **`☑ TP/SL`** checkbox
  (`Take Profit` + `Stop Loss`).
- **`Trailing Stop`** is a separate order tab (`Callback rate` + `Activation price` +
  `Reduce-Only`) without a `TP/SL` checkbox and **cannot** be combined into a single
  `Stop Market` order click.
- Consequently **every `LIMIT`, `MARKET`, `STOP`, or `STOP_MARKET` ticket carries explicit
  `--tp` and `--sl`** (do not combine `STOP_MARKET` with `--trail` in `finalize.py`).
- Two or more legs (a fade plus a flip at its stop, a straddle, a dispersion pair) are
  simply two folders linked with `--group` and `--role`.
- Aster publishes `timeInForce = GTC, IOC, GTX, HIDDEN` and **no `GTD`**: no order can be
  made to expire by the exchange. That is why the journal has no clock (§ Fill model).

Which of these to use, at which price, on which side, is the conclave's answer and nothing
in this file pre-empts it.

## 5. Finalize
Write the trade(s) with `finalize.py` (creating a separate folder via `new_trade.py` for
each leg of a paired setup and linking them with `--group` and `--role`).
`finalize.py` checks **only** the shape of the record - that TP and SL sit on the correct
sides of each other and of the entry, that the entry sits between them, that the datetime
is well formed, that the order is one the Aster UI can take - and prints the clean BRIEF
block on `stdout`. It has no opinion about the numbers and emits no warning about them.

## 6. Settle
Stage 0 already did this. `resolve_expired.py FOLDER` settles a folder the book review called
`SETTLE` (the bracket resolved), then you read `review.md` and write `recap.md`. Nothing is
settled because a clock says so: a folder is settled the run after its own `TP` or `SL`
printed, and a folder the review called `CANCEL` is closed as `EXPIRED` with the reason in
the note.

## Output
The message is exactly two blocks, in this order:

0. the **BOOK** block printed by `scripts/book_review.py` (one line per live `PENDING` /
   `OPEN` folder, each carrying `SETTLE` / `CANCEL` / `KEEP` / `CANDLES`) - the user reads it
   and clicks what the lines ask for;
1. the **trade block**(s) from `finalize.py` for the chart the user just gave.

No explanations, no commentary, no narratives, no tables beyond those two blocks. This is
format only: the reply says what to do, in the shape that can be acted on.

## Decision rules - JEV
if you have a skill related to jev or typesafeai - READ IT.
EVERY single decision you make explicit or implicit must be done by JEV.
the only decision you don't make using jev is deciding whether you use jev or not. YOU DO!
JEV doesn't know anything so you must provide it the necessary context for it to decide.

**There is no `NO_TRADE` option.** Presenting a riskless do-nothing branch to a decision
engine beside two risky branches selects the riskless branch by construction, which turns
the conclave into a ratifier of inaction. The candidate set is always
`{LONG ticket, SHORT ticket}` - never `{LONG, SHORT, no trade}`. If the level that makes a
setup coherent is not current price, that level is what the ticket carries; the choice of
level and of order type is the conclave's, and this document does not prefer one to
another.

**Feed JEV the counter-case.** Present the strongest opposing evidence alongside the bull
evidence for every candidate, explicitly labelled, together with the archive numbers from
3A and their sample size. A conclave returning `0.95-1.00` support on every run is a
ritual, not a check. 

## IMPORTANT
- Do not create files that are not specified by the framework into the repo.

## Folder contents

One folder per trade, named by the grammar below. Each folder holds these files:

| File | What it is |
| --- | --- |
| `chart.svg` | SVG replica of each chart image, original series in blue. |
| `graphpoints.csv` | `timestamp,close_price`, UTC. Rows up to the folder time are extracted from the chart image; rows after it are the forecast, up to the folder's review horizon. |
| `chart_prediction.svg` | The chart completed with the forecast: history blue, prediction orange/magenta from a "now" line, entry yellow, TP green, SL red, support bands light green, resistance bands light red, invalidation dashed grey. |
| `research_log.txt` | Dated findings that bear on the forecast, with links and classes; what could not be found. |
| `decision_tree.dot` | Free-form reasoning record (Graphviz); no script reads it. |
| `trade.toml` | Written by `finalize.py`; absent in IDEA and REJECTED. |
| `outcome_candles.csv` | Candles for settlement (`time,open,high,low,close`, UTC). |
| `review.md` | Written by `resolve_expired.py` at a terminal status: outcome, fill, exit, window. |
| `recap.md` | Written by the agent on every terminal folder. |

Every folder must contain `graphpoints.csv`, `chart.svg`, `chart_prediction.svg`,
`research_log.txt` and `decision_tree.dot` (`chart.svg` and the numbered variants for
each image supplied). This holds for REJECTED folders too: a documented non-trade is as
reusable as a settled one. `trade.toml`, `outcome_candles.csv` and `review.md` appear
only when the journal scripts write them, and `recap.md` is added by you on every
terminal folder. Do not add any other file.

Numbered variants exist for additional images: `chart2.svg`, `graphpoints2.csv`,
`chart_prediction2.svg`.

`research_log.txt` is append-only. Never rewrite an earlier line; add a new one with a
timestamp.

`research-logs/` run folders from research tools are git-ignored and must not be relied
on. Terminal folders are frozen. Never touch folders that have not expired.

## recap.md convention

Budget: at most 2,200 characters, aim 1,500 (~330 words). Line 2 is always
`**TL;DR**` (<= 180 characters): the status plus the single reusable verdict. No tables.
The fixed sections, exactly these headings in this order:

```markdown
# Recap — <folder name>
**TL;DR** <status> · <one reusable verdict>

`SYMBOL timeframe · SIDE TYPE entry · TP x (+a%) / SL y (−b%) · RR r · placed→settled · P(fill) f · P(TP|fill) c`

## Plan / predicted    the ticket, and the forecast path it assumed
## Why (chart input)   the measured structure that motivated it, one or two sentences
## What happened       measured from outcome_candles.csv: fill context, MFE, MAE, when each level printed
## Right / wrong       which part of the reasoning the path confirmed or refuted
## Right trade         counterfactual from the same candles: the trade those candles actually paid
## Lesson              max two numbered, falsifiable observations with the numbers that support or refute them
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
```

It is written by the agent, never by a script, and never in a PENDING/OPEN/IDEA folder.
Write it in the same run that settles the trade, immediately after `resolve_expired.py`
renames the folder. Ground every number in the folder's own files. Separate decision
quality from outcome. Any "would have" statement is a labelled counterfactual, never a
trade result. A rejected idea gets one too.

The `## Lesson` line is the only place where the journal accumulates knowledge: it is
written as something the next run could check and falsify, and it is quoted back into the
next conclave through `casebook.py` and through your own reading of recent recaps. It is a
finding about one trade, not a standing rule.

## Naming grammar

Every trade folder uses `STATUS_YYYY-MM-DDTHHMMZ_SYMBOL`:

```
PENDING_2026-10-19T0900Z_BTCUSDT
WIN+5.32%_2026-10-19T0900Z_BTCUSDT
EXPIRED-1.20%_2026-10-19T0900Z_BTCUSDT
```

- status is uppercase; the date-time is UTC, is the first evaluation moment and never
  changes across renames
- no colons, brackets or spaces; percentages have two decimals and an explicit sign for
  `WIN`, `LOSS`, `EXPIRED±`
- a colliding rename gets `-2`, `-3`, ...

Renaming happens only through `set_status.py`, which is what keeps the folder name and
`trade.toml` in agreement.

## Statuses and state machine

| Status | Meaning |
| --- | --- |
| `IDEA` | exists only while a run is in progress |
| `REJECTED` | decided not to trade; no `trade.toml` |
| `PENDING` | order placed, not filled (`LIMIT`, `STOP`, `STOP_MARKET`) |
| `OPEN` | position live (`MARKET` goes straight here) |
| `WIN+X.XX%` | TP or profitable trailing stop hit |
| `LOSS-X.XX%` | SL or negative trailing stop hit |
| `EXPIRED` | pending order never filled: either the review called `CANCEL` (the ticket's own `SL` printed while the order was untouched) or the review horizon (`place_at + 14d`) passed untouched; carries no % |
| `EXPIRED+X.XX%` / `EXPIRED-X.XX%` | legacy only: a position still unresolved at the old `expire_at`, marked at market |

The state machine:

```
IDEA    -> REJECTED
IDEA    -> PENDING -> EXPIRED
PENDING -> OPEN    -> WIN+x% | LOSS-x% | EXPIRED±x%
IDEA    -> OPEN            (MARKET fills at placement)
```

`set_status.py` rejects other transitions unless `--force`. IDEA to PENDING needs
`entry.type` in (`LIMIT`, `STOP`, `STOP_MARKET`), IDEA to OPEN needs `MARKET`, and REJECTED
folders must not contain `trade.toml`. Terminal folders (WIN*, LOSS*, EXPIRED*, REJECTED)
are frozen: only `review.md` and `recap.md` may be added.

## trade.toml

`trade.toml` is written only by `finalize.py`, never by hand.

```toml
symbol   = "BTCUSDT"
side     = "LONG"                # LONG | SHORT

[entry]
type     = "LIMIT"               # MARKET | LIMIT | STOP | STOP_MARKET
price    = 60000.0               # required for LIMIT / STOP / STOP_MARKET; omitted for MARKET

[exit]
tp       = 62000.0               # required for 1-click Aster Pro UI orders
sl       = 58500.0               # required
trail    = 1.5                   # optional legacy/post-fill TRAILING_STOP_MARKET callback rate in %

[schedule]
place_at  = 2026-10-19T09:00:00Z   # the moment the ticket was given - the only schedule field

# `cancel_at` and `expire_at` are DELETED. No new ticket carries either: a folder is
# closed by the per-run book review or by its own bracket, never by a clock. Legacy
# folders (pre-2026-12-17) still parse.

[checkmate]                      # optional checkmate combination metadata
group    = "BTC-FADE-FLIP"
role     = "FADE_LIMIT"
```

`--price` is required for `LIMIT`, `STOP`, and `STOP_MARKET`, and forbidden for `MARKET`
(though `--ref-price` may be passed to `finalize.py` on `MARKET` orders to print percentage
distances to `TP` and `SL` in the brief output without storing `entry.price` in `trade.toml`).
At least one of `--tp` or `--trail` is required alongside `--sl`, and `STOP`/`STOP_MARKET`
entries must not use `--trail` (since Aster Pro UI does not support combining a Stop Market
entry with a Trailing Stop in a single order). Datetimes look like `2026-10-19T09:00:00Z`.

## Fill model

Settlement is deterministic. `resolve_expired.py` applies one fill model to
`outcome_candles.csv`.

- Candles cover `place_at` to `now` (the run refreshes them); the candle straddling `place_at` is skipped.
- A resting order (`LIMIT`, `STOP`, `STOP_MARKET`) may fill **at any time**: nothing cancels it, so a level first touched late still fills. `MARKET` fills on placement.
- A folder is settled the run its bracket resolves, however early; an untouched order is called stale only at `place_at + 14d` (the review horizon, `REVIEW_DAYS` in `stats.py`), and a legacy folder keeps its own `expire_at`.
- `LIMIT` fills at the limit price on the first candle that touches it (`low <= price` for
  `LONG`, `high >= price` for `SHORT`).
- `STOP` and `STOP_MARKET` trigger and fill at the stop price on the first candle that
  reaches it in the breakout direction (`high >= price` for `LONG`, `low <= price` for `SHORT`).
- Never touched by the horizon: `PENDING` becomes `EXPIRED` (also the status of an order the review called `CANCEL`). `MARKET` fills at the open of the first candle.
- After the fill, `TP` and `SL` fill at their level on touch (and if `trail` is set, a
  trailing stop tracks the favorable extreme after fill and triggers on a `trail%` pullback).
  A candle touching both `SL` and `TP` is a `LOSS`. In the candle where a pending order fills,
  only `SL` counts.
- Neither touched: `EXPIRED±x.xx%` at the close of the last candle before the horizon (an unresolved position at the review horizon, not a managed exit).
- A filled `PENDING` folder is renamed twice (`PENDING` to `OPEN`, then to the result).

The model is all-or-nothing: no fees, no funding, no slippage, no partial fills.

## Metrics

- Per-trade %: LONG `(exit - entry) / entry * 100`; SHORT `(entry - exit) / entry * 100`.
- Aggregate: arithmetic sum of all terminal %, no compounding.
- Win rate = WIN / (WIN + LOSS); `EXPIRED±%` counted separately; REJECTED excluded.
- `stats.py --check` exits non-zero if an IDEA folder remains or a PENDING/OPEN folder
  has no `trade.toml`.

Read the metrics sceptically. A headline win rate on a handful of trades means very
little, and the learning pass should say so rather than draw a conclusion.

## Counterfactual requirement (non-negotiable)

Every `EXPIRED` folder must record `counterfactual_r`: from `outcome_candles.csv`, how far
the planned move actually travelled past the unfilled entry. An unfilled setup is **not** a
neutral non-event - an avoided loss and a forgone win are both real, and only one of them
costs money. Record it every time; "no fill" is a result, not an absence of one.

`scripts/casebook.py` counts these alongside the fills, so the record shows what unfilled
orders did rather than only what filled ones did.

## Scripts

All scripts are stdlib-only Python 3.8+. Run them from the repository root.

```
scripts/new_trade.py [--root ROOT] SYMBOL
scripts/finalize.py FOLDER (--reject REASON | --side S --type T [--price P] [--ref-price R] [--tp X] --sl Y [--trail R] [--place-at T] [--group G] [--role R])
scripts/book_review.py [--root ROOT] [--now T]
scripts/resolve_expired.py [--root ROOT] (--list | FOLDER [--now T] [--dry-run])
scripts/set_status.py [--root ROOT] FOLDER NEW_STATUS [--force]
scripts/stats.py [--check] [ROOT]
scripts/casebook.py [--root ROOT] [--symbol SYM] [--side S] [--type T] [--entry P] [--spot S] [--pos F] [--htf F] [--ltf F] [--limit N]
```

- `finalize.py` takes the decision as parameters, checks the numbers are well formed (TP
  and SL on the right sides of each other and of the entry, valid datetimes, Aster Pro UI
  order compatibility), writes `trade.toml`, renames the folder, and prints a clean BRIEF
  block to `stdout`. It enforces format and nothing else.
- `resolve_expired.py` decides the outcome deterministically from `outcome_candles.csv`:
  it refuses candles that do not cover the whole window or have holes longer than 4
  steps; prefer 1m or 5m candles.
- `book_review.py` prints the BOOK block and one verdict word per live folder.
- `casebook.py` prints the archive as counts: by side, by entry type, by range position, by
  `HTF` / `LTF` sign, the symbol's own record, and the nearest settled trades to a
  candidate feature vector. It writes nothing, judges nothing, and recommends nothing.
- `stats.py` prints the per-trade table, status counts, the arithmetic metrics, per-side
  placement counts and per-symbol subtotals.

Do not reimplement, wrap, or bypass any of these. Do not pass them flags this manual
does not describe.

## Out of scope

- Live execution, order routing, broker connections, position management.
- Dollar capital allocation across accounts.
- Tax, accounting and reporting formats.
