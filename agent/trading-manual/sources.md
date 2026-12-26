# Trading source reference

Updated 26 December 2026. Sharpe and FinancialJuice block plain scripted requests, so open them in a real browser.

## News and calendar

| Source | Link | What it is |
| --- | --- | --- |
| FinancialJuice | <https://www.financialjuice.com/home> | Live macro headlines and economic calendar |
| Tree News | <https://tree.news/> | Fast crypto news, listings, delistings |
| Hacker News | <https://news.ycombinator.com/> | Early tech, AI and chip news |
| ethresear.ch | <https://ethresear.ch/> | Ethereum research forum |

## Derivatives and positioning

| Source | Link | What it is |
| --- | --- | --- |
| Sharpe funding | <https://www.sharpe.ai/> | Funding rates across exchanges |
| Sharpe market brief | <https://www.sharpe.ai/market-brief> | Market-wide open interest, liquidations, Fear & Greed |
| Sharpe open interest | <https://www.sharpe.ai/open-interest> | Open interest change by coin and exchange |
| Sharpe liquidation heatmap | <https://www.sharpe.ai/liquidation-heatmap> | Price levels where leveraged positions get liquidated |
| Sharpe positioning risk | <https://www.sharpe.ai/positioning-risk> | Short pressure and pump/dump scores |
| Sharpe RWA perps | <https://www.sharpe.ai/rwa-perps> | Stock, ETF and commodity perpetuals |
| Aster Smart Money | <https://www.asterdex.com/en/smart-money> | Top wallets on Aster and Hyperliquid (mostly shows winners) |
| Deribit options | <https://www.deribit.com/statistics/BTC/metrics/options> | BTC expiries, strikes, put/call ratio, max pain |

## Order flow and liquidity

| Source | Link | What it is |
| --- | --- | --- |
| aggr.trade | <https://aggr.trade> | Live trades across exchanges |
| CoinGlass order book heatmap | <https://www.coinglass.com/LiquidityHeatmap> | Large resting orders (can be pulled) |
| CoinGlass Coinbase premium | <https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index> | US spot buying or selling pressure |

## Money flows and tokens

| Source | Link | What it is |
| --- | --- | --- |
| Farside | <https://farside.co.uk/btc/> | US spot Bitcoin ETF flows |
| DefiLlama stablecoins | <https://defillama.com/stablecoins> | Stablecoin supply and its changes |
| DefiLlama exchange reserves | <https://defillama.com/protocols/CEX> | Money moving in and out of exchanges |
| DefiLlama unlocks | <https://defillama.com/unlocks> | Upcoming token unlocks |
| DefiLlama yields | <https://defillama.com/yields> | Pool sizes and yields |
| Arkham | <https://intel.arkm.com> | Labelled wallets and transfer alerts |
| DEX Screener | <https://dexscreener.com> | Small-token liquidity, volume, pair age |
| Bubblemaps | <https://bubblemaps.io> | Linked holder wallets |
| Sharpe Rug Check | <https://www.sharpe.ai/rug-check> | Token contract risk |

## Macro and crowd odds

| Source | Link | What it is |
| --- | --- | --- |
| TradingView | <https://www.tradingview.com> | Dollar index, US 10-year yield, Nasdaq futures |
| CME FedWatch | <https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html> | Market odds for the next Fed decision |
| Polymarket economy | <https://polymarket.com/economy> | Crowd odds on rates and the economy |
| Polymarket crypto | <https://polymarket.com/crypto> | Crowd odds on crypto price levels |

Before sending size to an exchange, also check that exchange’s own status page.

## APIs that return numbers directly

| Source | Link | What it returns |
| --- | --- | --- |
| Aster futures | <https://fapi.asterdex.com> | Base address for market data |
| Binance futures | <https://fapi.binance.com> | Base address for market data |
| Aster Smart Money | <https://www.asterdex.com/bapi/futures/v1/public/future/smart-money/> | Add large-profit-position, leaderboard, leaderboard-detail, user-position or open-orders; also listed: campaign/smart-money/portfolio |
| DefiLlama stablecoins | `https://stablecoins.llama.fi/stablecoincharts/<Chain>` | Stablecoin supply on a chain |
| DefiLlama chain DEXs | `https://api.llama.fi/overview/dexs/<Chain>` | DEX volume on a chain |
| DefiLlama protocol DEX | `https://api.llama.fi/summary/dexs/<protocol>` | A protocol’s trading volume |
| DefiLlama fees | `https://api.llama.fi/summary/fees/<protocol>` | A protocol’s fees |
| DefiLlama protocol | `https://api.llama.fi/protocol/<protocol>` | Protocol overview |
| DefiLlama chain TVL | `https://api.llama.fi/v2/historicalChainTvl/<Chain>` | TVL history (moves with token prices, so not an inflow measure) |
| Deribit volatility | <https://www.deribit.com/api/v2/public/get_volatility_index_data> | Volatility index data (needs query parameters) |
| Polymarket | <https://gamma-api.polymarket.com/events?limit=20&active=true&closed=false> | Active events and odds |
| Kalshi | <https://api.elections.kalshi.com> | Base address for prediction market data |
| Hacker News | `https://hn.algolia.com/api/v1/search_by_date?query=<TERM>&tags=story` | Story search, newest first |
| ethresear.ch | <https://ethresear.ch/latest.json> | Latest forum topics |
| SEC EDGAR | `https://efts.sec.gov/LATEST/search-index?q=<TERM>` | Full-text search of company filings |
