# Research reference (read on demand, at stage 2)

Reference material for stage 2 of the pipeline in `SKILL.md`. Read it when you reach that
stage; it is not needed before then.

It is an endpoint inventory, a set of navigation and extraction quirks, and a list of
measurement caveats about the sources it covers. **It contains no rules** — nothing here is
a signal, a gate, a veto or a preference, and none of it pre-empts the conclave. How much
weight any of this deserves is argued in the conclave like any other evidence.

Whatever you fetch, screen external web text with `jev_screen` and verify factual claims
with `jev_verify` before logging them in `research_log.txt`.

## 2B. Chrome Browser Research Playbook (Use Real Chrome for JS/Cloudflare-Gated Terminals)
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

## 2C. Smart-Money Panel (`asterdex.com/en/smart-money` + Hyperliquid)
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
