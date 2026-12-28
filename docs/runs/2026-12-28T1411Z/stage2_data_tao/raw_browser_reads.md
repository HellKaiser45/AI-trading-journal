RAW BROWSER READS — STAGE 2 CLOSE-OUT (D1) — run 2026-12-28T1411Z
Verbatim captures of what the browser rendered, with the UTC instant of each read.
The user's Chrome runs in Europe/Paris = CET = UTC+1 (re-confirmed this stage:
`Intl.DateTimeFormat().resolvedOptions().timeZone` = "Europe/Paris" and the same instant's
`.toISOString()` = 2026-12-28T16:24:29.816Z). Any wall-clock value a page prints without a
"UTC" label is CET and is converted below by -1h.
No page was scraped by code and no number below is inferred: these are the pages' own text.

================================================================================
[A] 2026-12-28T16:31Z — https://www.sharpe.ai/futures/tao/open-interest
    title "Bittensor Futures Open Interest | Sharpe Terminal"
================================================================================
Track Bittensor perpetual futures open interest across 22 tracked perp venues.
"How to read the Bittensor Open Interest chart — Rising TAO open interest means new positions are
being opened; falling open interest means positions are being closed or liquidated. Read it with
price: open interest and price rising together suggests new longs are driving the move, while open
interest rising as price falls suggests new shorts. A sharp drop in open interest during a fast move
usually marks a deleveraging flush."
Latest Bittensor Open Interest snapshot ("Listed but not counted in the total, because its reported
open interest is unverified: MEXC"):
  MEXC $83.91M (not in total) | Binance $37.14M 29.2% | Hyperliquid $20.74M 16.3% |
  Bybit $15.21M 12.0% | OKX $12.24M 9.6% | Gate.io $9.68M 7.6% | WhiteBIT $9.29M 7.3% |
  Bitget $8.42M 6.6% | KuCoin $8.25M 6.5% | Kraken $3.41M 2.7% | Variational $567.53K 0.4% |
  Aster $560.87K 0.4% | Deribit $539.54K 0.4% | Lighter $327.65K 0.3% | GRVT $272.10K 0.2% |
  HTX $183.75K 0.1% | Extended $104.23K 0.1% | Crypto.com $64.65K 0.1% | Bitfinex $45.32K 0.0% |
  Pacifica $39.83K 0.0% | Backpack $39.14K 0.0% | ApeX $2.68K 0.0%
Session table (last snapshot of each UTC session, Tracked Total ex-MEXC):
  2026-12-19 $134.97M | 12-20 $126.84M | 12-21 $125.09M | 12-22 $124.57M | 12-23 $118.59M |
  12-24 $115.82M | 12-25 $117.61M | 12-26 $140.68M | 12-27 $133.92M | 12-28 $126.59M
  Aster column: 12-26 $677.25K | 12-27 $612.70K | 12-28 $560.87K
  Binance column: 12-26 $42.56M | 12-27 $38.99M | 12-28 $37.14M
  Hyperliquid column: 12-26 $22.01M | 12-27 $22.60M | 12-28 $20.74M
"Data last updated 2026-12-28 16:00 UTC"

================================================================================
[B] 2026-12-28T16:32Z — https://www.sharpe.ai/liquidation-heatmap
    title "Crypto Liquidation Heatmap: Live by Coin"
================================================================================
"Last 24 hours in 4-hour UTC blocks · Binance, Bybit, and Deribit. Liquidations in USD for the
20 most liquidated coins: 6 4-hour UTC blocks, oldest first and the newest still filling, then
24-hour longs, shorts and total."
  BTC  24h longs $38.77M  shorts $15.33M  total $54.10M
  ETH  24h longs $24.69M  shorts $6.86M   total $31.55M
  MAGMA $755.31K / $5.14M / $5.89M
  ZEC  24h longs $2.59M   shorts $1.93M   total $4.52M   <-- the book's other leg
  HOME $716.88K / $3.38M / $4.10M
  SOL  $3.13M / $779.75K / $3.91M
  XRP  $3.12M / $119.31K / $3.24M
  DOGE $1.47M / $99.81K / $1.57M
  BTW  $842.12K / $129.86K / $971.98K
  NEAR $761.36K / $107.55K / $868.91K
  AIOT $275.33K / $557.78K / $833.11K
  STRK $736.90K / $91.63K / $828.53K
  ENA  $671.64K / $96.55K / $768.20K
  PEPE $635.12K / $106.86K / $741.98K
  BNB  $672.29K / $43.66K / $715.95K
  SKYAI $342.04K / $301.77K / $643.81K
  RIVER $246.53K / $362.97K / $609.49K
  PUMP $411.46K / $183.90K / $595.36K
  WLD  $575.90K / $17.69K / $593.59K
  SUI  $491.70K / $19.95K / $511.66K   <-- #20, the cutoff
*** TAO DOES NOT APPEAR IN THE 20 MOST LIQUIDATED COINS. ***

================================================================================
[C] 2026-12-28T16:33Z — https://www.sharpe.ai/futures/tao/liquidations
================================================================================
"Track Bittensor perpetual futures liquidations across Binance, Bybit."
Latest snapshot (24h, USD notional, by the side liquidated):
  Binance  longs $209.01K  shorts $334.99K  total $544.00K
  Bybit    longs $38.19K   shorts $55.23K   total $93.42K
Session table (summed across tracked exchanges):
  2026-12-18 $31.52K / $227.87K / $259.39K (12.2% long share)
  2026-12-19 $73.95K / $474.46K / $548.42K (13.5%)
  2026-12-20 $132.39K / $18.88K / $151.27K (87.5%)
  2026-12-21 $187.44K / $2.66K / $190.09K (98.6%)
  2026-12-22 $137.61K / $95.72K / $233.33K (59.0%)
  2026-12-23 $131.17K / $51.65K / $182.82K (71.7%)
  2026-12-24 $32.33K / $118.14K / $150.46K (21.5%)
  2026-12-25 $52.53K / $27.17K / $79.69K (65.9%)
  2026-12-26 $158.57K / $400.25K / $558.82K (28.4%)
  2026-12-27 $103.65K / $64.25K / $167.90K (61.7%)
"Data last updated 2026-12-27 14:00 UTC"   <-- ~27h STALE at my read; not relied on
Panel footer showed "Binance mark price $174.82" (live) against the stale table stamp.

================================================================================
[D] 2026-12-28T16:33Z — https://www.sharpe.ai/futures/tao/funding-rate
================================================================================
"Track Bittensor perpetual futures funding rate across 29 tracked perp venues."
Last settled rate per venue (contract | rate | interval | annualized APR):
  HTX +0.0301% 4h +65.93% | Extended +0.0013% 1h +11.39% | Pacifica +0.0013% 1h +10.95% |
  Hyperliquid +0.0013% 1h +10.95% | Arcus +0.0013% 1h +10.95% | WhiteBIT +0.0050% 4h +10.95% |
  BingX +0.0050% 4h +10.95% | Bitget +0.0050% 4h +10.95% | OKX +0.0100% 8h +10.95% |
  Variational +0.0050% 4h +10.95% | Lighter +0.0012% 1h +10.51% | Bitunix +0.0048% 4h +10.43% |
  KuCoin +0.0031% 4h +6.79% | Backpack +0.0007% 1h +5.85% | GRVT +0.0012% 4h +2.63% |
  ApeX 0.0000% 1h +0.26% | Deribit +0.0002% 8h +0.18% | Bitfinex 0.0000% 8h 0.00% |
  Bybit -0.0003% 4h -0.55% | Gate.io -0.0008% 4h -1.77% | Aster -0.0017% 4h -3.71% |
  MEXC -0.0047% 4h -10.29% | edgeX -0.0048% 4h -10.43% | Binance -0.0048% 4h -10.50% |
  LBank -0.0049% 4h -10.73% | Nado -0.0017% 1h -15.06% | Crypto.com -0.0032% 1h -27.91% |
  Kraken -0.0060% 1h -52.38% | Phemex -0.0398% 4h -87.26%
"Data last updated 2026-12-27 13:00 UTC"   <-- ~27h STALE; superseded by my own direct
venue reads at 16:20:27-16:23:12Z (see the fetch ledger). Kept because it shows the sign
flip: a day earlier the majors were NEGATIVE on TAO.

================================================================================
[E] 2026-12-28T16:34Z — https://www.sharpe.ai/futures/tao/cvd
================================================================================
"Sharpe builds TAO CVD from Binance perpetual futures candles, the venue whose data carries taker
buy volume, so the chart is one venue's order flow rather than a cross-venue total."
  2026-12-24 buy $34.00M sell $33.98M net +$21.56K cum -$5.39M
  2026-12-25 buy $25.55M sell $25.97M net -$416.58K cum -$5.80M
  2026-12-26 buy $89.52M sell $90.36M net -$832.24K cum -$6.63M
  2026-12-27 buy $70.43M sell $75.16M net -$4.73M cum -$11.36M
"Data last updated 2026-12-27 00:00 UTC"   <-- STALE; direction only, not relied on

================================================================================
[F] 2026-12-28T16:33-16:34Z — https://www.coinglass.com/LiquidationHeatMap/TAO
================================================================================
"Binance TAOUSDT Liquidation Heatmap ... Model 1 / Model 2 / Model 3 ... 24 hour"
"Display: Sign in to view the liquidation heatmap  [Sign in]"
"Key liquidation levels — From price —  Market overview —"
*** LOGIN-WALLED. The forward price-level heatmap for TAO is NOT available on the free tier.
    Not bypassed, not worked around. Route /LiquidityHeatmap/TAO (the ORDERBOOK heatmap) IS free
    and was read: see [G]. Related-tools links present: /liquidation-levels/TAO (free, read at [H]),
    /pro/futures/LiquidationMap, /liquidation-maxpain, /legacy/liquidation-heatmap?coin=TAO.

================================================================================
[G] 2026-12-28T16:33Z — https://www.coinglass.com/LiquidityHeatmap/TAO  (orderbook, Binance perp, 1m, Live)
================================================================================
Last price · Binance Perp 175.54 | Bid 175.40 · Ask 175.60
Bid depth · 1% below 1.21M (6.9K TAO) | Ask depth · 1% above 1.27M (7.2K TAO)
Imbalance · ±1% -2.4% asks heavier (5 min ago +7.1%)
Largest bid wall 173.2 $410K (-1.25% from price, up 59s)
Largest ask wall 177.0 $324K (+0.91% from price, up 59s)
Latest book (grid 0.2), cumulative: 180.0 570/103K/2.52M ... 177.8Wall 1.7K/311K/1.80M |
177.0Wall 1.8K/324K/1.27M | 176.6Wall 1.8K/313K/884K | 176.0 1.2K/205K/378K |
175.50 spread 0.20 | 175.0 987/173K/293K | 174.6Wall 1.8K/317K/679K | 174.2 1.6K/282K/1.04M |
174.0 593/103K/1.14M | 173.8 407/70.8K/1.21M | 173.6 582/101K/1.31M
Global panel at the same instant: 24h Volume $147.14B +79.98% | Open Interest $96.08B -2.93% |
24h Liquidation $321.50M +181.18% | 24h Long/Short 49.78%/50.22%
*** NOTE the Binance ask wall at 176.6 ($313K) = the ticket's own entry level, and a bid wall at
    174.6 ($317K) just under the 174.00 rung.

================================================================================
[H] 2026-12-28T16:34:28.739Z — https://www.coinglass.com/liquidation-levels/TAO
    (browser `new Date().toISOString()` on the page = 2026-12-28T16:34:28.739Z, tz Europe/Paris)
================================================================================
"Binance TAOUSDT Liquidation Levels · LIVE · 3D · 1M"   Last price 175.7  -5.53% 24h
Nearest short magnet zone  180.5 - 181.5   +3.03% · Strength 127
Nearest long magnet zone   172.3 - 173.9   -1.40% · Strength 445
CLLD · Cumulative Liquidation Levels Delta  +2,211  ▲ Bullish turn 12-25 23:38 (CET = 22:38Z)
  "More long levels · 1h change +20"
  page's own caveat: "CLLD moves with price, not ahead of it: in our backtest its turns called the
  next hours right about half the time, so read them as shifts in who is adding leverage, not as
  trade signals."  ▲ Bullish turns 1 · ▼ Bearish turns 0
Key liquidation levels (within ±2%, sorted by strength):
  Short 179.1 +1.95% High leverage 21.8 | Short 178.7 +1.74% High 12.3 |
  Short 178.5 +1.60% High 40.4 | Short 178.3 +1.53% High 9.7 | Short 178.2 +1.46% High 13.1
  Long  173.8 -1.08% Mid 64.4 | Long 173.4 -1.29% Mid 68.9 | Long 173.0 -1.50% High 37.0 |
  Long  172.9 -1.57% High 51.4 | Long 172.8 -1.64% Mid 36.5
Strength by distance (Shorts · Longs): 0-1% 2 · 69 | 1-2% 125 · 429 | 2-3% 213 · 479 |
  3-5% 274 · 522 | 5-10% 964 · 133.   Totals: Shorts 1,578 · Longs 1,632 · Total 3,380
By leverage tier (Shorts · Longs): High 574 · 450 | Mid 969 · 777 | Low 205 · 405
Magnet zones ("adjacent open levels merged into bands · top 3 per side within ±10% · a risk map,
not a forecast"):
  Shorts get liquidated: 1) 189.3-191.4 +8.40% strength 445 width 1.20% |
                         2) 191.4-192.5 +9.31% strength 217 width 0.63% |
                         3) 180.5-181.5 +3.03% strength 127 width 0.56%
  Longs get liquidated:  1) 172.3-173.9 -1.40% strength 445 width 0.92% |
                         2) 169.9-171.1 -2.93% strength 268 width 0.70% |
                         3) 171.1-171.7 -2.39% strength 259 width 0.35%
Near-field balance (open strength within ±3% of price): Longs 76% · 977 | Shorts 24% · 307
  "Heavier on longs: a down-move would be amplified by long liquidations · short share -22 pts
   vs 24h ago"   (short-share series, 50% = balanced)

================================================================================
[I] 2026-12-28T16:38Z — https://www.coinperps.com/bittensor-liquidation-heatmap
    page's own stamp: "Updated 28 Dec 2026, 15:58 UTC"
================================================================================
"Bittensor (TAO) Liquidation Heatmap  $176.07  -4.42% 24h"
Short liquidations above $5.1M  Largest $182.23 · +3.5%
Long liquidations below $1.9M   Largest $173.68 · -1.3%
Liquidated · 24h $485K  89% longs
Open interest $266.8M  -7.21% in 24h
Long vs short · 24h  44.8% long · ratio 0.81
Liquidation profile ("If TAO falls, longs liquidated" / "if TAO rises, shorts liquidated",
 cumulative from $176.01):
   -5% $167.21 -> $1.8M | -3% $170.73 -> $1.3M | -2% $172.49 -> $842K | -1% $174.25 -> (nil)
   +1% $177.77 -> (nil)  | +2% $179.53 -> $243K | +3% $181.29 -> $821K | +5% $184.81 -> $2.0M
Key liquidation levels (all exchanges, 24H):
   $188.97 +7.4% $141K cum $3M | $186.60 +6.0% $165K cum $2M | $184.05 +4.6% $221K cum $2M |
   $182.23 +3.5% $222K cum $1M | $180.60 +2.6% $219K cum $673K | PRICE $176.01 |
   $173.68 -1.3% $211K cum $339K | $173.13 -1.6% $131K cum $670K | $171.86 -2.4% $151K cum $1M |
   $170.22 -3.3% $77K cum $1M | $168.40 -4.3% $71K cum $2M
Nearest shorts above $178.59 +1.5% · $44K | Nearest longs below $174.04 -1.1% · $90K
Liquidation map balance: Shorts above $5.1M · Longs below $2.0M · 72% shorts
  Largest short level $182.23 $222K +3.5% | Largest long level $173.68 $211K -1.3%
Liquidations by exchange, 28 Dec (UTC), longs vs shorts:
  Binance $248K 76% longs | OKX $84K 90% longs | Bybit $68K 70% longs | Bitget $30K 62% longs |
  HTX $16K 50% longs | Gate $5K 81% shorts | Aster $198 100% shorts
History: Total 3M $60.3M | Longs 88% $52.9M | Shorts 12% $7.4M | daily average $685K |
  largest day 5 Dec $7.3M
Coverage caveat, verbatim: "TAO is the coin where the heatmap sees the least of the market. MEXC
held about 25% of TAO perpetual open interest in October 2026 and Gate about 16%, while the three
modelled venues (Binance, Bybit and Hyperliquid) held about a third between them. Use the heatmap
for the structure of the levels, and expect the true totals to be larger."
Also: "The TAO crowd leans long more than any other coin here ... about 81% of the TAO positions
liquidated in the 90 days to October 2026 were longs, the strongest skew on Coinperps. TAO's books
are thinner than the large caps', so a cluster of the same size moves its price further."
Header context at the same read: BTC $48,502 -2.79% | ETH $1,539.06 -3.68% | SOL $58.8 -3.10% |
  ZEC $787.41 -2.88% | Open interest $88.42B | Liquidations $317.90M | Long/short 49.8%/50.2% |
  BTC ETFs +$281.70M | **Fear & greed 12 (Extreme fear)**
Spec: Market Binance+Bybit+Hyperliquid TAO perps | timeframes 12H-90D | price step $0.18 |
  candles 5-minute | open levels 133 | data "Modelled estimates"

================================================================================
[J] 2026-12-28T16:35:22Z and again 16:56:03Z — https://tree.news/coin/tao  (free tier, 5s delay)
================================================================================
Header: "335 stories in the last 24 hours" (16:56Z read; 333 at the 16:35Z read)
Panel: TAOUSDT · perp 176.06  -4.94% 24H | 24H HIGH 188.78 | LOW 173.85 | VOLUME $107.3M
       (16:35Z read: 175.66 -5.42% 24H, HIGH 188.78, LOW 173.85, VOLUME $107.2M)
*** "STORIES · 24H    0" ***  (identical at both reads)
LATEST · 1D: "Bittensor Ecosystem Highlights :: December 21-27, 2026 — This week, Bittensor passed
10,000 TAO burned, less than ten days after the burn went live. El ..."
Top $TAO stories (30 days): Coinbase (1w) "You may now stake TAO..." (+1.44%);
Openτensor Foundaτion (2w) "On December 17, Bittensor becomes quantum-resistant at the chain
level..." (-0.50%); BSCN (3w) "Opentensor promises chain will go 'fully post-quantum'..." (-2.79%)

================================================================================
[K] 2026-12-28T16:35:51Z / 16:37:04Z / 16:38:38Z — https://tree.news/ (main feed, free tier)
================================================================================
Top stories (7 days):
  Donald J. Trump · 9h · "A STATEMENT FROM THE PRESIDENT OF THE UNITED STATES At my direction, the
    United States Military and the United States Southern Command have launched a ..."
  Donald J. Trump · 19h · "I am not going to sign the Export Controls Modernization Act of 2026
    because it is not necessary, and does serious damage to our relationship with Chi ..."
Live feed items as rendered (stamps are CET; true UTC = displayed - 1h):
  16:42:25 (53m) HEADLINES/SPROUT — "FDA: AS OF DECEMBER 26, ALL PREVIOUS COVID-19 DEVICE
    EMERGENCY USE AUTHORIZATIONS ARE NO LONGER AUTHORIZED"  (= 15:42:25Z)
  16:19:41 (1h) HEADLINES+/SAPLING — "Strive Buys 94 BTC, Sells Over 2 Million Class A Shares"
    (= 15:19:41Z)  ASST 12.000 +0.42% · BTC +0.78%
  15:00:22 (2h) HEADLINES+/SAPLING — "CUBA SEVERS DIPLOMATIC TIES WITH US: RODRIGUEZ"
    (= 14:00:22Z)
  15:00:17 (2h) Spark @sparkfinance — "203.8M SPK permanently burned..." (= 14:00:17Z)
No IRAN / HORMUZ wire was on the free feed's visible head at these instants; the Iran leg was
verified from primary/agency reporting instead (see the fetch ledger, items N1-N4).

================================================================================
[L] 2026-12-28T16:41Z-16:52Z — https://bittensor.ai/explorer/stats   (ON-CHAIN, block-stamped)
================================================================================
Network at a glance:
  Latest finalized block 9,822,559 — finalized · 2026-12-28 16:26 UTC
  Extrinsics, 24h  107,753  (as of block 9,817,628 · 2026-12-27 UTC, full day)
  Active accounts, 24h  5,641  (block 9,817,628 · 2026-12-27 UTC)
  Fees, 24h  15.7721 τ  (block 9,817,628 · 2026-12-27 UTC)
  Total issuance  11,880,210 τ  (as of block 9,822,559 · 2026-12-28 16:26 UTC)
  Staked share  63.30%  (block 9,822,559 · 16:26 UTC) — "counts TAO staked on root and TAO in
    subnet pools"
  Subnets  145  (block 9,822,529 · 2026-12-28 16:20 UTC)
  Validator keys, all subnets  961  (block 9,822,549 · 2026-12-28 16:24 UTC)
  TAO price  $174.67  (block 9,822,559 · 2026-12-28 16:27 UTC)
Supply, as of block 9,822,559 · 2026-12-28 16:26 UTC:
  Total issued  11,880,210 τ   "All TAO that exists. It can never exceed 21 million."
  Circulating   10,025,910 τ   84.39% of issued  ("unstaked plus staked on root")
  Unstaked       4,334,729 τ   36.49% of issued
  Staked on root 5,691,182 τ   47.90% of issued
  In subnet pools 1,828,941 τ  15.39% of issued  ("No account owns it; alpha holders get some of
    it back when they sell.")
  Held by the protocol 25,358 τ  0.21% of issued — verbatim: "TAO in protocol accounts, not
    ordinary wallets: subnet registration locks kept outside the pools, TAO sent to the burn
    address, crowdloan escrow, and rounding dust."
  Max supply 21,000,000 τ
Daily series captions (all "30 days to 2026-12-27 UTC"):
  "Total issuance ... On 2026-12-27: total issuance 11,877,744.0587 τ."
  "Circulating supply ... On 2026-12-27: circulating 10,010,329.7674 τ."
  "Net new TAO per day ... On 2026-12-27: net new TAO 3,600.0000 τ."
  "Staked share of issuance ... On 2026-12-27: staked share 64.42%."
  "New accounts per day ... On 2026-12-27: 1,428 in all (new 1,258, re-created 170)."
Definition of "Net new TAO per day", verbatim (opened via "How this is measured" at 16:52Z):
  "Newly minted TAO (0.5 τ a block, about 3,600 τ a day) less the TAO taken out of supply:
   transaction fees paid in TAO, which are burned, and the TAO recycled by subnet and root
   registrations and by key swaps. TotalIssuance at the end of the day minus the day before, so
   it can be lower than the emission and, on some days, below zero.
   Until 28 May 2026, root dividends claimed as TAO were added to stakers' root stake but left
   out of the chain's root total. A runtime upgrade minted the 172,001 τ difference on
   15 September 2026.
   One UTC day per bar, finalized blocks only; gaps are listed above the charts."
"Net new TAO per day" TABLE (opened via "View as table" at 16:52Z), Day (UTC) -> Net new TAO:
  2026-12-27  3,600.0000 τ      2026-12-12  3,585.1666 τ
  2026-12-26  3,600.0000 τ      2026-12-11  3,578.6514 τ
  2026-12-25  3,600.0000 τ      2026-12-10  3,580.6517 τ
  2026-12-24  3,600.0000 τ      2026-12-09  3,580.0146 τ
  2026-12-23  3,600.0000 τ      2026-12-08  3,579.1752 τ
  2026-12-22  3,600.0000 τ      2026-12-07  3,580.7747 τ
  2026-12-21  3,600.0000 τ      2026-12-06  3,584.7160 τ
  2026-12-20  3,600.0000 τ      2026-12-05  3,577.8531 τ
  2026-12-19  3,600.0000 τ      2026-12-04  3,576.1961 τ
  2026-12-18  3,600.0000 τ      2026-12-03  3,572.2782 τ
  2026-12-17  3,596.5000 τ      2026-12-02  3,579.9603 τ
  2026-12-16  3,573.0651 τ      2026-12-01  3,581.6074 τ
  2026-12-15  3,575.1321 τ      2026-11-30  3,581.0474 τ
  2026-12-14  3,577.0498 τ      2026-11-29  3,583.5898 τ
  2026-12-13  3,582.7659 τ      2026-11-28  3,581.5457 τ
*** THE BURN WENT LIVE 16 DEC 2026 20:52 UTC. EVERY DAY FROM 18 DEC TO 27 DEC READS EXACTLY
    3,600.0000 τ = THE FULL GROSS EMISSION, WITH ZERO DEDUCTION. PRE-BURN DAYS RAN SLIGHTLY
    BELOW 3,600 (3,572-3,585) BECAUSE FEES AND RECYCLING WERE DEDUCTED. ***

================================================================================
[M] 2026-12-28T16:37:43Z — https://taostats.io/tokenomics (official Bittensor block explorer)
================================================================================
Total Supply 21,000,000 | Circulating Supply 11,880,216 | In Circulation 56.57%
"The total issuance used in Taostats is taken directly from the substrate blockchain."
Halvening table row CURR: Total in Circulation 11,880,216 | Issued This H 1,380,216 |
  Block Reward 0.5 | Duration (Blocks) 1,380,216 | Duration (S) 16,562,592 |
  Time (Epoch) 1798475863 [= 2026-12-28T16:37:43Z] | Date 28 Dec 2026
Next Halvening: 12 Dec 2029. 1st Halvening Actual: 15 Dec 2025 (10,500,000 in circulation).
*** ZERO OCCURRENCES OF THE STRING "burn" IN THE RENDERED PAGE. No burn counter, no burn field. ***

================================================================================
[N] 2026-12-28T16:53Z — https://www.subnetatlas.com/today  (live network read 15:13 UTC)
================================================================================
"Today in TAO — December 28, 2026 — Live network read · 15:13 UTC"
Atlas Regime: DEFENSIVE (High confidence) — "Capital is leaving subnets broadly - more subnets are
being sold than bought."
Regime history 7d (Dec 22 -> Dec 28): R D D D D S D =
  2026-12-22 RISK-ON | 12-23 DEFENSIVE | 12-24 DEFENSIVE | 12-25 DEFENSIVE | 12-26 DEFENSIVE |
  12-27 SELECTIVE | 12-28 DEFENSIVE
What changed vs Dec 27: "The network tightened overnight SELECTIVE -> DEFENSIVE. Net flow went from
+704 τ to -3.4K τ, while buyers and sellers stayed close to balanced at 29 up / 68 down."
  Net flow: Dec 27 +704 τ -> Dec 28 -3.4K τ
Notable moves: HeyDitto CAP Multiple 120.9x -> 112.0x | Targon CAP Multiple 6.7x -> 6.2x |
  ms.computer Capital flow Outflow -> Inflow
What to watch today ("signals, not recommendations"):
  "Outflow confirmed -1.8K τ — Teutonic — Second day of selling · Moderate outflow -1.4K τ
   yesterday, -1.8K τ today - the direction held."
  "Reversing +388 τ — ms.computer — Flipped to inflow · Went from -278 τ yesterday to +388 τ today."
  "Emerging +269 τ — Liquidity — Climbing the flow table · Moderate inflow · Net-flow rank #114
   yesterday, #5 today."
Atlas Map: "120 mapped · 26 excluded for thin liquidity or no measured flow", mapped subnets from
largest outflow to largest inflow (market cap, net 24h flow):
  Teutonic $24M -1.8K τ | Kokoah $6.9M -849 τ | Hone $9.6M -832 τ | iota $22M -728 τ |
  Targon $50M -621 τ | Actual $3.9M -303 τ | Chutes $69M -284 τ | engy $36M -256 τ |
  Gittensor $4.9M -256 τ | Ingot $4.2M -247 τ | NOVA $14M -191 τ | Reliquary $4.2M -190 τ |
  Ridges $6.3M -182 τ | AdTAO $2.0M -173 τ | DaniLabs $2.7M -175 τ | Vanta $39M -168 τ |
  TAOstatus $3.1M -165 τ | Noah $1.0M -141 τ | blockmachine $6.8M -142 τ | TTedu $1.3M -117 τ |
  Apex $4.7M -117 τ | Minos $7.9M -115 τ ... (long tail of negative flows) ...
  ms.computer +388 τ | Liquidity +269 τ
*** Teutonic is Subnet 3, the subnet the OpenTensor Foundation linked to Elon Musk's reply on
    26 Dec 16:47 UTC. It is on its SECOND consecutive day of net outflow. ***

================================================================================
[O] 2026-12-28T16:51Z — https://taostats.io/feature-voting
================================================================================
*** NOT CHAIN GOVERNANCE. *** It is a product feature-request board for the taostats website:
"Vote for the features you want most on Taostats, or suggest your own. The most wanted ideas go on
... one vote per idea, change it any time." Top ideas: "Group wallets in portfolio" 25 votes,
"choose your validator on mobile" 21 votes, "date range filter n explorer" 3 votes ("votes in the
last 7 days"). NO proposal, NO BIP, NO deadline, NO dated event of any kind.
Page also rendered the live TAO ticker: 175.90, -5.71%, Market Cap $2.06B, 24hr Volume $117.65M.

================================================================================
[P] 2026-12-28T16:54:57Z / 16:55:52Z — https://cryptopanic.com/news/bittensor/
================================================================================
News list panel: "Panic Score (╯°□°）╯︵ ┻━┻ — Can't retrieve data. Possible maintenance. Please try
again in a moment."   *** THE TAO STORY LIST DID NOT LOAD. One resource returned HTTP 429. ***
Ticker panel DID load: "Bittensor $TAO -5.22953% $175.800001 | 0.0036269360782844 BTC |
Market cap: $2,062,620,313 #37 | 24h volume: $98,120,715 | Data by coingecko.com"
Watchlist panel: MC $1.79T -0.97% | BTC $48,513 -2.71% | ETH $1542.6 -3.26% | BNB $458.52 -2.40% |
XRP $0.760 -5.32% | SOL $58.90 -2.74% | TRX $0.283 -1.34% | HYPE $68.42 -1.62% |
ZEC $794.01 -2.09% | DOGE $0.047 -2.86% | XMR $388.16 -1.18% | LINK $7.45 -5.09%
Scripted access separately blocked: curl of the public API returned a Cloudflare
"Attention Required!" challenge page (news_cryptopanic_api.json), curl of /news/tao/ returned 0 bytes.

================================================================================
[Q] 2026-12-28T16:29Z — https://coinstats.app/ai/a/latest-news-for-bittensor
    page's own stamp: "Updated 28 Dec, 2026 01:52 UTC · 8 min read"
================================================================================
"Bittensor News Today (28 Dec): Why TAO Is Down"
Key takeaways, verbatim:
  "• Bittensor's burn permanently removes about 1,000 TAO daily since mid-December.
   • Cumulative burned supply surpassed 10,000 TAO at 09:31 UTC on 26 December.
   • Burn rate set at 1,800 basis points, cutting daily issuance by around 28%.
   • Elon Musk replied to Subnet 3 research on looped models on 26 December.
   • Validator nodes migrated to ML-DSA quantum-resistant signatures on 17 December."
Body, verbatim: "The burn switched on at 20:52 UTC on December 16, and on-chain data shows
cumulative burned supply surpassed 10,000 TAO at 09:31 UTC on December 26. By 11:21 UTC on
December 27 the total had reached 11,147 TAO. Over the past seven days it averaged about 1,046 TAO
a day."
"The mechanism draws from subnet liquidity pools. The TAO comes from a pool liquidity tax, not from
wallets or block rewards. The rate is still set at 1,800 basis points, or 18% a year, and the chain
is still in burn mode rather than recycling the TAO. Because burned tokens cannot be re-minted, net
daily supply growth drops from 3,600 TAO to about 2,600 TAO, a daily issuance cut estimated at
around 28%."
"Attention also shifted to Subnet 3 after Elon Musk replied to subnet research. At 16:47 UTC on
Dec. 26, the Opentensor Foundation posted on X that Musk is moving Grok to looped models and had
replied to research on that design from Bittensor's Subnet 3. ... The reply itself is a public
remark on AI architecture; it has not been accompanied by a formal partnership announcement from
either party."
"The OpenTensor Foundation has also said the burn does not affect prices or anyone's balance, since
each subnet pool loses TAO and its subnet token in equal proportion. That makes the burn a
long-term supply factor rather than a direct explanation for intraday selling."
"Why is Bittensor down today? ... No specific news event has been confirmed as the cause of today's
1.84% decline. It looks more like a pullback after a sharp run."
Cited sources listed by the page: coinranking.com, cryptonews.net, cryptobriefing.com,
blockchainreporter.net, finance.biggo.com, blockonomi.com, coincodex.com (7 sources).

================================================================================
[R] 2026-12-28T16:29Z — https://coinranking.com/news/bittensor-burns-about-1000-tao-day-cutting-daily-supply
================================================================================
"Bittensor Burns About 1,000 TAO a Day, Cutting Daily Supply Growth to 2,600 — The OpenTensor
Foundation says the burn has run since December 16 and lowers the maximum supply below 21 million
TAO."
"The burned TAO comes from subnet liquidity pools, and an equal amount of alpha is burned too."
"Because both sides of the pool shrink together, the price and balance in the pools stay unchanged."
"The foundation describes the burn as about 1,000 TAO a day, not a fixed number, so the exact total
depends on how the mechanism runs from one day to the next."
"The burn is a live protocol change, not a one-time event. It continues every day, so the total
amount destroyed keeps growing for as long as the mechanism stays in place."
Sources named by the page: "OpenTensor Foundation: Bittensor burns approximately 1,000 TAO daily ·
ChainCatcher · TradingView (Binance News)".
Page's own live ticker at my read: "Bittensor TAO $182.33 -2.57% 24h Rank #33 Market cap $2.14
billion 24h volume $114.06 million" (stale price widget, not used).
