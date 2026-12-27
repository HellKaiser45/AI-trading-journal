# Risk review — run 2026-12-27T2220Z (risk manager · stage 4)

**Desk:** risk manager (the seat that signs the loss). **Written:** 2026-12-27T23:30Z (shell clock).
**Venue:** Aster futures `https://fapi.asterdex.com`, account `main` (only configured account, EIP-712, alias `AuoCfWoCmYAuSg`).
**Scope:** whole-book keep/cut, TAO place decision, ZEC new-ticket sizing, SOL alternate, placement standard.
**Non-goals honoured:** no chart reading, no venue state change (every call below is GET/read-only), no folder renames, no live-folder or `trade.toml` edits. This file is the desk's only journal write; raw payloads and scripts live outside the journal in `artifacts/stage4_risk_scratch/`.

**Companion reads (this run):** `venue_audit.md` (execution desk, 22:19:58–22:22:39Z), `book_review.md` (stage 0, 22:28Z), `market_read.md` (market desk, 22:55Z), `scorecard.md` (~22:45Z), `learning_pass.md` (23:14Z), `research_book.md` (23:00Z), both `IDEA_2026-12-27T2239Z_{ZECUSDT,SOLUSDT}` logs/trees, `agent/trading-manual/SKILL.md` stage 4 + `record-format.md`, skills `fund-mandate` + `thesis-contract`.

## Fetch log (every number below traces to one of these)

| # | Call | Type | Fetch (UTC) | Used for |
|---|---|---|---|---|
| S1 | `get_account_info(main)` | signed GET /fapi/v3/account (w5) | **23:24:10.023→.319Z** | equity, margin, positions, uPnL |
| S2 | `get_multi_assets_mode(main)` | signed GET /fapi/v3/multiAssetsMargin (w30) | **23:24:10.329→.570Z** | D6 resolution: `multiAssetsMargin: true` |
| S3 | `get_leverage_bracket(main, ZECUSDT)` | signed GET /fapi/v3/leverageBrackets (w1) | 23:24:10.570→.815Z | ZEC maint ratio / liq |
| S4 | `get_leverage_bracket(main, TAOUSDT)` | signed (w1) | 23:24:10.815→11.050Z | TAO maint ratio / liq |
| S5 | `get_commission_rate(main, ZECUSDT)` | signed GET /fapi/v3/commissionRate (w20, **once**) | 23:24:11.050→.297Z | maker **0**, taker **0.000400** |
| P1 | /fapi/v3/time | public | 23:26:21.517Z | clock |
| P2 | /fapi/v3/premiumIndex (all, one call w1) | public | **23:26:21.784Z** (data time 23:26Z) | freshest marks/funding |
| P3 | /fapi/v3/exchangeInfo | public | 23:26:22.252Z | filters (returns all 654 symbols; symbol param ignored — filtered locally) |
| P4 | klines TAO 1h×200, 1m×120; ZEC 1h×200, 1m×60; BTC/HYPE/AVAX/SOL 1h×40 | public | 23:26:22.857→24.503Z | ATR14, TAO floor, level verification |

Signed calls **WORK** this run (S1–S5 all authenticated; no signature error). The prior cycle's "SIGNED CALLS UNAVAILABLE" does not reproduce. Tooling nuance carried from the audit: the `get_balance` MCP wrapper raises a schema error with the payload intact — this desk used `get_account_info` (clean dict, w5) instead. **State changes this run: NONE.**

Marks moved risk-off between the audit (22:20Z) and this read (23:26Z): BTC 49861.9→49039.7, HYPE 70.188→68.947, AVAX 5.7786→5.668, TAO 184.02→179.99, ZEC 802.71→796.76, SOL 60.01→59.30. **The tape is not the tape the tickets were written into; every distance below is re-priced on the fresh marks.**

---

## 1. Equity and margin — D6 resolved

`multiAssetsMargin = true` (S2, 23:24:10Z). The account is in **Multi-Assets (joint-margin) Mode**: USDC/USDF/USD1 collateralise the USDT-settled positions together. That is why the USDT wallet is negative while free margin is positive — it is an accounting artifact, not a funding hole.

Venue truth (S1, 23:24:10Z), USDT terms:

| Field | Value |
|---|---|
| USDT walletBalance | **−45.34257584** |
| USDC walletBalance | 700.00000000 |
| USDF walletBalance | 84.31414004 |
| USD1 walletBalance | 38.94721250 |
| totalInitialMargin | 218.45506000 |
| totalMaintMargin | 4.61020200 |
| totalUnrealizedProfit | +6.36030000 |
| availableBalance | **565.61992855** |
| totalMarginBalance (USDT-only) | −38.98227584 |

**Book equity (the number that matters) = availableBalance + totalInitialMargin = 784.07499 USDT** (E). This is the joint-margin balance across all collateral assets plus uPnL. Cross-check: raw collateral sum (−45.3426 + 700 + 84.3141 + 38.9472) = 777.91878; + uPnL 6.3603 = 784.27908; the 0.20409 gap to E is the venue's USDF/USD1→USDT conversion haircut (~0.17% on 123.26). The USDT-only `totalMarginBalance −38.98` is **not** book equity — it excludes the other collateral assets.

- **Buffer to maintenance = E − totalMaintMargin = 779.46479 USDT = 99.41% of equity.** Liquidation is not the binding constraint on any live ticket; the resting stops are.
- Existing initial margin 218.45506 = BTC 98.2356 + HYPE 100.31146 + AVAX 19.908 (S1). Free margin 565.62.
- The negative USDT leg is realized losses/fees/funding (AVAX half-close −1.931 booked 26 Dec, prior losses) that joint-margin mode does not auto-convert away unless a threshold is hit. **No transfer or mode change is needed or made.**

---

## 2. Live tickets — keep/cut with the numbers

Marks: account 23:24:10Z (S1) for uPnL/margin; premiumIndex 23:26:21Z (P2) for the freshest distance. ATR14(1h) = simple mean of the last 14 true ranges on **completed** bars (P4, 23:26Z fetch); method named, forming 23:00Z bar excluded.

### BTCUSDT SHORT 0.010 @49900 — TP 48300 / SL 50720 — **KEEP**
- Mark 49039.7 (P2); uPnL **+7.822** (S1) / +8.603 at P2 mark. 5x cross, IM 98.2356, MM 0.6208874.
- To TP 48300: **1.508% = 1.837 ATR** (ATR 402.74). To SL 50720: **3.426% = 4.172 ATR**.
- **Remaining R:R from mark 0.440** (reward 739.7 / risk 1680.3). Low because the move has already run ~1.5% toward target; from entry it was 1.95.
- Premise: the third 49900 reclaim **failed on the close** — 22:00Z finalized C 49547.7 < 49900 (P4; the 22:16Z wick 49906.2 did not hold). 23:00Z forming C 49089, low 49020.6, pressing down. Falsifier (1h close > 50666.6) is 3.3% away and not printed.
- **Cross-liq computed ≈ 126,888 (+158.7% from mark)** holding other marks constant (mmr 0.001264 from MM/notional). Venue's 127989.74 is stale (positionRisk updateTime = fill time 25 Dec 21:38Z). Either way >150% away.
- **Verdict KEEP.** A winning short whose falsifier just failed, in a risk-off tape, is not a cut. The 0.44 remaining R:R is the cost of having been right early; the director *may* trail the stop to lock profit (e.g. toward the 50183.7 reclaim high), but that is management, not a cut. Stop 50720 resting (audit §4.1, orderId 35589290073).

### HYPEUSDT LONG 7.27 @68.7 — TP 70.9 / SL 68.3 (trailed) — **KEEP (weakest keep)**
- Mark 68.947 (P2); uPnL **+2.1083** (S1) / +1.797 at P2 mark. 5x cross, IM 100.31146, MM 1.0031146.
- To TP 70.9: **2.832% = 3.323 ATR** (ATR 0.5877). To SL 68.3: **0.939% = 1.101 ATR**.
- **Remaining R:R from mark 3.017** (reward 1.953 / risk 0.647).
- **The position round-tripped:** uPnL +10.818 (22:20Z) → +2.108 (23:24Z), ~8.7 USDT of open profit given back as HYPE fell 70.19→68.99. TP went from 0.35% away to 2.83% away. 23:00Z forming low 68.85; the higher-low ladder is under pressure. Falsifier (1h close < 67.18) never printed; discretionary 68.50-close line not triggered.
- **Cross-liq: no positive price** (computed −38.48). With the 779.46 USDT cross buffer, even HYPE→0 costs only 501.56 and leaves equity ~282.5 > maintenance. **Venue `liquidationPrice 0` is correct** — this position cannot be liquidated at any positive price holding the rest of the book constant; the binding exit is the stop.
- **Verdict KEEP**, stop 68.3 resting (audit §4.2, orderId 2946406531). Flag: 1.10 ATR to stop is the tightest live cushion; the 29 Dec unlock overhang is disputed across sources (research_book) and sits after the likely TP resolution. A 68.50 close (discretionary) or 68.3 stop exits. Do not add.

### AVAXUSDT LONG 35 @5.79 — TP 6.06 / SL 5.63 — **KEEP**
- Mark 5.668 (P2); uPnL **−3.57** (S1) / −4.27 at P2 mark. 10x cross, IM 19.908, MM 2.9862.
- To TP 6.06: **6.916% = 9.053 ATR** (ATR 0.0433). To SL 5.63: **0.670% = 0.878 ATR**.
- **Remaining R:R from mark 10.32** (reward 0.392 / risk 0.038) — high only because price is pinned near the stop; TP is 9 ATR away.
- Behind schedule (horizon 28 Dec 08:00Z), not refuted: invalidation (1h close < 5.648) never printed; mark 5.668 is 0.35% above that line; 23:00Z forming low 5.684. Higher-low ladder intact. Already halved 69→35 (−1.931 realized, booked).
- **Cross-liq: no positive price** (computed −16.94); even AVAX→0 costs 199.08, equity ~585 > maintenance. **Venue `0` correct.**
- **Verdict KEEP**, legs resting MARK_PRICE + priceProtect (audit §4.3, TP 1692305023 / SL 1692305053). Flag: 0.88 ATR to stop, the closest live position to its exit; a 5.648 close exits at market ahead of the 5.63 stop. Do not add.

**Liquidation note (the brief's "0" question):** HYPE and AVAX return `liquidationPrice 0` because in cross/joint-margin mode their computed liquidation price is **negative** — the whole-account buffer (779.46 USDT) exceeds the notional of either leg, so no positive price liquidates them in isolation. BTC's positive figure (~126,888 computed / 127,989.74 venue-stale) is the price that would exhaust the account buffer against a 0.010 short. **None of the three is anywhere near liquidation; the stops, not liq, are the risk.**

---

## 3. TAO place decision — the tape changed the question

**Fresh tape (P2/P4, 23:26Z): TAO mark 179.99.** The 22:00Z bar finalized C 181.69 (drift started on schedule); the 23:00Z forming bar O 182.06 / H 182.70 / **L 179.99** / C 179.99. The 1m tape shows **10 bars ≤ 181.2 since 23:11Z** (last 179.99 at 23:25Z) — **the 181.2 paper bid has been traded through.** Price is now **1.21 below the bid** and **0.49 (0.27%) above the 179.5 falsifier**, with the 23:00Z bar closing 23:59:59Z (~34 min from this read). Fresh **ATR14(1h) = 2.4771 (1.376%)**, up from 2.28 at 10:00Z.

**Floor verified (P4): 177.18 = 26 Dec 17:00Z 1h low** (C 177.80); the afternoon shelf cluster is 177.18/177.19/177.22/177.24 (26 Dec 14:00–18:00Z). Confirmed to the tick.

### The three options, priced (entry 181.2, TP 190.0)

| Option | SL | R:R from 181.2 | SL vs 177.18 floor | Cushion below 179.5 falsifier | Verdict |
|---|---|---|---|---|---|
| (a) as written | 178.40 | **3.143** | +1.22 above | 1.10 pts = **0.444 ATR** | the twice-rejected sub-ATR cushion (scorecard §6); a wick to 178.4 stops without falsifying |
| (b1) falsifier-anchored | 177.02 (=179.5−2.4771) | 2.107 | **−0.16 below** (0.065 ATR) | 2.48 = 1.0 ATR | **sweep trap** — sits at the floor; a wick through 177.18 tags it. (Brief's 177.22 used ATR 2.28 and sits +0.04 *above* the floor — same trap.) |
| (b2) shelf-anchored | **174.70** (=177.18−2.4771) | **1.354** | −2.48 below = **1.0 ATR** | 4.80 = 1.94 ATR | the honest widened level (brief's 174.9 used ATR 2.28 → R:R 1.40) |
| (c) skip now | — | — | — | — | **recommended for this moment** |

### Recommendation: **(c) DO NOT PLACE NOW — re-evaluate at the 23:00Z close.**

Reason, with the number: the entry geometry is already invalidated by the tape (mark 179.99 is **below** the 181.2 bid), and the read is **0.49 pts / 0.27% from its falsifier** with the deciding bar closing in ~34 min, into an hourly range of 1.38% (ATR). Placing a long here is not taking a good setup — it is buying the falsifier test itself, with a stop (178.4 as written) in the sweep zone the record rejected twice. This is a reasoned no, not timidity: the mandate permits absence, and the scorecard's named defect is overriding do-nothing because "the run must leave a ticket."

**Conditional path (the only acceptable placement geometry):**
- If the 23:00Z bar **closes ≥ 179.5** and price stabilizes: the read survives. If placing, use **(b2) SL 174.70** as a **NEW recorded decision** (R:R 1.354 from 181.2; from an actual ~180 fill, risk 5.30 / reward 10.0 → R:R ~1.89). **Not** 178.4 (0.44 ATR defect), **not** 177.02/177.22 (floor sweep trap). Bracket resting + verified in the same read (§6).
- If the 23:00Z bar **closes < 179.5**: the forecast is refuted — **expire the ticket and name the 23:00Z close as the refuting print** (record-format: expiry names the level/print). The 175.5/178.2/179.7 streak already taught that passive TAO bids miss expanding legs; this one would have filled into a falsification.

I do not recommend (a). The record's answer is "widen (recorded) or skip," not "place as written and hope" — and the fresh tape makes skip-now the higher-EV seat.

---

## 4. NEW TICKET — ZECUSDT SHORT (record-supported shape)

**Commission (S5, once, 23:24:11Z): maker 0, taker 0.000400 (0.04%).** Leverage bracket (S3): bracket 1 ≤1M notional, max 50x, maintMarginRatio 0.015, cum 0. Account ZEC leverage setting 5x (S1). Filters (P3): tickSize **0.0100**, stepSize **0.001**, minQty 0.001, maxQty 6000, MIN_NOTIONAL 5, PERCENT_PRICE **0.95/1.05 (±5%)**, maxPrice 10000, triggerProtect 0.0500 — **matches stage-1's read** (the desk's first parse grabbed symbols[0]=ASTER because the endpoint ignores the symbol param; corrected).

### The ticket

| Field | Value | Basis |
|---|---|---|
| Side / type | **SHORT LIMIT** (maker) | record shape (a): offer at the failed-bounce shelf |
| **Entry** | **810.00** | lower end of the directed 810–812 zone; under the 22:16/22:20Z failed bounce high 811.68 and the 808–814 ask walls |
| **TP** | **743.80** | interior, at the 6 Dec same-shelf winner's demand zone (742.94 demand +0.86; measured move 738.06 +5.74; 736.40 swing +7.40) — never at the extreme |
| **SL** | **848.00** | above 836.22 double top by **11.78 = 1.006 ATR** (ATR 11.7071); above 844.40 ceiling by 3.60; sweep-proof |
| **Qty** | **0.500 ZEC** | step 0.001 ✓; notional 405 ≥ minNotional 5 ✓ |
| **Notional** | **405.00 USDT** | 0.500 × 810.00 |
| **Leverage / margin** | **5x cross** | IM ≈ **81.00 USDT**; free margin after ≈ 484.62 |
| place_at | director's placement moment | bracket via place_bracket_order, MARK_PRICE + priceProtect |

### R:R (per ZEC; entry 810.00)
- Risk 38.00 (**4.691%**), reward 66.20 (**8.173%**). **Gross R:R 1.742.**
- Fees: maker entry **0**; bracket TP/SL are TAKE_PROFIT_MARKET/STOP_MARKET → **taker 0.0004**. Net reward 66.20 − 0.29752 = 65.90248; net risk 38.00 + 0.3392 = 38.3392. **Net R:R 1.719.**
- (Entry 811 → gross 1.816 / net 1.792; entry 812 → gross 1.894 / net 1.869. Higher entry = better R:R but deeper offer.)
- Funding tailwind: ZEC +0.0100%/8h pinned (P2), **longs pay shorts** → short receives ~0.03% notional over ~24h ≈ +0.12 USDT on 405. Small, positive.
- Context vs the record winner: 6 Dec SHORT 816.5→743.8 had gross R:R **1.13** (SL 881, +7.9%) and won +8.90% by absorbing a +5.2% spike. Tonight's 1.74 with a sweep-proof 848 envelope is a *better* ratio than the precedent that paid.

### Fill risk — named honestly (the tape moved)
Entry 810.00 is **+1.662% above the fresh mark 796.76** (P2). Measured against the finalized 22:00Z close 804.78 it is +0.65% (the ≤1% / 95%-fill band the brief anchors to), **but ZEC fell ~1% in the last hour**, so against live spot it is now in the **>1.5% deep-offer band (4/10 filled; ZEC's own deep offers 0/2 — learning_pass §2)**. It requires a +1.66% bounce into the 808–814 ask walls ($1.4M) that capped the 22:16Z bounce. **If ZEC breaks 787.14 without bouncing to 810, the offer misses while the move runs** (the 14 Dec / 28 Oct pattern). The record-consistent alternative is a ≤1%-from-spot offer (~800–805, ~95% fill) inside the coil with the same 848 envelope but lower R:R (~1.3) — or a breakdown STOP_MARKET < 787.14 (shape b, R:R ~0.71 to 743.8, late-trigger decay). **I recommend the directed 810.00 offer (shape a) and price the miss risk; the director may prefer the near-side offer if participation is weighted over price.**

### Correlation — ONE macro exposure, sized once
ZEC short + live BTC short are the **same risk-off bet**: r(ZEC,BTC) **0.935** today, beta **1.56** (market_read §3b); 23 Dec BTC+BNB shorts died in one 24 Dec 05:00Z bar, **−3.88% combined** (learning_pass §3, verified). The shared falsifier is the BTC 49900 reclaim that holds / close > 50666.6.

**Simultaneous BTC+ZEC stop-out (one reclaim bar), from fresh marks:**
- BTC short 0.010 to SL 50720 from 49039.7: **16.803 USDT**.
- ZEC short 0.500 to SL 848 (incl taker): **19.170 USDT**.
- **COMBINED gross = 35.973 USDT = 4.59% of equity (784.07).** In the neighborhood of the 23 Dec −3.88% lesson — a loss the fund can carry and learn from, not one that ends it.
- Beta-adjusted macro delta = BTC notional 490.4 + ZEC 405×1.56 = **1122.2 BTC-equiv ≈ 1.43× equity.** A 1% BTC move ≈ 11.2 USDT on the pair.

**What the alt longs do in the same reclaim bar:** a BTC rally to 50720 (+3.43%) is broad risk-on — HYPE likely runs to TP 70.9 (**+14.20 USDT, capped at TP**), AVAX rallies ~beta-1.0 partway (**~+6.80 USDT unrealized**, TP 6.06 not reached), TAO (if placed) gains too. **Net book drawdown ≈ 14.98 USDT = 1.91%** after the alt offset. The offset is real but **not guaranteed** (it assumes the reclaim is broad risk-on) and HYPE's gain is capped at its TP. The honest worst case for the macro pair alone is **−35.97 USDT (4.59%)**; with the alt offset the book hit is ~−15 USDT (~1.9%).

**Sizing verdict:** 0.500 ZEC (405 notional, ~81 margin). The fund's habitual clip is ~500 USDT; I size ZEC just under a full clip **because the BTC short already carries ~490 of the same bet and is wounded** (two failed reclaims, third just failed). The mandate allows concentration — I refuse nothing out of timidity; the setup is the fund's best ZEC bucket (4W/2L, uniform sign), record shape, sweep-proof SL, interior TP, R:R 1.7 net, funding tailwind, macro aligned. **If the director judges the macro premise stronger, scaling to 1.000 ZEC (810 notional, ~162 margin) puts the pair at ~7.0% gross stop risk (~2.0× equity beta-adjusted) — named, not hidden.** My risk seat prices 0.500 as the defensible unit on one shared falsifier.

---

## 5. SOL alternate — confirm DELETE

**Confirm delete.** Fresh mark 59.30 (P2) has now slipped below the 59.38 floor, but the record-consistent SOL short is a *breakdown* shape, and the geometry remains the alternate: lower highs 62.64→61.83→61.34→61.32, floor 59.38 broke-and-reclaimed once (27 Dec 02:00Z wick, no completed close below in 72 bars), 7d VWAP 59.50–59.63 sits just above the floor, bid wall 59.34 ($396k) defends it. Honest R:R ~1.2 (break 59.30 → 57.91, SL above 60.45), ATR 0.525 (0.88%) — a smaller, slower move where fees eat more. SOL is the most BTC-synced name (r 0.892); adding it to BTC+ZEC is the same bet a third time, not diversification. SOL short record n=4 (1W/1L/2 EXPIRED) is thinner than ZEC n=10. **No edge over the ZEC ticket; delete the IDEA folder per the manual (nothing left in IDEA).** (Deletion is the director's/strategy desk's write, not this desk's — non-goal no renames.)

---

## 6. Venue mechanics — the placement + verification standard for tonight

The record's named failures are all execution-layer (scorecard §8): **BTC naked 15m33s**, **HYPE naked 5h09m53s**, **TAO 1600Z TP silently dropped** (4h with a stop and no target), **SOL orphan stop**, **cycle-002 TAO not placed at all**, stale trade.toml. The bar the fund already met: **AVAX bracket auto-spawned 81 ms after fill** (26 Dec 03:56:00.231Z, MARK_PRICE + priceProtect).

**Prescribed standard (ZEC, and TAO if it survives the close):**
1. **Place with `place_bracket_order`** — entry LIMIT + TP/SL that **auto-spawn on fill** (OTOCO, one-cancels-the-other), `working_type="MARK_PRICE"`, `price_protect=true`, `time_in_force="GTC"` (or GTX for maker-only), a `client_strategy_id` for tracking. This is the AVAX 81ms mechanism; it removes the manual-leg naked window. Exit legs are TAKE_PROFIT_MARKET / STOP_MARKET with `closePosition=true` (close the whole position; no qty on exits).
2. **Verify in the SAME read:** `get_strategy_open_order(strategy_type="OTOCO", strategy_id=…)` to confirm the entry rests; **after the entry fills**, `get_open_orders(symbol)` to confirm BOTH TP and SL spawned and rest. Do not poll before fill — the legs do not exist until then (place w50, query w5). An HTTP 200 is not success: read `failureCode`.
3. **Mirror the venue state into `trade.toml` in the same run** (the ZEC/SOL stale-toml defect). Record the placement moment, the strategy id, and the spawned leg ids.
4. **MARK_PRICE + priceProtect** survives wick-through-last-price stops; triggerProtect bands (P3): ZEC/TAO/AVAX 0.0500, BTC/HYPE 0.0200, SOL 0.0300.
5. The existing BTC/HYPE/AVAX legs already rest (audit §4, confirmed 22:20Z) — **no re-placement**; a fresh `get_open_orders` per symbol confirms they still rest before any new risk is added.

**Filters verified placeable (P3, 23:26Z):**
- **ZECUSDT:** tick 0.0100 → 810.00 / 848.00 / 743.80 on tick ✓; step 0.001 → 0.500 ✓; notional 405 ≥ 5 ✓; maxPrice 10000 ✓. PERCENT_PRICE ±5% vs mark 796.76 → entry 810 (+1.66%) inside ✓. The conditional SL 848 (+6.43% vs mark) / TP 743.8 (−6.65%) sit outside ±5% **at current mark**, but conditional exit legs are validated at spawn/trigger, not as LIMIT prices — the **6 Dec ZEC precedent (SL +7.9%, TP −8.9%) placed and filled**, proving exit legs beyond ±5% are accepted. Confirm via the bracket's `failureCode` at placement.
- **TAOUSDT:** tick 0.010 → 181.2 / 190.0 / 174.70 on tick ✓; step 0.0010; minNotional 5; ±5%; maxPrice 100000; triggerProtect 0.0500. At a ~181.2 fill mark, TP 190 (+4.86%) and SL 174.70 (−3.59%) are inside ±5% ✓.
- Tooling nuance: `exchangeInfo` ignores the `symbol` param (returns all 654 symbols) — filter locally; do not read symbols[0].

---

## 7. Whole-book call (the book as it is, not as hoped)

| Ticket | Side/size | Mark (23:26Z) | uPnL (23:24Z) | To TP | To SL | Rem. R:R | Verdict |
|---|---|---|---|---|---|---|---|
| BTCUSDT | SHORT 0.010 @49900 | 49039.7 | +7.822 | 1.51% / 1.84 ATR | 3.43% / 4.17 ATR | 0.44 | **KEEP** (premise working; optional trail) |
| HYPEUSDT | LONG 7.27 @68.7 | 68.947 | +2.108 | 2.83% / 3.32 ATR | 0.94% / 1.10 ATR | 3.02 | **KEEP** (weakest; 1.10 ATR to stop; round-tripped MFE) |
| AVAXUSDT | LONG 35 @5.79 | 5.668 | −3.57 | 6.92% / 9.05 ATR | 0.67% / 0.88 ATR | 10.3 | **KEEP** (behind schedule; 0.88 ATR to stop; 5.648 line live) |
| TAOUSDT | LONG LIMIT 181.2 (paper) | 179.99 | flat | — | — | — | **DO NOT PLACE NOW**; re-eval 23:00Z close; if ≥179.5 use SL 174.70 (R:R 1.35), if <179.5 expire |
| ZECUSDT | **SHORT LIMIT 0.500 @810.00** (new) | 796.76 | — | TP 743.80 | SL 848.00 | 1.74 gross / 1.72 net | **PLACE** (best bucket; sweep-proof; +1.66% deep-offer fill risk named) |
| SOLUSDT | alternate | 59.30 | — | — | — | ~1.2 | **DELETE** |

**Book equity 784.07 USDT; free margin 565.62; maintenance buffer 779.46 (99.41%).** Net-long alts (HYPE+AVAX, TAO conditional) against BTC short + proposed ZEC short. The two shorts are **one macro bet** (r 0.935, beta 1.56): a synchronized reclaim stop-out costs **35.97 USDT gross (4.59%)**, ~15 USDT (1.91%) net of the alt-long offset. No live position is near liquidation. The binding risks are the tight alt stops (HYPE 1.10 ATR, AVAX 0.88 ATR) and the single shared macro falsifier — not leverage.

**The yes that survives me:** keep the three live brackets, add the ZEC short at 0.500 with the sweep-proof 848 envelope and interior 743.80 target, refuse the TAO placement at the falsifier test (re-evaluate at the close), delete SOL. The fund stays in the game, concentrated where the record is strongest, with the correlated loss named at 4.59% — a loss it can carry.

---

## 8. Corrections / findings this desk adds (named, not smoothed)

1. **D6 resolved:** `multiAssetsMargin=true` (S2). Book equity 784.07 USDT = availableBalance + totalInitialMargin; the −45.34 USDT wallet / −38.98 USDT-only marginBalance are joint-margin artifacts, not a funding hole. No transfer/mode change needed.
2. **HYPE/AVAX `liquidationPrice 0` explained:** computed cross-liq prices are negative (−38.48 / −16.94) — the 779.46 USDT account buffer exceeds either leg's notional; no positive price liquidates them in isolation. BTC cross-liq ≈ 126,888 computed (venue 127,989.74 is stale to fill time).
3. **TAO tape changed the decision:** mark 179.99 is below the 181.2 bid (swept through 23:11–23:25Z) and 0.49 from the 179.5 falsifier; fresh ATR 2.4771 (was 2.28). Honest widened SL is **174.70** (1.0 ATR below the verified 177.18 floor), R:R 1.354 — not the brief's 174.9 (older ATR) and not 177.02/177.22 (floor sweep trap).
4. **ZEC entry fill risk re-priced:** 810 is +0.65% vs the 22:00Z close 804.78 but **+1.66% vs the fresh mark 796.76** (deep-offer band, ZEC 0/2 precedent) because ZEC fell ~1% in the last hour. Named, not hidden.
5. **Filters confirmed, not discrepant:** the desk's first exchangeInfo parse read symbols[0]=ASTER (endpoint ignores the symbol param); the actual ZEC/TAO filters match the record (tick 0.01, step 0.001, ±5%). No venue filter discrepancy.
6. **Commission quoted once:** ZEC maker 0 / taker 0.0004 (S5, w20, not polled).

*Every verdict cites the exposure it rests on; every number is sourced to S1–S5 / P1–P4 above and timestamped. No chart was read, no venue state changed, no folder renamed. Raw payloads: `artifacts/stage4_risk_scratch/{signed_*.json, pub/*.json}`; scripts: `venue_signed_read.py`, `venue_public_read.py`, `analyze.py`, `compute.py`.*
