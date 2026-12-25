# Working sources (stage 2 and stage 0 reference)

Every page here was opened in the real Chrome browser and read as **rendered text**.
It is the short list: pages that load and hand back numbers you can actually quote.
Anything not on this list was evaluated and rejected - do not spend a run navigating to it.

API endpoints (Binance fapi, OKX liquidations, Aster fapi, Deribit DVOL, DefiLlama JSON,
Polymarket, HN Algolia, ethresear.ch) stay in `research.md` §2B - this file is the
browser read only.

**The canvas rule.** A number you could not read as text does not exist. Charts, heatmaps
and sparkline tables are painted on canvas/SVG and do not appear in `innerText`: if a page
below says "chart", either `screenshot` it and read it with your eyes, or drop the claim.
Never quote a figure you inferred from a chart you did not look at.

**The timestamp rule.** Every source gives a time. Cite it, and compare the ordering
against the candle: a headline published after the move did not cause the move.

---

## 1. FinancialJuice - economic calendar and live wire
`https://www.financialjuice.com/home`

- **Usable**: the **scheduled** calendar, text, extended at least a week out. Exact UTC
  times with Actual / Forecast / Previous (`US Core PCE`, `GDP`, `Durable Goods`,
  `EIA Crude`, `FOMC Minutes`, holidays, early closes).
- **Gated**: the live squawk wire shows `Breaking: Go Elite` without a subscription. Do not
  rely on it; the calendar is the part that works.
- **Read**: `goto` + `wait 4000`, then the calendar is the first part of the body text.
- **Use for**: Class 2. A print inside a ticket's life, or a holiday/early close removing
  the liquidity the ticket assumed.

## 2. Sharpe AI market brief - the one-page tape read
`https://www.sharpe.ai/market-brief`

- **Usable**, one page, most of what a review needs: total market cap and 24h %, BTC/ETH
  move, **how many of the top perps are up**, total OI and 24h change, 24h liquidation
  total, **liquidations split long vs short** (the squeeze/flush tell), Fear & Greed,
  BTC dominance, altcoin-season index, average RSI, stablecoin supply and 7d delta, top
  gainers and losers.
- Needs the browser (a datacenter `curl` gets Vercel's 429 checkpoint). `goto` + `wait 3500`.
- **Use for**: Class 1 in one call. This is the source that says "short squeeze" or
  "long flush" without any inference.

## 3. CoinGlass - per-coin funding, OI and liquidations
`https://www.coinglass.com/`

- **Usable**: the per-coin table - price, funding rate, OI, OI 24h %, 24h liquidations -
  and the global strip (total vol, total OI, total liq, long/short ratio, RSI, altcoin
  season). Cookie banner: decline it.
- **Chart only**: the **liquidation heatmap** (`/pro/i/liquidation-heatmap`) is a canvas -
  screenshot and read it, or do not cite it.
- The site's internal JSON (`capi.coinglass.com`) answers `{"success":true}` with no data
  from outside the page; do not try to reach it programmatically.
- **Use for**: Class 1, funding/OI per symbol; Class 1 crowding when you need the level
  clusters.

## 4. CryptoPanic - the news wire, with ages
`https://cryptopanic.com/` and per coin `https://cryptopanic.com/news/<slug>/`
(`/news/zcash/`, `/news/ethereum/`, `/news/solana/` ...)

- **Usable**: a live feed with **minute-level age per item**, plus a per-coin timeline and
  live tickers. Fastest news read on the list.
- The public REST API is 403 without a key and raw HTML is an empty shell: **Chrome only**.
- Never use `?filter=hot` or `?filter=rising` - they surface days-old viral posts.
- **Use for**: Class 3 - and for the timestamp rule: item age against the candle minute.

## 5. DefiLlama - structural and capital flow
`https://defillama.com/` · `/hacks` · `/bridges` · `https://defillama.com/stablecoins`

- **Usable**: TVL and 24h change, stablecoins total, DEX and perp volume, upcoming unlocks,
  ETF inflows (24h), RWA AUM, fees; `/hacks` incident totals; `/bridges` 24h and 7d net
  flows.
- The human stablecoin page is `defillama.com/stablecoins` - `stablecoins.llama.fi/` is an
  API host and returns `Cannot GET /` to a browser.
- JSON for the same numbers is in `research.md` §2B; `/bridges` returned 503 once, retry.
- **Use for**: Class 5, and Class 1 as a daily liquidity proxy (stablecoin supply delta).

## 6. Tokenomist - unlock calendar
`https://tokenomist.ai/`

- **Usable**, server-rendered: today's linear releases with dollar size, per-token daily
  emission, 7-day buyback/burn, and upcoming cliff dates.
- Their API needs a key (401); the page itself is the read.
- **Use for**: Class 2 supply catalysts - only meaningful on thin names (ASTER and
  HYPE-adjacent); irrelevant for BTC/ETH/SOL/BNB.

## 7. Laevitas - options calendar
`https://laevitas.ch/`

- **Usable**: the events calendar, shown with a `15 MIN DELAYED` watermark - it names the
  big dated events (e.g. `Deribit monthly/quarterly/annual BTC+ETH option expiry`, with
  notional and an impact rating), which is a scheduled liquidity event.
- **Chart only**: IV, skew and options OI tables are canvas.
- **Use for**: Class 2 - a large expiry inside a ticket's life.

## 8. Deribit DVOL statistics - BTC/ETH volatility regime
`https://www.deribit.com/statistics/BTC/volatility-index`

- **Usable as text**: DVOL IV rank and IV percentile. The option chain is chart-only; the
  chain numbers come from the JSON in `research.md` §2B instead.
- **Use for**: Class 1 - implied-vol regime for BTC and ETH only.

## 9. DEX Screener / GeckoTerminal - pool depth and trending
`https://dexscreener.com/` · `https://www.geckoterminal.com/`

- **Usable**: 24h DEX volume and txn counts, trending pools with liquidity, per-pair
  liquidity depth and volume.
- **Use for**: Class 5 on a DEX-listed name, and a check that a thin name has a pool deep
  enough for the ticket's size.

## 10. OKX public liquidation feed - the move, per side, per minute
Not a page - free JSON, and the complement to the list above:
`https://www.okx.com/api/v5/public/liquidation-orders?instType=SWAP&uly=BTC-USDT&state=filled`

- Returns each liquidation with side (long/short), price, size and timestamp. **The one
  source that shows a squeeze as it happens and can be matched to the candle minute.**
- **Use for**: Class 1 - "why did it move" (e.g. ZEC 22 Dec: short liquidations $3.05M vs
  long $0.17M inside 20 minutes).

---

## 11. Pre-trade source book - the six questions to ask before an order

Reference, not a gate: every answer is stage-2 evidence, quoted with its class, timestamp
and link, like anything else.

| # | Question | Source | What to look at |
| --- | --- | --- | --- |
| 1 | What is scheduled in the next few hours? | FinancialJuice calendar (1) - Laevitas (7) - DefiLlama unlocks - Tokenomist (6) | Releases with forecast and prior, speakers, options expiry, cliff unlocks on the symbol |
| 2 | What just happened in the last hour? | Tree News (tree.news) - per-coin CryptoPanic (4) | Headlines on your coin; Tree News shows listings and delistings live, some sources 5 s late |
| 3 | Is leverage crowded? | Sharpe brief + liquidation heatmap (screenshot) - CoinGlass funding/OI (3) - OKX liquidation feed (10) | OI, funding, basis, long/short liquidation skew |
| 4 | Is real buying behind the move? | aggr.trade - Coinbase premium (CoinGlass) | Live tape across venues, buy/sell pressure, large prints; US spot premium or discount vs price |
| 5 | Where is the liquidity? | CoinGlass liquidity heatmap (screenshot - walls can be pulled at any moment) | Order walls near the entry and the stop |
| 6 | What proves you wrong? | the record itself | Entry, invalidation level and size written down before the click (stages 4-5) |

Daily, once before the session - bias, never timing:

| Job | Source | What to look at |
| --- | --- | --- |
| Spot ETF flows | Farside `farside.co.uk/btc/` | Latest net flow and multi-day trend; arrives after the US session |
| Stablecoin supply | DefiLlama stablecoins (5) | 1-day and 7-day supply change |
| Exchange net flows | DefiLlama CEX reserves | 24 h and 7-day net inflows per exchange |
| Token unlocks | DefiLlama unlocks - Tokenomist (6) | Large unlocks this week on anything traded |
| Options levels and expiries | Deribit statistics (8) - Laevitas (7) | Next expiry, OI by strike, put/call, max pain (not a price target) |
| Wider markets | TradingView | Dollar index, US 10-year yield, Nasdaq futures |

Only when the trade calls for it:

| Situation | Source | What to look at |
| --- | --- | --- |
| A large transfer or a known fund moving | Arkham `intel.arkm.com` | Labelled wallets and alerts; some tracing tools are paid only |
| Small token: pool depth | DEX Screener (9) | Pool liquidity against your order size, volume, pair age |
| Small token: who holds it | Bubblemaps | Clusters of linked wallets; contract risk via Sharpe's rug check |
| DeFi pools and yields | DefiLlama yields | Pool size, yield, where capital moves |
| Fed decision days | CME FedWatch | Market-implied odds for the next rate decision |
| Before sending size to an exchange | that exchange's status page | Maintenance, paused withdrawals, degraded matching |

Aster Smart Money `asterdex.com/en/smart-money` shows top addresses' positions on Aster and
Hyperliquid. It is brand new and built around copy trading: a clue, not a signal.

**Left out on purpose**: CryptoPanic as a news duplicate of Tree News (one directory reports
its free feed refreshes every 5-10 min; kept above only for the per-coin timeline) - Sharpe
news and stablecoin pages (Tree News, DefiLlama) - CoinGlass/Coinalyze funding, OI and
liquidations as separate sources (Sharpe covers them; CoinGlass stays for the per-coin table
in 3) - Hyperdash and HyperTracker (Aster Smart Money already reads Hyperliquid wallets;
HyperTracker swaps in for positioning grouped by trader type) - SoSoValue (Farside) -
CryptoQuant and Glassnode (free tiers limited or delayed) - Tokenomist beyond what DefiLlama
shows - Polymarket (blocked in France since July 2026) - CFTC positioning report (weekly,
too slow).

**Trust**: the Sharpe page was loaded directly and the main picks were checked through web
searches. TradingView, DEX Screener, Bubblemaps, CME FedWatch and the DefiLlama unlocks and
yields pages come from background knowledge and were not re-checked - verify before quoting.
Free tiers change often: review this list every few months.
