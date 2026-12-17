---
name:trading-manual
description:trading manual guidelines to follow whenever the user gives a chart or a trading related request
---

## Pipeline order

The journal runs in one fixed order. Do not reorder it, and do not skip a stage because
it looks unnecessary.

0. **Book review (before anything else - before the user's chart is even read).**
   Refresh `outcome_candles.csv` for every `PENDING` / `OPEN` folder (fetch `place_at` ->
   `now`), run `python3 scripts/book_review.py`, and act on its one-word verdicts:
   `SETTLE` -> `resolve_expired.py FOLDER` then `recap.md`; `FILLED` -> the entry printed and
   the folder still says `PENDING`: `set_status.py FOLDER OPEN`; `CANCEL` -> the ticket's own
   `SL` level printed while the order was untouched, so the setup is void:
   `set_status.py FOLDER EXPIRED` plus a one-click cancel on the UI; `KEEP` -> nothing.
   There is no clock in the journal - this review is the only thing that ever looks at a
   resting order again, and it acts on a price event, never on a time event.
1. Chart analysis, vision only, as described below.
2. Searches: news, on-chain/protocol data, derivatives positioning, macro catalysts, and recent prices.
3. Learning pass over settled recaps, pre-trade chart geometry (`HTF`, `LTF`, `Pos`, `Range`), and active book exposure.
4. Decision: JEV conclave over trend alignment, execution mode (Near-Market `LIMIT`, `MARKET`, or `STOP_MARKET`), volatility-scaled structural `SL` and interior-scaled `TP`, Checkmate structure, and go or reject. There is **no expiry to choose any more**; the ticket is `side, type, entry, TP, SL`.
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

  Then do a thorough chart analysis to find:
  - the **Higher Timeframe (`HTF`, full visible multi-day chart) trend and slope**,
  - the **Lower Timeframe (`LTF`, final quarter of the chart) momentum and slope**,
  - the **Multi-Day Range Position (`Pos = (spot - low) / (high - low)`, from `0.00` at the chart floor to `1.00` at the chart ceiling)** and **total chart range span**,
  - key supports, resistances, VWAP/consolidation shelves, and chart patterns.
  Then draw the `chart_prediction.svg` with those findings.

## 2. Searches
Define and approve what to search, why, and how (parallel, sequential, or mixed) using our decision engine JEV (`jev_decide` / `jev_screen` / `jev_verify`).

### 2A. The 5-Class Information Hierarchy & Initiate-vs-Veto Rule
Separate every piece of research into five distinct classes:
1. **Class 1 — Positioning & Price Geometry (Continuous, Highest Signal-to-Noise)**: Multi-timeframe klines (`15m`, `1h`, `4h`), session/multi-day VWAPs (`12h`, `24h`, `48h`, `72h`, `7d`), ATR envelope, official cash-session close benchmarks (for stock/ETF/commodity perps), funding rates, **coin-denominated Open Interest** (never rely on USD-denominated OI alone, which falls mechanically when price drops), 24h long vs short liquidation skew, and implied volatility (`Deribit DVOL`).
2. **Class 2 — Scheduled Catalysts (Known Volatility Windows)**: Macroeconomic calendar prints (`US Core PCE`, `CPI`, `FOMC`, `NFP`, `PMI`, `EIA Crude Inventories`), earnings dates, stock splits, futures contract roll dates, and token unlocks.
3. **Class 3 — Unscheduled Catalysts & Real-Time Wires**: Breaking regulatory actions, executive/board changes, geopolitical strikes, exchange notices, and primary SEC filings (`SEC EDGAR`).
4. **Class 4 — Implied Crowd Probabilities**: Real-money prediction-market odds on discrete macro, geopolitical, and weekly price-bracket outcomes (`Polymarket`, `Kalshi`).
5. **Class 5 — Structural & On-Chain Thesis**: Protocol TVL, DEX volume, fee/burn revenue (`DefiLlama`), and long-horizon mechanism/protocol research (`ethresear.ch`).

**The Initiate-vs-Veto Rule**:
- **Initiating & Level-Anchoring (`Classes 1 & 2`)**: Entry timing, order type (`Near-Market LIMIT`, `MARKET`, or `STOP_MARKET`), and structural `TP`/`SL` placement must always be anchored in **Class 1** price/positioning geometry and **Class 2** scheduled catalyst windows.
- **Vetoing, Confirming & Sizing (`Classes 3, 4 & 5`)**: Headlines, crowd probabilities, and long-term thesis narratives must **never** be used to chase a counter-structural trade when Class 1 positioning contradicts them; use Classes 3–5 to **veto** dangerous setups (e.g., an unexpected CEO reinstatement or regulatory probe invalidating a thesis), **confirm** breakout triggers (`STOP_MARKET`), or **widen/select** the right Checkmate structure.

- **Class 2 is also a hard veto, not only an anchor.** A scheduled print inside the ticket's own life - from its `place_at` until its bracket resolves; there is no expiry to bound it any more, so assume the position can live for days - (`FOMC`, `CPI`, `NFP`, `PCE`, earnings, unlock, contract roll, cash-session open) **blocks placement by default**. Resolve it in one of three ways: close the position before the print, widen `SL` outside the print's typical range, or rest the entry so it only triggers afterwards. The archive contains a ticket whose own plan named `FOMC + CPI` and which was placed `4h30m` before the print regardless, then stopped at the cash open; and a second ticket that crossed an unflagged `NFP` print and won by luck. Measured value of the gate is small (`+0.7R` per 1,000 fills) - it is a **floor that removes account-ending tails, not an edge**.
- **Volume confirmation is a hypothesis, not yet a rule.** A flush printing `>= 2x` the 20-day median volume marks a liquidation cascade rather than drift (the December slide printed `137.9B` against the November flush's `60.7B`). It has a strong story and it has **not** been measured in the replay, so it may inform the read but may not gate a ticket on its own.

**The smart-money crowding layer (2C) sits outside all five classes and is veto-only.** It is never an initiating or level-anchoring source on its own; Class 1 geometry and Class 2 windows still start every trade.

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
   - *Use case*: Fastest early-warning signal for major tech, AI, semiconductor (`NVDA`, `AMD`, `MU`, `SKHYNIX`, `ANT`, `OPENAI`), cybersecurity, or regulatory stories; always cross-verify corporate headlines against primary IR/newsrooms or `SEC EDGAR` (`https://efts.sec.gov/LATEST/search-index?q=<TERM>`).

6. **`ethresear.ch` (Structural Ethereum & DeFi Mechanism Thesis)**:
   - *Chrome URL*: `https://ethresear.ch/` or JSON endpoint (`https://ethresear.ch/latest.json`).
   - *Use case*: Class 5 long-horizon protocol/AMM/L2 architecture context; never use as a short-term trade trigger.

7. **`DefiLlama` & On-Chain Capital Flow Playbook (Free REST APIs — Zero Key Required)**:
   - **A. Chain Stablecoin Net Inflows/Outflows (Real Dollar Capital Flows — Replaces Paywalled `/bridges`)**:
     - *Endpoint*: `https://stablecoins.llama.fi/stablecoincharts/<Chain>` (where `<Chain>` is `Ethereum`, `Base`, `Arbitrum`, `Optimism`, `BSC`, `Solana`, or `Hyperliquid%20L1`).
     - *Why this is the #1 on-chain flow metric*: Because stablecoins are pegged to `$1.00`, 24h and 7d changes in `totalCirculatingUSD.peggedUSD` measure **true net dollar inflows and outflows** entering or leaving an ecosystem (unlike USD TVL, which fluctuates mechanically with token prices). Note: `bridges.llama.fi/bridges` returns `HTTP 402` (paid tier), so always use `stablecoincharts/<Chain>` for free cross-chain capital flow tracking.
     - *Special edge for `HYPEUSDT`*: Querying `stablecoins.llama.fi/stablecoincharts/Hyperliquid%20L1` directly tracks the live USDC margin pool bridged into Hyperliquid.
   - **B. Chain DEX Volume & Ecosystem Aggregation (`ETH Mainnet + L2s` vs `BSC` vs `Solana`)**:
     - *Endpoint*: `https://api.llama.fi/overview/dexs/<Chain>` (`Ethereum`, `Base`, `Arbitrum`, `Optimism`, `BSC`, `Solana`).
     - *Mandatory ETH + L2 Aggregation Rule*: Nearly half of Ethereum's DEX volume and DeFi activity executes on Layer-2s (`Base`, `Arbitrum`, `Optimism`). When evaluating `ETHUSDT` or Ethereum DeFi tokens (`UNIUSDT`, `AAVEUSDT`), **always sum `Ethereum Mainnet + Base + Arbitrum + Optimism`** stablecoin netflows and DEX volumes rather than looking at Mainnet in isolation, and compare that aggregate against `BSC` (`BNBUSDT`, `CAKEUSDT`, `ASTERUSDT`) and `Solana` (`SOLUSDT`) to identify relative-strength dispersion pairs (`Setup E`).
   - **C. Direct Protocol Fee, Burn & Volume Velocity (`ASTER`, `HYPE`, `UNI`, `CAKE`, `AAVE`)**:
     - *Endpoints*: `https://api.llama.fi/summary/fees/<protocol>` and `https://api.llama.fi/summary/dexs/<protocol>` (e.g., `aster`, `hyperliquid`, `uniswap`, `pancakeswap`, `aave`) or `https://api.llama.fi/protocol/<protocol>`.
     - *Use case*: Tracks `total24h`, `total7d`, and `change_1d` fee generation and buyback/burn revenue velocity directly backing perp and DEX governance tokens.
   - **D. The Two On-Chain Traps to Avoid**:
     1. **Never Use Raw USD Chain TVL (`api.llama.fi/v2/historicalChainTvl/<Chain>`) as an Inflow/Outflow Signal**: Because most of Ethereum's TVL is denominated in `ETH` and most of BSC's TVL is denominated in `BNB`, a `-5%` token price drop causes USD TVL to fall `-5%` even when zero tokens left the chain (the exact same optical illusion as USD-denominated Open Interest). Always compute **Token-Denominated TVL (`TVL_USD / Native_Token_Price`)**—or use **Stablecoin Market Cap Delta**—to verify whether real tokens are entering or exiting DeFi contracts.
     2. **Do Not Use DefiLlama "Bitcoin TVL" to Trade `BTCUSDT`**: DefiLlama's Bitcoin chain TVL only tracks wrapped/staking sub-protocols (`<0.25%` of BTC market cap). For `BTCUSDT`, measure capital inflows/outflows via **Daily US Spot BTC ETF Net Inflows/Outflows (`IBIT`, `FBTC`, etc.)**, **CEX BTC Reserve Netflows**, and **Global Stablecoin Supply Deltas** (sourced via `Sharpe.ai /market-brief`, `FinancialJuice`, and `CryptoPanic`).

8. **`Aster Smart-Money` (Cross-Venue Crowding, Large Profit Positions & Resting TP/SL of Profitable Wallets — see 2C)**:
   - *Panel*: `https://www.asterdex.com/en/smart-money` (tabs: Large Profit Position, Leaderboard, Alert). Renders over raw HTTP but the rows are easier and cheaper to read through the REST endpoints listed in 2C.
   - *Use case*: crowding veto, resting-order level sourcing, and watchlist shortlisting. Never initiation.

Screen external web text with `jev_screen` and verify factual claims with `jev_verify` before logging them in `research_log.txt`.

### 2C. Smart-Money Crowding Layer (`asterdex.com/en/smart-money` + Hyperliquid)

A crowding **filter**, not a signal feed. It may veto a setup, cut its size, or supply a structural level. It may **never** initiate a ticket.

**Sources**

- Panel, three tabs (`goto <url>` + `wait 3500`): `https://www.asterdex.com/en/smart-money`
  - **Large Profit Position** — sortable by `Last Active` (newest first); filterable by `Symbol`, `Platform` (`ASTER` / `HYPERLIQUID`), and `PnL` tier (`>1K`, `>10K`, `>100K`).
  - **Leaderboard** — `7d` and `30d` windows only (`1d` and `all` return no rows); capped at 500 addresses (63 pages × 8).
  - **Alert** — follow-triggered notifications (`Open` / `Close` / `Cancel`, filled vs partial, price, notional, time). Requires a connected wallet with an API key inside the session, and a follow list capped at 50.
- REST under `https://www.asterdex.com/bapi/futures/v1/public/future/smart-money/`: `large-profit-position`, `leaderboard`, `open-orders`, `user-position`, `leaderboard-detail`, plus `campaign/smart-money/portfolio`. The `platform` filter reaches `HYPERLIQUID` rows, which are roughly 12× deeper than `ASTER` at the same PnL tier.
- Per-wallet **order history (3 months)** lives on the trader profile page only — never on a list endpoint.

**Measured disqualifiers (structural — do not re-derive them per run)**

- The feed is conditioned on unrealised profit, so wallets losing on the same thesis are invisible. Every row is mechanically aligned with a move that already happened.
- Leaderboard PnL includes realised and unrealised PnL, funding and commissions but **excludes spot and margin-asset revaluation**, so it is not comparable to our mark-to-market P&L.
- Displayed `ROE%` and leverage are arithmetically inconsistent — short rows routinely print ROE above the maximum achievable at the stated leverage, and rows of one symbol invert to mutually exclusive marks inside a single snapshot. Treat both fields as decoration and **never back-solve a price from ROE**.
- `Last Active` is the time since the most recent **order activity** on the position (adds, partial closes, `TP` amendments, leverage changes), **not** the position's age. A seconds-old row is normally a trim.
- Privacy / "flexible" mode removes accounts from the feed on request, and the docs state copyable traders earn fee rebates, so visibility is self-selected toward accounts that want to be seen.
- No history is published: `portfolio` returns 7 and 30 daily points only, and `1d` / `90d` / `1M` are empty.

**The three sanctioned uses**

- **A. Crowding veto (Stage 4 gate)**: query `large-profit-position` for the target symbol on both `ASTER` and `HYPERLIQUID` at the `PNL_10K` tier. Compute `one_sidedness = |L − S| / (L + S)` over every row and `fresh_share` (share of rows with `lastActionTime` under 1h). If the intended side is the crowded side and `fresh_share < 0.30`, cut size by half or stand down. The congestion this detects is usually a book entered far beyond spot and already deep in the money, which is squeeze fuel, not confirmation.
- **B. Level sourcing**: poll `/open-orders` for the two or three largest opposing wallets. Their resting reduce-only `TP` / `SL` prices are real future supply and demand that exist nowhere else in the stack, and are valid interior `TP` magnets (`0.70×–0.75×` scaling still applies) or a reason to widen `SL` outside them. `TP` / `SL` orders emit **no notification on placement**, only on trigger, so they must be polled. **A resting whale order is a level, not a forecast.** Its value is local supply and demand - where a large passive exit sits, and what becomes possible once it is absorbed. Its mere existence predicts nothing; the tradable event is the fill and the absorption. Do not short a price because a big `TP` rests there, and do not read a `139%`-away-from-spot target as a short-term direction call.
- **C. Shortlist for scoring**: sort by `Last Active`, keep rows newer than 15 minutes, then open each profile and require (i) that the position value grew rather than shrank, and (ii) 3 months of order history showing positive expectancy before the address enters any watchlist at all. Never quote one whale as consensus.

**Cross-venue block**

- The same EVM key works on Aster and Hyperliquid (Aster is a Hyperliquid fork), so **aggregate by address across venues before counting anything**.
- The primary value is subtractive: one address short on Aster and long on Hyperliquid is a single basis or hedge, and the panel counts it as **two** profitable directional positions — a systematic ~2× inflation of apparent agreement in any large directional move. Dedupe first.
- Duplicate operators are directly visible: identical PnL to the cent plus an identical position value at two ranks is one desk, not two votes.
- Cross-venue divergence in one-sidedness is a genuine dislocation signal: it says who is carrying inventory where.

**Mandatory logging (the only path from veto to sizing)**

Append to `research_log.txt` for each symbol under consideration: `one_sidedness`, wallet count, `fresh_share`, top-1 and top-4 concentration, and the clustered open-order level. **Promotion from veto-only to size-affecting requires 30 days × 40–60 symbols showing crowding beating a coin flip on forward 24h/72h cross-sectional relative return at real n.** Until that test clears, this layer vetoes and never initiates.

## 3. Learning pass & Active Book Audit
This is a mandatory two-part step.

### 3A. Settled Trades Review & The 5 Empirical Gain Multipliers
Review settled `recap.md` files and enforce the journal's five backtest-proven gain multipliers (scaling all levels to the specific instrument's measured chart range and volatility structure):

1. **Pre-Trade Range-Position Filter & The Falling-Knife Breakdown Flip (`Lever #1`)**:
   - Compute the pre-trade geometry from `graphpoints.csv`: full-chart trend (`HTF`), final-quarter momentum (`LTF`), and range position (`Pos` in `[0.00, 1.00]`).
   - **Never buy the top of a multi-day range (`LONG` when `Pos > 0.80`)**: Historical journal backtests prove that buying minor dips in the top quintile of a multi-day chart range results in `0%` wins and immediate mean-reversion losses.
   - **Never catch a falling knife with a passive `LONG LIMIT`** when `HTF` and/or `LTF` are declining (`LTF < 0%` or `HTF` in a one-way downtrend), unless price has just completed a deep multi-day capitulation flush at the very bottom of the range (`Pos <= 0.05`) confirmed by coin-denominated OI washout, volume climax, and a wide multi-ATR envelope stop.
   - **Flip Fragile Floors Into Breakdown `SHORT STOP_MARKET` Triggers (and Fragile Ceilings Into Breakout `LONG STOP_MARKET` Triggers)**: When an asset in an `HTF` downtrend is pressing on a weak support shelf (or rolling over from an exhausted `LTF` spike at the top of the range), do **not** place a passive `LONG LIMIT` at the support shelf. Instead, place a **`SHORT STOP_MARKET`** trigger just below that fragile support floor so you capture the breakdown cascade when the floor gives way (and symmetrically, place a **`LONG STOP_MARKET`** above a fragile resistance ceiling in an `HTF` uptrend).

2. **Near-Market Execution on Aligned Trend Setups (`Lever #2 — Defeating Adverse Selection`)**:
   - Historical journal data proves that passive `LIMIT` orders placed far from spot (`> 0.8%–6.0%` away) miss `~44%` of winning trend moves while still filling `100%` of losing moves.
   - When `HTF` and `LTF` are aligned (or an `LTF` pullback has already stalled at the `HTF 48h–72h VWAP` shelf), quote your **`LIMIT` entry on the immediate bid/ask edge very close to spot** (or use `MARKET`) so you get a **high but not certain** fill rate with low adverse selection and without paying thin-book taker slippage.
   - **A near-market limit is still a limit and can still miss.** Never describe a limit entry as guaranteeing participation. If the read is strong enough that a non-fill would be unacceptable, use `MARKET`; if it is not, a limit is honest and the non-fill is a real cost you must book (see the counterfactual requirement below).
   - **The order type follows the event you are waiting for, never a preference.** Waiting for price to *come back to you* (fading a bounce) is a `LIMIT`. Waiting for price to *go through a level* (joining a break) is a `STOP_MARKET`. Never use a limit to catch a breakout, never use a stop to catch a pullback.
   - **Nothing will cancel a resting order, so only place orders that are harmless when they rest (`no-hands`).** A `STOP_MARKET` that never triggers costs `$0` forever. A `LIMIT` that never fills waits, and fills later *because the level failed*. Quantified on the 37 `LIMIT` fills of this archive: `-12.02R` against `+13.63R` for the 17 `STOP_MARKET` fills, with the loss concentrated between `0.5%` and `1.5%` from spot (`-8.08R`) - so **`STOP_MARKET` is the default, `MARKET` is allowed at a shelf, and a passive `LIMIT` is allowed only within `0.30 × ATR14(1h)` of spot**. The `0.3%` of price that used to stand here was an accident of the sample: one `ATR14(1h)` is `0.69%` at p25, `1.16%` at the median and `1.66%` at p75 on this archive, so the ATR rule is `0.21%–0.50%` - looser on the alts, tighter on BTC. The break is at **distance**, not at whether the level is a real shelf: on the 37 `LIMIT` fills, the `12` inside `0.30 × ATR` returned `+0.43R`, the `15` at `0.30–1.0 × ATR` returned `-10.09R`, the `6` at `1.0–1.5 × ATR` `+1.64R` and the `4` beyond `1.5 × ATR` `-4.00R`; and the `22` far fills sitting on a 3+-touch prior-72h shelf returned `-12.17R` at `18%` win. **A shelf does not rescue a distant limit.** A setup that is only coherent at a far shelf is not a `LIMIT` ticket - it is a `STOP_MARKET` beyond the pivot, or the other side of the conclave.

3. **Multi-Timeframe Conflict Resolution via `STOP_MARKET` Re-Alignment Triggers (`Lever #3 — HTF = Compass, LTF = Trigger`)**:
   - **Higher Timeframe (`4H / 1D`, `48h–72h VWAP` slope & structure)** sets the directional bias and the true invalidation envelope (`SL`). Never chase a Lower Timeframe counter-trend impulse against the Higher Timeframe trend.
   - **When `LTF` Is Actively Expanding Against `HTF` (Counter-Bounce in Progress)**: If `HTF` is bearish but the final quarter of the chart (`LTF`) is actively ripping upward (or `HTF` is bullish and `LTF` is actively dumping), **never step in front of the accelerating `LTF` wave with a passive or near-market `LIMIT` order**. Instead, place a **`STOP_MARKET`** trigger in the `HTF` direction just beyond the `LTF` higher-low/lower-high pivot (just below spot for a short, or just above spot for a long). If the `LTF` counter-move keeps running against the `HTF` trend, your `STOP_MARKET` **never fills (`$0` loss)**; it only triggers the moment the `LTF` counter-bounce breaks down and re-aligns with the `HTF` trend.

4. **Volatility-Scaled Structural Envelope Stop (`Lever #4 — Never Inside Noise`)**:
   - Place `SL` strictly **outside the pivot that invalidates the setup** - the swing point whose break means the thesis is dead. **The pivot sets the stop; `ATR14` is a sanity band read after the fact.** On the 56 archive fills: stops under `1.5 × ATR` returned `-3.55R` (`9` fills), `1.5–2.5 × ATR` `+2.13R` (`20`), `2.5–4 × ATR` `+5.32R` (`13`), `>= 4 × ATR` `-1.45R` (`14`). The band is therefore **`1.5–4 × ATR`**, not `1.5–2.5 × ATR`, and the binding constraint is the pivot, not the multiple. **"The ATR is already used up" - i.e. the invalidating pivot sits beyond `4 × ATR` - does not mean squeeze the stop and does not mean skip the level: it means this entry is at the wrong price. Move the entry (a `STOP_MARKET` closer to the pivot) or take the other side of the conclave. `ATR` is a ruler, not a magnet.**
   - **The multi-day range extreme is not a stop anchor either.** On the same 56 fills the `19` stops placed beyond the prior-72h high/low returned `-1.66R` at `38.9%` win against `+4.11R` at `48.6%` for the `37` stops held inside that range. If the entry is already at or under the multi-day low there is no floor to hide behind: the invalidation pivot is the last lower-high, and the stop belongs just past that.
   - **Do not size the stop off the multi-day chart range.** A stop outside "the full multi-session overshoot and wick envelope" measures `~4.6 × ATR` on average and, paired with Lever #5's interior target, forces a realised Reward-to-Risk of `~0.65` by construction - which needs a `61%` win rate just to break even. In the 1,000-trade replay the `607` setups whose stops sat `>= 4 × ATR` out produced `-33.3R`, while the `358` at `2.5–4 × ATR` and the `33` at `1.5–2.5 × ATR` were both positive. **The envelope was the leak.**
   - Even when entering via `MARKET` or a `Near-Market LIMIT` close to spot, **keep `SL` behind the invalidating pivot** - never shift `SL` into mid-air noise just because entry is closer to spot.
   - **Reward-to-Risk is an output check, never an input constraint.** Compute `R:R` from the coherent trio (entry at the inflection, `SL` beyond the invalidating pivot, `TP` at the interior magnet) and then read it. `R:R < 1.0` means the **entry** sits too far from its own invalidation - move the entry, or rest an anticipatory order at the level where the geometry works. Never widen `TP` past the interior magnet to manufacture a number, and never squeeze `SL` into noise to do the same. Those are the same error with opposite signs.

5. **Interior Target Scaling (`0.70×–0.75×` of Outer Structure) & Full Multi-Session Horizon (`Lever #5`)**:
   - **Interior Target Scaling (`TP`)**: Never place `TP` on an outer wick extreme that has already rejected price. Scale `TP` inward to **`~70%–75%` of the distance to the outer structural extreme** (anchoring at a high-traffic interior magnet such as the `12h/24h/72h VWAP`, Volume Point of Control, or official cash-session close benchmark). Across historical journal trades, interior target scaling converts near-miss `EXPIRED+%` give-backs into full `WIN`s.
   - **No clocks: the bracket is the exit (`no-hands` rules, measured on the 75 terminal orders of Oct–Dec 2026).** `cancel_at` is deleted and `expire_at` is deleted with it: a new `trade.toml` carries `place_at` only (legacy folders still parse). What replaces the clock is the **per-run book review** (stage 0) - every run, `book_review.py` reads the live folders and calls `SETTLE` / `CANCEL` / `KEEP`. `CANCEL` is the one action with a trigger, and it is a **price event, never a time event**: an untouched order is void the moment the ticket's own `SL` level prints. On the archive `8` such orders filled later and lost `6` of `8` (`-5.77R`), while the `4` untouched orders whose `SL` never printed filled later and won `3` of `4` (`+4.68R`), and the remaining `7` never filled at all (`$0`). Settlement is the first touch of `TP` or `SL`, however long it takes; `EXPIRED±%` survives only for a position still unresolved at the horizon, marked at market. Measured: `46` of `56` fills resolved on their own inside the journal's own window and the clock only ever touched the `10` that had not - turning `4` wins / `5` losses / `1` open into ten rows of ±% that overstated the book by `+10.7pp` (one `+4.01%` booking was a `-16.03%` stop in reality). Aster publishes `timeInForce = GTC, IOC, GTX, HIDDEN` and **no `GTD`**, so a resting clock cannot be delegated to the exchange: it is a manual action, and manual actions do not happen. `MARKET` entries carry no `cancel_at` - they fill on placement.
   - **No tight early trailing choke**: do not attach tight trailing stops (`1%–1.5%`), which get shaken out by normal intraday noise long before `TP` is reached.
   - **No ladder, no breakeven stop, no trailing stop, no "close now".** The ticket carries only what one Aster Pro bracket takes: side, order type, entry, `TP`, `SL`. `resolve_expired.py` already replays a pure two-level bracket, so the ladder was never in the recorded P&L - it was advice nobody executed. Measured on the same `56` fills: half-size take-profit at `50%` of the `TP` distance plus the runner's stop at entry *raised* the win rate to `58.2%` and returned `-0.82R` against `+2.48R` for the plain bracket, truncating `8` winners (`XRP +7.77% -> +1.94%`, `ETH +6.89% -> +1.72%`, `ASTER +15.70% -> +11.77%`, `UNI +5.01% -> +1.25%`). Deleting it is `+3.3R`, not a concession to an absent operator.
   - **The order type must be self-expiring, because nothing will be cancelled: `STOP_MARKET` is the default.** `MARKET` is allowed at a shelf; a passive `LIMIT` only within `0.3%` of spot (a bid/ask-edge proxy). An unfilled stop costs `$0` forever and needs no clock; an unfilled limit eventually fills *because the level failed*. Measured: `LIMIT` `37` fills returned `-12.02R` (`LONG` `-7.72R` at `26%` win, `SHORT` `-4.30R` at `33%`; `0.5%–1.5%` from spot `-8.08R`, `>1.5%` `-3.64R`, `<0.5%` `-0.31R`), while `STOP_MARKET` `17` fills returned `+13.63R` at `69%` win and `MARKET` `+0.90R`; `19` orders left resting live instead of cancelled cost `-0.055R` each (`-1.04R` total), which is the price of deleting the cancel clock.
   - **Target = `0.70–0.75 ×` the interior magnet, and never stretch it back out.** Anchor the interior magnet as above, then scale it in to `0.70–0.75 ×` its own distance from entry so the bracket resolves on its own. Measured on the 56 fills with the target at `k ×` the planned distance (bracket to resolution, no clock, no ladder): `k=0.60 +2.18R`, `0.65 +4.28R`, `0.70 +6.38R`, `0.75 +8.48R`, `0.80 +2.29R`, `0.90 +3.40R`, `1.00 +2.45R`, `1.10 +2.85R`. That is a **plateau from `0.60` to `0.75`, not a magic constant**, and it is exactly the same rule as a **`1.5–1.75 × R`** target (`+5.30R` / `+5.80R`), which needs no reference to the planned `TP` at all. Leave-one-out over the 56 fills re-picks `k=0.75` every single time and never once picks `1.00` (`+8.48R` vs `+2.45R`); inside the window the median MFE is `0.80 ×` the planned `TP`, only `45%` of fills reach `1.0 × TP`. `ATR`-denominated targets are the one family that does **not** work (`0.75–1.5 × ATR` all negative, `+2.78R` only from `2.5 × ATR` up). `STOP_MARKET` + `MARKET` entries under the `0.70` rule: `19` fills, `15` win, `+9.54R`, `+51.38%`.
   - **The stop carries the whole risk.** Nothing closes the position early any more, so the `SL` distance *is* the worst case. The pivot sets the stop inside the `1.5–4 × ATR` band, never widened "to give it room": stops under `2%` from entry returned `-8.85R` over `23` orders, the `>= 6%` bucket owns the archive's single worst trade (`-16.03%`), and widening the archive's own stops from `1.0x` to `1.5x` fades the R sum from `+2.51R` to `-1.39R`.
   - **Expiry is a review, not an exit.** The recap reports the resolution moment and the resolution latency, and states what the old clock would have booked as a labelled counterfactual.
   - **Falsification & Corporate-Action Gates**: Verify sequence (`t_extreme < t_fill`), market-entry control, horizon stability (`24h/48h/72h`), and veto any ticker within `72h` of a stock split or futures contract roll.

### 3B. Active Book & Correlation Audit
Stage 0 has already refreshed this book this run (`book_review.py` printed one line per folder). Read those lines before finalizing anything new:
- **Same-direction concurrency limit: `2` per correlation group.** This is **not** a cap on how many trades the book may carry - it is a cap on how many express the *same* directional bet, because a single macro squeeze fills and wipes out all correlated tickets simultaneously. In the 1,000-trade replay, removing this limit cost `+13.2R`: `26.7%` of setups were blocked and the win rate was unchanged (`61.9% -> 62.0%`), i.e. the blocked trades were pure loss. Cross-asset and cross-class pairs (Setup E) do not consume this budget.
- **Post-liquidation cooldown (regime state).** After a flush of `>= $1B` of long liquidations in `24h` with funding flipped negative, the tape is in cascade-reversal state: no **new continuation** entry in either direction for `6h`. The reclaim long is allowed; the breakdown chase is not. This one rule covers the worst cluster in the archive - four shorts placed `09:46Z–11:47Z` on 2026-11-21, after a `$2.4B` flush and inside a `$400M+` short-covering wave, all stopped within `60` minutes into a `+9.0%` reversal day. Detect the state from Class 1 (liquidation skew, funding, coin-denominated OI) and record it as `regime_state` in `research_log.txt`.
- **Instrument clock.** Perps on equities, ETFs, metals and energy run on a cash session, not `24/7`. A trigger that fills pre-market can be reversed by the opening bell in a single minute - the archive has a short filled at `10:37Z` and stopped at `14:31Z` when the cash open gapped through it. Do not carry an equity-perp position through the open on a pre-market entry unless the setup was built on pre-market structure, and treat the open as a Class 2 scheduled catalyst.
- **Avoid the "Double-Limit" Adverse-Selection Trap**: Never pair a passive `LONG LIMIT` below spot with a passive `SHORT LIMIT` above spot as a "hedge"—in trending markets, only the losing limit fills while the winning limit sits unfilled.

## 4. Decision & Checkmate Conclave (JEV)
Based on all four sources of information:
- chart geometry (`HTF`, `LTF`, `Pos`, `Range`) and dominant trend read
- multi-track research & falsification checks
- settled trade intelligence (the 5 empirical gain multipliers)
- smart-money crowding (Stage 2C), which is veto-only and may never initiate
- active book exposure (`PENDING` and `OPEN` trades)

Refine `chart_prediction.svg` and use JEV (`jev_decide`, `jev_classify`, `jev_rerank`, `jev_verify`) to select the optimal execution structure from the **five proven Aster Pro UI setups**:

1. **Setup A — High-Conviction Near-Market Trend Trade (`LIMIT` on bid/ask edge or `MARKET`, with `TP` & `SL`)**:
   - **When to use**: `HTF` trend is clear, `LTF` is aligned (or has already stalled at the `HTF 48h–72h VWAP` shelf), and current spot sits near the structural inflection shelf so a volatility-scaled envelope `SL` and interior-scaled (`0.70×–0.75×`) `TP` offer strong Reward-to-Risk right from current price.
   - **How to execute**: Place a **Near-Market `LIMIT`** (quoted just off current spot on the bid/ask edge to prevent thin-book slippage while guaranteeing fill participation) or a **`MARKET`** order, with explicit structural `TP` and `SL`.

2. **Setup B — MTF Re-Alignment or Fragile-Floor Breakdown `STOP_MARKET` Trigger (`STOP_MARKET` with `TP` & `SL`)**:
   - **When to use**: Either (a) `HTF` is trending down/up while `LTF` is actively counter-bouncing against `HTF`, OR (b) price is pressing a fragile, repeatedly tested support floor in a downtrend (or fragile resistance ceiling in an uptrend) where a passive counter-trend limit order would be catching a falling knife.
   - **How to execute**: Place a **`STOP_MARKET`** trigger just beyond the `LTF` pivot or fragile support/resistance boundary in the `HTF`/breakout direction, with a volatility-scaled structural `SL` and an interior-scaled `TP`. If the level holds or the counter-bounce keeps running, the order never triggers (`$0` loss); if the floor/pivot breaks, you enter immediately with momentum confirmation.

3. **Setup C — Single-Chart Fade + Tight Breakout Flip (`LIMIT` + `STOP_MARKET` Pair)**:
   - **When to use**: Price is testing a major structural resistance or support shelf where a rejection offers high R:R, but a breakout squeeze through the shelf is a genuine threat.
   - **How to execute**:
     - **Leg 1 (`LIMIT` with `TP/SL`)**: Fade the structural shelf with a tight invalidation `SL` placed just outside the shelf and an interior `TP` (`R:R >= 2:1`).
     - **Leg 2 (Opposite-Side `STOP_MARKET` with `TP/SL`)**: Place a `STOP_MARKET` order in the opposite direction triggered at Leg 1's exact `SL` price, with a tight `SL` back inside the shelf and a wide breakout `TP` (`R:R >= 2.5:1`).
     - **Payoff across states**: If the shelf holds, Leg 1 wins and Leg 2 never triggers (`$0`). If price blasts straight through the shelf on a squeeze, Leg 1 takes a small stop and Leg 2 immediately triggers into the breakout momentum to recover the stop and net a profit.

4. **Setup D — Compressed-Coil Breakout Straddle (`LONG STOP_MARKET` + `SHORT STOP_MARKET` Pair)**:
   - **When to use**: Price is tightly compressed inside a multi-session consolidation coil where directional bias is 50/50 (e.g., post-squeeze consolidation with falling coin-denominated OI), and clean air exists beyond both boundaries.
   - **How to execute**: Place a `LONG STOP_MARKET` just above the coil ceiling and a `SHORT STOP_MARKET` just below the coil floor, each with an asymmetric expansion `TP` and `SL` inside the coil. If price chops inside the range, neither triggers; whichever side breaks out only fills when momentum confirms.

5. **Setup E — Cross-Asset or Relative-Strength Dispersion Pair (Market Scans & Portfolio Balancing)**:
   - **When to use**: When scanning the market for multiple opportunities or when adding a trade while the active book already carries directional exposure.
   - **How to execute**: Pair a trend-aligned `SHORT` on a structurally weak, catalyst-impaired asset (e.g., guidance-cut or regulatory-probed equity/crypto at resistance) with a trend-aligned `LONG` on an uncorrelated asset class (e.g., physical commodity with supply-side tailwinds, or an institutional IPO floor / relative-strength leader).

### Aster Pro Web UI Execution Rule (`asterdex.com/en/trade/pro/futures/<SYMBOL>`)
The user executes manually on the Aster Pro Web UI order panel (`Market` | `Limit` | `Stop Limit ▾ -> Stop Market`).
- In the Aster Pro UI, **`Market`**, **`Limit`**, and **`Stop Market`** each have a one-click **`☑ TP/SL`** checkbox (`Take Profit` + `Stop Loss`).
- **`Trailing Stop`** is a separate order tab (`Callback rate` + `Activation price` + `Reduce-Only`) without a `TP/SL` checkbox and **cannot** be combined into a single `Stop Market` order click.
- Therefore, **always specify explicit `--tp` and `--sl` on every `LIMIT`, `MARKET`, `STOP`, or `STOP_MARKET` ticket** (do not combine `STOP_MARKET` with `--trail` in `finalize.py`).

## 5. Finalize
Write the trade(s) with `finalize.py` (creating a separate folder via `new_trade.py` for each leg of a paired setup and linking them with `--group` and `--role`).
`finalize.py` automatically inspects `graphpoints.csv` against the journal's 5 empirical gain guardrails (emitting diagnostic warnings on `stderr` if a setup exhibits top-of-range long chasing, falling-knife passive bidding, counter-LTF passive limit stepping, far-from-spot limit chase, or an under-sized stop envelope) while printing only the clean BRIEF block on `stdout`.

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

No explanations, no commentary, no narratives, no tables beyond those two blocks.

## Decision rules - JEV
if you have a skill related to jev or typesafeai - READ IT.
EVERY single decision you make explicit or implicit must be done by JEV.
the only decision you don't make using jev is deciding whether you use jev or not. YOU DO!
JEV doesn't know anything so you must provide it the necessary context for it to decide.

**There is no `NO_TRADE` option.** Presenting a riskless do-nothing branch to a decision
engine beside two risky branches selects the riskless branch by construction, which turns
the conclave into a ratifier of inaction. The candidate set is always
`{LONG ticket, SHORT ticket}` - never `{LONG, SHORT, no trade}`.

**"Not yet" is still a ticket.** When neither side is coherently enterable at the current
price, the fallback is **a resting anticipatory order at the named level where the setup
does become coherent** - a `STOP_MARKET` beyond the pivot, never a far `LIMIT` (outside
`0.30 × ATR14` a limit is the one order type that fills only when the level has already
failed). It costs nothing until the level prints, and it is a complete decision rather than
an absence of one. Every run closes on an order.

**Feed JEV the counter-case.** Present the strongest opposing evidence alongside the bull
evidence for every candidate, explicitly labelled. A conclave returning `0.95-1.00` support
on every run is a ritual, not a check - the archive shows exactly that happening on trades
which then stopped out at `-8%`. If both candidates score weak, the answer is the
anticipatory order above, not a louder claim. 

## IMPORTANT
- Do not create files that are not specified by the framework into the repo.

## Folder contents

One folder per trade, named by the grammar below. Each folder holds these files:

| File | What it is |
| --- | --- |
| `chart.svg` | SVG replica of each chart image, original series in blue. |
| `graphpoints.csv` | `timestamp,close_price`, UTC. Rows up to the folder time are extracted from the chart image; rows after it are the forecast, up to the folder's review horizon. |
| `chart_prediction.svg` | The chart completed with the forecast: history blue, prediction orange/magenta from a "now" line, entry yellow, TP green, SL red, support bands light green, resistance bands light red, invalidation dashed grey, expiry dotted. |
| `research_log.txt` | Dated findings that bear on the forecast, with links; what could not be found. |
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

`SYMBOL timeframe · SIDE TYPE entry · TP x (+a%) / SL y (−b%) · RR r · placed→expired · P(fill) f · P(TP|fill) c`

## Plan / predicted    the ticket, and the forecast path it assumed
## Why (chart input)   the measured structure that motivated it, one or two sentences
## What happened       measured from outcome_candles.csv: fill context, MFE, MAE, when each level printed
## Right / wrong       which part of the reasoning the path confirmed or refuted
## Right trade         counterfactual from the same candles: the trade those candles actually paid
## Lesson              max two numbered, testable rules with the numbers that support them
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
```

It is written by the agent, never by a script, and never in a PENDING/OPEN/IDEA folder.
Write it in the same run that settles the trade, immediately after `resolve_expired.py`
renames the folder. Ground every number in the folder's own files. Separate decision
quality from outcome. Any "would have" statement is a labelled counterfactual, never a
trade result. A rejected idea gets one too.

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
costs money.

Measured on the archive: `8` of `17` unfilled setups ran the **entire planned distance to
`TP` without ever touching the entry**, and all `8` were `LIMIT` entries - `+10.50R`
forgone. Every unfilled `STOP_MARKET` had a trigger level that never printed at all, so it
cost nothing. The asymmetry is structural, not luck: **a limit needs a retracement into it,
a stop needs a breakout through it**, so in a trending regime limits systematically miss
winners while stops systematically confirm or stand aside at zero cost. Record it every
time; "no fill" is a result, not an absence of one.


## Scripts

All scripts are stdlib-only Python 3.8+. Run them from the repository root.

```
scripts/new_trade.py [--root ROOT] SYMBOL
scripts/finalize.py FOLDER (--reject REASON | --side S --type T [--price P] [--ref-price R] [--tp X] --sl Y [--trail R] [--place-at T] [--group G] [--role R])
scripts/book_review.py [--root ROOT] [--now T]
scripts/resolve_expired.py [--root ROOT] (--list | FOLDER [--now T] [--dry-run])
scripts/set_status.py [--root ROOT] FOLDER NEW_STATUS [--force]
scripts/stats.py [--check] [ROOT]
```

- `finalize.py` takes the decision as parameters, checks the numbers are coherent (TP
  and SL on the right sides of each other and of the entry, valid datetimes, Aster Pro UI
  order compatibility), audits pre-trade `graphpoints.csv` geometry against the 5
  empirical gain guardrails (printing non-blocking warnings to `stderr` if a guardrail
  is breached), writes `trade.toml`, renames the folder, and prints a
  clean BRIEF block to `stdout`.
- `resolve_expired.py` decides the outcome deterministically from `outcome_candles.csv`:
  it refuses candles that do not cover the whole window or have holes longer than 4
  steps; prefer 1m or 5m candles.

Do not reimplement, wrap, or bypass any of these. Do not pass them flags this manual
does not describe.

## Out of scope

- Live execution, order routing, broker connections, position management.
- Dollar capital allocation across accounts (directional correlation and state coverage across active `PENDING`/`OPEN` journal folders is evaluated during Stage 3B & Stage 4).
- Tax, accounting and reporting formats.
