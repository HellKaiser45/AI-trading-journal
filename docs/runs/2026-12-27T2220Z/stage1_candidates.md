# Stage 1 candidate search — run 2026-12-27T2220Z (strategy desk)

Written 2026-12-27T22:45Z. Companion to `book_review.md` and `venue_audit.md` (same run dir).
Operator ask: **one additional good trade/order for today**, venue Aster futures, account main.
No user chart image. Manual: `agent/trading-manual/SKILL.md` + `record-format.md`, plus
`strategies.md` and `sources.md`, read before starting. Skills read: fund-mandate,
thesis-contract, postmortem-protocol.

## Search rounds (all fetches logged in stage1_data/fetch_log.txt)

- **R1 — 22:34:28Z.** `GET https://fapi.asterdex.com/fapi/v3/ticker/24hr` (all symbols):
  649 symbols, 616 USDT pairs. Ranked by quote volume and 24h change; range position computed.
  Raw: `stage1_data/ticker24hr_all.json`.
- **R2 — 22:35–22:36Z.** For 16 shortlisted names: 1h (72 bars), 4h (42), 1d (30) klines,
  plus one-call `premiumIndex` (funding, all symbols) and `exchangeInfo` (filters, all symbols).
  Raw JSON per symbol/timeframe in `stage1_data/`. Summary: `summarize_round2.py` output.
- **R3 — 22:38Z.** Record pass: every terminal ZEC (14), ETH (9), SOL (6), XRP (7) ticket's
  `trade.toml` read side-by-side; recaps read for ZEC 23 Nov / 18 Dec / 25 Dec, ETH 21 Dec,
  SOL 25 Dec, HYPE 20 Dec, ENA 19 Dec, TAO 27 Dec, BTC 23 Dec.
- **R4 — 22:39–22:42Z.** Folders created for the two survivors; `chart.svg` rendered from the
  fetched 1h klines (`render_chart.py`), read with own vision on rsvg-convert PNG copies
  (`view_ZECUSDT_1h.png`, `view_SOLUSDT_1h.png`); levels cross-checked against fresh
  `klines?limit=4` + `ticker/24hr` at 22:41–22:42Z (`crosscheck.py`). One eye-estimate corrected
  by the endpoint: SOL 26 Dec 02:00Z high is 61.34, not ~61.5.

**The tape's one big fact:** a synchronized roll. ETH 1619.36→1578.68, SOL 61.32→59.94,
XRP 0.8100→0.7943, BNB 473.19→465.55, DOGE 0.04929→0.04810, ENA 0.13307→0.12616, ZEC
835.57→800.8 — every liquid name printed a local high 17:00–19:00Z and sold into 22:00Z.
BTC 50409.2→49516.9 (the live BTC short is aligned with the turn). The honest side of tonight's
tape is **short**; no long candidate survived the filter.

## Survivors — folders started (2)

### 1. ZECUSDT SHORT — **PREFERRED** → `trades/IDEA_2026-12-27T2239Z_ZECUSDT`
- **Geometry (own-vision read, cross-checked):** fresh double top **836.22** (25 Dec 22:00Z wick)
  / **835.57** (27 Dec 18:00Z wick) under the descending ceiling 844.40 (22 Dec squeeze top).
  The 27 Dec 20:00Z candle (O 825.07 H 825.08 L 802.00 C 804.40, vol 994 vs 270 prior hour)
  erased the 17:00–19:00 rally in one hour — a failed breakout at the second top. Four-touch
  coil floor **787.14 / 789.15 / 793.63 / 793.75**; sweep shelf **816.00–818.96**; last print
  800.8 (forming; 800.36 at cross-check). Below: 742.94 (24 Dec 4h low), 736.40; measured move
  836.22−787.14=49.08 → **738.06**. Target zone 738–743 is fetched structure.
- **The level that must hold:** the 836.22/835.57 supply. **The print that proves it wrong:**
  a completed 1h close above 836.22; for a breakdown entry, a reclaim of 816–819 that holds
  (1h close above 819 after the break). Market-wide falsifier shared with the BTC short:
  third reclaim of 49900 that holds / close above 50666.6.
- **Expected path:** 800.8 → retest 793.6/793.75 → break 787.14 → 770 → 755 → 738–743 in
  ~24–36h. ATR14: 1h 1.32%, 4h 3.11%, 1d 10.39%.
- **Why now:** second top printed today + market-wide turn + funding **+0.0100%/8h at the cap**
  (longs crowded and paying; next settle 28 Dec 00:00Z, inside the horizon).
- **Record:** ZEC SHORT is the fund's best ZEC bucket — n=10, 4W/2L (+2.95/+4.54/+5.76/+8.90
  vs −3.40/−4.76), 1 EXPIRED+1.14, 3 bare EXPIRED. The 6 Dec WIN+8.90% was a short from 816.5
  into 743.8 — same shelf, same target zone. The 25 Dec ZEC long recap named 836 as twice-defended
  supply. The 23 Nov lesson prescribes the breakdown STOP_MARKET below the coil floor (its
  inside-coil LIMIT with SL under the upper shelf got swept to 902.40); the 18 Dec lesson demands
  fresh levels + an expiry. **Tension for stage 4:** an SL above 816–819 sits below the 836
  ceiling (the swept placement); an SL above 836.22 is sweep-proof but ~6.3% wide from 787 →
  R:R ~1.0 to 743. Stage 2's VWAP-shelf location is the input that resolves it.
- **Venue:** TRADING, tick 0.01, step 0.001, minQty 0.001, minNotional 5 (exchangeInfo 22:35Z).

### 2. SOLUSDT SHORT — **ALTERNATE** → `trades/IDEA_2026-12-27T2239Z_SOLUSDT`
- Descending ceiling 62.64 → 61.83 → 61.34 → 61.32; fresh 20:00Z rejection candle on above-rally
  volume; floor **59.38** (broke once 27 Dec 02:00Z, reclaimed — second approach now), cluster
  59.61/59.64; shelf 60.45; below: 57.91, 56.46. Last 59.94. Funding neutral +0.00307%/8h.
- Falsifier: 1h close above 61.32; near: reclaim of 60.45 that holds after a break.
- **Why second:** the floor already broke-and-reclaimed once; price is mid-range, not at a fresh
  rejected extreme; no funding tell; break→57.91 is only −2.4% with ATR1h 0.79% (fees eat more);
  honest R:R ~1.2 before fees. SOL short record n=4 (1W/1L/2EXPIRED): shorts at the range top
  paid (25 Dec WIN+3.26%), shorts inside the range got swept (18 Dec LOSS-2.88%).
- If stage 4 proposes ZEC, this folder is **deleted**, not left standing.

**Concentration statement (both survivors):** the book is net-long alts (HYPE ~510 notional +
AVAX ~202 + TAO bid ~330 if filled) with the BTC short (~499) the only hedge. A ZEC or SOL short
**balances** that net-long delta rather than adding correlated alt-long exposure. BUT it is a
second expression of the same risk-off bet as the BTC short — the 23 Dec lesson (BNB+BTC
correlated shorts died in one 24 Dec 05:00Z bar) says two correlated shorts are **one bet**.
ZEC and SOL shorts are also correlated with each other. The director sizes the macro exposure,
not two independent edges. Taking both survivors is not diversification.

## The cut list — every other candidate and why it died

| Candidate | Kill reason |
|---|---|
| **ETHUSDT** (short geometry real: 1619.36 rejection under 1624.75, break level 1566) | **Record veto.** n=9, **0W/7L/2EXPIRED**, net −12.74% — losers on BOTH sides. The 21 Dec LOSS-2.05% was exactly this range-break short (STOP_MARKET 1466) and its recap says "ETH's 0/5 record predicted this loss"; lesson: per-symbol archive carries the same sign. The fund has paid seven times to learn ETH chops both sides in this regime. |
| **HYPEUSDT** | Live LONG 7.27 near TP 70.9 — a second ticket is the same bet doubled. Cohort's #2 coin (1,170 rows) = watchlist only, never a signal. |
| **TAOUSDT** | The resting 181.2 bid already represents the TAO idea; a second folder duplicates it. Tape 182.9–184, bid untouched. |
| **AVAXUSDT** | Live LONG 35; 24h quote vol only ~46k (thin); adds correlated alt-long concentration into a rolling tape. |
| **BTCUSDT** | Live short wounded twice (two 49900 reclaims that failed); record 1W/4L. Adding = averaging a wounded premise at a worse level, and doubling the only hedge concentrates the macro bet. |
| **ENAUSDT** (long retest of the 0.12571 box ceiling — the record's own WIN+7.71% setup) | The higher-low ladder is breaking NOW (last 0.12616 < 0.12654 prior low; 1h closes 0.13158→0.1287→0.12795→0.12616) into a synchronized risk-off; a long here adds correlated alt-long concentration. Watch: if 0.1257–0.1265 holds and BTC stabilizes, this becomes a candidate next cycle. |
| **XRPUSDT** (short: 0.7929 floor, lower highs all day) | Record shorts 2W/4L (recent: WIN+7.77% 4 Dec, then LOSS-2.10% 15 Dec, LOSS-2.11% 17 Dec); funding −0.0037%/8h = shorts pay. Geometry okay, record and funding against. |
| **DOGEUSDT** | Untried symbol; pos 0.28 mid-range; only idea is a 0.04786 floor break → 0.04673 (~2.4%) — thin target, no fresh structure, no catalyst. |
| **BNBUSDT** | Recent record 1W/3L/4EXPIRED since Nov (WIN+1.78% 12 Dec; LOSS-1.57% 20 Dec, LOSS-2.34% 23 Dec, LOSS-2.44% 21 Nov); mid-range pos 0.22, no fresh extreme. |
| **STRKUSDT** (fresh double top 0.06825/0.06751, neckline 0.05926 testing now) | Funding **−0.0255%/8h** — shorts crowded and paying longs ~0.076%/day: squeeze fuel against a fresh short (the ENA lesson's mirror). Untried symbol; ATR1h 2.4%; unlock calendar unverified. Watch, not a ticket. |
| **SKYAIUSDT** (−13.1%, 9.7M vol) | 1d ATR **27.7%**; daily closes 0.05→0.11→0.05→0.126→0.09→0.075→0.087→0.111→0.098 = repeated pump/dump pattern; no structure a stop can lean on; manipulation risk. |
| **BTWUSDT** (−27.7%, 6.8M vol) | Ten straight red daily closes 3.62→0.56 (−84%); 1d ATR 126.9%; at the low with no floor; funding clock differs (next settle 23:00Z vs 00:00Z); delisting/unlock risk unknown. Chasing a collapse is not an edge. |
| **LYNUSDT** (−74.4%), **GUAUSDT** (−90.3%) | At the lows, rug/delist shape, no structure, no recoverable thesis. |
| **MAGMAUSDT** (+134.4%, 7.2M vol) | The stretch is real (6× its 7.9% daily ATR) and funding +0.1698%/8h (17× the cap elsewhere) says longs are extremely crowded — but there is **no exhaustion print** (pos 0.91, holding near the high, no lower high) and the catalyst is unknown. Fading it now is the exhaustion-ladder break condition ("the move does not exhaust"). Watch: a lower high + volume fade + a found catalyst would make it a candidate; stage 2 must find the wire first. |
| **RIVERUSDT** (+11.5%) | Strong 30d uptrend 0.42→1.45; faded 1.4376→1.3509. Fading a trend = setup-1 break condition; chasing = no level. Pos 0.65 mid-move. |
| **BELUSDT** (+5.0%, 21% span) | 07:00Z spike 0.07624→0.09204 faded to 0.08112; a short's stop beyond the spike high is 13.5% away; a stop inside the spike range violates setup 6. No placeable geometry. |
| **SAHARAUSDT** (+10.9%) | Funding **−0.737%/8h** (shorts pay longs 2.2%/day) — a strategy-5 dislocation long would collect it, but the squeeze already faded 11% from 0.00489, qvol 650k is thin, and the cross-venue comparison was not fetched. Unverified dislocation + mid-fade geometry. Watch for a proper funding-spread read. |
| **LITUSDT** | Record LOSS-7.02% (18 Nov); choppy 2.14–2.732 range; funding −0.0126% against a short; no fresh structure. |
| **ASTERUSDT** | ATR1h 0.60%, contracting range 0.3929–0.4112, slow drift; any target <1.5% dies to fees/spread; no catalyst. Record's big ASTER wins were different regimes. |
| **NEAR / 1000PEPE / VVV** | Screened out before R2: mid-range positions (0.33/0.42/0.37), unremarkable movers, qvol <800k. Nothing for stages 2–3 to say. |
| **XAUUSDT / CLUSDT / NVDAUSDT / MSTRUSDT / SPCXUSDT** | RWA/commodity perps on a Sunday: underlying sessions closed or just reopening — gap risk is the setup-2 precondition failure; CL 24h span 0.37% is a dead tape. |

## What stage 2 must verify (for the preferred ZEC ticket)

1. **Calendar inside the ticket's life** (Sun 22:40Z → ~Tue 29 Dec): FinancialJuice via real
   browser (blocks scripts). No print is *known* to this desk in-horizon — not the same as none
   existing. Holiday-week liquidity is itself a fact for the decision.
2. **ZEC catalyst**: Tree News / wires on the 22 Dec squeeze and today's double top. A
   news-driven second top changes the fade's character.
3. **5d/7d VWAP shelf** (the 23 Nov lesson turns on it — it decides whether any SL placement is
   a sweep target), **coin OI**, **liquidation skew** below 787 (Sharpe / CoinGlass).
4. **Cross-venue funding + cap direction** (Sharpe): is Aster's +0.0100% the out-of-line rate?
5. **Venue**: full exchangeInfo filter set for the chosen prices; signed calls work this run
   (venue_audit §0) but the margin check is real (USDT wallet −45.34, available 566.55, D6).
6. **Unlocks**: DefiLlama — ZEC is PoW, no known cliff; verify, don't assume.

## Handover

- To research desk: the two folders' `research_log.txt` (dated, classed, linked; absences logged)
  and the history rows of `graphpoints.csv` (72 fetched 1h closes each; last bar forming at fetch).
- To decision: preferred **ZECUSDT SHORT**, geometry above, falsifiers above, the entry-type
  tension (breakdown STOP_MARKET vs sweep-proof SL width), and the correlation statement.
- Not done here (non-goals): no side/type/entry/TP/SL decision, no forecast rows, no
  chart_prediction.svg, no trade.toml, no venue signed calls, no edits to live folders, no
  renames. Both folders remain `IDEA` — the run is in progress on them.
