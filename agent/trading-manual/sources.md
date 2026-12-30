# Trading source reference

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
| + Hyperliquid oracle | <https://hyperliquid.gitbook.io/hyperliquid-docs/hypercore/oracle> | Index = weighted median of 9 venues (Binance 3, OKX 2, Bybit 2, six at 1). Validators publish every 3s; final oracle = stake-weighted median. Assets with <3 components get the venue's own external perp price added |
| + Hyperliquid funding | <https://hyperliquid.gitbook.io/hyperliquid-docs/trading/funding> | `F = average premium + clamp(interest − P, ±0.05%)`; premium sampled every 5s, averaged over the hour, paid hourly |
| + Hyperliquid liquidations | <https://hyperliquid.gitbook.io/hyperliquid-docs/trading/liquidations> | Liquidations trigger on **mark**, not last; maintenance margin 1.25%–16.7%; backstop vault |
| + Hyperliquid fees | <https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees> | 0.045% baseline taker; maker rebates paid continuously |
| + Aster mark price | <https://docs.asterdex.com/trading/perpetuals/fees-and-specs/mark-price-1> | Mark = median of three (funding-adjusted index, book-mid average, contract price); guards: >5% deviation → weight zero, 3s staleness → dropped, last print >5% off with no follow-up in 5s → replaced by mark |
| + Aster funding rate | <https://docs.asterdexcorp.com/trading/perpetuals/fees-and-specs/funding-rate.md> | `F = [P + clamp(interest − P, ±0.05%)] / (8/N)`; interest 0.01% (BNB 0%); 15s charge lag |
| + Aster fees | <https://docs.asterdexcorp.com/trading/perpetuals/fees-and-specs/fees.md> | Crypto General maker 0% / taker 0.04%; Group B 0 / 0.1% |
| + Aster stock perpetuals | <https://docs.asterdexcorp.com/trading/perpetuals/stock-perpetuals.md> | EWMA-smoothed mode off-hours; index includes Pyth; up to 50x |
| + Hyperliquid HIP-1 | <https://hyperliquid.gitbook.io/hyperliquid-docs/hyperliquid-improvement-proposals-hips/hip-1-native-token-standard> | Spot ticker allocated by Dutch auction; genesis tx carries supply + auction params — the auction *is* the announcement |
| + Aster AOS-2 listing | <https://docs.asterdex.com/aster-open-standards/aos-2-perpetual-listing> | 200,000 ASTER locked 4y → on-chain validator vote → risk config → live T+1; eligibility incl. Binance Alpha / Tier-2 CEX, circ mcap ≥ $10m, designated MM wallet |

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
| + HypurrScan | <https://hypurrscan.io/> | Hyperliquid positions, liquidations, vault flows |
| + Hyperdash | <https://www.hyperdash.com/> | Hyperliquid analytics — volume, OI, funding, liquidations |
| + Tokenomist | <https://www.tokenomist.ai/> | Vesting and unlock schedules |
| + Snapshot | <https://snapshot.box/> | Governance votes and full proposal text |
| + Cactus (ex-Tally) | <https://cactushq.xyz/> | On-chain governor proposals and voting power |
| + Nansen / Glassnode / Kaiko | <https://www.nansen.ai/> · <https://glassnode.com/> · <https://www.kaiko.com/> | Labelled wallets, holder cohorts, venue-level depth |
| + Chainalysis / TRM | <https://www.chainalysis.com/> · <https://www.trmlabs.com/> | Sanctions exposure and attribution |

## Oracles (the input to every mark)

| Source | Link | What it is |
| --- | --- | --- |
| + Pyth price feeds docs | <https://docs.pyth.network/price-feeds> | Pull model; publisher count, confidence interval, publish time |
| + Pyth Hermes feed list | <https://hermes.pyth.network/v2/price_feeds?query=HYPE&asset_type=crypto> | Feed ids (HYPE/USD `4279e31c…6cd98b`). Latest-price endpoint returned no `parsed` field — confidence unverified |
| + Chainlink price feeds docs | <https://docs.chain.link/data-feeds/price-feeds> | Deviation threshold + heartbeat per feed — the staleness window |
| + Chainlink reference API | <https://reference-data-api.chain.link/v1/feeds> | Feed list per network (call was rejected on options in-session — unverified) |

## Aggregators — where a swap price actually comes from

| Source | Link | What it is |
| --- | --- | --- |
| + CoW fair combinatorial auction | <https://docs.cow.fi/cow-protocol/concepts/introduction/fair-combinatorial-auction> | Solvers bid; scored on surplus over your signed limit; fairness per directed pair. No resting price |
| + CoW Swap UI (BNB) | <https://swap.cow.fi/#/56/swap/USDT/0x92aa03137385F18539301349dcfC9EbC923fFb10> | Live quote: 1000 USDT → 51,497.7 SKYAI, 1 SKYAI = 0.019418 USDT, smart slippage 6.05% |
| + CoW quote API (BNB) | <https://api.cow.fi/bnb/api/v1/quote> | Chain segment is `/bnb/`, not `/bsc/`; request field is `sellAmountBeforeFee`; `verified: true` only on the UI's authenticated call |
| + CoW version probe | <https://api.cow.fi/bnb/api/v1/version> | 200 = chain-56 orderbook live. Run this before claiming a chain is unsupported |
| + KyberSwap routes API | <https://aggregator-api.kyberswap.com/bsc/api/v1/routes> | Split route with per-hop pool, swapAmount, amountOut, gasUsd. BSC USDT has 18 decimals |
| + KyberSwap UI (BSC) | <https://kyberswap.com/swap/bnb/USDT-to-0x92aa03137385F18539301349dcfC9EbC923fFb10> | Rendered quote: est. output, rate, price impact, min received. Path is `/swap/bnb/` |

## Macro and crowd odds

| Source | Link | What it is |
| --- | --- | --- |
| TradingView | <https://www.tradingview.com> | Dollar index, US 10-year yield, Nasdaq futures |
| CME FedWatch | <https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html> | Market odds for the next Fed decision |
| Polymarket economy | <https://polymarket.com/economy> | Crowd odds on rates and the economy |
| Polymarket crypto | <https://polymarket.com/crypto> | Crowd odds on crypto price levels |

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
| + Hyperliquid info (POST) | <https://api.hyperliquid.xyz/info> | `metaAndAssetCtxs` → 235 perps with oraclePx, markPx, midPx, funding, premium, openInterest, dayNtlVlm; `l2Book` → **20 levels per side only** |
| + Aster premiumIndex | <https://fapi.asterdex.com/fapi/v1/premiumIndex?symbol=BTCUSDT> | markPrice, indexPrice, lastFundingRate, nextFundingTime. Use this — the `/markPrice` endpoint returns HTML |
| + Aster bookTicker / depth | <https://fapi.asterdex.com/fapi/v1/ticker/bookTicker?symbol=BTCUSDT> · <https://fapi.asterdex.com/fapi/v1/depth?symbol=BTCUSDT> | Best bid/ask with sizes; book ladder |
| + Aster exchangeInfo | <https://fapi.asterdex.com/fapi/v1/exchangeInfo> | 654 perp symbols with baseAsset, status, onboardDate |
| + Aster docs index | <https://docs.asterdexcorp.com/llms.txt> | Every doc page with its `.md` URL |
| + Dexscreener search | <https://api.dexscreener.com/latest/dex/search?q=SKYAI> | Pairs for a ticker across chains — contract, priceUsd, liquidity, 24h volume. Shows the same ticker resolving to different tokens |
