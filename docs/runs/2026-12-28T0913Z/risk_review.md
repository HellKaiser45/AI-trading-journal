# Risk review — run 2026-12-28T0913Z (risk manager · stage 4 pricing)

**Desk:** risk manager — the seat that signs the loss. I price; the director signs.
**Written:** 2026-12-28T10:30Z (shell clock). **Venue:** Aster futures `https://fapi.asterdex.com`,
account `main` (alias `AuoCfWoCmYAuSg`, EIP-712).
**Scope:** whole-book call (FLAT), per-ticket pricing of the two SHORT candidates, the pair as ONE
macro bet sized once, the gap tail, venue-mechanics risk, verdicts, calendar.
**Non-goals honoured:** every venue call below is GET/read-only — nothing placed, amended, canceled,
transferred; no setting changed; no IDEA-folder trade file edited (`trade.toml` is stage-4
director-signed via the strategy desk); no forecast rows; no folder rename. This file is the desk's
only journal write. Raw payloads + scripts: `artifacts/stage4_risk_scratch/run_2026-12-28T0913Z/`
(`venue_read.py`, `compute.py`, `fetch_log.json`, `signed_*.json`, `pub/*.json`).

**Companion reads (this run):** `book_review.md` (stage 0, five folders terminal, venue FLAT, ZEC
cancel flagged), `stage1_candidates.md` (the two survivors), `market_read.md` (market desk, postscript
10:03Z), `learning_pass.md` (memory desk 10:18Z), `scorecard.md` (last cycle graded), both
`IDEA_2026-12-28T0941Z_{ZECUSDT,SOLUSDT}` `decision_tree.dot` + `research_log.txt` (stage-1/2/3),
`EXPIRED_2026-12-27T2239Z_ZECUSDT/decision_tree.dot` (`s5_exec` schema + `s6_exec_cancel`), the last
recap/review on each symbol (ZEC `EXPIRED_2026-12-27T2239Z`, SOL `WIN+3.26%_2026-12-25T2050Z`) plus
the SL precedents (ZEC `WIN+8.90%_2026-12-06T0955Z`, `LOSS-3.40%_2026-11-23T1054Z`; SOL
`LOSS-2.88%_2026-12-18T1012Z`), last cycle's `risk_review.md` (2026-12-27T2220Z),
`agent/trading-manual/SKILL.md` stage 4 + `record-format.md`, skills `fund-mandate` + `thesis-contract`.

## Fetch log — every number traces to one of these (all 2026-12-28, read-only)

| # | Call | Type / weight | Fetch (UTC) | Used for |
|---|---|---|---|---|
| S1 | `get_balance(main)` | signed GET /fapi/v3/balance w5 | 10:26:50.106→.487Z | equity, available margin, wallets |
| S2 | `get_positions(main)` | signed GET /fapi/v3/positionRisk w5 | 10:26:50.487→.737Z | FLAT confirm (654 returned, 0 non-zero) |
| S3 | `get_commission_rate(main,ZECUSDT)` | signed w20 (once) | 10:26:50.745→.989Z | maker 0 / taker 0.000400 |
| S4 | `get_commission_rate(main,SOLUSDT)` | signed w20 (once) | 10:26:50.989→51.227Z | maker 0 / taker 0.000400 |
| S5 | `get_leverage_bracket(main,ZECUSDT)` | signed w1 | 10:26:51.227→.468Z | mmr 0.015, bracket-1 cap 1M, max 50x |
| S6 | `get_leverage_bracket(main,SOLUSDT)` | signed w1 | 10:26:51.469→.710Z | mmr 0.005, bracket-1 cap 50k, max 100x |
| S7 | `get_multi_assets_mode(main)` | signed w30 (once) | 10:26:51.710→.948Z | `multiAssetsMargin: true` (re-confirmed) |
| S8 | `get_open_orders(main,ZECUSDT)` | signed w1 | 10:26:51.949→52.190Z | `[]` — cancel holds, nothing resting |
| S9 | `get_open_orders(main,SOLUSDT)` | signed w1 | 10:26:52.190→.428Z | `[]` |
| P1 | /fapi/v3/time | public | 10:26:52.428Z | clock |
| P2 | /fapi/v3/premiumIndex (all, one call w1) | public | 10:26:52.683Z (data time 10:26Z) | marks, funding, next settle |
| P3 | /fapi/v3/exchangeInfo?symbol=ZEC/SOL | public w1 each | 10:26:52.925 / 53.217Z | filters (symbol param honoured this read; selected locally) |
| P4 | /fapi/v3/ticker/24hr ZEC/SOL/BTC | public w1 each | 10:26:53.506 / 54.205 / 54.904Z | 24h change/high/low/qvol |
| P5 | /fapi/v3/ticker/bookTicker ZEC/SOL/BTC | public w1 each | 10:26:53.739 / 54.442 / 55.135Z | bid/ask, clock anchor (ZEC time 1798453613700 = 10:26:53.700Z) |
| P6 | /fapi/v3/klines 1h×40 ZEC/SOL/BTC | public w1 each | 10:26:53.973 / 54.671 / 55.369Z | ATR14, last completed 09:00Z bar, forming 10:00Z bar |
| P7 | /fapi/v3/klines 1m×15 ZEC/SOL | public w1 each | 10:26:55.600 / 55.829Z | retest-tag freshness |

Signed calls WORK (S1–S9 authenticated). `get_balance` returned cleanly this run (last cycle's wrapper
schema error did not reproduce). **State changes: NONE.** ATR14(1h) = simple mean of the last 14 true
ranges on **completed** bars (P6; forming 10:00Z bar excluded; method named). Marks/funding = P2
(data time 10:26Z); last trade = P5 bid/ask mid. The tape faded further since market_read 09:56Z
(ZEC 780.99→779.75, SOL 58.73→58.59, BTC 48336→48234.85) — every distance below is re-priced on the
fresh marks, not the brief's 09:17Z snapshot.

---

## 0. Whole-book call — the book as it is

**FLAT across all symbols.** S2 returned 654 position records, **0 non-zero**; S8/S9 openOrders
ZEC/SOL = `[]`. The stage-0 sweep (09:17:52Z) and the verified ZEC cancel (09:35:20.600Z, strategy
40103034 dissolved) hold on my fresh read. No live exposure, no orphan leg, no missing protective
leg, no correlation constraint from the book. The only correlation that matters today is **between
the two candidates** (§2).

### Account snapshot — refreshed, and one material correction to the brief

S1 (10:26:50Z), non-zero stable wallets verbatim:

| Asset | wallet balance | availableBalance (account-wide, in asset) | updateTime (UTC) |
|---|---|---|---|
| USDT | **−38.65258857** | **784.57695084** | 2026-12-28T05:17:55.195Z |
| USDC | 700.00000000 | 783.99003423 | 2026-08-27T15:40:12.566Z |
| USDF | 84.31414004 | 784.57695084 | 2026-12-24T07:25:49.673Z |
| USD1 | 38.94721250 | 776.99911386 | 2026-12-16T03:01:30.254Z |

- **Book equity (raw stable sum) = −38.65258857 + 700 + 84.31414004 + 38.94721250 = 784.60876397 USDT** (E). This is the % denominator the brief names (784.61).
- **Venue availableBalance (USDT) = 784.57695084** — the free margin that can collateralise new positions. Haircut vs raw sum = **0.03181313** (~0.004%, the USDF/USD1→USDT conversion; consistent with last cycle's ~0.17% on a larger collateral base, now tiny).
- **CORRECTION (named, not smoothed):** the brief's "available 703.58" is the **09:17:52Z** snapshot, taken while the ZEC entry (orderId 3045943463, SELL LIMIT 810, qty 0.500, 5x) was **still resting**. A resting entry reserves initial margin: 0.500 × 810 / 5 = **81.00 USDT**. 784.58 − 703.58 = **80.997 ≈ 81.00** — the gap is exactly that reserved IM. The entry was cancelled 09:35:20.600Z; **free margin is now 784.58, not 703.58.** Sizing below uses the fresh 784.58. The negative USDT wallet (−38.65) is realized losses/fees/funding under joint-margin mode, not a funding hole.
- **Multi-Assets Mode = true** (S7, re-confirmed 10:26:51Z; stage 0 had not re-queried). USDC/USDF/USD1 collateralise the USDT-settled positions together. **Buffer to maintenance ≈ E − 0 = 784.58 (100% of equity, book flat).** Liquidation is not the binding constraint on any ticket priced below; the resting stops and the gap tail are.
- Fees (S3/S4, fresh): **ZEC maker 0 / taker 0.000400; SOL maker 0 / taker 0.000400.** Maker LIMIT entry = 0; bracket TP/SL are TAKE_PROFIT_MARKET / STOP_MARKET = **taker 0.0004 each exit**. Re-verified, not carried.

---

## 1. Per-ticket pricing (entry/SL/TP mine to establish; the director signs)

Fresh marks (P2 10:26Z): **ZEC 780.00** (index 780.2565, last 779.755), **SOL 58.61** (index 58.6480,
last 58.59), **BTC 48248.53** (index 48276.63, last 48234.85). Fresh ATR14(1h) (P6): **ZEC 12.7364
(1.631%)**, **SOL 0.5879 (1.001%)**, BTC 456.36 (0.945%). Last completed 09:00Z bars: ZEC O780.52
H786.83 L778.18 **C780.75** (retest tag 786.83 refused on the close); SOL O58.62 H58.89 L58.55
**C58.71** (still below the 59.38 floor); forming 10:00Z bars drifting lower (ZEC 780.73 / SOL 58.63).
Funding (P2): ZEC **+0.00010000** (+0.0100%/8h neutral pin, short RECEIVES), SOL **−0.00012218**
(−0.0122%/8h, deepened from −0.0114% at 09:56Z, short PAYS), next settle **16:00Z** both (in-life).

### #1 ZECUSDT SHORT — the ticket I establish

| Field | Value | Basis (sourced) |
|---|---|---|
| Side / type | **SHORT LIMIT** (maker 0) | record's winning shape: near-market passive offer at the broken-floor retest |
| **Entry** | **786.80** | just under the 09:27Z demonstrated retest high 786.83 (market_read F57); +0.872% vs mark 780.00, +0.903% vs last 779.755 → inside the ≤1% / 95%-fill band (learning_pass §2) |
| **SL** | **812.00** | sweep-proof above the **post-break** reclaim range: +13.60 = **1.068 ATR** above the 798.40 reclaim high; +8.85 above the coil VWAP 803.15 / 48–72h cluster 802–804; above the POC value-area top 810; +0.32 above the pre-break bounce high 811.68 (market_read §2a; learning_pass §3) |
| **TP** | **742.94** | interior demand (24 Dec 4h low), NOT the 738.06 measured-move extreme; same shelf the 6 Dec winner banked (743.8); below 766.44 the book is air (market_read §3d) |
| **Qty** | **1.000 ZEC** (recommended; §2/§5) | step 0.001 ✓; on tick 0.01 ✓ |
| **Notional** | **786.80 USDT** | 1.000 × 786.80 ≥ minNotional 5 ✓ |
| **Leverage / margin** | **5x cross** | IM = 786.80/5 = **157.36 USDT**; free-after = 784.58 − 157.36 = **627.22** |
| Risk / reward | risk 25.20 (**3.203%**, 1.979 ATR) / reward 43.86 (**5.574%**, 3.444 ATR) | from entry 786.80 |

**R:R (per ZEC, entry 786.80 / SL 812 / TP 742.94; maker entry 0, taker 0.0004 both exits):**
- **Gross R:R = 43.86 / 25.20 = 1.7405.**
- Net (taker both exits, no slippage): reward 43.86 − 742.94×0.0004 = 43.5628; risk 25.20 + 812×0.0004 = 25.5248 → **net 1.7067.**
- Net with stop-exit slippage (this cycle's observed range): **0.046% → 1.6821; 0.08% (base) → 1.6643; 0.158% → 1.6250.** (HYPE stop slipped 0.046%, AVAX 0.158% — book_review.)
- **Funding carry:** short RECEIVES +0.0300%/24h, +0.0400%/36h of notional = **+0.236 / +0.315 USDT** on 786.80. Tailwind, rounding-error size; its weight is that the pin carries NO crowding information (market_read §1).
- **PERCENT_PRICE band (±5%, P3) at fresh mark 780.00 → [741.00, 819.00]:** entry 786.80 **IN** (+0.872%); SL 812.00 **IN** (+4.103%); TP 742.94 **IN** (−4.751%, above the 741.00 floor by 1.94). **All three legs band-compliant at the fresh mark.** Conditional exit legs still validate at spawn/trigger, not as LIMIT prices — the **6 Dec ZEC precedent (SL +7.9% / TP −8.9%, beyond ±5%) placed and filled** (last cycle risk_review §6; `WIN+8.90%_2026-12-06T0955Z`). Confirm `failureCode` at placement.

**The SL tension, priced honestly (the 23 Nov vs 6 Dec natural experiment, n=2):**

| SL | risk (from 786.80) | gross R:R | net R:R (0.08% slip) | location verdict |
|---|---|---|---|---|
| 800 / 802 | 13.20 / 15.20 (1.68/1.93%) | 3.32 / 2.89 | 3.08 / 2.70 | **INSIDE the sweep zone** — 24h VWAP 799.55 inside, coil VWAP 803.15 above, POC 802–810; the 23 Nov defect (swept to 902.40). REJECT |
| **812.00** | **25.20 (3.20%)** | **1.74** | **1.66** | above post-break reclaim 798.40 by 1.07 ATR, above POC/coil VWAP; **+0.32 above pre-break 811.68** — residual wick risk named |
| 819.00 | 32.20 (4.09%) | 1.36 | 1.31 | clears the secondary shelf; more wick cushion, R:R cost |
| 825.50 | 38.70 (4.92%) | 1.13 | 1.10 | above the failed-breakout high 825.08; **matches the 6 Dec winner's R:R 1.13** |
| 836.50 / 848 | 49.70 / 61.20 (6.32/7.78%) | 0.88 / 0.72 | 0.86 / 0.70 | above the double top / last cycle's envelope — sweep-proof but R:R <1 |

**Why 812 and not wider:** the record's reconciled shape is *near-market entry (fills) + sweep-proof
SL above the demonstrated reclaim range (survives)*. The **post-break** demonstrated reclaim is 798.40
(the 03:00Z bounce that already failed); 812 clears it by 1.07 ATR and clears the coil/48–72h VWAP
cluster (802–804) and the POC value area (802–810). The 811.68/825.08 prints are **pre-break**
structure; a retest that reaches them is a full reversal of the breakdown — the falsifier (1h close
>798.40 that holds) fires first. **Invalidation (close >798.40) sits BELOW the SL (812): the stop is
reached only after the read is already dead** (thesis-contract alignment). The honest residual: 812
is only 0.32 above the pre-break 811.68 print, so a wick sweep to 812–815 that does NOT hold a close
above 798.40 stops us while the thesis is technically alive — that is the priced sweep risk, and the
close-based falsifier is the early-exit backstop. The 6 Dec winner absorbed a +5.2% MAE with a +7.9%
envelope; from 786.80 a +5.2% MAE = 827.7 would sweep 812 — but that was a different geometry (short
at the 816.5 rejection shelf in a HTF downtrend), the post-break covering bounce has maxed at 798.40
(+1.5%), and the squeeze fuel is largely discharged (OI falling, cascade printed; market_read §3/§6).
**The director may widen to 819 (net R:R 1.31) for more wick cushion at the R:R cost; I establish 812
as the record-consistent compromise and price the alternatives above.** A truly gap-proof envelope
(848) leaves R:R 0.70 — too thin to justify the ticket; the gap tail is managed by SIZE (§3), not by
a stop the reward cannot pay for.

**Entry sensitivity (SL 812 / TP 742.94, net 0.08% slip):** 786.00 → 1.585 (+0.769% vs mark);
786.80 → 1.664 (+0.872%); 787.00 → 1.685 (+0.897%); 788.00 → 1.792 (**+1.026%, outside the ≤1%
band** — deeper offer, the 0/3 miss shape). 786.80 sits at the upper end of the near-market band,
just under the demonstrated tag — the fill shape the record supports without reaching into the
deep-offer miss band.

### #2 SOLUSDT SHORT — the ticket I establish (and the weaker one)

| Field | Value | Basis |
|---|---|---|
| Side / type | **SHORT LIMIT** (maker 0) | broken-floor retest, same geometry as ZEC one scale down |
| **Entry** | **59.20** | lower edge of the 59.2–59.38 retest zone (UNTOUCHED; bounce high 58.89); **+1.007% vs mark 58.61, +1.041% vs last 58.59 → AT/just outside the ≤1% band edge**, with ~$4.56M Aster + $5.65M Binance supply at 58.8–59.2 BEFORE it (market_read §4b) |
| **SL** | **61.45** | sweep-proof above the demonstrated range high 61.32 (+0.13) and the 60.45 shelf (+1.00 = +1.65%); above EVERY VWAP (5d 60.16 / 7d 59.51 / 24h 59.82) — the 23 Nov upper-shelf mechanism is absent; the 18 Dec sub-0.6% wick-sweep defect (60.5) is avoided (learning_pass §3) |
| **TP** | **56.46** | the REAL target (22 Dec 4h low); **57.91 REJECTED** (sub-2×ATR, R:R 0.57 gross / 0.55 net, sits just above Binance's 57.6 $8.55M bid wall) |
| **Qty** | **5.00 SOL** (satellite only; §2/§5) | step 0.01 ✓; on tick 0.01 ✓ |
| **Notional** | **296.00 USDT** | 5.00 × 59.20 ≥ minNotional 5 ✓ |
| **Leverage / margin** | **5x cross** | IM = 296.00/5 = **59.20 USDT** |
| Risk / reward | risk 2.25 (**3.801%**, 3.827 ATR) / reward 2.74 (**4.628%**, 4.661 ATR) | from entry 59.20 |

**R:R (per SOL, entry 59.20 / SL 61.45 / TP 56.46):**
- **Gross R:R = 2.74 / 2.25 = 1.2178.** Net (taker both exits): **1.1947** (no slip) / **1.1694** (0.08% slip) / 1.1458 (0.158%).
- **To the rejected first target 57.91: gross 0.573 / net 0.545** — fees eat it; do not aim there.
- **Funding carry:** short PAYS −0.0367%/24h, −0.0489%/36h of notional = **−0.109 / −0.145 USDT** on 296. Headwind, rounding-error cost but a **crowding SIGNAL** (shorts the paying side, OI held; market_read §1/§6 — the more squeeze-prone of the two).
- **PERCENT_PRICE band (±3%, P3) at fresh mark 58.61 → [56.8517, 60.3683]:** entry 59.20 **IN** (+1.007%); **SL 61.45 OUT (+4.846%); TP 56.46 OUT (−3.668%).** At the **spawn mark ≈ entry 59.20 → [57.4240, 60.9760]: SL still OUT (+3.80%), TP still OUT (−4.63%).** Both conditional exit legs sit outside the ±3% band at placement AND at spawn. They validate at spawn/trigger (the 6 Dec ZEC precedent proves conditional legs beyond the band are accepted on ±5%); **on SOL ±3% via the API this is UNVERIFIED** — a real execution risk (§4). Confirm `failureCode`; if the venue rejects the exit legs, the sweep-proof SOL ticket cannot rest as designed.

**The SL/entry tension, priced (the 18 Dec vs 25 Dec natural experiment, n=2):**

| SL | risk (from 59.20) | gross R:R | net (0.08%) | location / band verdict |
|---|---|---|---|---|
| 60.50 / 60.60 | 1.30 / 1.40 (2.20/2.36%) | 2.11 / 1.96 | 1.98 / 1.85 | **the 18 Dec sub-0.6% wick-sweep defect** (60.5 = +0.08% above the 60.45 shelf, swept in one bar); band OUT at mark. REJECT despite the fat R:R |
| 61.00 | 1.80 (3.04%) | 1.52 | 1.45 | inside the demonstrated range to 61.32; band OUT |
| **61.45** | **2.25 (3.80%)** | **1.22** | **1.17** | above 61.32 (sweep-proof per tape); band OUT at mark AND spawn |
| 61.85 / 62.70 | 2.65 / 3.50 (4.48/5.91%) | 1.03 / 0.78 | 1.00 / 0.76 | above 61.83 / the 25 Dec winner's ceiling SL; R:R ≤1 |

**Entry sensitivity (SL 61.45 / TP 56.46, net 0.08%):** 58.90 → 0.921 (+0.495% vs mark, fills easier
but R:R <1); 59.00 → 0.997 (+0.665%); 59.20 → 1.169 (+1.007%); 59.38 → 1.352 (**+1.314%, deep**).
The honest crux: a SOL entry that fills comfortably (≤0.7% near-market, 58.9–59.0) leaves **net R:R
<1** to the real target with a sweep-proof SL; an entry with R:R >1.3 (59.38) is a deep offer behind
$10M of supply that may never fill (the 2 Nov SOL / 28 Oct ZEC miss signature). **59.20 is the
compromise: net R:R 1.17, at the band edge, fill uncertain.** This is structurally worse than ZEC on
every axis — the geometry pays less for the same survival cushion.

---

## 2. ONE macro bet — size the pair ONCE

**Correlation (market_read §5, re-measured 09:49Z on completed 1h log returns):** r(ZEC,SOL) =
**0.795 (24h, n=24) / 0.815 (48h, n=48)**; β(ZEC~BTC) = **1.47**, β(SOL~BTC) = **0.93**; β(ZEC~SOL)
1.59. SOL is the most BTC-synced name (r 0.906). **ZEC and SOL shorts are ONE risk-off bet, not
diversification.** The precedent: **23 Dec BTC+BNB correlated shorts died in ONE 24 Dec 05:00Z bar,
−3.88% combined (n=1 pair)** — both stops gave all their MFE in the first hour, then one bar killed
both (`LOSS-1.54%_2026-12-23T0936Z_BTCUSDT` + `LOSS-2.34%_2026-12-23T0901Z_BNBUSDT`). The shared
market-wide falsifier is a **BTC reclaim of 49900 that holds**; the live de-escalation wires
(Iran talks / Hormuz conditional reopening / Cuba "ready to talk", research stage 2) are the squeeze
trigger. The book is FLAT, so there is no live correlated leg — the pair IS the whole macro exposure.

### Simultaneous stop-out math — RECOMPUTED for the wide SLs at the fresh marks

BTC mark 48248.53 (P2). **BTC to 49900 = +3.423%** (the brief's +3.24% used the 09:56Z mark 48336;
re-priced). Linear beta approximation, named:

| | ZEC (β 1.47, mark 780.00) | SOL (β 0.93, mark 58.61) |
|---|---|---|
| Print at BTC 49900 (+3.423%) | **~819.25** | **~60.48** |
| SL death in BTC terms — tight SL | 800 → BTC **49090** (+1.744%); 802 → **49174** (+1.919%) | 60.5 → BTC **49922** (+3.467%); 60.6 → **50010** (+3.651%) |
| **SL death — the WIDE SL I propose** | **812 → BTC ~49595 (+2.791%)**; 819 → ~49890 (+3.401%) | **61.45 → BTC ~50762 (+5.210%)**; 61.85 → ~51117 (+5.944%) |

**The key finding the wide SLs change:** with the tight SLs the brief cites (ZEC 800–802, SOL
60.5–60.6), both stops die essentially together around the 49900 reclaim — one event. **With the
wide sweep-proof SLs I propose, the stops DECOUPLE:** ZEC SL 812 dies at BTC ~49595 (+2.79%, a
routine mean-reversion bounce, ~305 BELOW the 49900 falsifier); SOL SL 61.45 dies at BTC ~50762
(+5.21%, ABOVE the falsifier). **At a BTC 49900 reclaim, ZEC is already stopped (printed 819.25 >
812) but SOL is still alive (printed 60.48 < 61.45).** The wide SOL SL buys survival past the macro
falsifier. **BUT** SOL's own falsifier (1h close >59.38 that holds) fires at the ~60.48 print well
before its hard SL — so on a sustained reclaim both tickets die via their **close-based falsifiers**
on the same macro event even though the hard SLs sit at different BTC levels. The 23 Dec one-bar
kill transfers through the falsifiers, not through simultaneous hard-stop touches. **One bet, one
size; the close-based falsifier is the shared early exit, the bracket the backstop.**

### Three sizing options, priced (5x cross; per-unit risk incl taker + 0.08% stop slip: ZEC 26.1747, SOL 2.3238; reward ZEC 43.5628, SOL 2.7174)

| Option | ZEC qty / notional / margin | SOL qty / notional / margin | Total margin | Free-after (784.58) | **Combined stop-out USDT** | **% of E 784.61** | Pair net R:R |
|---|---|---|---|---|---|---|---|
| **(a) ZEC-only concentrated** | **1.000 / 786.80 / 157.36** | — | 157.36 | 627.22 | **26.175** | **3.336%** | 1.664 |
| (a′) ZEC-only habitual | 0.635 / 499.62 / 99.92 | — | 99.92 | 684.65 | 16.621 | 2.118% | 1.664 |
| (a″) ZEC-only scale-up | 1.500 / 1180.20 / 236.04 | — | 236.04 | 548.54 | 39.262 | 5.004% | 1.664 |
| **(b) split, sized once** | **0.800 / 629.44 / 125.89** | **5.00 / 296.00 / 59.20** | 185.09 | 599.49 | **32.559** | **4.150%** | 1.488 |
| (b′) split, larger SOL | 0.800 / 629.44 / 125.89 | 8.00 / 473.60 / 94.72 | 220.61 | 563.97 | 39.530 | 5.038% | 1.432 |
| **(c) equal both (~500 notional each)** | 0.635 / 499.62 / 99.92 | 8.45 / 500.24 / 100.05 | 199.97 | 584.61 | **36.257** | **4.621%** | 1.396 |

**Combined worst case including 36h funding** (ZEC received reduces loss, SOL paid increases it):
(a) **25.860 = 3.296%**; (a′) 16.421 = 2.093%; (a″) 38.790 = 4.944%; (b) **32.451 = 4.136%**;
(b′) 39.509 = 5.036%; (c) **36.301 = 4.627%**. All are losses the fund can carry and learn from
(the 23 Dec lesson was −3.88%; last cycle's ZEC+BTC pair was priced at 4.59%) — none ends the fund.

**Beta-adjusted macro delta (option a):** ZEC notional 786.80 × β 1.47 = **1156.6 BTC-equiv ≈ 1.47×
equity**; a 1% BTC move ≈ **11.6 USDT** on the leg. Option (b): ZEC 629.44×1.47 + SOL 296×0.93 =
925.3 + 275.3 = **1200.6 BTC-equiv ≈ 1.53× equity** — the pair adds beta but dilutes R:R.

**Reading the table:** (a) puts the whole macro budget on the strongest expression at the best R:R
(1.664) and the lowest worst-case (3.30%). (b) honors the two-trade ask, sizes the pair ONCE (ZEC
larger, SOL a small satellite), and keeps the worst case at 4.14% — but the pair R:R falls to 1.488
because SOL is the weaker leg, and the SOL stop risk (11.62) is paid for a ticket that **may not
fill** (supply before the zone). (c) equal both is the worst risk-adjusted: it gives the weaker
expression equal weight, pair R:R 1.396, worst case 4.63% — **two expressions of one bet, the
mediocre one weighted equally. REJECT (c).** The mandate: "Refusing a good setup to spread risk over
two mediocre ones is a way to lose slowly." (c) is that slow loss dressed as diversification.

---

## 3. TAIL — an adverse GAP through the SL (cross margin, liquidation distance)

The mandate permits losing the account but **not the ability to trade tomorrow or the record.** A
stop is not a guarantee of exit price: ZEC's demonstrated tail is the **22 Dec +28.3% day** and the
**23 Nov 795→902.40 up-sweep** (+13.5%, the SL-sweep that then paid +11.34% without us); SOL's is a
network/ETF headline (status.solana.com all-operational today, no incident; ETF flows small +$4.11M
24 Dec — research stage 2; the tail is a de-escalation/macro gap, not a scheduled SOL event). Holiday-
week thin books amplify any wire. I price a **+10% / +20% adverse gap that fills THROUGH the SL at
the gap price** (taker fee on the gap fill), cross margin, buffer 784.58:

| Position | +10% gap → price | loss USDT / %E | equity after | +20% gap → price | loss USDT / %E | equity after | cross-liq (single leg, others flat) |
|---|---|---|---|---|---|---|---|
| **ZEC 1.000 (rec)** | 865.48 | 79.03 / **10.07%** | 705.58 (89.9%) | 944.16 | 157.74 / **20.10%** | 626.87 (79.9%) | **~1548 (+96.8%)** |
| ZEC 0.635 | 865.48 | 50.18 / 6.40% | 734.43 (93.6%) | 944.16 | 100.16 / 12.77% | 684.45 (87.2%) | ~1992 (+153.2%) |
| ZEC 1.500 | 865.48 | 118.54 / 15.11% | 666.07 (84.9%) | 944.16 | 236.61 / 30.16% | 548.00 (69.8%) | ~1290 (+64.0%) |
| SOL 5.00 | 65.12 | 29.73 / 3.79% | 754.88 (96.2%) | 71.04 | 59.34 / 7.56% | 725.27 (92.4%) | ~215 (+263.2%) |
| SOL 8.45 | 65.12 | 50.24 / 6.40% | 734.36 (93.6%) | 71.04 | 100.29 / 12.78% | 684.32 (87.2%) | ~151 (+155.6%) |
| **Pair (b) ZEC0.8+SOL5, both gap** | — | 92.95 / **11.85%** | 691.66 | — | 185.53 / **23.65%** | 599.08 | — |

**Honest reading:**
- **Liquidation is nowhere near the binding risk.** At the recommended ZEC 1.000, cross-liq is ~1548
  (+96.8% from entry; mmr 0.015, S5) — the account buffer (784.58) dwarfs the leg. SOL 5.00 liq ~215
  (+263%; mmr 0.005, S6). Even a +20% gap leaves the fund with 626.87 (ZEC 1.000) or 599.08 (pair b)
  — **tradeable tomorrow, record intact.** The binding exit is the stop / the close-based falsifier,
  not liquidation. This is the multi-asset cross buffer doing its job.
- **The real tail cost is the gap THROUGH the stop, not the nominal stop.** ZEC 1.000's nominal stop
  risk is 3.34%, but a +10% gap costs **10.07%** and a +20% gap **20.10%** — the SL at 812 (+3.2%)
  is gapped through in any genuine squeeze (the 22 Dec +28.3% / 23 Nov +13.5% precedents). **This is
  why I size 1.000, not 1.500:** at 1.500 a +20% gap takes 30.16% (equity 548, still tradeable but a
  heavy blow), and the SL is only +3.2% above entry. The gap tail, not the stop, is the reason to
  respect size. At 1.000 the fund survives a +20% gap with ~80% equity — a loss it can carry and
  learn from (the mandate's test), not one that ends it.
- **SOL's tail is smaller in dollar terms** (5.00: +20% gap = 7.56%) because the clip is small and
  mmr lower — but SOL is the more squeeze-prone configuration (funding deepening negative with OI
  held, shorts paying to stay; market_read §6), so its gap PROBABILITY is higher even if its dollar
  tail is smaller. The pair (b) +20% simultaneous gap = 23.65% (equity 599) — carryable, but it is
  ONE bet gapping, not two independent tails.
- **No size here risks the ability to trade tomorrow** under a +20% gap. The mandate's red line is
  not crossed at (a) 1.000, (b), or even (a″) 1.500. I recommend (a) 1.000 because it is the largest
  clip whose +20% gap still leaves ~80% equity while concentrating on the best R:R.

---

## 4. VENUE MECHANICS RISK — the wrapper, the untested spawn, the verification standard

**The wrapper defect (last cycle, diagnosed not re-discovered):** `place_bracket_order` (MCP wrapper)
was REJECTED HTTP 400 **−1102** "Mandatory parameter 'secondDrivenId' was not sent, was empty/null,
or malformed." The correct schema is documented in
`trades/EXPIRED_2026-12-27T2239Z_ZECUSDT/decision_tree.dot` `s5_exec` (verified against the official
docs, `artifacts/aster-api-docs`):
- Use **`place_strategy_order`** (the documented escape hatch for custom trigger wiring) — SAME
  OTOCO, SAME levels, SAME protection, NOT a naked-leg fallback.
- **firstDrivenId AND secondDrivenId must be PRESENT on EVERY sub-order** (docs say optional; the
  venue validator requires them). Sentinel **"0"** = no driver. Entry: firstDrivenId "0",
  secondDrivenId "0" (root, placed immediately). Exits: firstDrivenId "1", firstDrivenOn "FILLED",
  firstTrigger "PLACE_ORDER" (**spawn on entry fill**).
- **closePosition = JSON BOOLEAN** (true/false), NOT a string. **priceProtect = STRING** "true"/"false"
  (opposite of closePosition). Exits: closePosition=true, **no quantity**.
- Exits mutual-cancel wired: TP→secondDrivenId "3", SL→secondDrivenId "2", secondDrivenOn "FILLED",
  secondTrigger "CANCEL_ORDER". workingType **MARK_PRICE**, priceProtect **true**, GTC/GTX.
- Last cycle: 5 rejected −1102 attempts placed NOTHING (validation precedes placement; openOrders []
  confirmed between attempts); accepted on the 6th call; strategyId 40103034 OTOCO WORKING
  failureCode 0; verified same-read 23:50:57.773Z (~9.5s post-place). **Reuse this schema; do not
  re-discover it.**

**The untested mechanism (scorecard §6/§10 — evidence: thin):** the API **spawn-on-fill is UNTESTED
on a live fill.** The ZEC entry never filled (TP/SL stayed PENDING orderId 0, never spawned); the
**AVAX 81ms auto-spawn was web-UI placed** (web_st_ ids), not API. The ZEC API placement was verified
at PLACEMENT (wiring intact, PENDING legs) but the actual spawn-on-fill has never been exercised.
**The next live fill is the first test.** This is a real execution risk, not a formality.

**SOL-specific band risk (§1):** the SOL exit legs (SL 61.45, TP 56.46) sit **outside the ±3%
PERCENT_PRICE band at the placement mark AND at the spawn mark (~entry 59.20)**. The 6 Dec ZEC
precedent (SL +7.9% / TP −8.9% beyond ±5%) placed and filled, proving conditional legs validate at
spawn/trigger rather than as LIMIT prices — but that was ±5% ZEC, and the API spawn is untested.
**On SOL ±3% the acceptance of out-of-band exit legs at spawn is UNVERIFIED.** If the venue rejects
them (−1102 / band error / failureCode ≠ 0), the sweep-proof SOL ticket cannot rest as designed; the
band-compliant alternative (SL 60.5) is the 18 Dec swept shape (REJECT). **This is another reason SOL
is the weaker ticket: its protective legs may not rest at all.** ZEC's legs are all inside ±5% at the
fresh mark (§1), so ZEC placement is band-clean.

**The verification standard execution MUST meet post-fill (the AVAX 81ms bar):**
1. Place via `place_strategy_order` with the documented schema; **read `failureCode` — HTTP 200 is
   NOT success** (a non-zero failureCode rejects the strategy). Confirm the entry rests
   (`get_strategy_open_order(OTOCO, strategyId)` + `get_open_orders(symbol)` shows the entry NEW).
2. **After the entry fills, in the SAME read:** `get_strategy_open_order` + `get_open_orders(symbol)`
   must show **BOTH TP and SL spawned — status NEW, real orderIds ≠ 0** (not PENDING orderId 0). Do
   not poll before fill (the legs do not exist until then; place w50, query w5). The bar is the AVAX
   81ms auto-spawn; the structural spawn-on-fill removes the manual-leg naked window.
3. **Mirror the venue state into `trade.toml` / `decision_tree.dot` in the SAME run** (the stale-toml
   defect): placement moment, strategyId, spawned leg orderIds, fill_price.
4. MARK_PRICE + priceProtect survives wick-through-last-price stops (triggerProtect: ZEC 0.0500,
   SOL 0.0300 — last cycle P3).

**If a leg fails to spawn (the pre-committed response):** the record's named failures are all
naked-window / dropped-leg (BTC naked 15m33s, HYPE naked 5h09m53s, TAO 1600Z TP silently dropped 4h,
SOL orphan stop). **Do not leave a position with no resting way out.**
- **Immediately place the missing protective leg manually** via `create_order` (the missing
  STOP_MARKET or TAKE_PROFIT_MARKET, reduceOnly/closePosition, MARK_PRICE + priceProtect, correct
  side) to close the naked window — then verify it rests in the same read.
- **If the manual leg also fails, or the position is naked beyond a brief window, CLOSE the position
  at market** and record the exit (EXPIRED±% naming the mechanism failure). A position with no
  resting exit is a bet that the venue stays friendly — the venue has silently dropped legs before.
  The close is the safe default; the manual leg is the first resort, not a hope.
- For SOL specifically: if the exit legs are rejected at spawn for the ±3% band, **do not improvise a
  band-compliant tight stop (the swept shape); close the position** and record that the sweep-proof
  SOL ticket is not placeable on this venue mechanics. Skip is mandate-permitted.

---

## 5. VERDICT per candidate — keep / cut / do-not-add, with the reason and the number

### ZECUSDT SHORT — **KEEP / PLACE** (the strong ticket)
**Recommended size: 1.000 ZEC @ 786.80, SL 812.00, TP 742.94, 5x cross** (notional 786.80, margin
157.36, free-after 627.22). **Stop risk 26.17 USDT = 3.34% of equity; net R:R 1.66; reward 43.56 =
5.55%; funding tailwind +0.03%/day.** The reason it survives me:
- The fund's **best ZEC bucket** (SHORT n=11, 4W/2L/1 EXPIRED+1.14%/4 bare EXPIRED; resolved
  directional n=6 uniform sign — anecdote, but the sign is uniform), and the **record's reconciled
  winning shape**: near-market entry (≤1% band, 95% fill, 35% win-among-fills) + sweep-proof SL above
  the demonstrated reclaim range. The 6 Dec WIN (R:R 1.13) and 23 Nov LOSS (R:R 1.11) natural
  experiment says the SL LOCATION, not the ratio, decides survival — 812 clears the post-break
  reclaim/POC/coil VWAP; 800–802 is the swept defect.
- **The freshest lesson applied:** the 27 Dec 810 DEEP offer missed while the move ran (0/3 deep
  offers, n=3 uniform sign); this prices NEAR-MARKET at the retest the tape already tagged (786.83)
  and refused on the close (780.75 < 787.14 floor). The retest is the fresh geometry; the continuation
  STOP below 766.44 chases an already-printed flush (late-trigger decay n=3, pays taker).
- **Macro aligned, cascade printed:** risk-off persists (synchronized red tape), the overnight flush
  liquidated LONGS 2.0:1 on ZEC, OI is NOT building into the bounce (covering, not new-long squeeze
  fuel), funding at the neutral pin (no crowding premium). The residual squeeze risk (Binance top
  traders 61.4% long adding + live de-escalation wires) is respected by the sweep-proof SL and the
  size, not by refusing the trade.
- **The numbers carry it:** net R:R 1.66 > the 6 Dec winner's 1.13 that banked +8.90%; worst case
  3.30% (carryable); +20% gap leaves ~80% equity (tradeable tomorrow); liq +96.8% away. The SL 812's
  residual wick risk (0.32 above pre-break 811.68) is named and priced; the close-based falsifier
  (>798.40 holds) is the early exit; the director may widen to 819 (net R:R 1.31) for more cushion.
- **Dissent carried (thesis contract):** the risk in this ticket is a de-escalation headline gapping
  through the +3.2% SL (the 22 Dec +28.3% precedent) — managed by SIZE (1.000 not 1.500) and the
  close-falsifier, not by a stop the reward cannot pay for. What would make me cut: a completed 1h
  close above 798.40 that holds (the falsifier), or coin-OI RISING into the bounce (new-long squeeze
  fuel) rather than flat/falling.

### SOLUSDT SHORT — **DO-NOT-ADD as an equal second ticket; small satellite only if the director insists on two**
The honest answer to the brief's question — *is SOL worth taking at R:R ~1.32 + funding headwind +
thin record + supply before the entry zone, given ZEC is the stronger expression of the SAME bet?* —
**the numbers say ZEC is the stronger expression on every axis, and one strong ticket beats two
expressions of one bet:**

| Axis | ZEC | SOL | Edge |
|---|---|---|---|
| Net R:R (real target, 0.08% slip) | **1.66** | **1.17** | ZEC |
| Funding | +0.030%/day RECEIVED (tailwind) | −0.037%/day PAID (headwind, deepening) | ZEC |
| Record (short) | n=11, 4W/2L (best bucket) | n=4, 1W/1L/2EXPIRED (thin, mixed) | ZEC |
| Entry fill | +0.87% vs mark, retest already tagged | +1.01% vs mark (band edge), $10M supply BEFORE the zone, retest UNTOUCHED | ZEC |
| Target depth | −5.57% interior demand | −4.63% (first target −2.3% rejected, R:R 0.55) | ZEC |
| Exit-leg band | all inside ±5% at mark | SL+TP OUTSIDE ±3% at mark AND spawn (untested API) | ZEC |
| Squeeze-prone | OI falling, covering done | OI held + funding deepening = shorts paying to stay (MORE squeeze-prone) | ZEC |

**SOL is not a bad trade in isolation — it is a weaker expression of the SAME bet (r 0.795).** Adding
it as an equal ticket (option c) overweights the mediocre leg (pair R:R 1.396, worst case 4.63%) —
the slow loss the mandate warns against. **My verdict: do-not-add SOL as a standalone equal ticket.**
But I do not refuse to price the second, and the operator asked for two:
- **If the director honors the two-trade ask, the acceptable form is option (b): ZEC 0.800 + SOL 5.00,
  sized ONCE as one macro exposure** (combined worst case 32.45 = 4.14%, pair net R:R 1.488). ZEC
  stays the larger/stronger leg; SOL is a small satellite (stop risk 11.62 = 1.48%). **Price the SOL
  miss openly** (supply before the zone, +1.01% band edge — the 2 Nov SOL / 28 Oct ZEC signature; a
  miss is mandate-permitted absence, do not chase). **Verify the ±3% exit-leg spawn before relying on
  it** (§4); if the legs are rejected, close/skip SOL — do not improvise the swept 60.5 stop.
- **I lean (a) ZEC-only 1.000.** It is the highest-conviction, best risk-adjusted expression: best
  R:R (1.66), lowest worst-case (3.30%), no fill uncertainty on a second leg, no untested band risk,
  concentration the mandate explicitly permits. The pair (b) adds 0.84pp of worst-case risk and beta
  for a weaker leg that may not fill, and dilutes R:R to 1.49. **One strong ticket beats two
  expressions of one bet when the second is weaker on every axis — the numbers say so here.** The
  director decides between (a) and (b); I price both and recommend (a). **(c) equal both: REJECT.**

**The skip is a valid answer** (scorecard §8.11; the TAO do-not-place and ZEC priced absence both
honored mandate-permitted absence). If the director judges the de-escalation wire too live or the
macro premise too wounded, **no trade is permitted** — but the setup here is the fund's best bucket
with the cascade printed and the retest refused on the close; refusing it out of timidity is the
"fund that takes no risk and calls it safety" the mandate rejects. I price the yes; it survives me at
(a) 1.000 with the sweep-proof 812 envelope, the close-falsifier backstop, and the gap tail managed
by size.

---

## 6. Calendar inside the ticket life — sizing consequence, named

Research stage 2 (verified fresh against federalreserve.gov / Census / TreasuryDirect / BLS,
cross-checked FinancialJuice; both IDEA research_logs):
- **Mon 28 Dec 13:30Z** US Advance Goods Trade Balance + wholesale/retail inventories; **15:30Z**
  Dallas Fed Mfg — SECONDARY, in-life (~3–5h after a placement now). **16:30Z** 2yr/26wk auction
  results; **18:00Z** 5yr/13wk results + Fed H.8/H.4.1; **21:15Z** H.10 — SECONDARY/MINOR.
- **Tue 29 Dec 18:00Z 7-Year Note ($44B) auction result — IN-LIFE** (to 29 Dec ~21:45Z at a ~36h
  horizon); last cycle's shorter horizon excluded it. Tue 13:55Z Redbook / 14:00Z CaseShiller/FHFA /
  16:30Z 6wk bill — MINOR.
- **Wed 30 Dec 19:00Z FOMC minutes (Dec 8–9 meeting)** — the FIRST MAJOR catalyst; **OUTSIDE the ~36h
  window** (28 Dec ~10:30Z → 29 Dec ~22:30Z) but **INSIDE the extended "possibly to 30 Dec" life.**
- **NO CPI/PCE/NFP/FOMC decision in-life.** BLS zero releases Dec 28–29. Dec 28 is a NORMAL Fed
  operating day (not a holiday). **Holiday-week thin liquidity is itself a FACT** (desks off to Jan 1;
  thin books amplify the Iran/Hormuz/Cuba wires).

**Sizing consequence, named:**
1. **No hard-veto print inside the ~24–36h life** — the in-life events are SECONDARY/MINOR (data +
   auctions + Fed statisticals). The ticket lives or dies on **unscheduled wires + geometry**, not a
   scheduled print. There is no scheduled rescue either. This argues for keeping the **horizon ≤36h
   so the position resolves before the first MAJOR catalyst (FOMC minutes Wed 19:00Z)** — the
   winning retest shorts paid in 1h40m–30h (ZEC) / ~28h (SOL), consistent with a ≤36h life. Do not
   let the ticket drift into the FOMC-minutes event by default; if it extends to 30 Dec, that is a
   NEW decision carrying the first major catalyst, priced then.
2. **Holiday-week thin books fatten the gap tail** (§3) — a wire moves price further on thin liquidity.
   This is a concrete reason to **respect size (1.000 not 1.500)** and to keep the **close-based
   falsifier as the early exit** ahead of the hard stop. The Tue 18:00Z 7yr auction is an in-life
   secondary supply event — noise risk, not a veto, but it sits inside the life and the thin book
   amplifies it.
3. **The live de-escalation cluster (Iran talks progressing + Hormuz conditional reopening + Cuba
   "ready to talk") is the unscheduled squeeze trigger** against both shorts, and it is LIVE this
   morning. It is not on a calendar — it cannot be scheduled around, only sized and stopped for. The
   sweep-proof SL + the close-falsifier + the 1.000 size are how I price it; a de-escalation headline
   is the named risk that gaps through the +3.2% ZEC SL (the +10%/+20% tail, §3).

---

## The yes that survives me — handover to the director

**Book FLAT, equity 784.61, free margin 784.58 (corrected from the brief's 703.58 — the resting ZEC
entry's 81 IM freed on the 09:35Z cancel), multi-asset cross, liquidation nowhere near binding.**

- **PLACE ZECUSDT SHORT 1.000 @ 786.80, SL 812.00, TP 742.94, 5x cross** — notional 786.80, margin
  157.36, stop risk 26.17 USDT (3.34% of equity), net R:R 1.66, reward 43.56 (5.55%), funding
  tailwind. The fund's best bucket, the record's reconciled winning shape (near-market fill +
  sweep-proof SL above the post-break reclaim/POC), macro aligned, cascade printed. All legs inside
  ±5% at the fresh mark. Falsifier: completed 1h close >798.40 that holds (early exit); SL 812 the
  backstop. Gap tail managed by size (+20% gap leaves ~80% equity, tradeable tomorrow).
- **SOL: do-not-add as an equal ticket.** If the director honors the two-trade ask, **option (b)
  ZEC 0.800 + SOL 5.00 @ 59.20 / SL 61.45 / TP 56.46, sized ONCE** (combined worst case 32.45 =
  4.14%, pair R:R 1.49) — SOL a small satellite, miss priced openly, ±3% exit-leg spawn verified
  before reliance. **(c) equal both REJECT** (overweights the weaker leg). **My recommendation is (a):
  one strong ticket beats two expressions of one bet — the numbers say ZEC is stronger on every
  axis.**
- **Execution standard (§4):** place via `place_strategy_order` with the documented −1102-correct
  schema (sentinel "0" drivers, closePosition BOOLEAN, priceProtect STRING, mutual-cancel wiring,
  MARK_PRICE + priceProtect); read failureCode; **verify BOTH legs spawned (NEW, real orderIds) in
  the SAME read after the fill** (the API spawn-on-fill is UNTESTED — this is its first live test);
  mirror the receipt same-run; if a leg fails to spawn, immediate manual protective leg, else close.
- **Calendar (§6):** keep the horizon ≤36h to resolve before FOMC minutes (Wed 30 Dec 19:00Z, the
  first major catalyst, outside ~36h / inside extended); holiday thin books fatten the gap tail —
  respect size and the close-falsifier.

Every verdict cites the exposure it rests on; every number is sourced to S1–S9 / P1–P7 above and
timestamped, or to the named companion document. No chart was read for the strategist, no venue state
changed, no IDEA trade file edited, no forecast row written. Raw payloads + compute:
`artifacts/stage4_risk_scratch/run_2026-12-28T0913Z/`. The director signs.
