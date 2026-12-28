# Stage 0 book review + Stage 0b registry — run 2026-12-28T0913Z (memory desk)

The desk that remembers. This run opened the cycle by walking every live folder against the
candles that followed and the venue's own answers. **All five live folders are now TERMINAL.**
The book is FLAT on the venue. One resting order remains (the ZEC entry) and is flagged for the
execution desk to cancel — this desk cancels nothing.

## Venue clock and fetch provenance

- Venue: Aster futures (`https://fapi.asterdex.com`), account `main` (alias `AuoCfWoCmYAuSg`).
- Director-verified run-start clock: BTC futures ticker closeTime **1798449220400 =
  2026-12-28T09:13:40Z**. The spot exchangeInfo `serverTime` is stale (shows Dec 24) and was NOT
  used. This desk's own fetch-moment clock readings (futures ticker/24hr closeTime, one per symbol):
  BTC 1798449453750 = 09:17:33.750Z; HYPE 1798449458900 = 09:17:38.900Z; AVAX 1798448746350 =
  09:05:46.350Z (stalest); TAO 1798449140650 = 09:12:20.650Z; ZEC 1798449466950 = 09:17:46.950Z.
- Fetch window: batch A (public klines + tickers + premiumIndex) 09:17:47–09:17:52Z; batch B
  (signed balance/positions/openOrders/get_order/strategy/userTrades) 09:17:52–09:17:56Z;
  follow-up (orphan-leg get_order, income, AVAX/HYPE 1m) 09:20:41–09:20:43Z. Shell clock bracket
  09:17:21Z → 09:20:43Z. Raw payloads + per-call ledger: `artifacts/stage0_book_scratch/`
  (`fetch_log.json`, `fetch_log2.json`). All calls GET / read-only. **No venue state was changed:
  nothing placed, amended, canceled, transferred; no setting changed.**
- Grading per `agent/trading-manual/record-format.md`: LIMIT fills on touch; the fill candle counts
  SL only; a candle touching both TP and SL is a LOSS; TP/SL fill at their LEVEL when touched; walk
  runs from the candle overlapping `place_at` to the last available candle. The 28 Dec 09:00Z bar
  was FORMING at fetch in every walk — included and flagged; close-based checks use completed bars.

## Verdicts — five terminal folders, five renames, review.md + recap.md on each

| Folder (renamed) | Side/type | Entry | TP | SL | Verdict | Grade |
|---|---|---|---|---|---|---|
| WIN+3.21%_2026-12-25T2050Z_BTCUSDT | SHORT LIMIT | 49900 | 48300 | 50720 | TP FILLED on venue | **WIN+3.21%** |
| LOSS-0.58%_2026-12-25T2050Z_HYPEUSDT | LONG LIMIT | 68.7 | 70.9 | 68.3 | SL FILLED on venue | **LOSS-0.58%** |
| LOSS-2.76%_2026-12-26T0300Z_AVAXUSDT | LONG LIMIT | 5.79 | 6.06 | 5.63 | SL FILLED on venue | **LOSS-2.76%** |
| LOSS-1.55%_2026-12-27T2150Z_TAOUSDT | LONG LIMIT (PAPER) | 181.2 | 190.0 | 178.4 | SL touched on tape; venue flat | **LOSS-1.55% (paper)** |
| EXPIRED_2026-12-27T2239Z_ZECUSDT | SHORT LIMIT | 810.0 | 743.8 | 848.0 | never filled; miss condition satisfied | **EXPIRED (bare)** |

### 1. BTCUSDT — WIN+3.21% (TP filled; SL leg auto-expired, NO orphan)

- TP touch on candles: 28 Dec 04:00Z 1h bar low **48225.4** ≤ 48300; first 1m bar ≤ 48300 is
  **04:09Z** (O 48468.9 H 48468.9 L 48267.0 C 48404.8). No earlier bar touched it (02:00Z low
  48426.0, 03:00Z 48415.1). Feed: Aster fapi 1h/1m klines, fetched 09:17:47/09:17:49Z.
- TP fill on venue: orderId **35589290072** (BUY LIMIT 48300, reduceOnly, CONTRACT_PRICE,
  priceProtect=false) status **FILLED**, executedQty 0.010, avgPrice 48300.0000, updateTime
  1798430971150 = **2026-12-28T04:09:31.150Z** (get_order 09:17:54Z). Trade id 152918482,
  maker=true, commission 0, realizedPnl **+16.00000000 USDT** (userTrades 09:17:55Z; income
  tranId 90031152918482). Fill minute = touch minute.
- **SL leg check (the brief's CRITICAL item):** orderId **35589290073** (BUY STOP_MARKET 50720)
  status **EXPIRED**, executedQty 0, **reduceOnly=TRUE**, updateTime 1798430971150 — the SAME
  millisecond as the TP fill. The venue auto-expired the reduce-only stop when the position closed.
  openOrders BTCUSDT = **[]** (09:17:52Z); positionRisk BTC flat. **No leftover non-reduce-only BUY
  STOP, no orphan, nothing to cancel.** The concern is refuted by the venue's own answer.
- Grade: fill candle 25 Dec 21:00Z counts SL only (high 50060 < 50720). Walk max high 50409.2
  (27 Dec 17:00Z) < SL; TP first touched 28 Dec 04:00Z; no both-touch. (49900−48300)/49900 =
  **+3.2064% → WIN+3.21%** gross. Venue net +16.00 USDT (maker both legs); funding received at the
  00:00Z settle +0.01575829 (income tranId 897193629762319660).
- Falsifiers never fired: highest completed close 50183.7 < 50666.6; third 49900 reclaim failed on
  the 27 Dec 22:00Z close 49547.7 (the director's 23:37Z KEEP number); TP ~4.5h later. Post-exit
  the tape ran to 47659.2 (07:45Z 1m low), 1.33% below the exit.
- Own record after: BTCUSDT n=6, 2W/4L, −1.53% gross — an anecdote.

### 2. HYPEUSDT — LOSS-0.58% (SL filled; TP leg auto-expired, NO orphan)

- SL touch on candles: 28 Dec 05:00Z 1h bar low **68.168** ≤ 68.3; first 1m bar ≤ 68.3 is **05:17Z**
  (O 68.547 H 68.556 L 68.252 C 68.298). Feed: Aster 1h/1m, fetched 09:17:47/09:20:42Z.
- SL fill on venue: orderId **2946406531** (SELL STOP_MARKET 68.3, CONTRACT_PRICE,
  priceProtect=false, reduceOnly) triggered **2026-12-28T05:17:55.150Z**; 10 taker fills
  68.30000→68.25200, qty 7.27, quote 496.31244, **VWAP 68.268561**, realizedPnl −3.13656,
  commission 0.19852494, **net −3.33508494 USDT** (userTrades 09:17:55Z; income tranIds
  9437024501483–92).
- TP leg **2945264682** (SELL LIMIT 70.9, reduceOnly): status **EXPIRED**, executedQty 0,
  updateTime 1798435075150 = the SAME ms as the SL fill. openOrders HYPEUSDT = [] (09:17:53Z);
  position flat. No orphan.
- Grade: fill candle 26 Dec 04:00Z counts SL only (low 68.506 > 67.30 and 68.30). Walk max high
  70.65 (27 Dec 19:00Z) < TP 70.9 (missed by 0.25/0.35%); SL first touched 28 Dec 05:00Z; no
  both-touch. (68.3−68.7)/68.7 = **−0.5822% → LOSS-0.58%** at the SL LEVEL. Venue actual exit VWAP
  68.268561 = −0.6280% (slippage 0.0314/0.046% below stop); net with fees −3.335 USDT. Both recorded.
- Discretionary 68.50-close line never got ahead of the stop (last completed close before trigger
  68.742; the 05:00Z close 68.442 printed at 06:00Z, after the exit). Falsifier 1h close < 67.18
  never printed even post-exit. **Trail counterfactual:** original 67.30 stop would have been taken
  at 07:00Z (low 67.194) = −2.04%; the 26 Dec trail converted −2.04% into −0.58%.
- Own record after: HYPEUSDT n=5, 2W/3L, +3.65% gross — an anecdote.

### 3. AVAXUSDT — LOSS-2.76% (SL filled; TP leg auto-expired, NO orphan)

- SL touch on candles: 28 Dec 02:00Z 1h bar low **5.621** ≤ 5.63; first 1m CONTRACT touch of 5.63
  is **02:46Z** (low 5.6300 exactly); the MARK_PRICE trigger fired **02:51:30.200Z** (fill-minute
  1m bar O 5.628 H 5.628 L 5.621 C 5.621). The ~5-min contract→mark gap is workingType=MARK_PRICE
  doing what it says. Feed: Aster 1h/1m, fetched 09:17:48/09:20:42Z.
- SL fill on venue: orderId **1692305053** (SELL STOP_MARKET 5.63, MARK_PRICE, priceProtect=true,
  reduceOnly) triggered **2026-12-28T02:51:30.200Z**; 2 taker fills 1 @ 5.6240 + 34 @ 5.6210,
  qty 35, quote 196.7380, **VWAP 5.621086**, realizedPnl −5.91200, commission 0.07869520,
  **net −5.99069520 USDT** (userTrades 09:17:55Z; income tranIds 902907281137/138).
- TP leg **1692305023** (SELL TAKE_PROFIT_MARKET 6.06, MARK_PRICE, priceProtect=true, reduceOnly):
  status **EXPIRED**, executedQty 0, updateTime 1798426290200 = the SAME ms as the SL fill.
  openOrders AVAXUSDT = [] (09:17:53Z); position flat. No orphan.
- Grade: fill candle 26 Dec 03:00Z counts SL only (low 5.773 > 5.63). Walk max high since fill
  5.836 (27 Dec 18:00Z) < TP 6.06; SL first touched 28 Dec 02:00Z; no both-touch.
  (5.63−5.79)/5.79 = **−2.7634% → LOSS-2.76%** at the SL LEVEL. Venue VWAP 5.621086 = −2.9173%;
  net with fees −5.9907 USDT on the 35-unit remainder.
- **5.648 close line / horizon:** first completed close below 5.648 = 02:00Z close 5.635, printed
  03:00Z — AFTER the 02:51:30 stop exit (01:00Z close 5.667 still above). The discretionary line
  never got ahead of the bracket. Horizon 28 Dec 08:00Z passed at close 5.544; the forecast ladder
  missed at EVERY row. The terminal event is the SL touch, not the passed horizon — a folder never
  expires for being old. Whole-position net: −1.9310028 (halving) − 5.9906952 (stop) = **−7.9216980
  USDT**, plus funding paid 00:00Z −0.01997466 (income tranId 897193630139804460).
- Own record after: AVAXUSDT n=4, 0W/2L/2 bare EXPIRED, −6.81% gross — an anecdote; origin defect
  (no written reason at placement) is the lesson, in recap.md.

### 4. TAOUSDT — LOSS-1.55% (PAPER; gate applied; venue flat)

- **THE GATE PRINT AND BRANCH:** the 23:00Z bar close (prints 00:00Z) = **181.80** (1h kline
  O 182.06 H 182.70 L 179.11 C 181.80; cross-checked by aggregating the 60×1m bars of that hour —
  exact match). **181.80 ≥ 179.5 → the >=179.5 branch fires** (premise NOT refuted at the gate; a
  venue placement could be considered ONLY as a NEW stage-4 decision with SL 174.70, R:R 1.35).
  The <179.5 expiry branch did NOT fire. **Gate delay named:** due 00:00Z, applied this run 09:13Z
  (fetches 09:17–09:20Z) — **~9h13m late**; the pre-committed 00:00Z print is the gate moment, not
  a later price. Feed: Aster 1h/1m klines, fetched 09:17:48/09:17:49Z.
- **Paper walk:** fill 181.2 first touched 23:11Z (1m low 180.58; 33×1m bars ≤ 181.2 in the hour).
  Fill candle counts SL only: 23:00Z low 179.11 > 178.4 (no stop); TP 190 not printed in it (high
  182.70). After: TP 190 NEVER touched (max high 182.90; zero 1m bars ≥ 190). **SL 178.4 first
  touched 28 Dec 04:20Z** (1m O 178.56 H 178.56 L 178.36 C 178.44), inside the 04:00Z 1h bar (low
  177.69, close 179.01). No both-touch. Grade (178.4−181.2)/181.2 = **−1.5453% → LOSS-1.55%**,
  paper exit at the SL level 178.4, 04:20Z / 04:00Z bar.
- **Gate × grading interaction:** the gate kept the paper ticket alive at 00:00Z; the as-written SL
  took it out at 04:20Z, before any new stage-4 decision existed (this run is the first desk since
  the gate). Terminal by its OWN BRACKET, not the gate's expiry branch. The >=179.5 branch's
  pre-committed option (new venue ticket, SL 174.70 ONLY) is **MOOT** — no live paper ticket
  remains, so **nothing to flag for stage 4**. The idea's invalidation (1h close < 179.5) first
  printed on the SAME 04:00Z bar (close 179.01), after the SL touch — one event, the stop is the grade.
- **Counterfactual (record, not grade):** the alternative SL 174.70 would ALSO have been taken
  (07:00Z low 174.00) at −3.59% — the wider cushion would have lost MORE. Direction failure
  dominated the cushion debate; TAO last 175.44 sits below both stops. One instance, not a rule.
- **Venue flat re-confirmed:** positionAmt 0.0000 (positionRisk 09:17:52Z), openOrders []
  (09:17:53Z), userTrades [] since 27 Dec 22:00Z (09:17:55Z). No venue action, no execution flag.
- Own record after: TAOUSDT n=4, 0W/1L/3 bare EXPIRED — first TAO fill in the journal, and it lost.
  The "bids too deep" miss pattern is FIXED (the bid filled); the direction then failed. Anecdote.

### 5. ZECUSDT — EXPIRED (bare; miss condition satisfied; cancel flagged)

- **Venue state (read-only 09:17Z):** entry orderId **3045943463** (SELL LIMIT 810, qty 0.500)
  status **NEW**, executedQty 0 — UNFILLED (get_order 09:17:54Z). openOrders ZECUSDT = exactly that
  one entry (09:17:53Z); updateTime 1798441202650 = 07:00:02.650Z with status still NEW/executedQty 0
  — a timestamp update with NO fill (userTrades [] confirms); cause not diagnosed.
  get_strategy_open_order(OTOCO, **40103034**): WORKING; entry
  sub1 NEW; TP sub2 + SL sub3 **PENDING, orderId 0** — spawn-on-fill BY DESIGN, NOT missing legs
  (entry never filled, nothing due to spawn). userTrades ZEC since 23:00Z = []; position flat.
- **MISS-CONDITION JUDGMENT (delegated by s4_falsifier):** "if 787.14 breaks BEFORE any bounce to
  810 the offer misses while the move runs — next stage 0 EXPIRES naming the break." Walked the 1m
  tape since the 23:33Z break (fetched 09:17:49Z):
  - 787.14 broke **23:33Z** (1m low **785.55**) BEFORE any bounce to 810. **No 1m bar ≥ 810 since
    placement** — max high since the break **799.44 at 01:06Z**, 1.31% below the offer.
  - The break was RECLAIMED 23:34–23:36Z (closes 787.76/790.11/792.00) — as of last cycle the move
    had NOT run; judgment correctly deferred.
  - Since then the reclaim FAILED (max bounce 799.44/798.40, never near 808–814 supply); the
    **02:00Z hourly close 786.01** printed BELOW the floor; 05:00Z close 784.39; then the move RAN:
    06:00Z low 773.28, **07:48Z 1m low 766.44** = 2.63% below the floor, 5.38% below the offer,
    through the thin 770–787 book. SIX hourly closes below 787.14 since 02:00Z (02:00Z 786.01,
    then 05:00Z–09:00Z five in a row: 784.39/778.77/775.68/781.01/780.07 forming); the
    03:00Z/04:00Z relief bounces (closes 797.00/788.16, highs 798.40/796.94) stayed far below 810.
    Last 779.37 (ticker closeTime 09:17:46.950Z).
  - The forecast's bounce-to-810-by-02:00Z leg NEVER occurred; its break-by-07:00Z leg occurred
    EARLY. **Condition SATISFIED → EXPIRE bare, naming the 23:33Z break of 787.14 (785.55) and the
    run to 766.44 (07:48Z).**
- NOT a falsifier-stop: primary falsifier (1h close > 836.22) never printed; direction was RIGHT
  (price 30.63 below the offer; a fill would be +3.78% open). The miss is the ENTRY SEQUENCE — the
  priced miss the director accepted (s4_dissent: "a miss is mandate-permitted absence"), the 14 Dec
  / 28 Oct pattern. trade.toml UNCHANGED (no fill_price — never filled).
- Own record after: ZEC SHORT n=11, 4W/2L/1 EXPIRED+1.14%/4 bare EXPIRED; ZEC deep offers (>1.5%
  above spot) now 0/3 while the market fell without us — n=3, anecdote, uniform sign.

## Account snapshot — read-only, for the risk manager (09:17:52Z)

**The venue is FLAT: zero non-zero positions across all 654 symbols returned by positionRisk.**
Every live leg closed this window (BTC TP, HYPE SL, AVAX SL); TAO and ZEC were never filled.
crossUnPnl = 0 on every asset.

Balances (GET /fapi/v3/balance, 09:17:52Z; non-zero assets, verbatim):

| Asset | balance | crossUnPnl | availableBalance | maxWithdrawAmount | updateTime (UTC) |
|---|---|---|---|---|---|
| USDT | **−38.65258857** | 0 | **703.58017815** | 0 | 2026-12-28T05:17:55.195Z |
| USDC | 700.00000000 | 0 | 703.05736668 | 700.00000000 | 2026-08-27T15:40:12.566Z |
| USDF | 84.31414004 | 0 | 703.58017815 | 84.31414004 | 2026-12-24T07:25:49.673Z |
| USD1 | 38.94721250 | 0 | 696.66295764 | 38.94721250 | 2026-12-16T03:01:30.254Z |
| ASTER | 0.00002313 | 0 | 1510.84857980 | 0.00002313 | 2026-01-29T20:18:55.112Z |

- **Equity (sum of the four stable wallet balances, no FX conversion applied):**
  −38.65258857 + 700 + 84.31414004 + 38.94721250 = **784.60876397 USDT-equivalent**.
- **Available margin (USDT): 703.58017815.** The USDT wallet is still NEGATIVE (−38.65) with
  positive availableBalance and 700 USDC held — the same multi-asset character as last cycle's D6
  (was −45.34 wallet / 566.55 available at 22:20Z). Multi-asset mode NOT re-queried this run.
- Open positions: NONE. (Last cycle's three — BTC −0.010@49900, HYPE +7.27@68.7, AVAX +35@5.79 —
  all closed; entry/mark/uPnL no longer applicable, venue flat.)

**Income reconciliation (GET /fapi/v3/income, since 27 Dec 22:00Z, fetched 09:20:42Z):**
REALIZED_PNL **+6.95144** (BTC +16.00, HYPE −3.13656, AVAX −5.912) + COMMISSION **−0.27722014**
+ FUNDING_FEE **+0.01576741** = **+6.68998727 USDT**. USDT wallet −45.34257584 (22:20Z) →
−38.65258857 (09:17Z) = **+6.68998727 — exact to the digit.** Funding detail: 00:00Z BTC
+0.01575829 / AVAX −0.01997466 / HYPE +0.00424768; 04:00Z HYPE +0.01573610.

## EXECUTION FLAGS (explicit; this desk performs NO venue writes)

1. **ZEC — CANCEL REQUIRED.** Entry orderId **3045943463** / strategyId **40103034**
   (clientStrategyId ZEC-20261227T2239Z, OTOCO WORKING) rests unfilled 3.9% above market; the
   folder is EXPIRED by its miss condition. Execution desk to cancel the entry (which should
   dissolve the OTOCO; TP/SL sub-orders are PENDING orderId 0) and VERIFY post-cancel:
   openOrders ZECUSDT = [] and strategy no longer WORKING (get_strategy_history_order). Stale-trigger
   risk: a later bounce to 810 would fill inside possibly-reclaimed structure (18 Dec / 16 Dec lessons).
2. **BTC SL leg 35589290073 — NO ACTION.** Verified EXPIRED, reduceOnly=true, executedQty 0,
   auto-expired at the TP fill (04:09:31.150Z). Not resting, not an orphan, cannot open a long.
3. **HYPE TP leg 2945264682 — NO ACTION.** EXPIRED, reduceOnly=true, auto-expired at the SL fill
   (05:17:55.150Z). Not resting.
4. **AVAX TP leg 1692305023 — NO ACTION.** EXPIRED, reduceOnly=true, auto-expired at the SL fill
   (02:51:30.200Z). Not resting.
5. **Missing protective legs — NONE.** ZEC's TP/SL are PENDING-by-design (spawn on entry fill); the
   entry never filled, so nothing was due to spawn. All other symbols flat with openOrders [].
6. **TAO — NO ACTION.** Venue flat, nothing resting, paper grade only. The gate's >=179.5 new-ticket
   option (SL 174.70) is moot — the paper ticket stopped out; nothing to place or flag.

**Net: one cancel needed (ZEC entry/strategy). No orphan legs, no missing protective legs, no other
venue action.** openOrders confirmed [] on BTC/HYPE/AVAX/TAO; ZEC holds only the flagged entry.

## Book as it stands

110 folders total: **0 PENDING, 29 WIN, 43 LOSS, 38 EXPIRED** (28 bare + 10 ±%). Five folders
terminated this run (1 WIN, 3 LOSS, 1 bare EXPIRED); review.md + recap.md written on each; all five
renamed per grammar; outcome_candles.csv refreshed/created on all five. The venue is flat with one
resting order flagged for cancel. Realized this window +6.69 USDT net (the BTC win outweighed the
HYPE+AVAX stops); the TAO loss is paper (no venue PnL) and the ZEC miss is absence (no PnL).

## Stage 0b — trader registry (reference only; writes nothing, decides nothing)

Read: `registry/traders_top10.json` (updated **2026-12-25T20:16:36Z** — ~2.5 days stale at this
run), `registry/audit.log` (two identical refreshes 34s apart on 25 Dec, no ranking change,
graveyard empty), `agent/trading-manual/reference/trades_100pct_nolosspct.csv` (4,064 rows, 33
addresses; max entry 25 Dec 11:52:22Z, max exit **25 Dec 12:01:17Z**). The cohort was selected on a
100% win rate: it shows what worked and cannot show what fails. No number in it decides anything;
no refresh required or performed.

Relevant to the symbols that just resolved (cohort stats re-derived this run, sample sizes attached):
- **ZEC**: n=1,222 (1,195 long / 27 short), median gain 0.500%, median hold 10 min — scalps, not the
  24–36h horizon the expired ticket traded. Rank-1 0x7ca83c86 is ZEC-only (954 trades). The cohort
  ends 25 Dec 12:01Z and says NOTHING about the 27–28 Dec breakdown the miss condition judged.
- **HYPE**: n=1,170 (1,169 long / 1 short), median 0.849%, hold 123 min. The stopped ticket's +2.84%
  MFE was ~3.3x the cohort median; the cohort's HYPE gains are small and fast — reference, not a ceiling.
- **BTC**: n=171 (122 long / 49 short), median 0.865%, hold 173 min. Cohort BTC shorts exist (49) but
  long-only top addresses dominate — no support either way for the short that won; watchlist only.
- **TAO**: n=81, ALL long, median 1.797%, hold 492 min (~8h). Most recent cohort TAO entries 24 Dec
  18:30/18:40Z longs held 791 min (+0.83%/+1.60%) — BEFORE the 26 Dec expansion; says nothing about
  the 27–28 Dec failed breakout the paper ticket graded.
- **AVAX**: n=1 in the whole cohort (a 5-min +0.43% scalp by rank-2 on 16 Dec). Evidence: none — thin
  data. The cohort cannot inform the AVAX leg.
- For any later candidate search: cohort activity concentrates in ZEC (1,222) and HYPE (1,170); zero
  cohort entries after 25 Dec 12:01Z. Anything found on these symbols is a watchlist entry, never a
  signal. The registry is stale relative to tonight's tape and was not refreshed (non-goal).

## Files written this run

- `trades/WIN+3.21%_2026-12-25T2050Z_BTCUSDT/` — outcome_candles.csv (62 rows), research_log append,
  review.md, recap.md; renamed from PENDING.
- `trades/LOSS-0.58%_2026-12-25T2050Z_HYPEUSDT/` — outcome_candles.csv (62 rows), research_log append,
  review.md, recap.md; renamed from PENDING.
- `trades/LOSS-2.76%_2026-12-26T0300Z_AVAXUSDT/` — outcome_candles.csv (55 rows), research_log append,
  review.md, recap.md; renamed from PENDING.
- `trades/LOSS-1.55%_2026-12-27T2150Z_TAOUSDT/` — outcome_candles.csv (13 rows), research_log append,
  review.md, recap.md; renamed from PENDING.
- `trades/EXPIRED_2026-12-27T2239Z_ZECUSDT/` — outcome_candles.csv (11 rows, CREATED), research_log
  append, review.md, recap.md; renamed from PENDING.
- This report. No trade.toml level amendments anywhere; no fill_price added (ZEC never filled; TAO's
  paper fill_price was already present from the director's signed update). No venue writes.
