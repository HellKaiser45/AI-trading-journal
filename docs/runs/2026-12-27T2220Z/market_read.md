# Market read — run 2026-12-27T2220Z (market desk · stage 2 positioning)

**Desk:** market desk (tape + positioning). **Written:** 2026-12-27T22:55Z (shell clock).
**Fetch window:** 2026-12-27T22:48:58Z → 22:50:26Z (Aster + Binance public REST), ccxt cross-check ≈22:49Z,
Sharpe probe ≈22:53Z. **Venue of record:** Aster futures `https://fapi.asterdex.com` (account `main` exists;
**PUBLIC endpoints only — no signed calls, no state changes**).
**Companion to:** `venue_audit.md`, `book_review.md`, `stage1_candidates.md` (same run dir) and the two
`IDEA_2026-12-27T2239Z_{ZECUSDT,SOLUSDT}` research logs. This file is the desk's only write; no
`research_log.txt` and no live folder was touched (research desk owns those appends).

**Scope / non-goals:** confirm-or-refute the stage-1 geometry on fresh data, locate the real supply shelf,
read the BTC reclaim, quantify the sync, read crowding. **No ticket is recommended and no side/type/entry/TP/SL
is decided here** — the levels and arithmetic below are inputs; the director decides. Raw fetch payloads and
the transformation scripts live outside the journal in `artifacts/stage2_market_scratch/` (fetch_log.txt there
is the per-call timestamp ledger); every number in this file is reproduced from those payloads.

## Feed register (every claim below cites an F#; fetch ts = when this desk pulled it)

| F# | Feed / endpoint | Params | Fetch ts (UTC) | Data ts / freshness |
|---|---|---|---|---|
| F0 | Aster `/fapi/v3/time` | — | 22:48:58.839Z | serverTime 22:48:58.726Z |
| F1 | Aster `/fapi/v3/klines` | ZECUSDT 1h limit 200 | 22:48:59.776Z | last bar 22:00Z **forming** (closeTime 22:59:59.999Z) |
| F2 | Aster `/fapi/v3/klines` | ZECUSDT 4h limit 60 | 22:49:00.026Z | last 4h forming |
| F3 | Aster `/fapi/v3/klines` | ZECUSDT 1d limit 30 | 22:49:00.271Z | last 1d forming |
| F4 | Aster `/fapi/v3/klines` | ZECUSDT 1m limit 60 | 22:49:00.528Z | to 22:48Z |
| F5 | Aster `/fapi/v3/depth` | ZECUSDT limit 1000 | 22:49:00.778Z | E 22:49:00.631Z; 721 bids / 604 asks |
| F6 | Aster `/fapi/v3/trades` | ZECUSDT limit 1000 | 22:49:01.249Z | prints 21:16:10Z→22:48:44Z |
| F7 | Aster `/fapi/v3/openInterest` | ZECUSDT | 22:49:01.507Z | **venue snapshot time 22:44:15.156Z (~4.8 min old)** |
| F8 | Aster `/fapi/v3/fundingRate` | ZECUSDT limit 200 | 22:49:02.750Z | settlements 10-22 08:00Z→12-27 16:00Z |
| F9 | Aster `/fapi/v3/ticker/bookTicker` | ZECUSDT | 22:49:02.999Z | time 22:49:02.850Z |
| F10 | Aster `/fapi/v3/ticker/24hr` | ZECUSDT | 22:49:03.245Z | closeTime 22:48:44.800Z |
| F11 | Aster `/fapi/v3/premiumIndex` | **all symbols, one call (weight 1)** | 22:48:59.515Z | every entry `time`=22:48:58.000Z (0 stale >120s) |
| F12–F21 | Aster klines/depth/trades/OI/funding/bookTicker/ticker | SOLUSDT (1h/4h/1d/1m, depth 500, trades 1000, OI, fundingRate 200, bookTicker, 24hr) | 22:49:03.597Z→22:49:06.902Z | depth E 22:49:04.385Z; OI snapshot 22:46:40.871Z; ticker closeTime 22:49:00.300Z |
| F22–F31 | Aster same set | BTCUSDT (depth 500) | 22:49:07.260Z→22:49:10.617Z | depth E 22:49:08.186Z; OI snapshot 22:45:04.689Z; ticker closeTime 22:49:00.800Z; 1m to 22:48Z |
| F32 | Aster `/fapi/v3/klines` | ETHUSDT 1h limit 72 | 22:49:10.968Z | last forming |
| F33 | Aster `/fapi/v3/ticker/24hr` | ETHUSDT | 22:49:11.218Z | — |
| F34 | **Binance** `/futures/data/openInterestHist` | ZEC/SOL/BTC period 1h limit 72 | 22:50:24.128Z / :25.128Z / :26.115Z | to 12-27 22:00Z; **cross-venue proxy, NOT Aster** |
| F35 | **Binance** `/futures/data/topLongShortPositionRatio` | ZEC/SOL/BTC 1h limit 24 | 22:50:24.379Z / :25.381Z / :26.361Z | to 22:00Z; Binance top-trader positions |
| F36 | **Binance** `/futures/data/globalLongShortAccountRatio` | ZEC/SOL/BTC 1h limit 24 | 22:50:24.628Z / :25.629Z / :26.608Z | to 22:00Z; Binance accounts |
| F37 | **Binance** `/futures/data/takerlongshortRatio` | ZEC/SOL/BTC 1h limit 24 | 22:50:24.876Z / :25.872Z / :26.859Z | to 21:00Z; Binance taker buy/sell |
| F38 | ccxt-market `get-price` (Binance) | ZEC/USDT, SOL/USDT, BTC/USDT | ≈22:49Z (tool returns no venue ts) | 803.5 / 60.05 / 49506.19 |
| F39 | Sharpe `/liquidation-heatmap` via web.fetch (http) | — | ≈22:53Z | **unusable shell — see NO_DATA** |
| F40 | stage-1 `exchangeInfo.json` (read-only reuse) | ZEC/SOL/BTC filters | fetched 22:35Z by stage 1 | no `contractSize` field present |

**Clock audit (F0 vs shell):** serverTime 22:48:58.726Z vs shell wall clock 22:48:58.839Z at the same instant
= **−113 ms drift**. Wall clock and tape agree; neither is drifting. The 22:00Z 1h bar is **forming** in every
symbol (closeTime 22:59:59.999Z > now); its "close" is the last print, not a final close. All close-based checks
below use **completed** bars unless explicitly flagged forming.

---

## 1. ZECUSDT — preferred candidate (SHORT). Geometry CONFIRMED; the funding "cap" claim REFUTED.

### 1a. Stage-1 geometry vs fresh klines (F1/F2/F3) — every level reproduces to the tick

| Level (stage-1 claim) | Fresh bar (UTC) | O / H / L / C | Vol (ZEC) | Taker SELL % | Verdict |
|---|---|---|---|---|---|
| Top 1 **836.22** | 25 Dec 22:00Z | 817.88 / **836.22** / 812.40 / 815.52 | 828.5 | 41.8 | ✓ exact |
| Top 2 **835.57** | 27 Dec 18:00Z | 825.25 / **835.57** / 820.05 / 827.20 | 587.7 | 40.3 | ✓ exact |
| Ceiling **844.40** (4h) | 22 Dec 20:00Z 4h | high **844.40** | — | — | ✓ exact (F2) |
| Floor 1 **787.14** | 25 Dec 15:00Z | 800.50 / 803.60 / **787.14** / 795.73 | 1030.2 | 63.5 | ✓ exact |
| Floor 2 **789.15** | 26 Dec 04:00Z | 799.40 / 801.36 / **789.15** / 797.58 | 908.5 | 45.0 | ✓ exact |
| Floor 3 **793.63** | 26 Dec 22:00Z | 801.12 / 804.80 / **793.63** / 804.44 | 897.0 | 55.0 | ✓ exact |
| Floor 4 **793.75** | 27 Dec 13:00Z | 805.50 / 807.42 / **793.75** / 802.44 | 793.8 | 52.0 | ✓ exact |
| Shelf **816.48** | 26 Dec 13:00Z | high **816.48**, C 813.47 | 838.0 | 51.6 | ✓ exact |
| Shelf **818.96** | 27 Dec 08:00Z | high **818.96**, C 815.52 | 510.6 | 26.2 | ✓ exact |
| Shelf **816.00** | 27 Dec 14:00Z | high **816.00**, C 809.19 | 489.9 | 70.5 | ✓ exact |
| **20:00Z failed breakout** | 27 Dec 20:00Z | 825.07 / 825.08 / 802.00 / **804.40** | **994.5** | **79.6** | ✓ exact |

- **Double top is real and unbroken:** max high since 25 Dec 22:00Z = **836.22** (F1); **no completed 1h close
  above 836.22 in the whole 200-bar window** (F1). Descending ceiling 844.40 → 836.22 → 835.57 confirmed.
- **The 3.7x volume claim confirmed:** 20:00Z vol 994.5 / 19:00Z 269.8 = **3.69x** the prior hour, and **1.81x**
  the prior-72h average (548.9) (F1). Taker fields (kline idx 9/10) show **79.6% taker SELL** on that bar —
  aggressive selling, not a passive drift. The 18:00Z top hour was 40.3% sell (buyers pushing to 835.57), the
  19:00Z hour flipped to **73.1% sell** (distribution at the top) *before* the 20:00Z collapse. The top was sold into.
- **Nuance the stage-1 read understated:** the 816–819 shelf was **closed above for three completed hours today**
  — 17:00Z 825.32, 18:00Z 827.20, 19:00Z 825.07 (F1) — then erased in one hour. So 816–819 is a shelf that
  **already swept upward today** (see 1d). The four floor lows are *rising* (787.14→789.15→793.63→793.75): a
  compressing coil, not a flat floor.
- **Last print:** 802.71 (F10, closeTime 22:48:44.800Z); forming 22:00Z bar O 802.42 / H 811.68 / L 796.62 /
  C 802.71, vol 824.9 so far (F1). The stage-1 "~800.8" is now 802.71. 1m path (F4): bounce tagged **811.68 at
  22:16Z and 22:20Z** (failed back), low **796.62 at 22:38Z**, last 1m closes 799.65→802.81→802.71 (22:44→22:48Z).
  A bounce to 811.68 already failed back to ~803 — the shelf underside is capping.
- **24h ticker (F10):** high 835.57, low 793.75, last 802.71, +0.026%, quoteVol 9.57M — matches the klines.
- **Fresh ATR14 (simple mean of last 14 TR, F1/F2/F3):** 1h **11.71 (1.46%)**, 4h **18.40 (2.29%)**,
  1d **77.37 (9.64%)**. (Stage-1 quoted 1h 10.54 / 4h 24.93 / 1d 83.20 on a 42-bar window and a different ATR
  convention; the 1h rose because the 20:00Z range bar entered the last-14 window. Method named; not a dispute.)
- **Daily closes (F3):** 21 Dec 610.00 → 22 Dec 782.70 (+28.3% squeeze) → 23 Dec 712.56 → 24 Dec 809.02 →
  25 Dec 810.56 → 26 Dec 804.14 → 27 Dec 802.71 (forming). 30d range 588.71–982.75. The 787–836 coil is the
  post-squeeze consolidation; **the coil itself is ~55h (25 Dec 15:00Z → now), coil low/high exactly 787.14 / 836.22.**

### 1b. Funding — VERIFY result: rate confirmed, "at cap" REFUTED (F11, F8)

- **Confirmed:** ZEC `lastFundingRate` = **+0.00010000 = +0.0100%/8h**; `nextFundingTime` = **2026-12-28T00:00:00Z**
  (1798416000000), ~1h11m after fetch — inside any ticket written tonight (F11, data time 22:48:58.000Z).
- **REFUTED — "+0.0100% is the cap":** the venue's own funding history (F8, 200 settlements since 22 Oct) shows
  ZEC settled **above** +0.0001 twice: **07 Nov 16:00Z +0.00069673 (+0.0697%)** and **08 Nov 00:00Z +0.0001443**.
  And right now **45 of 658 USDT pairs print funding above +0.0001** (F11; MAGMA +0.1633%). So +0.0001 is **not a
  hard cap** on ZEC or venue-wide.
- **What +0.0001 actually is:** it equals the `interestRate` field (0.00010000) exactly, and **155 of 200 ZEC
  settlements sit at exactly +0.0001** (F8/F11). It is the venue's **default/neutral pin** — the interest-rate
  component reached when the perp premium is ~zero — not a crowded-long extreme. The "99th percentile" the raw
  rank suggests is an artifact of the pin (198/200 ≤ +0.0001), **not** evidence of unusual long crowding.
- **The squeeze tell is absent:** on the **+28.3% squeeze day (22 Dec)** ZEC funding settled **+0.0000732 /
  +0.00005187 / +0.00010000** (F8) — i.e. **neutral through the squeeze**. Funding is not a reliable crowding or
  squeeze shield on this symbol. Stage-1's "longs are the crowded, paying side, at the cap" overstates the rate:
  longs pay **0.03%/day baseline carry**, not a crowding premium.
- **Basis (F11):** mark 802.998 vs index 803.402 = **−0.0503% (perp at a discount)**. No long premium in the basis
  either. Crowding must be read from OI/positioning (1e), not from this funding print.

### 1c. The real supply shelf — VWAP + volume profile (F1; method stated)

**Method:** VWAP = Σ(TP·baseVol)/Σ(baseVol), TP=(H+L+C)/3, from 1h bars (an approximation — each bar's volume is
lumped at its typical price; the volume profile distributes each bar's volume uniformly across its [L,H] into $1
buckets). Completed bars unless noted. This is computed from klines, **not** a venue VWAP field.

| VWAP anchor | Value | Where vs price 802.71 |
|---|---|---|
| Rolling 5d (120 completed 1h) | **777.03** | **below** the coil floor |
| Rolling 7d (168 completed 1h) | **751.28** | below |
| Anchored 22 Dec 00:00Z (squeeze start) | 756.01 | below |
| Anchored 23 Dec 00:00Z | 774.21 | below |
| Anchored 25 Dec 00:00Z | 808.49 | above (overhead) |
| **Coil-anchored 25 Dec 15:00Z (55 bars)** | **807.01** (806.91 incl forming) | **above — price is below the coil mean** |
| Session 27 Dec 00:00Z | 809.87 (809.41 incl forming) | above |

**Why the 5d/7d VWAPs sit below the coil:** the 120/168-bar windows span the 22 Dec squeeze (610→844) and the
23 Dec flush (low **683.61**, F1) — that low-price volume drags the rolling means to 777/751. **The 23 Nov lesson
does NOT transfer tonight:** on 23 Nov the 5d/7d VWAP shelf (828–853) sat *above* price and an SL below it got
swept; tonight the 5d/7d VWAPs are *below* price. There is **no upper VWAP shelf above the market** to sweep into.
The relevant mean is the **coil/session VWAP ~807–810, overhead**, and price 802.71 is below it (sellers in control
intraday; the 811.68 bounce tagged just above it and failed).

**Coil volume profile (25 Dec 15:00Z → now, 55 bars, F1):**

| Band | Share of coil volume | Read |
|---|---|---|
| 787–794 | 3.4% | floor wicks, thin acceptance |
| 794–802 | 22.6% | lower value |
| **802–809** | **40.6%** | **POC / fair value (top $1 buckets 805/804/806/803/808/807)** |
| 809–816 | 21.0% | upper value |
| 816–819 | 4.0% | minor shelf |
| 819–828 | 5.6% | — |
| 828–836 | 2.8% | — |
| **836–845** | **0.0% (8 ZEC)** | **zero acceptance above the double top** |

**Answer — which shelf is real supply:** **836.22/835.57 is the real supply.** It was defended twice, no completed
close has ever printed above it in the window, and **essentially no volume (0.0%) has been accepted above 836** —
the wicks are pure rejection. **816–819 is a secondary shelf, not the ceiling:** only 4.0% of coil volume, three
wick rejections on the way up (816.48/818.96/816.00) **and it was swept upward today** (17:00–19:00Z closed above
it, traded to 835.57). An SL parked just above 819 sits **inside today's demonstrated sweep range**. The immediate
battle is lower: the **808–814 ask walls** (1d) and the **~807 coil VWAP**. A sweep-proof short SL must sit **above
836.22** (above everything printed since 25 Dec); the empirical sweep argument replaces the (inapplicable) 23 Nov
VWAP-shelf argument.

### 1d. Order book around the levels (F5 snapshot 22:49:00.631Z; F9 spread) — resting size, pullable

Spread (F9): bid **803.00** (1.213) / ask **803.08** (0.007) = **0.08 wide (~0.010%)** — tight, placeable.
Depth covers bids 1.80→802.88 (721 levels) and asks 803.01→2413.32 (604 levels), so all three zones are inside the book.

| Zone | Resting size (base / USDT / levels) | Read |
|---|---|---|
| **Asks 800–816** | 4311.6 ZEC / **$3.49M** / 110 | the real near supply; walls **814.24 ($635k)**, 810.76 ($488k), 808.07 ($347k), 810.65 ($272k), 807.65 ($271k) |
| **Asks 816–819 (shelf)** | 14.8 ZEC / **$12.1k** / 8 | **thin** — the shelf is not heavily offered right now |
| Asks 819–830 | 54.5 / $44.9k / 23 | thin |
| Asks 830–836.22 | 13.8 / $11.5k / 11 | thin |
| **Asks 836.22–844.40 (ceiling)** | 19.4 / **$16.3k** / 16 | **thin above the double top** |
| Asks 844.40–860 | 215.5 / $184.5k / 40 | first size above the ceiling |
| Bids 795–800 | 1842.9 / $1.47M / 46 | near support |
| Bids 793–795 | 653.9 / $520k / 13 | floor-4 cluster |
| **Bids 787–793 (floor)** | 875.1 / **$693k** / 23 | floor defended; wall **791.72 ($597k)**, 794.96 ($479k) |
| **Bids 780–787** | 80.9 / **$63k** / 25 | **air pocket below the floor** |
| Bids 770–780 | 67.0 / $52k / 34 | thin |
| Bids 743–770 | 388.5 / $294k / 64 | next size (target zone) |
| Bids 738–743 | 14.7 / $10.9k / 11 | thin at the measured-move target |

Imbalance: within ±2% bid$3.76M vs ask$3.50M (**1.07**), within ±5% **1.11** — mildly bid-heavy overall, but the
**ask walls 808–814 cap the bounce** and the **bid book thins sharply below 787** ($63k in 780–787, $52k in 770–780).
(A far bid wall 665.0 / 1900 ZEC / $1.26M sits deep in the returned range — noted, not interpreted as near support.)
**Caveat (strategy-6 wall/display):** this is a single snapshot; resting size can be pulled or be an iceberg tip.
Persistence through prints was **not** verified (would need a depth stream / repeated snapshots) — treat walls as
indicative, not confirmed absorption.

### 1e. Coin-OI and positioning skew (F7 Aster; F34/F35/F36/F37 Binance proxy)

- **Aster OI snapshot (F7):** **5062.157** (venue units) at **22:44:15.156Z** (~4.8 min before fetch — the
  openInterest endpoint updates on a slower cadence than the tape; named, not treated as live). **exchangeInfo
  carries no `contractSize` field** (F40), so the coin conversion is **unverified**; if 1 contract = 1 ZEC this is
  ~5062 ZEC ≈ $4.06M. No Aster OI *history* endpoint exists (NO_DATA below), so Aster coin-OI-vs-price trend is
  not fetchable here.
- **Binance coin-OI (F34, cross-venue proxy — NOT Aster):** ZEC **507,435 → 514,828 ZEC (+1.46%)** over
  24 Dec 23:00Z→27 Dec 22:00Z; **last 24h −0.06% (flat)**; value $413.3M. **OI built during the coil and has NOT
  been flushed by the 835→800 drop** — no long-liquidation cascade has printed yet. Price coiled/fell while coin-OI
  rose = new positions entering, not forced closure.
- **Binance top-trader POSITION ratio (F35):** **1.5918 (61.4% long)** at 22:00Z, **up from 1.5176** 24h ago —
  big positions **net long and adding** into the coil/dip.
- **Binance global ACCOUNT ratio (F36):** **0.7702** — retail accounts **net SHORT** (more short accounts than long).
- **Binance taker buy/sell (F37):** 19:00Z 1.0188, **20:00Z 0.8809**, 21:00Z 0.9209 — corroborates the Aster kline
  taker fields (sell-dominant reversal hour).
- **Aster recent trades (F6, 1000 prints 21:16→22:48Z):** full window 49.7% sell; **last 60m 43.7% sell** (the bounce
  was bought); **last 15m 66.1% sell** (pressing again into 22:48Z). Mixed, recently sell-side.

**Crowding verdict (ZEC):** this is **not a crowded-long funding setup**. Funding is the neutral default pin (1b),
basis is a slight perp discount, coin-OI is rising (not flushed), **top traders are net long and adding while retail
accounts are net short** — a configuration that carries **squeeze risk for a short** (the 23 Nov +13.5% and 22 Dec
+28.3% precedents both ran with neutral funding). The short case rests on **geometry + the market-wide turn + price
below the coil VWAP**, not on funding crowding. The SL must respect the demonstrated sweep range (above 836.22).

### 1f. Stop / liquidation bands (inference from structure + book; heatmap NO_DATA)

Actual liquidation-heatmap levels are **NO_DATA** (F39 unusable; CoinGlass not fetched). The bands below are
**inference** from where leveraged positions would sit, labelled as such:
- **Below 787.14 (long stops):** the four-touch coil floor (787.14/789.15/793.63/793.75) is where coil longs rest
  stops. The bid book is **thin 770–787 (~$115k total)** → a clean break of 787.14 likely **accelerates** toward the
  743–770 bids ($294k) and the measured-move target. Fetched structure below: **742.94** (24 Dec 20:00Z 4h low),
  **736.40** (23 Dec 12:00Z 4h swing high); measured move 836.22−787.14 = 49.08 → **738.06**. Target zone **738–743**
  sits on fetched structure; the 23 Dec flush low **683.61** is the deeper air-pocket floor if 738 fails.
- **Above 836.22 (short stops):** double-top shorts rest stops above 836.22/844.40. Asks **836.22–844.40 are thin
  ($16.3k)**, first size 844.40–860 ($184k) → a break above 836.22 could **squeeze fast** to 844.4/860 (the 23 Nov
  795→902.40 pattern). This is why an SL inside 819–836 is exposed.

### 1g. The stage-4 tension, as arithmetic (facts; the director chooses)

R:R on a SHORT, gross, before fees/funding/slippage; entry assumptions explicit (tick 0.01, F40):

| Entry (assumption) | SL | TP | Risk % | Reward % | R:R |
|---|---|---|---|---|---|
| Breakdown STOP_MARKET **786.50** (below 787.14) | 821.00 (above 819) | 743.00 | 4.39 | 5.53 | **1.26** |
| Breakdown 786.50 | 821.00 | 738.06 | 4.39 | 6.16 | 1.40 |
| Breakdown 786.50 | **838.50 (above 836.22)** | 743.00 | 6.61 | 5.53 | **0.84** |
| Breakdown 786.50 | 838.50 | 738.06 | 6.61 | 6.16 | 0.93 |
| Limit retest **817.00** (816–819 shelf) | 821.00 | 743.00 | 0.49 | 9.06 | 18.5 *(SL inside today's sweep range)* |
| Limit retest 817.00 | **838.50** | 743.00 | 2.63 | 9.06 | **3.44** |
| Limit retest 817.00 | 838.50 | 738.06 | 2.63 | 9.66 | 3.67 |

**What the tape says:** the sweep-proof SL (above 836.22) is **cheap from a shelf retest (R:R ~3.4–3.7)** but that
fill needs a **+1.8% bounce to 817** that the **808–814 ask walls may cap first**; from a **breakdown entry below 787**
the same sweep-proof SL is **~6.6% wide → R:R ~0.84–0.93** (stage-1's "~1.0"). An SL above 819 but below 836 buys
R:R ~1.26 from the breakdown **but sits inside the range the tape already swept today (17–19Z → 835.57)**. That is
the tension, stated as the tape's arithmetic — not a recommendation.

---

## 2. SOLUSDT — alternate (SHORT). Lower highs confirmed; floor break NOT imminent this instant.

- **Lower highs (F12, exact):** 62.64 (25 Dec 10:00Z) → 61.83 (25 Dec 22:00Z) → 61.34 (26 Dec 02:00Z) →
  **61.32 (27 Dec 19:00Z)**. Descending ceiling all window. 24h high 61.32 / low 59.38 (F21).
- **Floor 59.38 — broke-and-reclaimed once, on a wick, no close below:** 27 Dec 02:00Z low **59.38** (C 59.53),
  03:00Z low 59.45 (C 59.80 = reclaimed); cluster 59.61 (26 Dec 10:00Z) / 59.64 (27 Dec 13:00Z). **No completed 1h
  close below 59.38 in the last 72 bars** (F12). The 02:00Z break was **absorbed within one hour**.
- **The rejection (F12):** 19:00Z tap 61.32 (C 61.07, 67.6% taker sell) → **20:00Z O 61.07 H 61.09 L 60.29 C 60.43,
  vol 59,319 > the 19:00Z rally hour 33,680** → 21:00Z C 60.24 on **78.4% taker sell** (aggressive) → forming 22:00Z
  O 60.22 H 60.56 L **59.78** C 60.01, 50.2% sell (balanced). Last print **60.01** (F21, 22:49:00.300Z).
- **Is the break imminent or absorbed?** **Neither yet — second approach in progress.** Price 60.01 is **1.06% above
  59.38**, not at the floor; 1m low since 22:00Z is 59.78 (F13). Session VWAP **60.38** / 5d **60.27** (F12, method
  as 1c) — price is **below the session mean**. Taker flow last 15m **54.9% sell** (F14, 339 prints), last 60m 51.5%.
  Structure presses (lower highs + a 78.4%-sell hour + rising OI) but the floor is **defended in the book** and flow
  has balanced — a break is not printing this instant.
- **Book (F15, E 22:49:04.385Z):** spread bid 59.99 / ask 60.00 (F19). **Bid wall 59.34 (6667 SOL / $396k) sits 4
  ticks under the 59.38 low**, 59.58 ($362k); bids 59.38–59.64 $595k, 59.0–59.38 $562k. **Asks 60–60.45 $3.96M**
  (walls 60.44 $417k, 60.69 $405k, 60.05 $374k), 60.45–61.32 $1.11M. ±2% bid/ask **1.15**. The floor has a defender;
  the overhead 60–60.45 is heavy. Below 59.38: 58.5–59.0 $147k, 57.91–58.5 $173k → a close below 59.38 opens
  **57.91** (23 Dec 12:00Z 4h low, −2.4% from the break), then 56.46.
- **Funding (F11):** **+0.00002534 = +0.0025%/8h, neutral** (29.5th percentile of 200; F16), next 00:00Z. Basis
  mark 60.01 / index 60.044 = **−0.0566% discount**. No crowding tell either way (unlike ZEC's pin).
- **Positioning (Binance proxy F34–F37):** coin-OI **9.47M → 9.77M SOL (+3.15%)** 3d, **+0.65% last 24h** into the
  drop; top-trader position ratio **2.1045 (67.8% long), down from 2.2218** (whales trimming longs); global account
  ratio **2.8670** (retail heavily long); taker LS 20:00Z 0.8354. **Aster OI snapshot 1,522,953.56 units @22:46:40.871Z**
  (F17, unit unverified, no contractSize).
- **Fresh ATR14 (F12):** 1h 0.525 (0.87%), 4h 0.806 (1.34%), 1d 3.184 (5.31%). Break→57.91 is ~−2.4% with 1h ATR
  0.87% — a smaller, slower geometry than ZEC's 787→738–743; fees eat more of it.
- **Verdict:** geometry real (lower highs, fresh above-rally-volume rejection), but price is **mid-range, not at a
  fresh rejected extreme**, the floor already broke-and-reclaimed once and is defended in the book, funding neutral.
  The record-consistent shape (SOL shorts at the range top paid 25 Dec; inside the range got swept 18 Dec) is a
  breakdown below 59.38, not a mid-range short. **Alternate, not preferred** — confirmed.

---

## 3. BTCUSDT — the live short and the macro bet. Third reclaim is a WICK TAG, not holding.

Live ticket (read-only context, `PENDING_2026-12-25T2050Z_BTCUSDT`): SHORT LIMIT 49900, fill 49900, TP 48300,
SL 50720; falsifier lines from `book_review.md`: completed 1h close > **50666.6**, or a third reclaim of 49900 that holds.

- **Last (F30/F22):** ticker **49477.7** (closeTime 22:49:00.800Z); forming 22:00Z 1h bar O 49631.5 / H **49906.2** /
  L 49346.0 / C(last) **49487.7**, vol 403.3. Mark 49483.2 / index 49496.48 (F11) = **−0.0268% basis**.
- **The 49906.2 tag (F23 1m):** printed **at 22:16Z** (that 1m bar H 49906.2, C 49886.0 — already back below 49900),
  the **only** 1m bar with high ≥ 49900 since 22:00Z. Low **49346.0 at 22:38Z**; last 1m closes 49435→49403→49470→
  49462→49489→49488 (22:43→22:48Z). **The third reclaim tagged 6.2 above the line at 22:16Z and immediately failed
  back below; price is now ~0.83% under 49900.** The bar completes 23:00Z — unless it closes above 49900 the third
  reclaim does **not** confirm. As of 22:49Z it is a wick, not a hold.
- **Completed 1h closes > 49900 since the 25 Dec 21:00Z fill (F22):** 25 Dec 22:00Z 49920.0; 26 Dec 01:00Z 49989.7;
  27 Dec 11:00Z 49993.4; 15:00Z 49911.6; **17:00Z 50159.4 / 18:00Z 50183.7 / 19:00Z 50180.1**. The line has been
  crossed repeatedly; the desk's "two prior reclaims" (`book_review.md`) groups these into episodes. Max high since
  fill **50409.2 at 27 Dec 17:00Z** (0.51% under the 50666.6 falsifier). 21:00Z completed close **49638.4**, 20:00Z
  **49744.1** — both below 49900.
- **Taker flow (F22 kline fields / F25 trades):** 20:00Z 53.2% sell, 21:00Z 52.3%, forming 22:00Z 53.8%; last 1000
  prints (22:33→22:49Z) **55.0% sell**, last 15m 55.3%. **Mild persistent sell pressure, not capitulation.**
- **Book (F24, E 22:49:08.186Z):** spread bid 49477.7 / ask 49477.8 (F29). **Asks 49900–50000 $2.95M**, **50000–50720
  $8.19M** (wall **50078 $3.92M**, 49965 $2.02M, 50065 $1.97M) — supply stacked through the SL zone; **50720–51000
  $0** (book ends 50247.1 on the ask side at 500 levels). **Bids 49000–49500 $30.4M** (walls 49228.4 $4.03M, 48881.4
  $3.87M), 48300–49000 $6.35M. ±2% bid/ask **0.98** (balanced). The 49900–50000 band is where each reclaim dies.
- **Distances from last 49487.7:** to SL 50720 **+2.49%**, to falsifier close 50666.6 **+2.38%**, to TP 48300
  **−2.46%** → remaining R:R **~0.99**. 24h high 50409.2 / low 49119.1 (F30; the 48931.7 low in `book_review.md` has
  rolled out of the 24h window). Fresh ATR14 1h 402.7 (0.81%), 4h 660.7 (1.34%), 1d 2362 (4.77%) (F22).
- **Positioning (Binance proxy F34–F37):** coin-OI **113,824 → 118,153 BTC (+3.80%)** 3d, **+1.07% last 24h**;
  top-trader ratio **1.7654 (63.8% long), down from 1.9465** (trimming); global accounts 1.2983; funding **+0.0024%/8h
  neutral** (18th pct), next 00:00Z. Aster OI snapshot 5458.754 units @22:45:04.689Z (F26, unit unverified).
- **Reclaim status verdict:** the third reclaim is **failing in real time** (22:16Z wick to 49906.2, back to ~49480,
  mild sell flow, $11M of asks stacked 49900–50720). Not refuted — the 50666.6 close line is 2.38% away and the bar
  is still forming — but **not holding** as of 22:49Z. The premise is wounded, alive, and the tape is on its side
  for now.

### 3b. Synchronization — ONE bet, not two (F1/F12/F22/F32, completed-bar log returns)

| Window | r(ZEC,SOL) | r(ZEC,BTC) | r(SOL,BTC) |
|---|---|---|---|
| 72h completed (n=72) | 0.749 | 0.693 | **0.892** |
| Today 12:00→21:00Z completed (n=10) | 0.897 | **0.935** | **0.938** |
| Selloff 20:00Z+21:00Z completed (n=2) | 1.000 | 1.000 | 1.000 |

*(n=2 correlation is degenerate — ±1 trivially; cited only to show the two completed selloff bars moved together,
not as evidence.)* **Beta ZEC~BTC over 72h = 1.56.**

**High sync (today's local highs, bars starting 16:00–19:00Z):** BTC **50409.2 @17:00Z**, ETH **1619.36 @17:00Z**,
ZEC **835.57 @18:00Z**, SOL **61.32 @19:00Z** — staggered across two hours, all sold into 22:00Z. Drawdown to the
forming 22:00Z close: **ZEC −3.93%, SOL −2.14%, BTC −1.83%, ETH −2.26%.** Selloff bar returns: 20:00Z ZEC −2.54% /
SOL −1.05% / BTC −0.87% / ETH −1.09%; 21:00Z −0.24 / −0.31 / −0.21 / −0.29%; forming 22:00Z ZEC +0.03% / SOL −0.38% /
BTC −0.30% / ETH −0.13%.

**Verdict:** tonight is **one synchronized risk-off turn**, not independent moves. ZEC is the **high-beta (~1.56x)
idiosyncratic expression** (its own double top + 3.69x failed-breakout volume) of the same macro move; SOL is the
most BTC-synced (r 0.892). **A ZEC short added to the live BTC short is the same bet doubled at higher beta** — the
23 Dec lesson (correlated BNB+BTC shorts died in one 24 Dec bar) applies. ZEC and SOL shorts are also correlated
with each other (r 0.749 72h / 0.897 today). The director sizes **one macro exposure**, not two edges; taking both
survivors is not diversification.

---

## 4. Crowding across the majors (F11, one all-symbol premiumIndex call, data time 22:48:58.000Z)

769 symbols returned; **658 USDT pairs**. Distribution of `lastFundingRate`: **82 pinned at exactly +0.0001**
(the neutral default), **45 above +0.0001**, **105 negative**. `nextFundingTime`: **580 symbols 28 Dec 00:00Z**,
**78 at 27 Dec 23:00Z** (ZEC/SOL/BTC all 00:00Z — verified). Every entry's `time` = 22:48:58.000Z; **0 stale >120s**.

| Major | Funding %/8h | Next settle | Mark | Basis vs index |
|---|---|---|---|---|
| BTCUSDT | +0.0024 | 00:00Z | 49483.2 | −0.027% |
| ETHUSDT | +0.0060 | 00:00Z | 1582.55 | — |
| SOLUSDT | +0.0025 | 00:00Z | 60.01 | −0.057% |
| BNBUSDT | +0.0052 | 00:00Z | 466.23 | — |
| XRPUSDT | **−0.0037** | 00:00Z | 0.79543 | — |
| DOGEUSDT | +0.0050 | 00:00Z | 0.048261 | — |
| **ZECUSDT** | **+0.0100 (pin)** | 00:00Z | 802.998 | −0.050% |
| HYPEUSDT | **−0.0003** | 00:00Z | 69.267 | — |
| AVAXUSDT | +0.0100 (pin) | 00:00Z | 5.725 | — |
| TAOUSDT | +0.0016 | 00:00Z | 181.907 | — |
| ENAUSDT | +0.0050 | 00:00Z | 0.126841 | — |
| STRKUSDT | **−0.0249** | 00:00Z | 0.059759 | — |
| LITUSDT | −0.0116 | 00:00Z | 2.59792 | — |
| MAGMAUSDT | **+0.1633** | 00:00Z | 0.46419 | — |
| SAHARAUSDT | **−0.7592** | 00:00Z | 0.004327 | — |

- **No dislocation that contradicts the risk-off read on the majors.** Every major is neutral-to-mildly-positive
  (longs pay a little) except XRP −0.0037% and HYPE −0.0003% (mildly negative, shorts pay a little) — none shows the
  deeply-negative funding a crowded-short squeeze would print, and none shows a euphoric positive. All three tape
  symbols (ZEC/SOL/BTC) trade at a **slight perp discount to index** — consistent mild sell-side pressure, no long premium.
- **The extremes are in small caps, not the macro bet:** most negative **THE −0.811%/8h, SAHARA −0.759%/8h**
  (shorts pay longs ~2.28%/day — squeeze fuel, the strategy-5 dislocation stage-1 flagged), ID −0.334%, CFG −0.153%;
  most positive **MAGMA +0.163%/8h** (longs pay ~0.49%/day), TAC +0.097%, ARIA +0.075%. These are idiosyncratic
  crowding, not evidence against the majors' risk-off turn. SAHARA's rate widened from stage-1's −0.737% to −0.759%
  (F11 vs stage-1 22:35Z) — still unverified cross-venue (NO_DATA below).
- **Funding percentiles (F8/F16/F27, 200 settlements each):** ZEC +0.0001 = 99.0th pct **but that is the pin artifact**
  (1b); SOL +0.0000253 = 29.5th pct (neutral-low); BTC +0.000024 = 18.0th pct (neutral-low). BTC's last settlement
  27 Dec 16:00Z was **−0.000028** (briefly negative) — no persistent crowding.

---

## 5. Handover to the strategy desk / director

**Crowding verdict:**
- **ZEC (preferred SHORT):** geometry **confirmed to the tick**; the short edge is **geometric + timing + price below
  the ~807 coil VWAP**, **NOT funding crowding**. The "+0.0100% at cap / longs crowded" framing is **refuted** — it is
  the neutral default pin, ZEC has settled +0.0697% before, and the 22 Dec squeeze ran at neutral funding. Positioning
  is **mixed-to-long** (Binance top traders 61.4% long and adding; retail accounts net short; coin-OI +1.46% and not
  flushed) → **squeeze risk is real**; the SL must sit above the demonstrated sweep range.
- **SOL (alternate SHORT):** lower highs + fresh rejection confirmed; floor 59.38 broke-and-reclaimed once (wick, no
  close below), defended in the book (59.34 wall), price mid-range 1.06% above it; funding neutral. Break not imminent
  this instant; record-consistent shape is a breakdown below 59.38, not a mid-range short.
- **BTC live short:** third reclaim of 49900 is a **22:16Z wick to 49906.2 that failed back to ~49480** — not holding
  as of 22:49Z, premise wounded but alive (50666.6 close line 2.38% away). Mild sell flow, $11M asks stacked 49900–50720.
- **Macro:** **one bet.** r(ZEC,BTC) 0.935 today, beta 1.56; r(SOL,BTC) 0.892 72h. ZEC short + BTC short = same
  risk-off doubled at higher beta; size one macro exposure.

**Stop-band levels (the levels themselves; inference where labelled):**
- ZEC real supply ceiling **836.22 / 835.57** (0.0% coil volume accepted above); secondary shelf **816–819** (swept
  today, thin resting $12k); coil VWAP **~807** and ask walls **808–814** overhead; coil floor **787.14 / 789.15 /
  793.63 / 793.75** (rising); **air pocket 770–787 (~$115k bids)**; target structure **742.94 / 736.40 / measured
  738.06**, deeper flush low 683.61. Above 836.22 asks thin ($16.3k to 844.4) → squeeze lane to 844.4/860.
- SOL floor **59.38** (bid wall 59.34), cluster 59.61/59.64; below → **57.91 / 56.46**; ceiling 61.32, shelf 60.45.
- BTC reclaim line **49900**, supply 49900–50720 (wall 50078), falsifier close **50666.6**, SL 50720, TP 48300;
  thick bids 49000–49500 ($30.4M).

**Corrections to stage-1 (named, not hidden):**
1. **ZEC funding "at the cap" → REFUTED** (F8: +0.0697% on 07 Nov; F11: 45 pairs above +0.0001 now). +0.0001 is the
   interest-rate default pin (155/200 ZEC settlements), not a cap and not a crowding extreme.
2. **ZEC "longs crowded and paying" → overstated.** Basis is a −0.05% perp discount; top traders net long, retail net
   short; the squeeze precedents ran at neutral funding. Crowding is not the short's evidence.
3. **816–819 shelf "sweep zone between spot and ceiling" → it already swept today** (17–19Z completed closes above it,
   high 835.57). An SL just above 819 is inside today's proven sweep range; the 23 Nov VWAP-shelf logic does not transfer
   (5d/7d VWAPs 777/751 are *below* price tonight).
4. **ZEC last "~800.8" → 802.71** (F10, 22:48:44.800Z); forming 22Z bar bounced to 811.68 (22:16/22:20Z) and failed.
5. **SOL funding "+0.00307%" → +0.0025%** (F11, fresh; still neutral).

**NO_DATA register (absences are findings):**
- **Aster OI history + long/short skew + taker-LS ratio:** `/futures/data/{openInterestHist,globalLongShortAccountRatio,
  topLongShortPositionRatio,takerlongshortRatio}` → **HTTP 404** (22:49:01–09Z), and alt paths `/fapi/v3/openInterestHist`,
  `/fapi/v3/globalLongShortAccountRatio` → **404** (22:50:23Z). Aster exposes only the OI *snapshot* (F7/F17/F26).
  **Binance futures-data used as a clearly-labelled cross-venue proxy** (F34–F37) — it is Binance positioning, not Aster's.
- **Aster OI coin conversion:** exchangeInfo has **no `contractSize`** (F40) → OI reported in raw venue units, coin
  conversion unverified.
- **Liquidation heatmap levels (ZEC/SOL/BTC):** Sharpe `/liquidation-heatmap` via plain HTTP (F39, ≈22:53Z) returned a
   garbled, **coin-less / level-less aggregate shell** (the "Coin" column holds dollar amounts; no ZEC token, no price
   levels) — **unusable**, confirming sources.md's "needs a real browser" in substance. CoinGlass not fetched. Stop bands
   in §1f/§5 are **structure+book inference, not heatmap data**.
- **Cross-venue funding (Sharpe funding page):** not fetched → Aster's +0.0100% is **this venue's own**; whether it is
   out-of-line vs other venues is **unverified** (the strategy-5 dislocation read is not established).
- **Calendar / wires inside the ticket horizon (Sun 22:40Z → ~Tue 29 Dec):** not this desk's tape scope; stage-1 logged
   the absence (FinancialJuice browser-only, Tree News not fetched). **No print is KNOWN in-horizon — not the same as none
   existing.** Holiday-week liquidity is itself a fact for the decision.
- **Depth persistence (wall vs display):** single snapshots only; absorption not verified through prints.

**Feed failures:** none on the core tape — all Aster klines/depth/trades/premiumIndex/fundingRate/bookTicker/ticker
returned 200 (F0–F33); the only failures are the Aster stats endpoints (404, above) and the Sharpe shell. ccxt cross-check
(F38, Binance ≈22:49Z): ZEC 803.5 / SOL 60.05 / BTC 49506.19 — **consistent with the Aster tape** (802.71 / 60.01 /
49477.7) within ~0.1–0.3%; no feed divergence to name.

*Market desk — read-only. Nothing placed, amended, canceled or changed; no research_log.txt or live folder edited.
This file is the desk's single handover. The ticket decision and size are the director's.*