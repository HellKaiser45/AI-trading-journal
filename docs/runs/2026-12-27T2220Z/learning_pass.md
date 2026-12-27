# Learning pass — run 2026-12-27T2220Z (memory desk · stage 3)

**Desk:** memory desk (the record's grader of its own forecasts). **Written:** 2026-12-27T23:14Z
(shell clock). **Companion to:** `book_review.md` (stage 0, 22:28Z), `scorecard.md` (~22:45Z),
`market_read.md` (22:55Z), the stage-2 appends in both IDEA folders, and this pass's appends to
`trades/IDEA_2026-12-27T2239Z_ZECUSDT/research_log.txt` and
`trades/IDEA_2026-12-27T2239Z_SOLUSDT/research_log.txt` (append-only; old lines stand).

**Scope / non-goals:** put the record's own past forecasts against the candles that followed,
re-derive the buckets stage 1 quoted, and answer the five questions stage 4 needs. **No ticket
decision** (stage 4 is the director's with the risk manager), **no venue calls beyond read-only
public klines**, **no edits to live PENDING folders or terminal folders** — the only writes are
the two IDEA research-log appends and this file.

**Method.** Every count below was re-derived from the folders themselves, not quoted:
`artifacts/stage3_learning_scratch/analyze.py` parses all 109 trade folders' `trade.toml` ×
folder-status × `outcome_candles.csv` × `graphpoints.csv` into `records.json`; `buckets.py`
aggregates. Forecast-vs-tape convention: **actual at forecast time T = close of the candle whose
interval contains T** (start ≤ T < start+interval); forecast rows beyond the last available
candle fall back to the last close and are flagged (they exist only where the walk ended at an
exit before the forecast horizon — SOL 18 Dec, ZEC 18 Dec post-exit rows). Fresh tape verified
against Aster fapi public 1h/1m klines fetched **23:10Z** (raw JSON in the scratch dir). Skills
read: fund-mandate, thesis-contract, postmortem-protocol; manual stage 3 + record-format read.

**Read this pass:** all 14 terminal ZEC folders, all 6 SOL, all 4 TAO (3 EXPIRED + the paper-live
PENDING), the 23 Dec BTC+BNB pair, the 28 Nov BNB late-trigger folder, the live BTC/HYPE/AVAX
folders' stage-0 logs, `strategies.md`, `reference/trades_100pct_nolosspct.csv` (4,064 rows),
`registry/` via book_review's stage-0b, and this run's four desk documents.

---

## 1. Q1 — the ZEC SHORT bucket: verified n=10, and what the winners did differently

Stage 1's count reproduces **exactly**: SHORT n=10 = 4 WIN / 2 LOSS / 1 EXPIRED+1.14% / 3 bare
EXPIRED. (ZEC LONG n=4: 2W/2L — the 8 Dec MARKET +3.53% and 25 Dec LIMIT +4.31% wins; the 23 Oct
and 12 Nov LIMIT losses.) Every folder verified against its `trade.toml`:

| Folder | Shape | Entry | SL (dist from entry) | TP | Outcome |
|---|---|---|---|---|---|
| WIN+2.95%_2026-11-19T1333Z | LIMIT offer +0.76% | 950 | 978 (+2.95%), above 72h high 972.34 | 922 (interior 72h VWAP) | fill 22 min, MAE −0.12%, TP 1h40m |
| WIN+4.54%_2026-11-24T0938Z | STOP_MARKET breakdown | 738.5 (under fragile 739.08) | 772 (+4.54%), above 12h VWAP 761.61 / 771.19 high | 705 (0.72× interior) | fill 57 min, MAE −0.87%, TP 6h |
| WIN+5.76%_2026-11-26T0931Z | LIMIT offer +0.24% | 746 | 789 (+5.76%), above 788.78 wick / 168h VWAP 785.82 | 703 (0.73× interior) | fill 9 min, MAE −0.59%, TP 5h05m |
| WIN+8.90%_2026-12-06T0955Z | LIMIT offer +0.5% | 816.5 | 881 (+7.9%), above the wick envelope | 743.8 (interior) | fill 10 min; survived 858.93 spike (MAE −5.20%); TP 30h20m |
| LOSS-3.40%_2026-11-23T1054Z | LIMIT offer +0.42%, INSIDE coil | 795 | 822 (+3.40%), above 816 wick but BELOW 5d/7d VWAP 828.03/853.09 | 765 | swept 13:55Z → 902.40 peak; then collapsed through 765 to 704.82 |
| LOSS-4.76%_2026-12-18T1037Z | STOP_MARKET breakdown | 630 | 660 (+4.76%) | 585 | filled 2.5 days LATE after invalidation printed; 22T19:00Z +12% bar took SL |
| EXPIRED+1.14%_2026-10-19T1143Z | LIMIT offer +0.2% | 1151 | 1172 | 1105 | filled 14:45Z but favourable extreme predated fill by 45 min; drift only |
| EXPIRED_2026-10-28T0840Z | LIMIT offer +1.15% | 1332 | 1348 | 1310 | never touched (window high 1320.88, 0.83% short); TP printed without us |
| EXPIRED_2026-12-14T1042Z | LIMIT offer +2.62% | 729 | 752 | 700 | never touched (94.1h high 712.40); TP printed 2h after placement; move ran 5× |
| EXPIRED_2026-12-16T0951Z | STOP_MARKET breakdown | 592 | 623 | 558 | cancelled when its own SL 623 printed first (2h15m); never filled |

**Winners vs losers (n=6 resolved directional tickets — an anecdote, but the sign is uniform):**
- Winners: near-market offers **≤0.76%** at stalled shelves (3 of 4) or a **confirmed breakdown
  stop** (1 of 4). Every winning SL sat **above the relevant wick envelope / VWAP shelf /
  post-breakdown high**, volatility-scaled (2.95–7.9%). Every winning TP was **interior** (VWAP
  magnet or 0.72–0.73×), never at the extreme.
- Losers: both had the **direction right**. 23 Nov = SL below the upper VWAP shelf inside a coil;
  18 Dec = a stale trigger that filled inside invalidated structure. Neither was a direction miss.

**The 6 Dec precedent is real and same-geometry:** SHORT LIMIT 816.5 → TP 743.8 — tonight's shelf
zone (816–819) and target zone (738–743). It filled in 10 minutes and its **7.9% envelope absorbed
a +5.2% adverse spike that "a template 3–4% stop would have lost"** (recap). One instance, not a
base rate. Context difference the director must price: 6 Dec was a trend-aligned fade in a
−12.9%/72h HTF downtrend; tonight is a post-squeeze coil after a +28.3% day, funding at the
neutral pin, top traders **adding** longs (market_read §1e) — squeeze risk the 6 Dec ticket did
not carry.

### The 23 Nov loss — exact geometry, and a correction to the brief's phrasing

The brief says "stop swept below the double top." **The folder does not show a double top.**
`LOSS-3.40%_2026-11-23T1054Z_ZECUSDT` was a **44h post-flush coil 772–804** with repeated
upper-wick rejections (804.91 on 22 Nov 12:00Z; 24h high 816.00 rejected at 09:00Z). The ticket:
SHORT LIMIT 795 inside the coil, SL 822 "above the morning 816.00 wick" — but **below the 5d VWAP
828.03 and 7d VWAP 853.09** (the folder's own stage-2 numbers). What happened, from
`outcome_candles.csv` (854 × 5m):

- fill 795 at **11:35Z**; pre-exit MFE 783.68 (+1.42%) at 12:45Z;
- **SL 822 tagged at 13:55Z** on a 5m bar O 792.73 / H 846.14 — a violent sweep bar;
- peak **902.40 at 14:25Z** (the 5d/7d VWAP shelf sweep);
- reversal straight down through TP 765 at **24T01:40Z**, window low **704.82**, expiry close
  724.08. The thesis paid +11.34% from entry — **without us**.
- The recap's counterfactual winner: SHORT STOP_MARKET 775 below the coil floor, TP 738 / SL 804
  = **+4.77% WIN**, never filled by the upper wick.

### Does tonight's "SL above 836.22 only" reading match the record?

**Partly — it is the sweep-proof application of the record's principle, not the only placement
the record supports.**

1. The 23 Nov mechanism (SL below an **upper VWAP shelf**) **does not reproduce tonight**: every
   measured VWAP (12h→7d, both venues) is ≤812.6 and the 5d/7d sit *below* the coil floor
   (stage-2 VWAP answer; market_read §1c, exact agreement 777.03/751.28). There is no upper VWAP
   shelf to sweep into.
2. What transfers is the deeper lesson: the 23 Nov sweep ran to **902.40**, far above the 816
   wick the SL leaned on — **an SL must sit above the demonstrated sweep range, not above the
   last polite rejection.** Tonight's demonstrated range is 816–835.57 (17:00–19:00Z completed
   closes above the shelf) with **0.0% coil volume accepted above 836.22**. So "above 836.22"
   is exactly the record's principle applied to tonight's tape.
3. But the record does **not** say "only above the double top": the **24 Nov winner's SL 772 sat
   +4.5% above a breakdown entry**, above post-breakdown structure (12h VWAP + the 771.19 high),
   not above any absolute ceiling — because a breakdown stop **never fills during the upper
   sweep**. The two record-consistent shapes are:
   - **(a) retest/near-market offer + wide envelope above the ceiling** (6 Dec shape);
   - **(b) breakdown STOP_MARKET below 787.14 + SL above the reclaim structure** (24 Nov / 23 Nov
     C2 shape) — carrying the freshness lesson (18 Dec) and the late-trigger lesson below.
4. **ATR arithmetic (input, not a decision).** The record's own stop standard — the 2025Z TAO
   tree's requirement *"stop at least 1×ATR(1h) outside the level that falsifies the read"* —
   applied to a falsifier at 836.22 with fresh 1h ATR **11.71** puts a sweep-proof SL near **848**
   (above the 844.40 ceiling too). market_read's **838.50** option is only 2.28 pts = **~0.19
   ATR** above 836.22 — the same sub-ATR cushion the scorecard flagged on TAO (§4). From an 817
   offer: SL 848 / TP 743 → R:R ~2.4; from a 786.50 breakdown: SL 848 → R:R ~0.71 to 743. The
   tension is real and priced; the director chooses.

**Late-trigger lesson for shape (b) (n=3, anecdote, identical sign):** BNB
`EXPIRED-1.70%_2026-11-28T0957Z` (24h unfilled → fired into a defended base, MFE +0.31%), SOL
`EXPIRED-0.12%_2026-12-06T2012Z` (14h55m late, MFE +2.25% vs a 9.52% target — "a trigger that
waits 15h has already lost its catalyst"), ZEC `LOSS-4.76%_2026-12-18T1037Z` (2.5 days late).
And `EXPIRED_2026-12-16T0951Z_ZECUSDT`: the resting 592 stop was cancelled when its **own SL 623
printed first** — a price-event cancel. That recap's archive claim (untouched orders whose SL
printed first later filled and lost **6/8, −5.77R**; whose SL never printed won **3/4, +4.68R**)
is cited as the folder's own count, not re-derived here. If 836.22 prints while a breakdown order
rests, the setup is void before the entry fills.

---

## 2. Q2 — entry-shape buckets across all 109 folders: re-derived, stage 1 verified

Counting rule: folder status × `trade.toml` entry type; "filled" = WIN/LOSS/EXPIRED±% (or
`fill_price` present); the commented-toml `EXPIRED+3.95%_2026-10-18T1535Z_ASTERUSDT` (LONG LIMIT)
counts as LIMIT. PENDING excluded from resolved buckets.

| Bucket (resolved) | n | W | L | EXPIRED± | bare EXPIRED | Fill rate | Win among fills |
|---|---|---|---|---|---|---|---|
| **LIMIT** | **66** | 14 | 31 | 5 | 16 | **50/66 = 75.8%** | **14/50 = 28.0%** |
| **STOP_MARKET** | **37** | 12 | 9 | 5 | 11 | **26/37 = 70.3%** | **12/26 = 46.2%** |
| MARKET | 2 | 2 | 0 | 0 | 0 | 2/2 | 2/2 — **anecdote, n=2** |

Stage 1's "LIMIT n=66 76% fill 28% win; STOP_MARKET n=37 70% fill 46% win" **verified to the
rounding**. Never-filled: LIMIT 16/66 = 24.2%, STOP_MARKET 11/37 = 29.7% — both buckets miss
~1 in 4. Side splits (resolved): LIMIT SHORT n=35 (fill 71.4%, win 28.0%); LIMIT LONG n=30
(fill 80.0%, win 29.2%); STOP_MARKET SHORT n=27 (fill 77.8%, win 38.1%); STOP_MARKET LONG n=10
(fill 50%, win 80% — n=5 fills, anecdote). The stop bucket's edge among fills is real on this
record but pays taker fees + slippage the ticket's R:R does not show (manual stage 4).

### Passive SELL limits above the market — the inverse of the TAO deep-bid miss

Resolved SHORT LIMIT offers above the placement-candle open: **n=33**, split by distance:

| Distance above market | n | Filled | Fill rate | Wins among fills |
|---|---|---|---|---|
| ≤1.0% | 20 | 19 | **95.0%** | 6 |
| 1.0–1.5% | 3 | 1 | 33.3% | 0 |
| >1.5% | 10 | 4 | **40.0%** | 1 |

**The symmetry is real: deep offers miss just like deep bids.** And the ZEC-specific deep offers
went **0/2 while the market fell without us**:
- `EXPIRED_2026-10-28T0840Z_ZECUSDT`: offer 1332 (+1.15%); window high 1320.88, **0.83% short**;
  price fell through TP 1310 to 1234.25. Recap: "the entry required the sweep while the re-anchor
  note said the failed probe strengthens the fade" — the entry must not require the probe.
- `EXPIRED_2026-12-14T1042Z_ZECUSDT`: offer 729 (+2.62%); highest high in 94.1h was **712.40**;
  TP 700 printed **2h after placement**; the move ran 5× the TP distance to 593.69. Recap lesson:
  *"where the level is 2%+ from spot and the LTF is not bouncing, the same geometry exists at the
  near side"* (710.36 was tradeable with 0.4% overhead risk).

**Retest offers that FILLED (precedents):** all three ZEC winner offers (+0.19/+0.5/+0.76%,
fills in 9/10/22 min), SOL 25 Dec (+0.82%, ~1h), and — the deep ones — HYPE
`WIN+6.27%_2026-12-20T1004Z` (+2.61%, filled 10h later **into a rally**), HYPE
`LOSS-3.43%_2026-11-21T1042Z` (+2.2%), UNI `EXPIRED+1.73%_2026-10-26T0903Z` (+1.7%), ETH
`LOSS-1.08%_2026-10-18T1703Z` (+1.64%). Deep offers fill when the tape bounces, not because the
level is right — n=4, anecdote.

**Sequence gate** (`EXPIRED+1.14%_2026-10-19T1143Z_ZECUSDT`): the +0.2% offer filled 14:45Z but
the favourable extreme 1110.79 printed **14:00Z, 45 min before the fill**; post-fill MFE only
+3.18%, TP never printed, banked drift. If a retest offer fills after the down-leg already
printed, reprice P(TP|fill) far down.

**Tonight's arithmetic input:** an **817 retest offer is +1.78% above 802.7** — in the >1.5% band
(4/10 filled, anecdote) where ZEC's own deep offers are 0/2; the 22:16/22:20Z bounce to 811.68
already failed and the 808–814 ask walls cap (market_read §1d). A ≤1% near-market offer (the
95%-fill band) sits ~803–811 — below the shelf, inside the coil: the 23 Nov inside-coil shape,
which then needs the sweep-proof envelope. The tension is stated, not resolved here.

---

## 3. Q3 — correlated shorts: what exactly died in one bar, and what it prescribes

**Verified from both folders' `outcome_candles.csv`:** `LOSS-1.54%_2026-12-23T0936Z_BTCUSDT` and
`LOSS-2.34%_2026-12-23T0901Z_BNBUSDT` — both SHORT STOP_MARKET, placed 23 Dec 09:37:44Z /
09:08:57Z, filled on the coil-floor break at **13:00Z (46,900)** / **14:00Z (448.0)**. MFE
**+1.68%** (BTC, 46,110.6 at 15:00Z) / **+0.59%** (BNB, 445.38 at 15:00Z — *the entire favourable
excursion was one hour*). Then drift up, and **both stops printed in the SAME 24 Dec 05:00Z 1h
bar**:

- BTC: O 47,176 / H **47,880** / L 47,153.8 / C 47,720.1 → SL 47,620 touched (−1.54%).
- BNB: O 454.02 / H **458.73** / L 453.49 / C 457.60 → SL 458.5 touched (−2.34%).

One impulse, two tickets, **−3.88% gross combined = one bet, not two** (BTC recap lesson 1).
Three hours later BTC printed 48,277. The BNB recap adds the stop-placement autopsy: its SL sat
**0.34 ATR (1.77 pts, ATR14 5.24) above the last post-fill high 456.73** — "not an invalidation";
the 05:00Z bar traded 2.0 pts above that high with no change in the level structure.

**Prescriptions for adding a ZEC short (beta 1.56, r 0.935 today — market_read §3b) to the live
BTC short:**
1. **Size ONE macro exposure.** ZEC adds ~1.56× BTC-equivalent delta on the *same* falsifier
   (BTC 49900 reclaim that holds / close above 50666.6). Taking ZEC and SOL both is not
   diversification either (r 0.749 72h / 0.897 today; SOL is the most BTC-synced, r 0.892).
2. **The pair dies together in one bar if the market reclaims** — that is the 24 Dec 05:00Z
   shape, and the live BTC short's falsifier is ZEC's market-wide falsifier (both IDEA trees say
   so).
3. **A ZEC SL inside the reclaim noise (sub-ATR above the sweep high) is the BNB defect
   repeated** — see §1's 838.50 = 0.19 ATR arithmetic.
4. **"MFE all in the first hour = sweep, not trend"** (BNB lesson 1) is the tell to watch on any
   breakdown fill tonight.
5. Fresh tape (23:10Z): BTC 22:00Z **completed close 49,547.7 < 49,900** — the third reclaim
   (22:16Z wick 49,906.2) **failed on the close**; 23:00Z forming low 49,020.6, last 49,272.6.
   The macro premise is alive tonight — a timing fact, not a diversification argument. Note the
   difference from 23 Dec: ZEC coin-OI is **rising, not flat** (market_read §1e) — new positions,
   not exhausted covering; the squeeze fuel is present, not spent.

---

## 4. Q4 — TAO place decision: what the ATR-vs-stop record actually says

**The ticket as written** (`PENDING_2026-12-27T2150Z_TAOUSDT`): LONG LIMIT 181.2 / TP 190.0 /
SL 178.4, R:R 3.14, never placed (cycle-002 signature failure; venue_audit confirms no such order
ever existed; signed calls work this run). Falsifier: 1h close below 179.5.

**The cushion, priced against the record's own standard.** The 10:00Z research_log measured
**ATR14(1h) = 2.28 pts (1.23%), falling** as the spike bars leave the window. SL 178.4 is
**1.1 pts below the 179.5 invalidation = 0.48 ATR**, and **1.2 pts below the 179.58 retest low =
0.53 ATR**. The record has rejected exactly this cushion **twice**, and paid for it twice more:

1. `EXPIRED_2026-12-26T2025Z_TAOUSDT/decision_tree.dot`: requirement (0) *"stop at least 1×ATR(1h)
   outside the level that falsifies the read"* flagged **LONG LIMIT 181.0 / SL 175.9 as
   CONTRADICTED** — the stop sat 0.2 under the 177.18 shelf floor = **0.07 ATR**.
2. Same tree, AVAX node: **tighten-to-5.66 contradicted twice** — day low 5.684, ATR ~0.05, so
   5.66 is "inside one hour of noise — the exact mistake the record keeps paying for."
3. `LOSS-2.34%_2026-12-23T0901Z_BNBUSDT` recap: SL **0.34 ATR** above the post-fill high swept in
   one bar — "not an invalidation."
4. `LOSS-2.88%_2026-12-18T1012Z_SOLUSDT` recap: SL **0.2% above the swing high 56.82**, JEV-flagged
   "not an invalidating level"; the 16:00Z bar took out 56.82 and 57.20 in one hour.
5. `WIN+3.26%_2026-12-25T2050Z_SOLUSDT` recap: the 61.90 trail sat **0.07 above the highest print
   of the whole trade**; the 1×ATR-outside-the-swing stop was 62.18; it survived **by luck** and
   the recap books it as luck.

**The three options, as the record prices them (no decision here):**
- **Place as written (181.2/190/178.4):** contradicts the record's own ≥1×ATR standard and the
  two named rejections; a wick to 178.4 without a close below 179.5 stops the position **without
  falsifying the read** (scorecard §6). Note the sequence: book_review (22:28Z) recommended
  PLACE AS WRITTEN *before* the scorecard (~22:45Z) named the cushion — the two reads of this run
  disagree, and the director should see both.
- **Widen the stop before placement — a NEW decision, to be recorded as such.** The record's
  standard puts SL ≤ 179.5 − 2.28 = **177.22** (falsifier anchor); the 2025Z ticket's structural
  anchor (1×ATR under the 177.18 shelf floor, then ATR 2.91 → SL 174.3) would today be
  177.18 − 2.28 = **174.90**. R:R consequences: SL 177.2 → (190−181.2)/(181.2−177.2) = **2.2**;
  SL 174.9 → **1.40**. Caveat: 177.22 sits 0.04 above the 177.18 shelf floor itself — a wick
  through the floor tags it; the deeper anchor is the 2025Z shape. ATR is falling, so the cushion
  in ATR terms improves if the drift continues — that is a forecast, not a fact.
- **Skip:** the mandate permits absence; the 2025Z do-nothing override ("the run must leave a
  ticket") is the scorecard's named process defect (n=3 pattern). Against skipping: the read is
  intact, the entry-depth fix is the record's own lesson applied, and an unplaced ticket teaches
  nothing except another absence. The 1000Z pre-written conclusion ("if the third bid misses
  while 189.5 prints, change the entry SHAPE") is **half-fired**: the third bid missed (low
  183.70) but 189.5 did not print (189.35, 0.15 shy) — and the 181.2 bid *is* the shape fix (bid
  above the retest low, not under it).

**The fresh tape changes the timing question, not the stop question.** Verified 23:10Z fetch:
the **22:00Z bar finalized O 183.78 / H 184.20 / L 181.67 / C 181.69** — the drift leg the
forecast drew (182.67 → 181.2 by 28 Dec 00:00Z) **has started, on schedule**, on thin volume
(72.7 contracts vs 578 the prior hour — holiday tape). The 23:00Z forming bar printed **181.27 at
23:08Z** — the 181.2 paper bid is **still untouched, 0.07 pts away**; no 1m bar has traded ≤181.2
since place_at. Invalidation 179.5 is 2+ pts away; nothing is refuted. If the bid fills, the
record's execution lessons apply in full: bracket legs resting and verified **in the same read**
(AVAX 81 ms auto-spawn is the standard; BTC 15m33s / HYPE 5h09m53s naked and the TAO 1600Z
silently-dropped TP are the failures), and the margin check is real (USDT wallet −45.34,
available 566.55 — venue_audit D6). **The stop-cushion question is the one unpriced risk; the
record's answer is "widen (new decision, recorded) or accept the sweep risk explicitly in
writing or skip" — not "place as written and hope."** The decision and size are the director's.

---

## 5. Q5 — same-geometry forecast honesty: where past ZEC/SOL forecasts missed

Forecast rows of `graphpoints.csv` (rows after the folder time) against the
`outcome_candles.csv` that followed. Convention in the header; endpoint = last forecast row.
"Max |err|" is the largest absolute close-vs-forecast deviation over the checked rows.

| Folder | Endpoint fc → actual (err) | Max \|err\| | Where the reading missed |
|---|---|---|---|
| LOSS-3.40% 23 Nov ZEC | 765 → 724.08 (−5.35%) | 7.14% | **Path missed the sweep entirely** (17:00Z fc 788.2 vs actual 840.57, +6.64%); direction right, distance overshot |
| WIN+2.95% 19 Nov ZEC | 922 → 781.62 (−15.23%) | 25.65% | TP banked in 1h40m; the forecast's remaining 46h drew a bounce that never came — price collapsed to 679.66 |
| WIN+4.54% 24 Nov ZEC | 705 → 746.84 (+5.93%) | 9.44% | TP in 6h; the 26 Nov squeeze to 788.78 was not in the path |
| WIN+5.76% 26 Nov ZEC | 703 → 733.24 (+4.30%) | 7.13% | TP in 5h05m; expiry-window bounce not in path |
| WIN+8.90% 6 Dec ZEC | 743.8 → 758.21 (+1.94%) | 5.67% | **Path missed the +5.2% counter-spike** (07T09:00Z fc 772 vs 815.76); TP printed ~8h early; the SL envelope, not the path, absorbed the miss |
| EXPIRED 14 Dec ZEC | 697 → 639.07 (−8.31%) | 15.72% | Direction right, **distance badly undershot** (move ran 5× TP); entry never filled |
| EXPIRED 16 Dec ZEC | 568 → 665.0 (+17.08%) | 19.18% | **Direction wrong** (the 18–21 Dec squeeze); cancelled on the SL print |
| LOSS-4.76% 18 Dec ZEC | 585 → 668.78 (+14.32%) | 19.52% | Steady-drift path; actual rallied to 708.97 first; endpoint LEVEL nearly printed (588.71) but **48h late**, then squeeze — timing/freshness |
| WIN+4.31% 25 Dec ZEC (LONG) | 844 → 804.53 (−4.68%) | 4.68% | Dip-then-climb shape right; **the level itself one shelf too high** — 836.22/835.57 rejected twice, 844 never printed |
| WIN+3.26% 25 Dec SOL | 59.45 → 59.80 (+0.59%) | 2.47% | **Endpoint to the tick** (low touched 59.45 twice); fill 5h early, TP 1h early; **path wrong — 22 of 28h in a 59.6–60.6 band** |
| LOSS-2.88% 18 Dec SOL | 52.0 → 56.94 at exit (+9.5%) | 9.61%* | **Direction wrong after fill** — shelf reloaded; 15:00Z close reclaimed the ceiling one candle after fill (*post-exit rows fall back to last close) |
| LOSS-2.63% 19 Dec SOL (LONG) | 62.95 → 58.77 (−6.64%) | 6.64% | Box read as continuation was a top; MFE +4.50% gave back; the book's three longs topped in consecutive hours |
| LOSS-1.45% 4 Nov SOL (LONG) | 99.2 → 89.34 (−9.94%) | 10.54% | Direction wrong |
| EXPIRED-0.12% 6 Dec SOL | 54.2 → 59.32 (+9.45%) | 9.45% | 9.5% continuation target needed a catalyst in-window; pre-FOMC compression; trigger fired 14h55m late into a defended base |
| EXPIRED 2 Nov SOL | 94.7 → 93.07 (−1.72%) | 4.52% | Direction right; the +1.98% deep offer never filled |
| EXPIRED 28 Oct ZEC | 1313 → 1253.52 (−4.53%) | 4.72% | Direction right; offer +1.15% missed; entry required a probe the tape refused |
| EXPIRED+1.14% 19 Oct ZEC | 1106.4 → 1142.63 (+3.27%) | 4.20% | **Sequence**: favourable extreme 45 min before fill; second leg never came |

Context (live book, from book_review + this pass's fetch): the live BTC short's forecast missed
its TP-by-27T00:00Z row outright (48,300 forecast vs 49,211.6 actual; TP never printed), and the
TAO 1600Z/2025Z/1000Z forecasts all had the **endpoint right and the sequence inverted** (target
in 3h vs a 26h path; rally first, no dip). The TAO 2150Z drift forecast is the first in this
streak whose **timing is occurring as drawn** (22:00Z close 181.69).

**Systematic signature — where this desk's reading misses:**
1. **Direction** is usually right when anchored to fetched structure; the outright direction
   misses (ZEC 16 Dec, SOL 18/19 Dec, SOL 4 Nov) were all fades of squeezes or boxes read as
   continuation.
2. **Timing/sequence** is the most common miss: passive orders needing a retest the tape refuses
   (3 TAO + AVAX + ZEC 28 Oct/14 Dec/2 Nov), favourable extremes predating fills (19 Oct), and
   steady-drift paths that pay in 2 hours after 22 hours of nothing (SOL 25 Dec) — or arrive in
   3h against a 26h path (TAO 1600Z). **"The endpoint is the forecast; do not size, trail or
   abandon on the path."**
3. **Distance**: the final forecast step sits one shelf too far (844, 585, 1105, 54.2) or badly
   undershoots a trending move (14 Dec, 19 Nov). Interior targets (0.72–0.73×, VWAP magnets)
   banked every ZEC short win.
4. **The level itself**: SLs inside noise/sweep range (23 Nov 822, 18 Dec SOL 57.20, BNB 458.5,
   TAO 178.4 as written) are the record's most expensive recurring defect; TPs above a
   twice-rejected shelf (844) or under a prior floor (585) miss by inches.

For tonight's forecast rows: draw the path, but the bracket must survive the coil's demonstrated
two-way range **787–836** without leaning on the path; an interior TP inside the 738–743
structure and an SL outside the demonstrated sweep range are the record-consistent anchors.

---

## 6. Cohort + strategies read-through (reference, never a signal)

`reference/trades_100pct_nolosspct.csv`: **4,064 rows / 33 addresses**, 5 Nov – 25 Dec 12:01Z,
selected on a **100% win rate** — it shows what worked and cannot show what fails. Computed this
pass: **ZEC n=1,222** (1,195 long / 27 short; median gain 0.500%, median hold **10 min** — scalps,
not this 24–36h horizon; the 27 shorts: median +1.3%, hold 34 min). **SOL n=54** (43L/11S, median
0.964%, 240 min). **TAO n=81, ALL long** (median 1.797%, 492 min — the closest horizon analog to
the live TAO ticket, but the cohort ends before the 26 Dec breakout). HYPE n=1,170, BTC n=171
(per book_review's stage-0b). Nothing in it decides anything; watchlist only.

`strategies.md` read in full. Relevant cautions, none of them rules: setup 6 (wick catch) needs a
**cascade AND a verified persistent wall** — tonight's 788.8 $996k bid wall is a single unverified
snapshot (persistence not checked, stage-2 log), and "nothing behind the spike means nothing stops
it" cuts both ways for the 770–787 air pocket; setup 1's break condition ("the move does not
exhaust") is the named risk of fading a squeeze that has not printed a daily lower high; setup 5
(funding spread) is **not established** — the cross-venue comparison shows a neutral pin, not a
dislocation (stage-2). The ticket is always one entry, one TP, one SL; the shape is stage 4's.

---

## 7. Record defects + corrections found this pass (named, not smoothed)

1. **`EXPIRED_2026-12-16T0951Z_ZECUSDT` has no `review.md`** (recap.md present). record-format
   requires both on terminal folders. Flagged, not repaired — non-goal: no terminal-folder edits.
2. **Stage-2's "finalized" 22:00Z closes were read before the bar closed.** The 22:58:32Z
   re-fetch preceded the 22:59:59.999Z closeTime by 88s. Final closes (23:10Z fetch): **ZEC
   804.78** (not 804.44), **SOL 60.10** (not 60.03). VWAP inputs shift <0.05%; the no-upper-shelf
   answer is unchanged. Corrections appended to both IDEA logs; old lines stand.
3. The brief's **"23 Nov stop swept below the double top"** phrasing does not match the folder:
   it was a coil 772–804 with upper-wick rejections; the sweep mechanism was the upper VWAP shelf
   828–853. Corrected in §1 and in the ZEC append; the lesson transfers by mechanism, not shape
   name.
4. Carried from the scorecard (not re-litigated): stale trade.toml on the ZEC/SOL 25 Dec winners,
   the discarded ZEC amendment reasoning, the unrecorded ~18:59Z pulls, the ZEC review's
   fill-candle misstatement (fill was 26T04:00Z, not the placement candle — this pass's
   first-touch scan of `WIN+4.31%_2026-12-25T2050Z_ZECUSDT/outcome_candles.csv` confirms the
   first 793 touch is the 26T04:00Z candle).

---

## 8. Handover to stage 4 (the director's, with the risk manager)

The record's evidence, with sample sizes attached — **no recommendation, no decision:**

- **ZEC SHORT n=10 (4W/2L resolved directional n=6 — anecdote, uniform sign):** winners =
  near-market offers ≤0.76% or confirmed breakdown stops; SL above the wick envelope/VWAP
  shelf/post-breakdown high, volatility-scaled; interior TPs. The 6 Dec same-shelf/same-target
  win used a **7.9% envelope** that absorbed a +5.2% spike. Tonight's sweep-proof SL is above
  **836.22** (0.0% acceptance above; today's sweep ran to 835.57); by the record's own ≥1×ATR
  standard that means ~**848**, not 838.50 (0.19 ATR). The 817 retest offer is a **+1.78% deep
  offer** (band fill rate 4/10, ZEC deep offers 0/2); a ≤1% offer fills ~95% but sits inside the
  coil (23 Nov shape) and needs the wide envelope. A breakdown stop under 787.14 carries the
  late-trigger decay (n=3) and the price-event cancel lesson.
- **Entry buckets (real samples):** LIMIT n=66 → 75.8% fill, 28.0% win among fills; STOP_MARKET
  n=37 → 70.3% fill, 46.2% win among fills, taker cost unpriced in R:R; MARKET n=2 anecdote.
- **Correlation (verified one-bar kill):** ZEC + live BTC short = one macro bet at ~1.56× beta;
  size once; the pair dies together on a reclaim; sub-ATR SLs are the BNB defect.
- **TAO:** the drift leg started on schedule (22:00Z close 181.69; 23:08Z low 181.27, bid
  untouched); the **only unpriced risk is the 0.48–0.53 ATR stop cushion**, which the record
  rejected twice and paid for twice more. Widen (a NEW decision, recorded as such; R:R 3.14 →
  ~2.2 at 177.2 or ~1.4 at 174.9), accept the sweep risk explicitly in writing, or skip. If
  placed: bracket resting + verified in the same read; margin check first.
- **Forecast discipline:** the endpoint is the forecast; the path is a second, usually-wrong
  forecast; interior TPs and envelope SLs are what converted this record's right reads into
  booked wins.

*Memory desk — read-only on the journal except the two IDEA research-log appends and this file.
Nothing placed, amended, canceled or renamed. Every finding above cites its folder and its
print; a bucket of four is called an anecdote wherever it appears.*
