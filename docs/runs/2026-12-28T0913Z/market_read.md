# Market read — run 2026-12-28T0913Z (market desk · stage 2 positioning)

**Desk:** market desk (tape + positioning). **Written:** 2026-12-28T09:59Z, postscript 10:03Z (shell clock).
**Fetch window:** 2026-12-28T09:49:05Z → 09:49:26Z (Aster/Binance/Bybit/OKX public REST), supplement
09:53:15–17Z (Aster 1m×300, Bybit OI history), browser probes 09:54:21–09:55:40Z (Sharpe, CoinGlass),
final freshness refresh 09:56:47–49Z. ccxt cross-check ≈09:49Z.
**Venue of record:** Aster futures `https://fapi.asterdex.com` — **PUBLIC endpoints only; no signed
calls, no venue writes** (account `main` not needed for anything below).
**Subjects:** the two stage-1 SHORT survivors `IDEA_2026-12-28T0941Z_ZECUSDT` / `IDEA_2026-12-28T0941Z_SOLUSDT`
(retests of broken floors after the overnight risk-off flush). Companion to `stage1_candidates.md` and
`book_review.md` (same run dir). This file is the desk's only write: no `research_log.txt` append (research
desk owns it in parallel), no IDEA-folder edit, no level amendment, no ticket decision.
**Raw payloads + scripts:** `artifacts/stage2_market_scratch/run_2026-12-28T0913Z/` (outside the journal;
`fetch_log.txt` there is the per-call timestamp ledger; `report.txt` the computed tape report). Every number
below reproduces from those payloads. Prior-run observations are cited as **P1** =
`docs/runs/2026-12-27T2220Z/market_read.md` (fetches 27 Dec 22:48:58–22:50:26Z); stage-1 as **S1**
(`stage1_candidates.md`, fetches 09:36–09:41Z).

## Feed register (every claim cites an F#; fetch ts = when this desk pulled it)

| F# | Feed / endpoint | Params | Fetch ts (UTC, 28 Dec) | Data ts / freshness |
|---|---|---|---|---|
| F0 | Aster `/fapi/v3/time` | — | 09:49:05.622Z | serverTime **09:49:05.516Z** |
| F1 | Aster `/fapi/v3/premiumIndex` | all symbols, one call | 09:49:05.891Z | every entry `time` 09:49:05.000Z; 658 USDT pairs; **0 stale >120s** |
| F2 | Aster `/fapi/v3/fundingInfo` | all symbols | 09:49:06.157Z | cfg `time` 09:47:59.000Z (interestRate, interval, cap/floor) |
| F3–F12 | Aster klines 1h×200 / 4h×60 / 1d×30 / 1m×120, depth×1000, trades×1000, openInterest, fundingRate×200, bookTicker, ticker/24hr | ZECUSDT | 09:49:06.415Z → 09:49:08.891Z | depth E 09:49:07.282Z (603 bids/617 asks); **OI snapshot 09:43:56.490Z (5.2 min old)**; bookTicker 09:49:08.500Z; ticker closeTime 09:48:44.200Z; funding settlements 23 Oct 00:00Z → 28 Dec 08:00Z |
| F13–F22 | same set (depth×500) | SOLUSDT | 09:49:09.242Z → 09:49:11.750Z | depth E 09:49:10.123Z (500/500); **OI snapshot 09:47:03.540Z (2.0 min old)**; bookTicker 09:49:11.350Z; ticker closeTime 09:49:10.100Z |
| F23–F32 | same set (depth×500) | BTCUSDT | 09:49:12.099Z → 09:49:14.362Z | depth E 09:49:12.976Z (500/500, asks end 49040.0); **OI snapshot 09:45:32.208Z (3.6 min old)**; bookTicker 09:49:13.950Z; ticker closeTime 09:49:11.900Z |
| F33 | Aster `/futures/data/openInterestHist`, `/futures/data/topLongShortPositionRatio` | ZECUSDT 1h | 09:49:14.711Z / :14.960Z | **HTTP 404 both** (re-probe of last run's absence) |
| F34 | Binance `/fapi/v1/premiumIndex` | ZEC/SOL/BTC | 09:49:15.232 / :17.700 / :19.741Z | data `time` 09:49:15 / :17 / :19.000Z |
| F35 | Binance `/fapi/v1/fundingRate` | limit 30 each | 09:49:15.946 / :17.982 / :20.012Z | last settlements to 28 Dec 08:00Z |
| F36 | Binance `/fapi/v1/openInterest` | each | 09:49:16.220 / :18.258 / :20.292Z | venue ts 09:49:08.895 / :12.992 / :17.608Z |
| F37 | Binance `/futures/data/openInterestHist` | 1h limit 48 each | 09:49:16.497 / :18.531 / :20.569Z | 26 Dec 10:00Z → 28 Dec 09:00Z; **coin-denominated, cross-venue proxy NOT Aster** |
| F38 | Binance `/futures/data/topLongShortPositionRatio` | 1h limit 30 | 09:49:16.775 / :18.813 / :20.848Z | to 28 Dec 09:00Z; top-trader POSITIONS |
| F39 | Binance `/futures/data/globalLongShortAccountRatio` | 1h limit 30 | 09:49:17.051 / :19.085 / :21.130Z | to 09:00Z; ACCOUNTS |
| F40 | Binance `/futures/data/takerlongshortRatio` | 1h limit 30 | 09:49:17.327 / :19.365 / :21.407Z | to 08:00Z; taker buy/sell VOLUME |
| F41 | Binance `/fapi/v1/allForceOrders` | ZEC limit 20 | 09:49:21.777Z | **HTTP 404 (deprecated endpoint)** |
| F42 | Bybit `/v5/market/tickers` | linear, each | 09:49:22.039 / :22.470 / :22.901Z | fundingRate, nextFundingTime, OI+value (no ts field) |
| F43 | Bybit `/v5/market/funding/history` | linear, limit 12 | 09:49:22.224 / :22.653 / :23.095Z | to 28 Dec 08:00Z |
| F44 | OKX `/api/v5/public/funding-rate` | ZEC/SOL-USDT-SWAP, BTC | 09:49:23.391 / :24.171 / :24.960Z | current period, fundingTime 16:00Z |
| F45 | OKX `/api/v5/public/funding-rate-history` | limit 12 | 09:49:23.660 / :24.431 / :25.224Z | to 28 Dec 08:00Z |
| F46 | OKX `/api/v5/public/open-interest` | SWAP, each instId | 09:49:23.911 / :24.691 / :25.478Z | ts 09:49:23.804 / :24.577 / :25.369Z; **oiCcy = coin OI** |
| F47 | OKX `/api/v5/rubik/stat/contracts/open-interest-volume` | ccy ZEC/SOL/BTC period 1H | 09:49:25.755 / :26.029 / :26.299Z | 720 rows [ts, oiUSD, volUSD]; 30d of 1H |
| F48 | ccxt-market `get-price` (Binance) | ZEC/SOL/BTC | ≈09:49Z (tool returns no venue ts) | 782.8 / 58.84 / 48370.33 |
| F49 | Aster `/fapi/v3/klines` 1m limit 300 | each | 09:53:15.664 / :16.417 / :16.902Z | covers ~04:53/04:54Z → 09:52/09:53Z |
| F50 | Bybit `/v5/market/open-interest` | linear, intervalTime 1h limit 24 | 09:53:15.879 / :16.617 / :17.100Z | 27 Dec 10:00Z → 28 Dec 09:00Z; coin OI |
| F51 | Sharpe `/liquidation-heatmap` (aggregate table) via real browser | — | **09:54:21Z** (page-clock eval) | "Last 24 hours in 4-hour UTC blocks · Binance, Bybit, Deribit"; 08:00–12:00 block still filling |
| F52 | Sharpe `/liquidation-heatmap/zec` and `/sol` via browser | — | 09:54:35Z | **STALE caches — named in §3, NOT used** (price fields 776.20 / 59.70 vs live tape) |
| F53 | CoinGlass `/LiquidityHeatmap/BTC` (orderbook heatmap, Binance perp) via browser | — | ≈09:54:50Z | page "Live"; last 48,376.9 |
| F54 | CoinGlass `/LiquidityHeatmap/ZEC` and `/SOL` via browser | — | ≈09:55:05–15Z (eval 09:55:19.643Z) | Binance perp books, wall-age annotations |
| F55 | CoinGlass `/LiquidationHeatMap/ZEC` (price-level liquidation heatmap) via browser | — | ≈09:55:40Z | **"Sign in to view the liquidation heatmap" — login wall, NO_DATA** |
| F56 | Aster final refresh: bookTicker + ticker/24hr + premiumIndex | each / all | 09:56:47.414Z → 09:56:49.024Z | bookTicker ts 09:56:47.250 / :47.800 / :48.350Z; ticker closeTime 09:56:34.550 / :42.850 / :36.450Z; premiumIndex `time` 09:56:48.000Z |
| F57 | Aster `/fapi/v3/klines` 1h limit 3 + bookTicker (postscript) | each | 10:03:05.140Z → 10:03:06.540Z | **09:00Z bar COMPLETED** (closeTime 09:59:59.999Z passed); bookTicker ts 10:03:05.250 / :05.800 / :06.400Z |

**Clock audit (F0 vs shell):** serverTime 09:49:05.516Z vs wall 09:49:05.622Z at the same instant =
**−106 ms**. Wall clock and tape agree; neither is drifting. The **09:00Z 1h bar is FORMING** in every
symbol (completes 10:00Z); its "close" is the last print. All close-based checks below use **completed**
bars unless explicitly flagged forming. The 09:27Z bounce highs and 07:45–07:48Z flush lows are 1m-bar
prints (F49), not hourly closes.

**Tape at write time (F56, 09:56:47–49Z):** ZEC **780.99** (bid 780.83 / ask 780.87), 24h −3.38%, low
766.44; SOL **58.73** (58.73/58.74), −2.67%, low 58.03; BTC **48336.0** (48336.0/48336.1), −2.69%, low
47659.2. All three **faded in unison after the synchronized 09:27Z bounce peak** (ZEC 786.83→780.99,
SOL 58.89→58.73, BTC 48407.1→48336.0; F49+F56). Risk-off persists; the bounce is stalling, not reversing.

---

## 1. FUNDING — ZEC +0.0100% is the neutral pin, NOT a dislocation; SOL shorts pay market-wide, and the rate is deepening

### 1a. Aster current (F1 @09:49:05Z data; F56 @09:56:48Z data; next settle 16:00Z both reads)

| Symbol | lastFundingRate 09:49Z | 09:56Z (F56) | Mark / Index 09:49Z | Basis | fundingInfo (F2, cfg 09:47:59Z) |
|---|---|---|---|---|---|
| ZECUSDT | **+0.00010000 (+0.0100%/8h)** | +0.00010000 (unchanged) | 782.611 / 782.857 | **−0.0315%** | interestRate **0.00010000**, interval 8h, **cap ±0.02 (±2%/8h)** |
| SOLUSDT | **−0.00011143 (−0.0111%/8h)** | **−0.00011369 (−0.0114%)** | 58.798 / 58.841 | **−0.0727%** | interestRate 0.00010000, interval 8h, **cap ±0.00375 (±0.375%/8h)** |
| BTCUSDT | −0.00001003 (−0.0010%/8h) | −0.00001508 | 48345.2 / 48381.4 | −0.0748% | interestRate 0.00010000, interval 8h, cap ±0.003 |

- **ZEC +0.0100% = the venue's interest-rate default pin, confirmed three ways:** (i) it equals the
  `interestRate` field exactly (F2); (ii) **155 of the last 200 ZEC settlements sit at exactly +0.0001**
  (F8, window 23 Oct 00:00Z → 28 Dec 08:00Z), including all of the last 9 (25 Dec 16:00Z → 28 Dec 08:00Z);
  (iii) the same +0.0100% prints on **Binance, Bybit and OKX simultaneously** (§1c). The 99.0th-percentile
  rank of the current rate in its own history is a **pin artifact**, not long crowding. ZEC has settled
  **+0.0697% (07 Nov 16:00Z)** and **−0.0016% (11 Dec 00:00Z)** within this 200-settlement window (F8) —
  +0.0001 is neither cap nor extreme. The fundingFeeCap is ±2%/8h: the current rate is **0.5% of the cap**.
  **Verdict: neutral pin. No dislocation. The "cap" points nowhere — it is 200× away.**
- **SOL −0.0111% → −0.0114% is a real low-tail print:** **4.5th percentile** of 200 settlements (F18);
  window min **−0.0251% (21 Nov 00:00Z)**, max +0.0100%. The rate is **deepening through the flush and
  bounce**: 28 Dec 00:00Z **−0.0009%** → 08:00Z **−0.0051%** (F18) → 09:49Z −0.0111% → 09:56Z −0.0114%
  (F1/F56). Stage-1's −0.0106% (S1, 09:37Z) drifted to −0.0114% by 09:56Z — **named drift, same direction**.
  Shorts are paying, and paying more each hour. Still only **3.0% of the ±0.375% cap** — not a cap story.
- **Basis:** all three perps at a **discount to index** (−0.03% to −0.07%, F1) — mild sell-side pressure,
  no long premium anywhere. Venue-wide (F1): 658 USDT pairs, **76 pinned at +0.0001, 58 above, 113
  negative, 0 stale**.

### 1b. Recent settlement history (F8/F18/F28, Aster fundingRate ×200; last 9 shown in report.txt)

ZEC: nine consecutive +0.0100% pins through the double top, the break and the flush — funding gave **no
crowding warning before the breakdown and none after** (same behavior as the 22 Dec +28.3% squeeze, P1 §1b).
SOL: +0.0100% (25 Dec 16:00Z) → +0.0093 → −0.0048 → +0.0072 → +0.0014 → +0.0036 → +0.0031 → **−0.0009
(28 Dec 00:00Z) → −0.0051 (08:00Z)** — the flip to negative coincides with the floor break and is widening.
BTC: mixed ±0.007%, last −0.0028% (27 Dec 16:00Z), +0.0032/+0.0025 — neutral.

### 1c. Cross-venue funding — who is out of line (F34/F42/F44 current; F35/F43/F45 history; all next settle 16:00Z)

| Venue / feed | ZEC %/8h | SOL %/8h | BTC %/8h |
|---|---|---|---|
| **Aster** (F1, 09:49:05Z; F56 09:56:48Z) | **+0.0100** | **−0.0111 → −0.0114** | −0.0010 → −0.0015 |
| Binance (F34, 09:49:15–19Z) | +0.0100 | −0.0113 | −0.0027 |
| Bybit (F42, 09:49:22Z) | +0.0100 | **−0.0127** (most negative) | +0.0035 |
| OKX (F44, 09:49:23–25Z) | +0.0100 | −0.0052 (least negative) | +0.0013 |

- **ZEC: nobody is out of line.** All four venues print the same +0.0100% neutral default. The only recent
  divergence: **OKX ZEC settled −0.0134% at 27 Dec 16:00Z** and −0.0006% at 08:00Z (F45) — briefly negative
  during the breakdown — and Bybit +0.0007% at 28 Dec 00:00Z (F43); both back at the pin by 08:00Z.
  **No venue's cap is pointing any direction; strategy-5 dislocation is NOT established on ZEC.**
- **SOL: the whole market is negative — Aster is mid-pack, not the outlier.** Bybit −0.0127% is the extreme,
  OKX −0.0052% the mildest. Binance history (F35) shows the same flip: +0.0031% (27 Dec 16:00Z) → −0.0010%
  (28 Dec 00:00Z) → −0.0072% (08:00Z). **This is market-wide short-side pressure on SOL, not an Aster
  dislocation** — and it is the one genuine positioning signal in the funding set: shorts pay to stay.

### 1d. SOL carry over a ~24–36h life (the brief's quantification)

Settlements inside the life (nextFundingTime 16:00Z, F1/F56): **28 Dec 16:00Z, 29 Dec 00:00Z, 08:00Z**
(3 in 24h from ~09:50Z), **+ 29 Dec 16:00Z** (4th in 36h). At the 09:56Z rate −0.0114%/8h:
**24h ≈ 3 × 0.0114% = 0.034% of notional PAID by the short; 36h ≈ 4 × 0.0114% = 0.045%** (at the 09:49Z
−0.0111%: 0.0334% / 0.0446%; at stage-1's −0.0106%: 0.0318% / 0.0424%). **Per $1,000 notional: $0.33–0.45.**
If the rate keeps deepening at the observed pace (~+0.0005/h of rate), the 36h cost stays <0.06%.
**Against targets of −2.3% / −4.8%, carry is a rounding error — its weight is as a crowding signal (§6),
not as a cost.** ZEC's short RECEIVES the pin: +0.030% (24h) / +0.040% (36h) — a tailwind of the same
rounding-error size. Funding settles 16:00Z today, inside any ticket written now (F1).

---

## 2. VWAP SHELVES — ZEC's SL zone sits under the coil mean (not clean air); SOL's SL is above every VWAP but inside the 18 Dec wick-sweep geometry

**Method (named):** VWAP = Σ(TP·baseVol)/Σ(baseVol), TP=(H+L+C)/3, from Aster 1h klines (F3/F13);
each bar's volume lumped at its typical price — an approximation, not a venue VWAP field. Completed bars
unless noted; the forming 09:00Z bar included only where flagged. Cross-check: the venue's own 24h
`weightedAvgPrice` field (F56 ticker, 09:56:34–42Z) = **ZEC 798.0302, SOL 59.7472, BTC 49100.8** —
consistent with the computed 24h values below (trade-weighted vs bar-TP method difference ~0.2%).

| VWAP anchor | ZEC (last completed close 781.01, 08:00Z) | SOL (last completed close 58.62) |
|---|---|---|
| Rolling 5d (120 completed 1h) | **779.21 — below price** | **60.16 — below the 60.45 shelf** |
| Rolling 7d (168 completed 1h) | **754.69 — below** | **59.51 — below** |
| Rolling 24h (24 completed) | **799.55** (venue field 798.03) | **59.82** (venue field 59.75) |
| Session 28 Dec 00:00Z (9 completed) | 784.32 (784.19 incl forming) — above price | 59.01 (58.99) — above price |
| Anchored coil/floor start | **25 Dec 15:00Z (66 bars): 803.15** (802.94 incl forming) | 27 Dec 02:00Z (31 bars): 59.84 (59.82) |
| Anchored break candle | 27 Dec 23:00Z (10 bars): 786.84 (786.60) | 28 Dec 02:00Z (7 bars): 58.86 (58.85) |
| Anchored flush low 28 Dec 07:00Z | 776.15 (777.44 incl forming) | 58.54 (58.57) |

### 2a. ZEC SL zone (must sit above the 798.40 reclaim high; illustrative 800–802) — **NOT clean air**

- **The 23 Nov mechanism does NOT reproduce via the 5d/7d means:** both sit BELOW price (779.21 / 754.69;
  they span the 22 Dec squeeze and 23 Dec flush, same drag as P1 §1c). There is no 5d/7d upper shelf to
  sweep into.
- **But the relevant upper means sit right on the SL zone:** the **24h VWAP 799.55 is INSIDE 798.4–802**,
  and the **coil-anchored VWAP 803.15 sits just above it**. Price 781 is below both the session mean
  (784.32) and the coil mean. Volume acceptance (profile, §2c): **798.4–802 = 7.5%** of window volume,
  **POC 802–810 = 38.2%**. An SL at ~800–802 parks at the **lower edge of the coil's value area, below the
  coil mean** — a mean-reversion sweep to 803 takes it out.
- **The sweep is already demonstrated once:** 28 Dec 03:00Z reclaimed to **798.40** (C 797.00) then failed
  (04:00Z C 788.16, **82.8% taker sell**) (F3). Pre-break, 27 Dec 20:00–22:00Z **closed above the zone
  three hours running** (804.40 / 802.48 / 804.78, high 811.68) before the 23:00Z break (F3). The zone is
  traded-through territory, not air. Fresh ATR14(1h) = **12.67 (1.62%)** (F3, simple mean of last 14 TR,
  completed bars; stage-1's 11.28 rolled — method named): an SL at 800–802 is **<1×ATR from the 798.40
  print**, inside the 23 Nov / BNB sub-ATR sweep band.
- **Cross-venue supply sits in the zone too:** Binance ask wall **801.2, $1.26M, appeared ~2 min before
  09:55Z** (F54) — contested, not empty.
- **Tape-clean SL locations (facts, not amendments):** above **811.68** (the pre-break bounce high) clears
  the last demonstrated upward print; above **819 / 825.08** clears the secondary shelf and the failed-
  breakout high; above **836.22** clears everything since 25 Dec (P1's sweep-proof line, still unbroken —
  max high since 27 Dec 20:00Z = 825.08, F3). The falsifier as written (1h close > 798.40 that holds) is
  the director's; this desk reports that **an SL just above 798.40 sits under the 803.15 coil VWAP with a
  demonstrated sweep to 798.40 already on the tape**.

### 2b. SOL SL zone (above the 60.45 shelf; illustrative 60.5–60.6) — **above every VWAP, but the 18 Dec geometry**

- **No VWAP shelf above the SL:** 5d **60.16**, 7d **59.51**, 24h **59.82**, floor-anchored **59.84**,
  session **59.01** — ALL below 60.45. The 23 Nov upper-VWAP-sweep mechanism is **absent** on SOL.
- **But the SL is sub-0.6% above the shelf high:** 60.5–60.6 is only **+0.08–0.25% above 60.45** (26 Dec
  18:00Z high, F13). That is exactly the 18 Dec loss geometry (SL 0.2% above the swing high, taken in one
  bar; recap LOSS-2.88%_2026-12-18T1012Z). The demonstrated range extends to **61.32** (27 Dec 19:00Z
  lower high, F13); acceptance **60.45–60.6 = 4.9%, 60.6–61.32 = 15.0%** (§2c). No completed 1h close
  above 60.45 since 27 Dec 20:00Z (F13) — the shelf has held on closes, but wicks traded to 61.09–61.32.
- **Book context:** Binance walls **60.0 ($6.72M) / 60.2 ($8.27M, up 1.1h) / 60.4 ($6.16M)** (F54) sit
  BELOW the SL — supply capping the bounce under the stop; **Aster asks 60.45–61.32 are near-empty
  (~$2.4k total)** (F15) — if 60.45 goes on Aster, there is little resting resistance until 61.32–62
  ($71k). Fresh ATR14(1h) = **0.584 (1.00%)** (F13; stage-1's 0.516 rolled): 60.5–60.6 is ~1.9–2.1×ATR
  above the 59.38 floor, but only ~0.1–0.3×ATR above the shelf print itself.
- **Verdict: clean on the VWAP axis, exposed on the wick-sweep axis.** A sweep-proof SL per the tape sits
  above **61.32** (the last lower high); 60.5–60.6 is the 18 Dec "stop parked on a level the market trades
  through" shape. Facts for the director; no level is amended here.

### 2c. Volume profile (each 1h bar's volume spread uniformly across [L,H]; completed+forming; F3/F13)

**ZEC, window 25 Dec 15:00Z → now (67 bars, 35,994 ZEC):** 730–743 **0.0%** / 743–766 **0.0%** /
766–780 5.0% / 780–787 5.8% / 787–794 7.6% / 794–798.4 13.4% / **798.4–802 7.5%** / **802–810 38.2%
(POC)** / 810–819 16.4% / 819–836 6.1% / 836–850 **0.0%**. Zero acceptance below 766 and above 836 in
the window — both target zone and ceiling are wick-only territory.
**SOL, window 26 Dec 00:00Z → now (58 bars, 2.56M SOL):** 56–56.46 **0.0%** / 56.46–57.91 **0.0%** /
57.91–58.03 0.6% / 58.03–58.9 9.9% / 58.9–59.38 11.7% / **59.38–60.45 57.8% (POC)** / 60.45–60.6 4.9% /
60.6–61.32 15.0% / 61.32–62 0.2%. The 59.38–60.45 range is where the market's volume lives; below 57.91
is air on this venue's window.

---

## 3. OI + LIQUIDATION SKEW — the flush hurt LONGS 2–5:1; ZEC OI is not building into the bounce (covering, not squeeze fuel); SOL OI held + funding deepening = shorts paying to stay

### 3a. Aster OI snapshots (F7/F17/F27 — raw venue units, coin conversion UNVERIFIED, no contractSize in exchangeInfo per S1 09:37Z)

| Symbol | OI now (venue units) | Snapshot ts | Age at fetch | vs prior run P1 (27 Dec ~22:44–22:46Z) |
|---|---|---|---|---|
| ZEC | **4,802.900** | 09:43:56.490Z | 5.2 min | 5,062.157 → **−5.12%** |
| SOL | **1,540,961.42** | 09:47:03.540Z | 2.0 min | 1,522,953.56 → **+1.18%** |
| BTC | **5,460.943** | 09:45:32.208Z | 3.6 min | 5,458.754 → +0.04% |

The openInterest endpoint updates on a slower cadence than the tape — ages named, not treated as live.
**Aster OI history: NO_DATA** (F33, `/futures/data/*` 404 re-probed 09:49:14Z). Aster coin-OI-vs-price
trend is therefore read from the snapshots + cross-venue histories below, labelled as such.

### 3b. Cross-venue coin-OI since the flush (Binance F37; Bybit F50; OKX F46/F47 — NOT Aster)

**Binance coin-OI (F37, 1h, to 28 Dec 09:00Z):**

| Hour (UTC) | ZEC (coin) | SOL (coin) | BTC (coin) |
|---|---|---|---|
| 27 Dec 20:00Z (pre-break) | 518,617 | 9,771,263 | 119,628 |
| 27 Dec 23:00Z (ZEC break) | 508,530 | 9,667,603 | 118,575 |
| 28 Dec 02:00Z (SOL break) | 504,171 | 9,740,654 | 117,029 |
| 28 Dec 07:00Z (flush low) | 508,440 | 9,738,347 | 117,951 |
| 28 Dec 09:00Z (last) | **508,046** ($396.9M) | **9,698,403** ($568.4M) | **118,213** ($5697.1M) |
| 27 Dec 23:00Z→07:00Z / 07:00Z→09:00Z | **−0.02% / −0.08%** | **+0.73% / −0.41%** | −0.53% / +0.22% |

*(Window note: the first leg is measured from 27 Dec 23:00Z — ZEC's break hour — for all three. SOL's own
break was 28 Dec 02:00Z: from its own break to the flush low SOL coin-OI was **−0.02% (flat)**; the +0.73%
build happened 23:00Z→02:00Z, before the break. BTC has no symbol-specific break hour.)*

**Bybit coin-OI (F50, 1h, to 09:00Z):** ZEC 143,444.6 (27 Dec 20:00Z) → 138,824.1 (23:00Z) → 132,602.3
(07:00Z) → **128,241.3** (09:00Z): **−4.48% break→flush, −3.29% flush→last, −10.6% from the pre-break
peak**. SOL 5,033,043.7 → 5,030,215.0 → **5,027,833.1**: **−0.06% / −0.05% (flat)**. BTC 70,735.4 →
69,555.3 → **66,758.0**: −1.67% / **−4.02%** (most of the drop in the 09:00Z hour).
**OKX (F46 snapshots 09:49:23–25Z):** ZEC **183,955.73 coin ($143.8M)**, SOL **2,864,049.9 ($168.3M)**,
BTC **34,919.77 ($1687.5M)**. Rubik 1H history (F47) is **USD-only**; approx coin = oiUSD ÷ Aster 1h close
(method named, approximation): ZEC ~186,930 (27 Dec 20:00Z) → ~188,334 (08:00Z) **+0.75%**; SOL ~3.40M →
~3.44M **+1.06%**; BTC ~49,600 → ~49,535 **−0.13%**.

**Synthesis (the squeeze question):**
- **ZEC: OI is NOT rising into the bounce.** Binance flat (−0.08% off the low), Bybit −3.3% off the low
  (−10.6% from the peak), OKX +0.8%, Aster units −5.1% vs last night. Mixed-to-down = **mild deleveraging;
  the bounce is short-covering + bid absorption, not new-long squeeze fuel.** The 766.44 flush did NOT
  cascade (OI barely moved through it) — but note the other side: **Binance top traders are still 61–62%
  long and flat through the whole flush (§6)** — longs held their positions, they were not forced out.
- **SOL: OI held everywhere** (Binance +0.73% from 27 Dec 23:00Z to the flush low — build front-loaded
  before its own 02:00Z break, flat from the break itself; Bybit flat, OKX +1.1%) **while funding
  deepened to the 4.5th percentile (§1)** — positions were not flushed and **shorts are paying to stay**.
  That is the more squeeze-prone configuration of the two on the funding/OI axis.
- **BTC: mixed** (Binance +0.22% off the low, Bybit −4.0%) — mild rebuild on one venue, trim on another.

### 3c. Liquidation skew — REAL forced-flow data (F51 Sharpe aggregate, browser, 09:54:21Z; Binance+Bybit+Deribit, NOT Aster)

| Coin | 24h LONGS liq | 24h SHORTS liq | Skew | Flush block 04:00–08:00Z | Current block 08:00–12:00Z (filling) |
|---|---|---|---|---|---|
| ZEC | **$3.13M** | $1.58M | **2.0 : 1 long** | **$1.70M** (its largest block) | $194.30K |
| SOL | **$3.68M** | $707.28K | **5.2 : 1 long** | **$2.00M** (largest) | $12.07K |
| BTC | **$40.48M** | $14.89M | **2.7 : 1 long** | **$19.48M** (largest) | $2.19M |

**The overnight flush was a forced-LONG event on all three** — longs already got hurt 2–5:1, concentrated
in the 04:00–08:00Z block that contains the 07:45–07:48Z lows. Current-block liquidations are small
(ZEC $194K, SOL $12K) — the bounce is not liquidating shorts in size. Market-wide context (F53 CoinGlass
header ≈09:54:50Z): 24h liquidations **$317.76M (+308.5%)**, long/short 49.46%/50.54%.
**STALE named (F52):** Sharpe's per-coin pages `/zec` `/sol` (09:54:35Z) show price fields **776.20 /
59.70** vs the live tape 782 / 58.8, inconsistent block windows and totals ($4.53M vs $4.70M ZEC; SOL
window rotated to end 04:00Z) — **stale caches, not used**. The aggregate table (F51) is the feed of record
for skew; it carries **USD by 4h block, no price levels**.

### 3d. Where forced positions sit (price-level heatmap NO_DATA — bands below are INFERENCE, labelled)

**NO_DATA:** CoinGlass price-level liquidation heatmap = **login wall** (F55, ≈09:55:40Z, "Sign in to
view"); Binance `allForceOrders` = **404 deprecated** (F41); Sharpe gives no levels (F51). The bands below
are inferred from structure + book + OI, not heatmap data:
- **ZEC below 766.44 (long stops / cascade lane):** the coil longs' stops at 787–794 already ran once
  (23:00Z break, 02:00Z close below) without an OI cascade — positions held. Below the flush low the Aster
  bid book is **thin: 755–766.44 $72k, 743–755 $163k, 738–743 $18k** (F5) and the window profile shows
  **0% acceptance 730–766** (§2c) → a clean break of 766.44 travels fast toward the **742.94 / 738.06**
  target structure; first cross-venue defense is Binance's **767.0 bid wall $2.04M** (F54) 0.56 above the
  low, then 751 bids ($51k+$35k+$19k walls, F5).
- **ZEC above 798.40 (short stops / squeeze lane):** Aster asks **793.75–810 total ~$149k** (F5) — thin;
  above 810: $19k to 819, $76k to 836.22, $7k to 845. A 1h close above 798.40 that holds opens a fast lane
  to **811.68 / 825.08 / 836.22** (the 23 Nov 795→902.40 pattern, P1). Binance's new **801.2 ask wall
  $1.26M** (F54) is the only size parked in the lane.
- **SOL below 58.03:** Aster bids **57.91–58.03 $1k, 56.46–57.91 $166k** (F15), profile **0% acceptance
  56–57.91** → air pocket; **Binance bid wall 57.6 $8.55M** (F54) is the first real cross-venue defense
  below the low — target **57.91 sits just above it**, 56.46 sits in the air below.
- **SOL above 60.45:** Aster asks near-empty to 61.32 (§2b); short stops above the shelf and above 61.32;
  Binance supply 59.6–60.4 ($4.9–8.3M walls, F54) must be eaten first.

---

## 4. ORDER BOOK — demonstrated supply NOW: ZEC 786.8–793.75 (~$3.9M Aster, retest SOLD into at 09:28Z); SOL 58.8–59.2 ($4.6M Aster + $5.7M Binance) BEFORE the entry zone; the SOL retest has not printed

Spreads (F9/F19/F29 @09:49Z; F56 @09:56:47Z): ZEC 782.18/782.25 → **780.83/780.87** (~0.005–0.009%);
SOL 58.76/58.77 → **58.73/58.74**; BTC 48325.0/48325.1 → **48336.0/48336.1**. Tight, placeable.
Single snapshots; resting size is pullable (persistence caveat below).

### 4a. ZEC (F5, depth E 09:49:07.282Z, 1000 levels; bids 1.80–782.35 / asks 782.45–2331.0)

| Zone | Resting size | Walls | Read |
|---|---|---|---|
| **ASK 782–787** | 2,644.9 ZEC / **$2.08M** / 76 | **786.78 ($471k)**, 784.57 ($201k), 785.74 ($197k) | supply right at the retest high 786.83 |
| **ASK 787–793.75** | 2,312.2 / **$1.83M** / 32 | **789.89 ($626k), 792.35 ($608k)**, 790.46 ($227k) | the broken-floor underside is HEAVILY offered |
| ASK 793.75–798.4 | 48.9 / $39k / 15 | 794.76 ($9k) | thin above the floor cluster |
| ASK 798.4–802 (SL zone) | 59.0 / $47k / 14 | 798.45 ($30k) | thin on Aster; Binance 801.2 $1.26M (F54) |
| ASK 802–810 / 810–819 / 819–836.22 | $63k / $19k / $76k | 802.64 ($23k) / 831.44 ($60k) | thin squeeze lane (§3d) |
| BID 780–786 | 1,360.3 / $1.06M / 66 | 781.08 ($200k) | near support |
| **BID 766.44–780** | 3,341.7 / **$2.59M** / 61 | **776.2 ($599k), 772.89 ($593k), 778.27 ($466k)** | the bounce is being BID here |
| BID 755–766.44 / 743–755 / 738–743 | $72k / $163k / $18k | 762.4 ($22k) / 751.01 ($51k) | thin below the flush low |

Imbalance ±2%: bid $3.65M / ask $3.94M = **0.93**; ±5% **0.95** (ask-heavy).
**Is the retest being sold into or bought? SOLD INTO, then bought lower.** 1m tape (F49): the 09:27Z tag
of **786.83** printed 0% taker sell, but **09:28Z was 100% taker SELL at 786.33**; 09:30Z/09:31Z tags
786.5/786.66 failed; **no 1m high ≥786 since 09:31Z**; price faded to 780.99 by 09:56:47Z (F56). The
08:00Z bounce hour was **80.8% taker BUY** (F3, V 521.6) — covering off the low — but the 09:00Z forming
hour is only 73% buy and fading (27.0% sell, F3). The 786.78 ask wall sat 5 ticks under the retest high.
**Demonstrated supply NOW = 786.78–793.75 (~$3.9M), with the 772–778.3 bids ($1.66M of walls) the demonstrated
demand.** Entry zone 786–788 is +0.64–0.90% above the 09:56Z last (F56) — the 09:27Z tag already touched
its lower edge once and was refused.

### 4b. SOL (F15, depth E 09:49:10.123Z, 500 levels; bids 21.07–58.77 / asks 58.78–71.31)

| Zone | Resting size | Walls | Read |
|---|---|---|---|
| **ASK 58.8–59.2** | 77,431 SOL / **$4.56M** / 39 | **59.17 ($467k), 58.81 ($452k), 58.84 ($347k)** | heavy supply BEFORE the entry zone |
| ASK 59.2–59.38 (entry zone) | 4,630.8 / $274k / 14 | **59.25 ($192k)**, 59.21 ($55k) | the offer the ticket would rest into |
| ASK 59.38–60.45 | 20,504 / $1.22M / 70 | **59.41 ($528k)**, 59.71 ($207k), 59.65 ($194k) | broken-floor underside offered |
| ASK 60.45–60.6 / 60.6–61.32 | **$0.4k / $2k** | — | near-empty above the shelf (Aster) |
| ASK 61.32–62 | 1,157.8 / $71k / 33 | 61.39 ($20k) | first size above the lower high |
| BID 58.5–58.9 | 61,263 / $3.59M / 27 | 58.57 ($326k), 58.74 ($311k) | bounce being bid |
| BID 58.03–58.5 | 26,770 / $1.56M / 31 | 58.43 ($403k), 58.19 ($396k) | flush-low defense |
| BID 57.91–58.03 / 56.46–57.91 | **$1k** / $166k | 57.75 ($57k) | air pocket below the low |

Imbalance ±2%: bid $5.22M / ask $6.23M = **0.84**; ±5% **0.84** (ask-heavy).
**The SOL retest has NOT printed:** bounce high **58.89 @09:27Z** (F49), **zero 1m bars ≥59.2 since
08:00Z** (F49); last 58.73 (F56). Entry zone 59.2–59.38 is **+0.80–1.11% above the 09:56Z last** with
**~$4.8M of Aster asks (58.8–59.38) in between**, plus Binance **59.2 $5.65M / 59.0 $5.88M** (F54).
The bounce is being sold into at 58.8–59.2; the floor retest is pending, not yet refused — a different
state than ZEC's (which tagged and failed).

### 4c. BTC (F25, depth E 09:49:12.976Z; asks end 49040.0 at 500 levels)

ASK 48300–49000: **$37.5M** (walls **48899.3 $4.49M, 48681.1 $3.05M, 48559.7 $2.17M**); ASK 49000–49900:
$1.92M (wall **49001.9 $1.87M**). **Resting size at 49900–50720: NO_DATA in this snapshot** (book ends
49040; P1 saw $11.14M stacked there at 27 Dec 22:49Z — prior observation, not current). BID 48000–48400:
$23.0M (48015.9 $3.07M); BID 47659–48000: **$13.8M** (wall **47793.1 $4.32M**); BID 47000–47659: $2.2M
(wall **47633.3 $2.15M directly under the flush low**). ±2% imbalance **0.99** (balanced).

### 4d. Cross-venue book (CoinGlass orderbook heatmap = Binance perp, F53/F54, ≈09:54:50–09:55:19Z)

- **ZEC:** last 781.97; ±1% imbalance **+8.6% bids heavier** (5 min ago +6.5%); largest bid wall **767.0
  $2.04M** (−1.89%, up 23m); largest ask wall **801.2 $1.26M** (+2.48%, **up 2m — freshly posted**).
- **SOL:** last 58.77; ±1% **−7.6% asks heavier** (5 min ago **+13.0% — flipped to ask-heavy within 5
  minutes**); largest bid wall **57.6 $8.55M** (up 28m); largest ask wall **60.2 $8.27M** (up 1.1h —
  persistent); wall ladder **60.4 $6.16M / 60.0 $6.72M / 59.6 $4.87M / 59.2 $5.65M / 59.0 $5.88M**;
  bid **58.0 $6.11M**.
- **BTC:** last 48,376.9; ±1% **−7.6% asks heavier**; bid wall **47,870 $14.03M**; ask wall **49,000
  $13.22M** (up 27m) — corroborates Aster's 49001.9 wall and the 47.7–47.9k bid defense.
- **Persistence caveat:** Aster zones are single snapshots (pullable/iceberg risk). CoinGlass wall-age
  annotations give partial persistence: the 801.2 ZEC ask is 2 minutes old (may be transient), the 60.2
  SOL ask has rested 1.1h (demonstrated supply). Absorption through prints was not verified on Aster.

---

## 5. CORRELATION — one macro bet; the numbers for simultaneous stop-out math

**Method:** completed 1h closes (F3/F13/F23), log returns, Pearson r and OLS beta (alt ~ BTC); windows
named; the forming 09:00Z bar excluded. n attached.

| Window | r(ZEC,SOL) | r(ZEC,BTC) / β(ZEC~BTC) | r(SOL,BTC) / β(SOL~BTC) |
|---|---|---|---|
| **Last 24 completed** (27 Dec 09:00Z → 28 Dec 08:00Z, n=24) | **0.795** | **0.715 / 1.47** | **0.906 / 0.93** |
| Last 48 completed (26 Dec 09:00Z → 28 Dec 08:00Z, n=48) | 0.815 | 0.740 / 1.32 | 0.897 / 0.89 |
| Flush+bounce (27 Dec 22:00Z → 08:00Z, n=10) | 0.644 | 0.513 / 0.92 | 0.880 / 0.78 |

β(ZEC~SOL) = **1.59** (24h) / 1.46 (48h). The n=10 window's lower r(ZEC,BTC) reflects ZEC's idiosyncratic
23:00Z break hour (its own double-top unwind); the 24h/48h windows are the sizing numbers. SOL remains the
most BTC-synced name (r 0.906). **ZEC and SOL shorts are one risk-off bet at r 0.795–0.815 — the 23 Dec
one-bar kill lesson (P1/S1) applies; size the macro exposure ONCE.**

**Simultaneous stop-out arithmetic** (from F56 lasts 09:56Z: BTC 48336.0, ZEC 780.99, SOL 58.73; 24h
betas primary, 48h in parentheses; linear beta approximation, named):
- BTC to the **49900** market-wide falsifier = **+3.24%**. At β 1.47/0.93 that prints **ZEC ~818.1,
  SOL ~60.50** — both tickets deep through their SL zones before/at the BTC line.
- **ZEC SL 800 dies at BTC ≈ 49136 (+1.66%); SL 802 at BTC ≈ 49221 (+1.83%)** (48h β: 49227 / 49321).
  **The ZEC stop is taken ~680–765 BELOW the BTC 49900 reclaim** — it does not need the market-wide
  falsifier to die; a routine mean-reversion bounce kills it.
- **SOL SL 60.5 dies at BTC ≈ 49902 (+3.24%); SL 60.6 at BTC ≈ 49991 (+3.42%)** (48h β: 49973 / 50065).
  **The SOL stop dies essentially AT the 49900 reclaim line** — its survival is the macro falsifier itself.
- If SOL runs to its SL (+3.0%), β(ZEC~SOL) 1.59 prints ZEC ~+4.8% (~818) — the two stops are the same
  event. **One bet, one size.**

---

## 6. CROWDING — top traders long-and-holding on ZEC; SOL shorts are the paying side; the bounce is covering, not new buying

**Binance positioning (F38/F39/F40 — cross-venue proxy, NOT Aster; to 28 Dec 09:00Z / 08:00Z):**

| Metric | ZEC | SOL | BTC |
|---|---|---|---|
| Top-trader POSITION ratio (F38) | **1.5902 (02:00Z) → 1.5879 (09:00Z), 61–62% long, FLAT through the flush** | **1.9938 → 1.8623 (67% → 65% long, trimming)** | 1.7661 → 1.7827 (64–65% long, flat) |
| Global ACCOUNT ratio (F39, 09:00Z) | **0.8546 — retail net SHORT** (0.8057 at 07:00Z → rising = retail covering into the bounce) | **3.1911 — retail heavily LONG** | 1.6838 |
| Taker buy/sell VOL ratio (F40) | flush 23:00Z 0.8835, 06:00Z 0.8921; **bounce 08:00Z 1.2379** | 07:00Z 0.9114; 08:00Z 1.0721 | 07:00Z 0.9804; **08:00Z 1.2089** |

**Aster taker fields (F3/F13/F23 kline idx 9/10; sell% = 1 − takerBuyBase/vol):**
- **Flush hours (aggressive selling):** ZEC 27 Dec 23:00Z **62.0% sell** (V 1,449.8, the window's biggest),
  04:00Z **82.8%**, 06:00Z **75.2%**, 07:00Z 60.5%; SOL 03:00Z **75.7%**, 07:00Z **60.2%** (V 155,898,
  window's biggest); BTC 07:00Z **59.9%** (V 1,324.1).
- **Bounce hours:** ZEC 08:00Z **19.2% sell = 80.8% taker BUY** (the strongest buy hour of the window),
  09:00Z forming 27.0% sell; SOL 08:00Z 49.2% (balanced), 09:00Z forming 40.6%; BTC 08:00Z 55.2% sell,
  09:00Z forming 48.7%.
- **Aster recent prints (F6/F16/F26, /trades ×1000):** ZEC 07:44:08→09:48:44Z: full 44.1% sell, 60m 41.5%,
  15m 47.9%, 5m 17.2%; SOL 08:21:02→09:49:10Z: 41.7 / 42.1 / 42.5 / 40.4; BTC 09:14:48→09:49:11Z:
  44.9 / 44.9 / 52.3 / 44.7. Buy-side tilt on the bounce, mild, fading in the last 15m on ZEC/BTC.

**Is the bounce short-covering or new buying?**
- **ZEC: covering-dominated.** The 80.8%-buy bounce hour came with **no OI build** (Binance −0.08% off the
  low, Bybit −3.3%, §3b) — buys closing shorts, not opening longs. Top traders stayed 61–62% long through
  the flush (held, not flushed); retail accounts are net short and covering (0.8057→0.8546). Funding pin
  says no crowding premium either way. **Squeeze risk for a ZEC short is moderate and comes from
  mean-reversion to the 803 coil VWAP + the macro tape, not from a crowded-short funding spring.**
- **SOL: covering/trimming, weak new buying.** OI −0.41% off the low (Binance), top traders 67→65% long
  trimming, taker only 1.07 on the bounce hour. BUT the funding deepening to −0.0114% (4.5th pct) with OI
  held means **shorts are now the paying, crowded side market-wide** — the spring that could fire on a
  de-escalation headline or a BTC reclaim. Retail 3.19 long was the fuel that already fired 5.2:1 (§3c).
- **BTC: mild covering + some new buying** (Binance OI +0.22% off the low, taker 1.21) — the anchor is
  bouncing, not reversing (§7).

---

## 7. BTC ANCHOR — one paragraph, feeds named

BTC flushed to **47659.2 at 07:45Z** (F49 1m; the 07:00Z 1h bar O 48380.7 / L 47659.2 / C 47994.5,
V 1,324.1 = the window's biggest hour, 59.9% taker sell, F23), bounced in sync with ZEC/SOL to **48407.1
at 09:27Z** (F49), and is **48336.0 at 09:56:36Z** (F56), −2.69% on 24h (high 50409.2 / low 47659.2).
The **49900 reclaim line is +3.24% overhead**; **no completed 1h close above 49900 since 27 Dec 19:00Z
(50180.1)** (F23), and last night's third reclaim was a 22:16Z wick to 49906.2 that failed back (P1,
27 Dec 22:49Z feed). Supply on the way up: Aster asks **48559.7 ($2.17M) / 48681.1 ($3.05M) / 48899.3
($4.49M) / 49001.9 ($1.87M)** (F25, 09:49:12.976Z) plus Binance's **49,000 ask wall $13.22M** (F53,
≈09:54:50Z); resting size at 49900–50720 itself is outside this snapshot's 500-level range (NO_DATA;
P1 saw $11.14M there at 22:49Z). Demand: Aster **47793.1 ($4.32M)** and **47633.3 ($2.15M, directly under
the flush low)** (F25), Binance **47,870 bid wall $14.03M** (F53). Funding neutral on all four venues
(−0.0015% Aster / −0.0027% Binance / +0.0035% Bybit / +0.0013% OKX, F1/F34/F42/F44, 09:49–09:56Z);
24h liquidations **$40.48M longs vs $14.89M shorts** (F51, 09:54:21Z); OI mixed (Binance +0.22% off the
low, Bybit −4.0%, F37/F50). **The market-wide falsifier (a 49900 reclaim that holds) is intact and 3.2%
away; the beta math (§5) says the ZEC stop dies first at BTC ~49140–49220 and the SOL stop at ~49900–49990
— the anchor does not need to reach its own falsifier to kill both tickets.** The synchronized 07:45–07:48Z
lows and 09:27Z bounce peak across BTC/ZEC/SOL (F49), and the synchronized fade since (F56), confirm this
is one macro tape: risk-off persists, the relief bounce is stalling under stacked supply.

---

## Handover — decision-relevant summary (crowding verdict + stop-band levels)

**Funding direction:** ZEC **+0.0100%/8h = neutral interest-rate pin on all four venues** (Aster F1/F2
09:49/09:56Z; Binance/Bybit/OKX F34/F42/F44) — NOT a dislocation, cap ±2% is 200× away; shorts receive
0.030–0.040% over 24–36h (rounding error). SOL **−0.0114%/8h and deepening** (4.5th pct of 200;
−0.0106→−0.0111→−0.0114 across 09:37→09:49→09:56Z), **negative on all four venues** (Bybit −0.0127 most,
OKX −0.0052 least) — market-wide shorts-paying, Aster not out of line; **carry 0.034% (24h) / 0.045% (36h)
of notional, $0.33–0.45 per $1k** — a crowding signal, not a cost. All perps at a discount to index.

**VWAP shelf verdict per SL zone:**
- **ZEC (SL above 798.40, ~800–802): NOT clean air.** 5d/7d VWAPs (779.21/754.69) are below price — the
  23 Nov 5d/7d mechanism does not reproduce — but the **24h VWAP 799.55 sits inside the zone and the
  coil-anchored VWAP 803.15 just above it**; 7.5% of window volume accepted 798.4–802, POC 802–810 (38.2%);
  the 03:00Z reclaim already swept 798.40 once; pre-break closes ran 802.48–804.78. An SL at 800–802 is
  <1×ATR(1h 12.67) from the sweep print and under the coil mean. Tape-clean air starts above 811.68,
  then 819/825.08, then 836.22.
- **SOL (SL above 60.45, ~60.5–60.6): above EVERY VWAP (5d 60.16 / 7d 59.51 / 24h 59.82 / session 59.01)
  — no upper-VWAP sweep magnet — but +0.08–0.25% above the shelf high is the 18 Dec sub-0.6% wick-sweep
  geometry**, inside the demonstrated range to 61.32 (15% of volume 60.6–61.32). Aster asks above 60.45
  are near-empty; Binance walls 60.0/60.2/60.4 cap the bounce below the stop. Sweep-proof per tape = above
  61.32.

**OI / squeeze read:** flush liquidated **LONGS 2.0:1 ZEC / 5.2:1 SOL / 2.7:1 BTC** (Sharpe F51 09:54:21Z,
$3.13M/$1.58M, $3.68M/$0.71M, $40.48M/$14.89M). **ZEC OI not building into the bounce** (Binance −0.08%
off the low, Bybit −10.6% from the pre-break peak, Aster units −5.1% vs last night) → **bounce =
short-covering, not new-long squeeze fuel**; top traders 61–62% long and holding = the residual risk is
mean-reversion/macro, not a funding spring. **SOL OI held everywhere + funding deepening negative =
shorts paying to stay → the more squeeze-prone of the two.** Price-level liquidation clusters: NO_DATA
(login wall / deprecated endpoint / stale per-coin pages); inferred bands in §3d.

**Correlation number (size once):** **r(ZEC,SOL) = 0.795 (24h) / 0.815 (48h)**; β(ZEC~BTC) **1.47**,
β(SOL~BTC) **0.93** (24h, n=24 completed 1h log returns). **ZEC SL 800–802 dies at BTC ~49136–49221;
SOL SL 60.5–60.6 dies at BTC ~49902–49991 ≈ the 49900 market-wide falsifier.** BTC to 49900 (+3.24%)
prints ZEC ~818 / SOL ~60.50 — both stops are one event.

**Where the demonstrated supply sits NOW (09:49Z Aster snapshots + ≈09:55Z Binance/CoinGlass):**
- **ZEC: 786.78–793.75 (~$3.9M: walls 786.78 $471k / 789.89 $626k / 792.35 $608k)** — the retest tagged
  786.83 at 09:27Z and was **sold into (09:28Z 100% taker sell)**; price 780.99 at 09:56Z. Above 793.75
  Aster is thin ($149k to 810) but Binance posted **801.2 $1.26M** ~09:53Z. Demand: 772–778.3 bids $1.66M
  of walls; below 766.44 = air ($72k+$163k+$18k to the targets).
- **SOL: 58.8–59.2 ($4.56M Aster: 59.17 $467k / 58.81 $452k / 58.84 $347k; plus Binance 59.2 $5.65M /
  59.0 $5.88M) BEFORE the 59.2–59.38 entry zone**, then 59.41 $528k under the broken floor; the retest
  has NOT printed (high 58.89, zero 1m tags ≥59.2). Above 60.45 Aster near-empty; Binance 60.0/60.2/60.4
  walls $6.7M/$8.3M/$6.2M. Below 58.03 = air on Aster; Binance 57.6 bid $8.55M under target 57.91.
- **BTC: 48559.7/48681.1/48899.3/49001.9 ($2.2M/$3.0M/$4.5M/$1.9M Aster) + 49,000 $13.22M Binance**
  between spot and the 49900 falsifier; bids 47793.1/47633.3 + 47,870 $14.03M defend the flush low.

**Corrections / drift vs stage-1 (named, not hidden):**
1. SOL funding −0.0106% (S1 09:37Z) → **−0.0111% (09:49Z) → −0.0114% (09:56Z)** — deepening, same sign.
2. ZEC last "~783" (S1 forming) → **780.99** (F56 09:56:34Z); the 09:27Z retest high 786.83 is unchanged
   but was refused; entry zone now +0.64–0.90% above spot (was ~+0.4–0.7%).
3. SOL bounce high 58.89 confirmed (09:27Z), **entry zone still untouched**; spot 58.73, zone +0.80–1.11%.
4. Fresh ATR14(1h): ZEC **12.67 (1.62%)** vs S1 11.28; SOL **0.584 (1.00%)** vs S1 0.516 (window rolled;
   simple-mean TR method named). ZEC 4h 18.96 (2.43%), 1d 77.95 (9.98%); SOL 4h 0.911 (1.55%), 1d 3.200
   (5.46%); BTC 1h 448.9 (0.93%).
5. Stage-1's "funding +0.0100% tailwind" stands as arithmetic but **carries no crowding information**
   (pin, §1); the SOL "headwind" is real but tiny in cost and meaningful as positioning.
6. Flush lows are **07:45Z (SOL/BTC) / 07:48Z (ZEC)** 1m prints, not 07:00Z bar opens; bounce peaks all
   **09:27Z** — synchronized to the minute (F49).

**NO_DATA register (absences are findings):**
- **Aster OI history / long-short / taker stats:** `/futures/data/*` **404** (F33, 09:49:14Z, re-probed).
  Binance F37–F40 used as clearly-labelled cross-venue proxies; Bybit F50 / OKX F47 added this run.
- **Aster OI coin conversion:** no `contractSize` in exchangeInfo (S1, 09:37Z) — raw units, unverified;
  snapshot ages 2.0–5.2 min named (§3a).
- **Price-level liquidation heatmaps:** CoinGlass **login wall** (F55 ≈09:55:40Z); Binance allForceOrders
  **404 deprecated** (F41 09:49:21Z); Sharpe aggregate has **no price levels** (F51). §3d bands are
  structure+book inference, labelled.
- **Sharpe per-coin heatmap pages STALE** (F52 09:54:35Z: price fields 776.20/59.70 vs live 782/58.8;
  rotated block windows; inconsistent totals) — named as stale venue-side caching, not used.
- **BTC resting size 49900–50720:** outside the 500-level depth range this snapshot (F25); P1's $11.14M
  (27 Dec 22:49Z) is a prior observation, not current.
- **OKX rubik OI history is USD-only** — coin figures are oiUSD÷Aster-close approximations (F47, method
  named). Bybit ticker OI carries no timestamp (F42).
- **Depth persistence on Aster:** single snapshots; walls pullable. CoinGlass wall-age notes (801.2 "up
  2m", 60.2 "up 1.1h") are the only persistence evidence, and they are Binance's book.
- **Calendar / catalyst wires inside the ticket life:** research desk's scope, not fetched here — no
  print is KNOWN in-horizon by this desk, which is not the same as none existing (holiday-week liquidity
  is itself a fact for the decision).

**Feed failures:** none on the core tape — all Aster/Binance/Bybit/OKX REST calls returned 200 except the
named 404s (F33, F41). ccxt cross-check (F48 ≈09:49Z): ZEC 782.8 / SOL 58.84 / BTC 48370.33 — consistent
with the Aster tape (782.35 / 58.78 / 48331.4) within ~0.1%; no feed divergence to name. Clock drift
−106 ms (F0): wall and tape agree.

---

## Postscript — the 09:00Z bar completed (F57, fetched 10:03:05Z)

The forming bar flagged throughout this read has closed. **Completed 09:00Z 1h bars:**
- **ZEC: O 780.52 / H 786.83 / L 778.18 / C 780.75**, V 400.9, 70.4% taker buy. **The retest bar closed
  BELOW the broken floor 787.14** — the 09:27Z tag of 786.83 was refused on the hourly close; no print
  near the 798.40 falsifier. Book 780.71/780.84 at 10:03:05.250Z.
- **SOL: O 58.62 / H 58.89 / L 58.55 / C 58.71**, V 49,890.9, 63.0% taker buy. Still below the 59.38
  floor; the entry zone remains untouched. Book 58.66/58.67 at 10:03:05.800Z.
- **BTC: O 48191.0 / H 48407.1 / L 48132.0 / C 48312.6**, V 381.9, 51.0% taker buy. Book 48272.7/48272.8
  at 10:03:06.400Z — drifting lower, 49900 still ~3.4% overhead.

Nothing in §§1–7 changes: the retest is rejected on ZEC's completed close, pending on SOL, and the
synchronized bounce is fading under the supply named in §4. All earlier forming-bar figures remain
labelled as of their fetch timestamps.

*Market desk — read-only. No signed calls, nothing placed/amended/canceled, no research_log.txt or IDEA
folder touched, no levels amended. This file is the desk's single handover. The ticket decision and size
are the director's; the macro bet is sized ONCE.*