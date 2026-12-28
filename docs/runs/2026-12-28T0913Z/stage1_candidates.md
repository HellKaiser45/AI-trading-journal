# Stage 1 candidate search — run 2026-12-28T0913Z (strategy desk)

Written 2026-12-28T09:43Z. Companion to `book_review.md` (same run dir, stage 0). Operator ask:
**"check ongoing trades and also find 2 best trades for today"** — the book check is done (stage 0:
all five prior folders terminal overnight, venue FLAT, one ZEC entry flagged for cancel). THIS desk's
job: the TWO best new tickets for today, Mon 28 Dec 2026. Venue Aster futures, account main. No user
chart image. Manual `agent/trading-manual/SKILL.md` + `record-format.md` read before starting, plus
`strategies.md` and `sources.md`. Skills read: fund-mandate, thesis-contract, postmortem-protocol.
The five fresh `recap.md` files (this cycle's evidence) and last cycle's `learning_pass.md` /
`research_book.md` read.

## Search rounds (all fetches logged in stage1_data/fetch_log.txt)

- **R1 — 09:36:06Z.** `GET https://fapi.asterdex.com/fapi/v3/ticker/24hr` (all symbols, one call,
  weight 40): 649 symbols, 616 USDT pairs. Ranked by quote volume + 24h change; range position
  computed. Venue clock anchor: BTC closeTime 1798450547600 = **2026-12-28T09:35:47.600Z** (the spot
  exchangeInfo serverTime is stale and was NOT used). Raw: `stage1_data/ticker24hr_all.json`;
  scan: `scan_tape.py`.
- **R2 — 09:37–09:38Z.** For 16 shortlisted names: 1h (72 bars), 4h (42), 1d (30) klines, plus
  one-call `premiumIndex` (funding, all symbols) and `exchangeInfo` (filters, all symbols). Raw JSON
  per symbol/timeframe in `stage1_data/`; summary `summarize_round2.py`.
- **R3 — record pass.** The five fresh recaps read in full (BTC WIN+3.21%, HYPE LOSS-0.58%, AVAX
  LOSS-2.76%, TAO LOSS-1.55% paper, ZEC EXPIRED bare). ANT's six folders read (4W = catalyst LONGs,
  2L = swept SHORTs). Last cycle's `learning_pass.md` entry-shape buckets and ZEC/SOL geometry cited.
- **R4 — 09:41–09:42Z.** Folders created for the two survivors from `trades/_template`
  (`IDEA_2026-12-28T0941Z_ZECUSDT`, `IDEA_2026-12-28T0941Z_SOLUSDT`); `chart.svg` rendered from the
  fetched 1h klines (`render_chart.py`) and **READ WITH OWN VISION** on rsvg-convert PNG copies
  (`views/ZECUSDT.png`, `views/SOLUSDT.png`, plus MAGMA/ENA/HYPE contender views). Levels cross-checked
  vs fresh `klines?limit=4` + `ticker/24hr` at **09:41:26Z** (`crosscheck.py`). One forming-bar drift
  noted: ZEC 09:00Z close 783.04 at render → 781.99 at cross-check (the bar was still forming); SOL
  58.78 unchanged. No script read the chart; no invented numbers.

## The tape's one big fact — and the regime question the brief posed

**Risk-off PERSISTS, but a relief bounce is underway off the 07:00–08:00Z lows.** Every liquid name
is red on 24h: BTC −2.73% (47659.2 low → 48328), ETH −3.61% (1521.11 low), SOL −2.62% (58.03 low),
XRP −4.58%, ZEC −3.23% (766.44 low → 783), HYPE −1.66% (67.194 low), ENA −7.08%, TAO −3.92%. The
bounce is real but young: BTC +1.4% off 47659, ZEC +2.2% off 766.44, SOL +1.3% off 58.03. **The
regime did NOT flip to risk-on overnight — it flushed and is now retesting broken structure from
below.** That is exactly the geometry the fund's record knows: a confirmed breakdown whose floor is
now resistance. The honest side of today's tape is still **short the retest**, not long the bounce
(no liquid name has printed a higher low / reversal structure; HYPE's ladder broke, ENA is drifting
at the lows). The brief's "verify, do not assume continuation" is answered: continuation of the
risk-off REGIME is verified by the synchronized red tape; the bounce is a retest within it, not a
reversal of it. A de-escalation headline (the US–Iran talks channel) is the two-way risk.

## Survivors — folders started (2), ranked

### #1. ZECUSDT SHORT — `trades/IDEA_2026-12-28T0941Z_ZECUSDT`
- **Geometry (own-vision read, cross-checked 09:41:26Z):** double top **836.22** (25 Dec 22:00Z) /
  **835.57** (27 Dec 18:00Z) under ceiling 844.40. Four-touch coil floor **787.14 / 789.15 / 793.63 /
  793.75**. The 27 Dec 20:00Z failed-breakout rejection (O 825.07 H 825.08 L 802.00 C 804.40, V 994)
  preceded the break candle **27 Dec 23:00Z (L 785.55, C 795.11, V 1,450 = the window's biggest 1h
  volume)**. First hourly close below the floor: 28 Dec 02:00Z **786.01**. Relief bounce reclaimed to
  **798.40** (03:00Z, C 797.00) then failed (04:00Z C 788.16). Move ran to **766.44** (07:00Z, V 958).
  Now bouncing INTO the broken floor: 08:00Z C 781.01, **09:00Z high 786.83** (forming C 783.04 at
  render / 781.99 fresh). Below: demand **742.94** (24 Dec 4h low); measured move 836.22−787.14 =
  49.08 → **738.06**. ATR14: 1h 1.44%, 4h 3.24%, 1d 10.32%.
- **The level that must hold:** the broken floor 787.14 caps the retest; price stays below the
  **793.75–798.40** reclaim zone (798.40 = the demonstrated reclaim high). 766.44 = near support.
- **Falsifier candidates (before outcome):** primary = completed 1h close **above 798.40** that holds;
  stronger = above 807.50/816 or 836.22; near = back above 793.75 after rejection; market-wide = BTC
  reclaim of 49900 that holds / close > 50666.6. A wick without a close is NOT the falsifier; stop
  ~1×ATR(1h)=11.28 outside the print.
- **Expected path (framed):** 783 → retest 787–790 rejects → break 766.44 → 755 → 738–743 in ~24–36h.
- **Why now:** breakdown confirmed + ran overnight; the retest is LIVE now (09:00Z high 786.83);
  funding **+0.0100%/8h** longs pay (tailwind, next settle 16:00Z); the fund's best ZEC bucket; and the
  freshest lesson applied — the 27 Dec **810 DEEP offer missed while the move ran**, so this prices
  NEAR-MARKET.
- **Entry-type tension:** near-market LIMIT ~786–788 (≤1%, 95%-fill band, maker, the winning shape)
  needs a sweep-proof SL ABOVE 798.40 (the 03:00Z reclaim swept once); a breakdown STOP_MARKET below
  766.44 grades better among fills (46%) but chases an already-printed flush (late-trigger decay n=3)
  and pays taker. Illustrative R:R ~2.5–3 from ~787 / SL ~800–802 / TP ~743–748. **Stage 4 decides.**
- **Record:** ZEC SHORT n=11, 4W/2L/1 EXPIRED+1.14%/4 bare EXPIRED. Winners = near-market offers
  ≤0.76% or confirmed breakdown stop; SL above wick/VWAP; interior TP. Deep offers >1.5%: **0/3**.
- **Venue:** TRADING, tick 0.01, step 0.001, minQty 0.001, minNotional 5 (exchangeInfo 09:37Z).

### #2. SOLUSDT SHORT — `trades/IDEA_2026-12-28T0941Z_SOLUSDT`
- **Geometry (own-vision read, cross-checked):** descending ceiling **62.64 → 61.83 → 61.32** (27 Dec
  19:00Z). Shelf **60.45** (26 Dec 18:00Z). Floor **59.38** (27 Dec 02:00Z 4h low; retested 28 Dec
  01:00Z L 59.23 C 59.38) broke on **28 Dec 02:00Z (C 59.09)**; ran to **58.03** (07:00Z, V 155,898 =
  window's biggest). Bounce 08:00Z C 58.62, 09:00Z C 58.78 **H 58.89** (still below the floor). Below:
  **57.91** (23 Dec 4h low), **56.46** (22 Dec 4h low). ATR14: 1h 0.88%, 4h 1.79%, 1d 6.14%.
- **The level that must hold:** broken floor 59.38 caps the retest; price stays below the 60.45 shelf.
  58.03 = near support; break opens 57.91 then 56.46.
- **Falsifier candidates:** primary = 1h close **above 59.38** that holds; stronger = above 60.45 or
  61.32; market-wide = BTC reclaim of 49900 that holds. Stop ~1×ATR(1h)=0.52 outside the print.
- **Expected path (framed):** 58.78 → retest 59.2–59.38 rejects → break 58.03 → 57.91 → 56.46.
- **Why now:** fresh breakdown + retest pending; the record's range-top short shape (25 Dec WIN+3.26%).
- **Entry-type tension:** near-market LIMIT ~59.2–59.38 (+0.7–1%, 95%-fill band, maker), SL above
  60.45; TP 57.91 (−2.3%, R:R ~1.15 — THIN, fees) / 56.46 (−4.8%, R:R ~2.4). STOP_MARKET below 58.03
  chases the flush. **Funding −0.0106%/8h shorts pay (headwind).** Stage 4 decides.
- **Why #2 not #1:** record thinner + mixed (SOL short n=4, 1W/1L/2EXPIRED) vs ZEC's best bucket;
  funding headwind vs ZEC tailwind; first target only −2.3% (fees eat more); correlated with ZEC;
  59.38 broke-and-reclaimed once before (less clean than ZEC's four-touch floor).
- **Venue:** TRADING, tick 0.01, step 0.01, minQty 0.01, minNotional 5.

**Concentration statement (both survivors):** the venue is FLAT (no live correlation constraint), but
ZEC and SOL shorts are **correlated with each other** (r 0.749 72h / 0.897 today; SOL is the most
BTC-synced name, r 0.892) and both express the SAME risk-off macro bet. The 23 Dec lesson (BTC+BNB
correlated shorts died in ONE 24 Dec 05:00Z bar, −3.88% combined) says **two correlated shorts are one
bet, not diversification.** Taking both is legitimate (the operator asked for two; each has its own
broken floor, falsifier and target structure) but the director must **size the macro exposure once**,
not as two independent edges. The shared market-wide falsifier is a BTC reclaim of 49900 that holds.
ZEC is the stronger expression (record, funding, target depth); SOL is the alternate that adds beta.

## The cut list — every other candidate and why it died

| Candidate | Kill reason |
|---|---|
| **MAGMAUSDT** (+78.65%, 8.58M vol, pos 0.93) | The stretch is real (0.20→0.47→0.68 in two days, ~6× daily ATR) and funding +0.143%/8h says longs crowded — but **NO exhaustion print**: the second leg (28 Dec 06:00Z→09:00Z) is still making new highs 0.528→0.584→0.649→0.679, no lower high, no rejection candle (own-vision read). Volume is fading on the second leg vs the first leg's climax — a hint, not a reversal. Fading now is setup-1's break condition ("the move does not exhaust"). Catalyst unknown. **Watch:** a lower high + volume fade + a found wire would make it a candidate; stage 2 must find the catalyst first. |
| **ENAUSDT** (−7.08%, box breakdown) | Direction read is valid (broke the 0.12654 box floor, ran to 0.12008) but **the entry is the problem**: price sits at the lows (pos 0.07) with only a +0.8% bounce; the broken floor 0.12654 is **+4.5% overhead = a DEEP retest offer (the miss band)**, and a continuation STOP below 0.12008 chases the low. No near-market entry — the exact deep-offer-miss / chasing geometry the record just paid for (ZEC 27 Dec). ENA short untried. Watch. |
| **HYPEUSDT** (−1.66%, relative strength) | Relative strength is real (−1.66% vs market −3–4%) but **the higher-low ladder BROKE** (68.561→68.168→67.194) and price is barely bouncing (67.194→67.905, no higher low, no reversal print — own-vision read). A long here catches the exact knife the fund just got stopped by (the 68.7 long stopped at 68.3 overnight). **29 Dec unlock overhang** (disputed, ~1.42% supply / ~$982M, CoinGlass vs DefiLlama disagree) sits at the edge of a ~36h window. TAO lesson: high-beta alt long into a fading tape. Watch. |
| **ETHUSDT** (−3.61%, range-break short geometry real) | **Record veto — the strongest in the journal.** n=9, **0W/7L/2EXPIRED**, net −12.74%, losers on BOTH sides. The 21 Dec LOSS-2.05% was exactly this range-break short and its recap says "ETH's 0/5 record predicted this loss." The fund has paid seven times to learn ETH chops both sides in this regime. |
| **ANTUSDT** (−2.69%, stock perp) | The 4 wins were ALL **catalyst-driven LONGs** on the Nasdaq-100 inclusion bid (executed 18–19 Dec, now SPENT); the 2 losses were **SHORT LIMITs swept by snap-back below the cash close** (0/2). No fresh dated buyer; funding −0.0217%/8h against a short; **Monday cash-open gap risk** (US market opens 14:30Z, holiday-week thin). A long has no catalyst either. Watch. |
| **XRPUSDT** (−4.58%, short) | Record shorts 2W/4L; funding **−0.0055%/8h shorts pay**; at the lows (pos 0.11), retest deep. Geometry okay, record + funding against (same kill as last cycle). |
| **STRKUSDT** (−12.25%) | Yesterday's double-top short idea (0.06825/0.06751, neckline 0.05926) **already RAN** to 0.0555 (−18%). At the lows (pos 0.04); retest offer at the neckline is +6% deep (miss). Funding eased to −0.0057% but the geometry is spent — chasing the low is not an edge. |
| **TAOUSDT** (−3.92%) | Paper LONG stopped overnight (LOSS-1.55%); record 0W/1L/3EXPIRED; direction just failed (last 176.4 below both stops). Funding −0.014% against a short. No fresh long thesis; the breakout-continuation premise is dead. |
| **BTCUSDT** (−2.73%) | Record weak (n=6, 2W/4L, −1.53%); the live short just WON and closed. Mid-bounce (47659→48328), no fresh rejected extreme. A BTC short + ZEC short = one macro bet anyway; used as the macro anchor, not a standalone ticket. |
| **NEARUSDT** (−5.62%) | Untried symbol; mid-drift down (pos 0.22), no fresh extreme a stop can lean on; 1d ATR 9.69%. Nothing for stages 2–3 to say. |
| **DOGEUSDT** (−3.71%) | Untried; mid-drift (pos 0.12), broke 0.04786 → 0.04669, thin target, no fresh structure, no catalyst. |
| **BNBUSDT** (−2.89%) | Record 1W/3L/4EXPIRED since Nov; mid-range (pos 0.22), no fresh extreme; funding 0 neutral. The 23 Dec BNB sub-ATR stop loss is the standing lesson. |
| **BELUSDT** (+12.85%) | Two-way spike (0.09674 high → 0.08859 low → 0.09159); a short's stop beyond the spike high is ~5.6% away, a stop inside the spike range violates setup 6. ATR1h 3.55%, untried. No placeable geometry (same kill as last cycle). |
| **RIVERUSDT** (+6.65%) | Strong 30d uptrend 0.42→1.45; fading a trend = setup-1 break condition; chasing = no level. Pos 0.51 mid-move, funding +0.044%/8h, 1d ATR 16.25%. |
| **SKYAIUSDT** (−37.17%), **BTWUSDT** (−24.00%) | Pre-R2 screen-out: collapse / pump-dump patterns (SKYAI 1d ATR ~28%, repeated 0.05→0.12→0.05 closes; BTW ten straight red daily closes). At the lows with no floor a stop can lean on; manipulation/delist risk. Chasing a collapse is not an edge. |
| **LYNUSDT** (−74.4%), **GUAUSDT** (−90.3%) | Pre-R2 screen-out: at the lows, rug/delist shape, no structure, no recoverable thesis. |
| **XAU / XAG / CL / NVDA / MSTR / SOXL / SAMSUNG / UNITREE** | RWA/commodity/equity perps: Monday cash sessions reopening — gap risk is the setup-2 precondition failure; the index-inclusion / equity catalysts are not this desk's fetched edge. CL 24h span 2.88% is a dead tape. Screened out before R2. |
| **TRUST / AIOT / THE / 1000PEPE / VVV** | Pre-R2 screen-out: mid-range positions or thin qvol (<1M for the movers), unremarkable structure. Nothing for stages 2–3 to say. |

## What stage 2 must verify (for both survivors)

1. **Calendar inside the ticket's life FRESH** (Mon 28 Dec ~09:41Z → ~Tue 29 Dec): the 13:30Z US
   Advance Goods Trade Balance + inventories, 15:30Z Dallas Fed Mfg, 16:30Z/18:00Z auction results,
   21:15–21:30Z Fed H.8/H.10/H.4.1 are LAST CYCLE's read — confirm today (FinancialJuice via real
   browser; blocks scripts). FOMC minutes 30 Dec 19:00Z outside. Holiday-week liquidity is a fact.
2. **Catalyst wires** (Tree News): is the ZEC/SOL breakdown news-driven or positioning-driven? The
   Middle-East escalation cluster's CURRENT state — a de-escalation headline is the squeeze risk
   against both shorts (the US–Iran talks channel exists; two-way risk).
3. **5d/7d VWAP shelf location** for each (the 23 Nov ZEC / 18 Dec SOL sweep mechanism: an SL under
   an upper VWAP shelf gets swept) — does any VWAP sit above a ZEC ~800–802 SL / a SOL ~60.5 SL?
   **Coin-OI** (rising = new longs = squeeze fuel vs flat = covering done); **liquidation skew** below
   ZEC 766.44 / SOL 58.03 (Sharpe / CoinGlass).
4. **Cross-venue funding + cap direction** (Sharpe): is Aster's ZEC +0.0100% / SOL −0.0106% the
   out-of-line rate? (Strategy 5 is not established by one venue's rate.)
5. **The ZEC+SOL correlation TODAY** (re-measure r/beta) — size as ONE macro exposure, not two edges.
6. **Venue**: full exchangeInfo filter set for chosen prices; margin (USDT wallet −38.65, available
   703.58, equity 784.61 — the multi-asset character is real). Signed calls work this run (stage 0).
7. **Unlocks**: DefiLlama ZEC (PoW, no cliff expected) and SOL — verify, don't assume. HYPE 29 Dec
   (disputed) is the killed-long's risk, logged for completeness.

## Handover

- **To research desk:** the two folders' `research_log.txt` (dated, classed, linked; absences logged)
  and the history rows of `graphpoints.csv` (72 fetched 1h closes each; last bar forming at fetch).
- **To decision:** ranked **#1 ZECUSDT SHORT, #2 SOLUSDT SHORT**, geometry above, the level that must
  hold, falsifier candidates, the entry-type tension (near-market retest LIMIT vs continuation
  STOP_MARKET), the ranking reason, and the concentration statement (one macro bet, size once).
- **Not done here (non-goals):** no side/type/entry/TP/SL decision, no forecast rows, no
  chart_prediction.svg, no trade.toml, no venue signed calls, no venue writes, no edits to terminal
  folders, no chart_source.png (no user image). Both folders remain `IDEA` — the run is in progress on
  them; the rename to PENDING is stage 5's last write. Nothing else is left in IDEA (the 14 killed
  candidates were never foldered; only the two survivors were started).

---

## Stage 4 verdict — DIRECTOR-SIGNED (appended 2026-12-28T10:41:18Z by the strategy desk)

The director chaired the desks (stage 0 book review, this candidate search, market read 09:59Z +
postscript 10:03Z, learning pass 10:18Z, risk review 10:30Z, last cycle's scorecard) and SIGNED one
ticket. The strategy desk records it faithfully with the disagreements named; it does not re-decide it.

### #1 ZECUSDT SHORT — SIGNED, proposed (folder renamed PENDING as stage 5's last write)

**ZECUSDT SHORT LIMIT 1.000 @ 786.80 | TP 742.94 | SL 812.00 | 5x cross.**
place_at **2026-12-28T10:41:18Z** (shell clock at the trade.toml write); expire_at
**2026-12-29T22:00:00Z** (unfilled by then → pull, the 18 Dec stale-trigger lesson). Notional 786.80,
margin 157.36, available 784.58 (the 09:17Z "703.58" carried the old ZEC entry's 81.00 IM, freed on the
09:35Z cancel — risk S1 correction). Stop risk **26.17 USDT = 3.34%** of equity 784.61; reward 43.56
(5.55%); gross R:R **1.74**, net **~1.66** (maker entry 0, taker bracket 0.0004, 0.08% stop slip).
Entry +0.87% vs fresh mark 780.00 (risk P2 10:26Z) — inside the ≤1%/95%-fill band (learning n=21),
just under the refused 786.83 retest tag: near-market, the record's reconciled winning shape, NOT a
deep wall-anchor (the 27 Dec 810 miss is the priced lesson). SL 812 = 1.07×ATR14(1h 12.74) above the
post-break 798.40 reclaim high, above the 811.68 failed-bounce high and the 802–810 POC / 803.15
coil-VWAP sweep zone — sweep-proof, the 6 Dec WIN envelope shape, NOT the 800–802 defect. Falsifier
(1h close above 798.40 that holds) sits BELOW the SL — thesis-contract agreement. TP 742.94 interior
demand (24 Dec 20:00Z 4h low), measured move 738.06 below it — interior banks. Gap tail +10% → −10.07%,
+20% → −20.10% (equity 626.87, tradeable tomorrow); cross-liq ~1548 (+96.8%) not binding. Whole macro
budget on the best expression — concentration the mandate permits. Horizon ≤36h, resolves before FOMC
minutes Wed 30 Dec 19:00Z. Miss condition: if 766.44 breaks again and RUNS before any fill at 786.80,
next stage 0 expires the resting offer naming the break (bare EXPIRED) — the 27 Dec miss pattern,
priced not hidden. Execution: place_strategy_order, the −1102-correct schema (27 Dec ZEC s5_exec);
API spawn-on-fill UNTESTED — post-fill verification standard in risk_review §4. Forecast rows +
chart_prediction.svg in the folder; full reasoning in its decision_tree.dot s4 nodes.

### #2 SOLUSDT SHORT — PASSED (not proposed; IDEA folder DELETED; the lost argument written down)

The operator asked for TWO trades. Risk priced the acceptable two-ticket form — **option (b): ZEC
0.800 + SOL 5.00 @ 59.20 / SL 61.45 / TP 56.46, sized ONCE as one macro exposure** (combined worst
32.45 = 4.14% of equity incl 36h funding; pair net R:R 1.49; SOL stop risk 11.62 = 1.48%). **The
director FOLLOWED option (a): ZEC-only 1.000.** SOL is the weaker expression of the SAME bet
(r 0.795 24h / 0.815 48h) on every axis:

| Axis | ZEC (signed) | SOL (passed) |
|---|---|---|
| Net R:R (real target, 0.08% slip) | **1.66** | 1.17 (to 56.46; first target 57.91 rejected, 0.55) |
| Funding | +0.030%/day RECEIVED (tailwind) | −0.034%/day PAID (headwind, deepening to 4.5th pct) |
| Record (short) | n=11, 4W/2L (best bucket) | n=4, 1W/1L/2EXPIRED (thin, mixed) |
| Entry fill | +0.87% vs mark, retest already tagged 786.83 + refused | +1.01% vs mark (band edge), zone UNTOUCHED behind ~$10M supply (Aster 58.8–59.2 $4.56M + Binance 59.2 $5.65M / 59.0 $5.88M) that may stall the bounce BEFORE the zone |
| Squeeze-prone | OI falling, covering done | OI held everywhere + funding deepening = shorts paying to stay (MORE squeeze-prone) |
| Exit-leg band | all inside ±5% at mark | sweep-proof SL must clear 61.32, but ±3% band at fill ~59.38 caps at ~61.16 — OUT at placement AND spawn |

**STRUCTURAL VENUE KILL:** a sweep-proof SOL SL must clear **61.32** (60.5–60.6 is the 18 Dec
sub-0.6% wick-sweep defect), but the ±3% PERCENT_PRICE band at fill ~59.38 caps at **~61.16** — a
sweep-proof SOL bracket cannot sit in-band at placement AND spawn. Out-of-band legs on the UNTESTED
API spawn mechanism is the fund's naked-leg failure shape (BTC naked 15m33s / HYPE naked 5h09m53s /
TAO 1600Z TP silently dropped 4h). If the legs are rejected at spawn, the band-compliant alternative
(60.5) is the swept shape — the ticket is not placeable as designed on this venue mechanics.

**What would make the dissent right:** SOL prints a higher-low reversal structure with funding
flipping POSITIVE (shorts flushed) AND mark rising enough that 61.4+ sits inside ±3% — then it is a
DIFFERENT ticket, not this one. The skip is mandate-permitted absence (scorecard §8.11); the miss is
priced openly (the 2 Nov SOL / 28 Oct ZEC signature — do not chase).

**Disposition:** `trades/IDEA_2026-12-28T0941Z_SOLUSDT` DELETED (not proposed — nothing left in IDEA).
No forecast rows, no trade.toml, no chart_prediction.svg for SOL. The pass is also recorded in the ZEC
folder's decision_tree.dot `s4_dissent_two_trades` + `s4_book`, so the lost argument survives the
folder. Option (c) equal-both REJECTED (overweights the weaker leg: pair R:R 1.396, worst 4.63%).

### Book

All five prior folders TERMINAL this run (BTC WIN+3.21%, HYPE LOSS−0.58%, AVAX LOSS−2.76%, TAO paper
LOSS−1.55%, ZEC prior bare EXPIRED cancelled 09:35:20.600Z). Venue FLAT. TAO gate ≥179.5 branch fired
(close 181.80) but the paper SL touched 04:20Z — the new-ticket option is MOOT; no TAO placement.
One ticket proposed: **PENDING_2026-12-28T0941Z_ZECUSDT** (6 files, complete). No venue call of any
kind was made by the strategy desk — placement is the execution desk's next step.
