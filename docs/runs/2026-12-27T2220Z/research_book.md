# Research book scan — run 2026-12-27T2220Z (research desk, stage 2)

**Written:** 2026-12-27T23:00Z. **Fetch window:** 22:49–23:00Z (per-call ledger:
`stage2_data/fetch_log.txt`; raw payloads in `stage2_data/`). **Window assessed:** the next ~36h
(27 Dec ~23:00Z → 29 Dec ~11:00Z) for the four live tickets. Companion to `book_review.md`
(stage 0 verdicts), `venue_audit.md`, `market_read.md` (market desk tape, 22:55Z) and the two
IDEA folders' stage-2 appends. **This desk did NOT edit any live folder's log** (stage 0 already
appended there); nothing was placed, amended or canceled. Classes per the manual: 1 positioning,
2 scheduled, 3 unscheduled wires, 4 crowd odds, 5 structural.

## Book-wide (all four tickets)

- **[22:52–22:56Z, browser] CLASS 2 — macro calendar in-window (FinancialJuice, verified in
  Chrome; display UTC+1 converted; cross-checked federalreserve.gov + bls.gov):** Mon 28 Dec
  13:30Z US Advance Goods Trade Balance (fcst −146.4B) + wholesale/retail inventories advance;
  15:30Z Dallas Fed Mfg (fcst 5.3 vs 6.80); 16:30Z bill/2-year and 18:00Z 5-year auction results;
  21:15–21:30Z Fed H.8/H.10/H.4.1 (minor). Japan 27 Dec 23:50Z industrial output/retail sales.
  Tue 29 Dec: nothing before 13:55Z (Redbook) / 14:00Z (CaseShiller/FHFA). **No CPI/PCE/NFP/FOMC
  decision in-window.** FOMC minutes (Dec 8–9 meeting) **30 Dec 19:00Z — verified OUTSIDE the
  36h window** on both the Fed's December calendar and FJ. BLS: zero releases 28–29 Dec.
  Holiday-week liquidity (Christmas/Boxing Day passed, desks off to Jan 1) is itself a fact:
  thin books amplify any wire. Links: <https://www.financialjuice.com/home>,
  <https://www.federalreserve.gov/newsevents/2026-december.htm>,
  <https://www.bls.gov/schedule/2026/12_sched.htm> (scripted 403; read via web-fetch pipeline).
- **[22:54Z] CLASS 3 — the live unscheduled cluster is MIDDLE-EAST ENERGY ESCALATION
  (FinancialJuice wire, UTC):** 19:10–19:12Z Houthis claim attacks on a Riyadh power station /
  "sensitive target" and a Jeddah power transmission station; 20:55–20:56Z Trump warns Iran
  ("overdoing the pressure", "increase in Iranian military activity"); 21:26–21:29Z Trump
  refuses to sign the Export Controls Modernization Act of 2026 (China ag purchases "DEAD");
  21:31Z UKMTO: **tanker hit by unidentified projectile in the Strait of Hormuz** (18nm NE of
  Khasab, Oman); 21:36–21:37Z Saudi coalition intercepts Houthi drones toward Riyadh; 19:53Z
  senior Iranian official: US requested direct talks earlier this month, Tehran has not replied
  (a diplomatic channel exists — two-way risk). This cluster fits the timing of the market-wide
  17:00–19:00Z tops / 20:00Z reversal (causality inferred, not confirmed). **For the book:** it
  supports the BTC short's risk-off premise and threatens the three alt longs (HYPE/AVAX/TAO);
  an oil-supply shock is also an inflation risk that could move rates expectations either way.
  Link: <https://www.financialjuice.com/home>.
- **[22:55Z] CLASS 4 — crowd odds (Polymarket gamma, fetched 22:54–22:55Z):** BTC >50k at noon
  ET: 28 Dec **35.5%**, 29 Dec **39.5%**, 30 Dec **41%** (>48k: 85/77.5/74%; >52k: 6.1/11.65/16%).
  "Fed Decision in January?" (Jan 26–27 2027 FOMC): **+25bp hike 90.5%**, no change 8%, +50bp
  0.7%, cuts ~0.9% combined — the crowd prices continued tightening after 9 Dec's +25bp to
  4.00–4.25%. Hawkish regime = structural headwind for the alt longs, tailwind for the BTC
  short's direction. Links:
  <https://gamma-api.polymarket.com/events?slug=bitcoin-above-on-december-28-2026> (+29/+30),
  <https://gamma-api.polymarket.com/events?slug=fed-decision-in-january-20260729233815502>.
- **[22:57Z, browser] CLASS 1 — market regime (Sharpe market-brief):** Fear & Greed **16 Extreme
  Fear**; market cap $1.80T −2.34%/24h; 24h liquidations $75.26M (L $38.81M / S $36.44M — no
  cascade); OI $63.60B +0.89%; stablecoin supply $284.01B +0.10%/7d. CoinGlass header: 24h liq
  $144.9M, OI $98.1B (wider coverage). Top losers are alts (ARB/ALGO/CRV/PEPE/WLD/NEAR…) —
  risk-off within crypto. Links: <https://www.sharpe.ai/market-brief>,
  <https://www.coinglass.com/LiquidityHeatmap/BTC>.
- **[22:49Z] CLASS 1/2 — expiries/funding:** Deribit BTC daily options/futures expire 28 Dec
  08:00Z and 29 Dec 08:00Z (in-window, small); no weekly/monthly until 1 Jan 08:00Z (Dec monthly
  expired 25 Dec). DVOL 62.55 (72h 58.8–63.58, easing). All four symbols' funding settles 28 Dec
  00:00Z. Links: <https://www.deribit.com/api/v2/public/get_instruments?currency=BTC&kind=option&expired=false>,
  <https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC>.

## PENDING_2026-12-25T2050Z_BTCUSDT — SHORT 49900, TP 48300, SL 50720

- **CLASS 2:** no BTC-specific scheduled event in-window (calendar above; no ETF flow session
  until Mon 28 Dec US open; CME closed 25 Dec, reopen 28 Dec — gap risk on the reopen is a
  holiday fact, not a print). FOMC minutes 30 Dec 19:00Z outside.
- **CLASS 3:** the escalation cluster above is the live wire risk (two-way: risk-off supports
  the short; a de-escalation headline — the US–Iran talks channel — is the squeeze risk).
  BTC mining difficulty **−5.94% early Sunday 27 Dec** (The Block via Tree News 21:19Z; 2026's
  first annual decline, −14.6% — miner stress, background). BlackRock BTC ETF short interest
  ATH 79.4M shares (Tree News listing; article page JS-empty, date unverified — logged).
  Farside BTC ETF flows: 21 Dec −102.0, 22 Dec +8.3, 23 Dec +58.7, **24 Dec +135.7 (IBIT +140.8)**
  — a strong Christmas-Eve inflow is a counterweight to the short; The Block's "+$7.4M
  Christmas week" (27 Dec 19:02Z) does not reconcile with Farside's daily rows (week
  definition/coverage differs) — both logged, not reconciled. Links:
  <https://tree.news/news/bitcoin-mining-difficulty-drops-5-9-making-2026-its-first-down-year-ever-my6cq59bz2>,
  <https://farside.co.uk/btc/>,
  <https://tree.news/news/the-block-bitcoin-etfs-logged-their-first-positive-christmas-week-with-7-4-g8kchgk74pmx>.
- **CLASS 1 (market desk, cited not re-fetched):** third reclaim of 49900 = 22:16Z wick to
  49906.2 that failed back to ~49480; $11M asks stacked 49900–50720 (wall 50078 $3.92M); thick
  bids 49000–49500 ($30.4M); remaining R:R ~0.99 (market_read.md §3). This desk's CoinGlass BTC
  orderbook read (23:02Z): bid wall **48,280 $12.33M**, ask wall **50,150 $11.75M**, ±1% bids
  heavier +16%, last 49,497.6 — the TP zone 48300 sits just above the largest bid wall; the
  50,150 ask wall caps the reclaim lane below the 50666.6 falsifier.
  Link: <https://www.coinglass.com/LiquidityHeatmap/BTC>.
- **CLASS 4:** >50k 28 Dec 35.5% / 29 Dec 39.5% — crowd sees BTC pinned below the reclaim line
  through the window; >52k 6–12% prices the falsifier zone as unlikely. **Verdict: no scheduled
  catalyst threatens this ticket in-window; the unscheduled escalation cluster currently aligns
  with it; the named risks are a de-escalation headline and the 24 Dec ETF-inflow momentum.**

## PENDING_2026-12-25T2050Z_HYPEUSDT — LONG 68.7, TP 70.9, SL 68.30 (trailed)

- **CLASS 2 — the one dated supply event near the window: HYPE unlock 29 Dec, 14.18M HYPE
  (1.42% of supply, ~$982M at $69.3), per CoinGlass vesting page (fetched 22:57Z; monthly
  cadence: 29 Dec, 29 Jan, 28 Feb…; 57.7% unlocked). SOURCE DISAGREEMENT, logged honestly:**
  DefiLlama /unlocks/hyperliquid says "no upcoming HYPE unlock into circulation" (circ 235.01M
  vs CoinGlass "unlocked" 576.70M — different definitions), and CoinStats' 27 Dec summary says
  the unlock is "scheduled for January". CoinGlass is the only source giving the exact 29 Dec
  date/size; the director should treat 29 Dec as a POSSIBLE contributor-vesting overhang,
  unverified across sources, time-of-day unknown. The ticket's TP 70.9 is 0.35% away (27 Dec
  19:00Z high 70.65) and will likely resolve before 29 Dec — but if it lingers, this is the
  dated risk. Links: <https://www.coinglass.com/currencies/HYPE/vesting>,
  <https://defillama.com/unlocks/hyperliquid>, <https://coinstats.app/ai/a/latest-news-for-hyperliquid>.
- **CLASS 3:** (a) **Hyperliquid Strategies (Nasdaq: PURR) began unstaking ~904,000 HYPE
  (~$62M) 24 Dec**, 7-day queue → tokens free ~31 Dec; The Bull Signal reports a 6 Jan unlock
  of the unstaked tokens ($62.6M); reason undisclosed (CoinStats 27 Dec) — supply overhang
  OUTSIDE the 36h window but named. (b) **Circle commits $300M to Variational** (Hyperliquid
  rival; $100M initial; Variational onto Circle's Arc chain) — Bloomberg 22 Dec, fetched;
  competitive overhang: Variational OI $501.6M +8.52%/7d (Sharpe venue table). Not a 36h print.
  (c) Ecosystem expansion: Trade.xyz OpenAI perp 24 Dec (5x), Stripe/Ramp/Kalshi/Polymarket/
  Kraken perps 25 Dec ($25M OI caps); Q4 perp volume $764B; 57.2% share of decentralized perp
  OI (25 Dec). (d) Assistance Fund bought 14.43K HYPE (~$1.0M) in 24h to 26 Dec 22:19Z; YTD net
  buybacks 12.60M HYPE through 21 Dec; Q4 purchases +40% vs Q3 — ongoing structural bid.
  (e) HYPE ETFs +$18.1M over 14–23 Dec (8 sessions; best day 22 Dec +$4.6M) — Farside's HYPE
  page 404/empty, number from CoinStats, logged. Links:
  <https://coinstats.app/ai/a/latest-news-for-hyperliquid>,
  <https://www.bloomberg.com/news/articles/2026-12-22/hyperliquid-rival-teams-up-with-circle-in-300-million-deal>,
  <https://www.sharpe.ai/open-interest>.
- **CLASS 1:** funding −0.0003%/8h (neutral, market desk §4); tape 22:00Z close 69.519 (22:58Z
  re-fetch) — pulled back from 70.65 with the market; the higher-low ladder (market desk/book
  review) is intact. **Verdict: the 29 Dec vesting date (disputed) is the only scheduled item
  near the window; the live threat is the same market-wide risk-off that hit every alt at
  20:00Z; buybacks + ecosystem news are the structural support. No in-window hard catalyst found.**

## PENDING_2026-12-26T0300Z_AVAXUSDT — LONG 5.79 (35 units), TP 6.06, SL 5.63

- **CLASS 2:** DefiLlama /unlocks/avalanche (fetched 22:58Z): **next unlock 24 Jan 2027, 1.67M
  AVAX ($9.62M, 0.37% of circ, Foundation) — NOTHING in-window.** No AVAX-specific scheduled
  event found in the 36h window on any source fetched. Link: <https://defillama.com/unlocks/avalanche>.
- **CLASS 3/5 (CoinStats 27 Dec, dated items):** staking-reward formula change effective 21 Dec
  (lower rewards for short-duration stakes → slower issuance, governance-driven); REX-Osprey
  AVAX+Staking ETF registration effective 18 Dec; Ava Labs quantum-resistant "Quill" wallet on
  testnet 17 Dec (audit early 2027, Q1 mainnet target). CoinStats: "no AVAX-specific catalyst
  confirmed for today's move" — it tracks the broader sell-off. CAUTION: the same page's
  "broader market pressure" paragraph carries stale numbers (BTC $41k/$45.3k, −49% YTD, ~$2B
  December ETF outflows) inconsistent with the live tape (BTC 49.5k) and Farside (24 Dec
  +135.7M) — flagged, not relied on. Link: <https://coinstats.app/ai/a/latest-news-for-avalanche-2>.
- **CLASS 1:** tape 22:00Z close 5.725 (22:58Z re-fetch) — back under the 5.79 fill; funding
  +0.0100% pin (market desk §4); Binance futures positioning net-long (CoinStats citing
  blockchain.news 26 Dec). **Verdict: no scheduled catalyst in-window; the threat is the
  market-wide risk-off (the ticket is already −0.86% at last print) and its own stalled ladder
  (book review: behind schedule, not refuted; 5.648 close line intact).**

## PENDING_2026-12-27T2150Z_TAOUSDT — LONG LIMIT 181.2 (paper-live, never placed), TP 190, SL 178.4

- **CLASS 2:** DefiLlama /unlocks/bittensor (fetched 22:58Z): **no upcoming TAO unlock into
  circulation; next vesting event 15 Dec 2029 (mining); halvings at supply thresholds (dates
  estimates) — nothing in-window.** Link: <https://defillama.com/unlocks/bittensor>.
- **CLASS 3/5 (shizzyunchained subnet news 27 Dec, fetched; block-checked by that source):**
  burn crossed **11,000 TAO at 27 Dec 02:55 ET (07:55Z)**, 22h24m after 10,000; 24h to 27 Dec
  9:52 ET: issued 3,600, burned ~1,076 → **net +2,524 TAO/day, burn offsets ~30% of new supply**
  (the TAO ticket's Class-5 thesis continues, updated). SN64 Chutes halves TEE text-model prices
  (offer 27 Dec → 2 Jan); SN35 TTedu rewards resumed 26 Dec 16:49 UTC after a ~2-week review
  hold; SN91 Cascade miner-software deadline **28 Dec 00:00Z** (subnet operational item, removed
  a plagiarism winner — minor, no TAO-level supply impact). Link:
  <https://shizzyunchained.com/subnet-news/2026-12-27>.
- **CLASS 1 — the bid is close:** 22:00Z completed close **181.69** (22:58:32Z re-fetch; 20:00Z
  184.53, 21:00Z 183.46) — the drift leg the book review said had not started HAS started;
  price is 0.49 (0.27%) above the 181.2 bid. A fill is plausible within hours; the risk-off
  tape that started the drift is also the threat to the long's 190 target. Funding +0.0016%/8h
  neutral (market desk §4). **Verdict: no scheduled catalyst in-window; burn dynamics supportive;
  the market-wide turn is the two-way risk — it may fill the bid and then keep pressing toward
  the 179.5 invalidation. Placement/size remain the director's call (this desk places nothing).**

## NOT FOUND / NOT FETCHED (book scan)

- CoinGlass forward liquidation heatmap: /LiquidationHeatmap/ZEC, /LiquidationHeatmap,
  /pro/i/liquidation-heatmap all 404 in-browser (3 attempts) — no forward liq levels for any
  book symbol; orderbook heatmaps (BTC/ZEC) DID work and are cited above.
- Sharpe funding-rates UI not opened (API funding used); Sharpe liquidation-heatmap is
  realized-liq only (no price levels).
- Farside HYPE ETF page: /hype/ 404, /hyperliquid/ empty — HYPE ETF flow number from CoinStats.
- Tree News BlackRock-short-interest article page: JS-empty ("Loading the story…") — headline
  + listing date only, article date unverified.
- Aster announcement page: JS-empty; Binance listing feed (latest 15, 17–23 Dec): no ZEC/SOL/
  HYPE/AVAX/TAO item; deeper catalogs not fetched.
- DefiLlama unlocks/emissions API: 404/402 (paywall) — website pages used instead.
- CME FedWatch: not attempted this run (JS tool; Polymarket Fed odds used as the crowd proxy).
- HYPE 29 Dec unlock: exact time-of-day and category breakdown not fetched (CoinGlass table
  "Main Categories" column empty); DefiLlama/CoinStats disagree — flagged, not resolved.

*Research desk — read-only on the book. No live folder log edited, no venue state changed,
no ticket decided. The decision and size are the director's.*
