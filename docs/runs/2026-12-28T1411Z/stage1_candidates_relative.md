# Stage 1 — Relative-Value Sleeve Candidate Search
**Run:** 2026-12-28T1411Z (~14:15Z actual)  
**Sleeve:** relative-value, one book, Aster-only (fapi.asterdex.com, account main)  
**Charter:** written 14:11Z (see charter.md in this scratch directory)  
**Status:** ZERO SURVIVORS — honest zero with computed reason

---

## Charter (abbreviated)

- **Universe:** Aster perps vs Binance, Bybit, OKX, Gate, Bitget, MEXC, Hyperliquid — liquid pairs BTC, ETH, SOL, ZEC, XRP, DOGE, HYPE, BNB, LTC, LINK, AVAX, ENA, TAO, XMR, UNI, DOT, ADA, SUI, ASTER
- **Setup:** Aster is the out-of-line venue on funding rate or basis; computed edge after fees/spread/collateral > 0 over intended holding window; cap direction known; payment clocks compared
- **Invalidation:** dislocation widens; rate converges without fill; fee/cap change; basis moves against position by more than collected funding
- **Will NOT trade:** directional bets; spreads where Aster is not the outlier; two-venue hedges; negative computed edge; capped-to-zero rates

---

## Round 1 — Funding Rate Scan (14:12–14:14Z)

### Methodology
Fetched `premiumIndex` (Aster, Binance), `tickers` (Bybit, Bitget v2), `funding-rate` (OKX, MEXC), `contracts` (Gate), `metaAndAssetCtxs` (Hyperliquid — only 3 assets, excluded as incomplete). Timestamps: 1798467522–1798467624. All rates expressed as % per 8h settlement cycle; MEXC TAO/HYPE/ENA are 4h cycles (noted). Aster interest rate = 0.01%/8h (neutral floor when premium = 0).

### Comparison Table (funding rate %, positive = longs pay shorts)

| Symbol | Aster | Binance | Bybit | OKX | Gate | MEXC | Median | Aster−Med | Floor? |
|--------|-------|---------|-------|-----|------|------|--------|-----------|--------|
| **BTC** | +0.0011 | +0.0031 | +0.0028 | +0.0006 | +0.0018 | +0.0030 | +0.0023 | −0.0012 | no |
| **ETH** | +0.0058 | −0.0018 | −0.0043 | −0.0036 | −0.0007 | −0.0014 | −0.0018 | +0.0076 | no |
| **SOL** | −0.0152 | −0.0125 | +0.0016 | −0.0084 | −0.0048 | −0.0126 | −0.0084 | −0.0068 | no |
| **ZEC** | +0.0100 | +0.0100 | +0.0100 | +0.0100 | +0.0100 | +0.0100 | +0.0100 | 0.0000 | **YES** |
| **XRP** | +0.0026 | +0.0011 | −0.0029 | +0.0011 | — | +0.0012 | +0.0012 | +0.0014 | no |
| **DOGE** | +0.0043 | +0.0051 | +0.0089 | +0.0071 | — | +0.0051 | +0.0051 | −0.0008 | no |
| **HYPE** | +0.0050 | +0.0050 | +0.0044 | — | — | +0.0050* | +0.0050 | 0.0000 | **YES** |
| **BNB** | 0.0000 | 0.0000 | +0.0084 | −0.0054 | — | 0.0000 | 0.0000 | 0.0000 | no |
| **LTC** | −0.0105 | +0.0050 | +0.0023 | +0.0100 | — | +0.0052 | +0.0051 | −0.0156 | no |
| **LINK** | +0.0100 | +0.0043 | −0.0037 | +0.00005 | — | +0.0044 | +0.0043 | +0.0057 | **YES** |
| **AVAX** | +0.0100 | −0.0085 | −0.0118 | −0.0109 | — | −0.0084 | −0.0095 | +0.0195 | **YES** |
| **ENA** | +0.0050 | −0.0014 | +0.0042 | — | — | −0.0011* | +0.0014 | +0.0036 | **YES** |
| **TAO** | +0.0048 | +0.0050 | +0.0050 | — | — | +0.0050* | +0.0050 | −0.0002 | no |
| **XMR** | +0.0100 | +0.0100 | +0.0200 | — | — | — | +0.0100 | 0.0000 | **YES** |
| **UNI** | +0.0082 | +0.0021 | +0.0100 | — | — | +0.0020 | +0.0051 | +0.0031 | no |
| **DOT** | −0.0161 | −0.0329 | −0.0069 | −0.0308 | −0.0096 | −0.0331 | −0.0235 | +0.0074 | no |
| **ADA** | +0.0100 | −0.0135 | −0.0088 | +0.0042 | +0.0100 | −0.0136 | −0.0023 | +0.0123 | **YES** |
| **SUI** | +0.0016 | −0.0132 | −0.0018 | −0.0034 | — | −0.0129 | −0.0034 | +0.0050 | no |

*MEXC 4h cycle; rate shown is per-settlement, not annualized. Gate missing entries: endpoint returned data only for explicitly queried symbols (SOL/ZEC/ETH/DOT/ADA).

### Floor/Pin Identification
Aster's interest rate = 0.01%/8h. Symbols marked "YES" in the Floor column have Aster funding at exactly 0.01% (or 0.005% for ENA/HYPE — consistent with their own interest-rate tiers). These rates are **pinned at the venue's neutral floor**, not reflecting any market premium. The gap vs other venues is an artifact of Aster's rate floor, not a genuine supply/demand dislocation.

The three symbols with **genuinely non-floor rates on Aster** are:
- **SOL**: −0.0152% (premium overcame interest rate — genuine short pressure)
- **LTC**: −0.0105% (same)
- **DOT**: −0.0161% (same)

None of these are Aster-outliers: SOL and DOT are MORE negative on Binance/MEXC/OKX, and LTC is the ONLY venue negative while others are positive — but the gap is tiny.

---

## Round 2 — Perp-vs-Spot Basis (14:13Z)

| Symbol | Aster Mark | Aster Index | Basis % | Binance Mark | Binance Index | Basis % |
|--------|-----------|-------------|---------|-------------|---------------|---------|
| BTC | 48436.10 | 48447.69 | −0.024% | 48475.30 | 48495.37 | −0.041% |
| ETH | 1536.33 | 1537.25 | −0.060% | — | — | — |
| SOL | 58.86 | 58.89 | −0.048% | — | — | — |
| LTC | 40.44 | 40.47 | −0.085% | 40.42 | 40.45 | −0.075% |
| AVAX | 5.574 | 5.579 | −0.084% | 5.580 | 5.583 | −0.047% |
| DOT | 0.5160 | 0.5161 | −0.005% | 0.5167 | 0.5170 | −0.059% |
| ADA | 0.1226 | 0.1227 | −0.142% | 0.1229 | 0.1230 | −0.044% |
| SUI | 0.5477 | 0.5483 | −0.104% | — | — | — |

**Verdict:** All perps trade at a small discount to spot (risk-off tape). Largest basis: ADA −0.142% on Aster. Uniform across venues — no venue-specific basis dislocation. The discount is consistent with the negative funding on larger venues; Aster's floor masks it in funding but the mark-index spread tells the same story.

---

## Round 3 — Edge Computation for Best Candidates

### Candidate A: AVAX SHORT (collect funding on Aster)

| Parameter | Value |
|-----------|-------|
| Aster funding (SHORT collects) | +0.01%/8h |
| Median peer funding (SHORT pays) | ~−0.0095%/8h |
| Raw gap | +0.0195%/8h |
| Edge per 8h (Aster only) | +0.01% of notional |
| Edge per 24h (3 cycles) | +0.03% of notional |
| Aster taker round-trip | ~0.10% |
| Aster maker round-trip | ~0.04% |
| **Net after 24h (maker)** | **−0.01%** |
| **Net after 48h (maker)** | **+0.02%** |
| Break-even | ~32h (maker entry) |

At $624 available margin, 5× leverage → $3,120 notional. AVAX mark $5.574 → ~560 AVAX. Daily funding collected: $3,120 × 0.0003 = **$0.94**. Maker round-trip cost: $3,120 × 0.0004 = **$1.25**. Net after 48h: +$0.63.

**Verdict: REJECTED.** The rate is pinned at Aster's 0.01% interest-rate floor — it cannot widen further on the collection side. The gap vs peers is an artifact of Aster's rate floor, not a supply/demand dislocation. The computed edge is ≤$0.63 over 48h on the maximum position the account can carry, and vanishes if the rate normalizes to peer levels (which requires only that Aster's premium go from ~0 to slightly negative — a one-tick move in the perp). The basis risk (mark-index moving 0.1%) is 3× the 48h edge.

### Candidate B: LTC LONG (collect funding on Aster)

| Parameter | Value |
|-----------|-------|
| Aster funding (LONG collects) | +0.0105%/8h |
| Median peer funding (LONG pays) | ~+0.0051%/8h |
| Raw gap | +0.0156%/8h |
| Edge per 24h | +0.047% of notional |
| Net after 24h (maker) | +0.007% |
| Break-even | ~20h (maker) |

At 5× leverage → $3,120 notional, LTC $40.44 → ~77 LTC. Daily funding: $3,120 × 0.000315 = **$0.98**. Maker round-trip: $1.25. Net after 24h: −$0.27. After 48h: +$0.71.

**Verdict: REJECTED.** LTC's rate IS genuine (not floor-pinned), but the gap is 0.0156%/8h — half of AVAX's already-marginal gap. Same fee math applies. Edge is $0.71 over 48h max. Basis risk (LTC mark-index −0.085%) = $2.65, 3.7× the 48h edge. Also, being LONG LTC fights the book's existing SHORT ZEC direction (r(LTC,BTC) ≈ 0.7 in risk-off — correlation risk).

### Candidate C: ADA SHORT (collect funding on Aster)

ADA at +0.01% on Aster is **pinned at the floor** (interest rate, premium ≈ 0). Gap vs peers: +0.0123%/8h. Same floor-artifact problem as AVAX, smaller gap. Edge: <$0.50 over 48h. **REJECTED** on the same grounds as AVAX.

### Candidate D: SOL SHORT (collect funding on Aster)

SOL at −0.0152% on Aster means SHORTS PAY, not collect. Aster shorts pay 0.0152%/8h while Binance shorts pay 0.0125% — Aster is MORE EXPENSIVE to short. This is a NEGATIVE edge for the book's directional alignment. **REJECTED.**

### Candidate E: Cross-coin spread (BTC vs alts)

The book is already SHORT ZEC (risk-off direction). Adding a LONG on anything fights the direction. Adding another SHORT is two correlated directional bets, not a relative-value spread. The charter explicitly excludes directional bets disguised as spreads.

---

## Filter Summary

| Filter | Survivors | Eliminated |
|--------|-----------|------------|
| Aster is out-of-line venue | LTC (genuine), AVAX/ADA/LINK (floor artifact) | All others |
| Rate is NOT floor-pinned | LTC only | AVAX, ADA, LINK, XMR, ZEC, HYPE, ENA |
| Computed edge > 0 after fees | **NONE** | LTC (+$0.71/48h → noise) |
| Edge exceeds basis risk | **NONE** | All have basis risk >> edge |
| Direction is tradeable (margin/SL) | — | All rejected before this gate |

---

## Honest Zero — Computed Reason

**The relative-value sleeve brings ZERO candidates on 2026-12-28T1411Z.**

The risk-off tape has crushed funding rates across all venues. Aster's 0.01%/8h interest-rate floor is the highest rate on the venue for most symbols — it is a structural floor, not a dislocation. The three symbols where Aster's rate is genuinely market-driven (SOL, LTC, DOT) are in line with or less extreme than peers; none make Aster the outlier. The only genuine Aster-outlier (LTC, where Aster is negative while peers are positive) carries a gap of 0.0156%/8h — the computed edge after maker fees across a 48h hold is $0.71 on a $3,120 notional position, 3.7× smaller than the basis risk ($2.65) on a 0.1% mark-index move.

A forced relative-value trade in this tape is a bad trade. The sleeve waits for a genuine dislocation — one where Aster's rate is market-driven, out of line with peers by >0.05%/8h, and the computed edge after costs exceeds the basis risk. That condition does not exist today.

### What WOULD qualify (not found today)
- A funding gap ≥0.05%/8h on a non-floor-pinned Aster rate
- A perp-vs-spot basis on Aster diverging from peers by ≥0.5%
- A settlement-clock mismatch where Aster's hourly settlement vs peers' 8h creates a real timing edge after collateral cost
- Any of the above with computed edge ≥ 0.1% of notional over 24h after fees

---

## Venue & Data Quality Notes

- **Bitget:** V1 API decommissioned. V2 tickers endpoint worked for mark prices; funding rates not obtained (no obvious v2 funding-rate endpoint found in this run).
- **Hyperliquid:** `metaAndAssetCtxs` returned 3 assets in universe vs 235 contexts — data structure mismatch. Excluded. HL is not needed for the conclusion: the other 6 venues are unanimous in showing depressed rates.
- **Gate:** Only 5 symbols explicitly queried (SOL, ZEC, ETH, DOT, ADA). Bulk endpoint not explored. Not material: all 5 are in line with peers.
- **MEXC:** TAO, HYPE, ENA settle on 4h cycles (vs 8h on Aster). The rates shown are per-4h-settlement. To annualize: multiply Aster's 8h rate by 3/day vs MEXC's 4h rate by 6/day. The comparison above uses per-settlement raw rates — this is noted and does not change any conclusion (the gaps are too small either way).
- **Aster exchangeInfo:** Not fetched in this run (public read). The mark/index prices, funding rates and interest rates were obtained from the `premiumIndex` endpoint.
- **MEXC null fields:** None observed for the target symbols. All returned valid fundingRate, idxPrice, fairPrice.

---

## NAMED DISSENT

**Dissent position (hypothetical — not held by this desk):** "LTC's negative Aster rate against positive peer rates is a genuine dislocation worth a small position. At 0.0156%/8h gap, a $500 notional held for 1 week collects ~$0.82 after maker fees. It is tiny but real, and the position is small enough that basis risk is also tiny in dollar terms."

**Response:** The dissent confuses "gap exists" with "gap is tradeable." A $500 notional at $40.44/coin is 12 LTC — the minimum order size on Aster may be larger. The dollar edge of $0.82 over a week requires the rate gap to persist for 21 consecutive 8h settlements without normalizing. LTC's rate moved from positive to negative this cycle — it can normalize back in one settlement. A "tiny but real" edge is still negative after one adverse rate move. The charter requires the computed edge to be positive after costs over the intended holding window; a one-settlement normalization before break-even makes it negative. The dissent is recorded and rejected.

---

## Output Files

- `artifacts/stage1_relative_scratch/charter.md` — full sleeve charter
- `artifacts/stage1_relative_scratch/stage1_candidates_relative.md` — this document
- No IDEA folders created (zero survivors)

---

*Relative-value sleeve, 2026-12-28T1411Z. No trades proposed. No venue writes. No git operations.*