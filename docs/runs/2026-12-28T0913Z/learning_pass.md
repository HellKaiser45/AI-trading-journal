# Learning pass — run 2026-12-28T0913Z (memory desk · stage 3)

**Desk:** memory desk — the record's grader of its own forecasts. **Written:** 2026-12-28T10:18Z
(shell clock). **Companion to:** `book_review.md` (stage 0, all five live folders terminal, venue
FLAT), `stage1_candidates.md` (the two survivors), `market_read.md` (market desk, postscript 10:03Z),
the stage-2 appends in both IDEA folders, and this pass's appends to
`trades/IDEA_2026-12-28T0941Z_ZECUSDT/research_log.txt` and
`trades/IDEA_2026-12-28T0941Z_SOLUSDT/research_log.txt` (append-only; old lines stand).

**Subjects:** today's two candidates — ZECUSDT SHORT retest of the broken 787.14 coil floor, and
SOLUSDT SHORT retest of the broken 59.38 floor. Both are broken-floor retests in a trending risk-off
flush whose overnight cascade (04:00–08:00Z) has already printed; the bounce is short-covering, not
new-long demand (market_read §3/§6).

**Scope / non-goals:** put the record's own past forecasts against the candles that followed,
re-derive the entry-shape buckets with the five new terminals, and answer the six questions stage 4
needs. **No ticket decision** (stage 4 is the director's with the risk manager), **no level
amendments**, **no venue calls**, **no edits to terminal folders**, **no forecast rows**. The only
writes are this file and the two IDEA research-log appends. Every R:R below is an arithmetic input,
not a recommendation; every SL location is what the record shows a placement *deserves*, not a level
this desk sets.

**Method.** Every count re-derived from the folders themselves, not quoted:
`artifacts/stage3_learning_scratch/run_2026-12-28T0913Z/analyze.py` parses all 110 trade folders'
`trade.toml` × folder-status × `outcome_candles.csv` × `graphpoints.csv` into `records.json`;
`buckets.py` aggregates; `fillcandle_rule.py` scans the fill-candle SL-only rule's bite. Convention
for "actual at forecast time T": close of the candle whose interval contains T; forecast rows beyond
the last available candle fall back to the last close and are flagged. The inline-comment TOML
(`EXPIRED+3.95%_2026-10-18T1535Z_ASTERUSDT`) is parsed as LONG LIMIT (the prior pass's manual fold is
now automatic). Skills read: fund-mandate, thesis-contract, postmortem-protocol; manual stage 3 +
record-format + strategies.md read.

**Read this pass:** the five fresh terminal folders (review.md + recap.md + graphpoints.csv vs
outcome_candles.csv on each); all 11 ZEC SHORT folders + the 4 ZEC LONG; all 6 SOL; all 4 TAO; the
23 Dec BTC+BNB pair; the 28 Nov BNB late-trigger folder; last cycle's `learning_pass.md`
(2026-12-27T2220Z); `strategies.md`; `reference/trades_100pct_nolosspct.csv` (4,064 rows); this run's
four desk documents and both IDEA stage-2 appends.

---

## 1. Q1 — last cycle's ZEC forecast vs what followed, and the priced dissent REALIZED

### The forecast as written (`EXPIRED_2026-12-27T2239Z_ZECUSDT/graphpoints.csv`, stage 4)

Bounce ~796.8 → **810.00 fill by 28 Dec 02:00Z** (retest of the 808–814 supply), rejection, **break
787.14 by 28 Dec 07:00Z**, acceleration through the thin 770–787 book with a relief bounce, **TP
743.80 by 29 Dec 08:00Z** (~32h). Ticket: SHORT LIMIT 0.500 @ 810, TP 743.80, SL 848.00, place_at
27 Dec 23:37:14Z.

### The tape that followed (`outcome_candles.csv`, 11 × 1h; 1m detail in review.md)

| Forecast row | fc | actual close | err | verdict |
|---|---|---|---|---|
| 28 Dec 00:00Z | 801.5 | 790.32 | −1.39% | bounce already failing |
| 28 Dec 01:00Z | 807.0 | 790.56 | −2.04% | max high 799.44 (01:06Z) — never 807 |
| **28 Dec 02:00Z (fill deadline)** | **810.0** | **786.01** | **−2.96%** | **fill leg MISSED outright; close already BELOW the floor** |
| 28 Dec 03:00Z | 803.5 | 797.00 | −0.81% | relief bounce high 798.40, far below 810 |
| 28 Dec 07:00Z (break row) | 786.0 | 775.68 | −1.31% | break ran EARLY (02:00Z close below) |
| 28 Dec 09:00Z | 770.0 | 780.07* | +1.31% | flush low 766.44 printed 07:48Z, ~1h early |
| 29 Dec 08:00Z (endpoint) | 743.8 | 780.07* | +4.88% | TP not yet printed at expiry |

*Rows after 09:00Z fall back to the last available close (780.07, the FORMING 09:00Z bar at the
09:17:48Z fetch). The market desk's later completed-bar read (F57, 10:03Z) finalizes 09:00Z as
O 780.52 / **H 786.83** / L 778.18 / **C 780.75** — the 09:27Z retest tag of 786.83 postdates the
stage-0 outcome CSV. Both numbers are recorded; the retest high and the below-floor close are from
the completed bar.

### Where the reading missed — direction, timing, distance, entry sequence

- **Direction: RIGHT.** The floor broke and the move ran through the thin book to 766.44, roughly on
  the forecast's acceleration timing. The primary falsifier (1h close > 836.22) never printed. A fill
  at 810 would be **+3.78% open** at the 779.37 expiry mark. This is not a direction failure.
- **Timing/sequence: WRONG, and it is the whole miss.** The forecast drew bounce-first-then-break;
  the tape broke-first-then-bounced-small. The break came ~5h EARLY (02:00Z close 786.01 vs the
  07:00Z row); the bounce to 810 NEVER came (max 799.44, 1.31% below the offer). The entry required a
  retest the LTF declined to produce — the exact 28 Oct / 14 Dec signature.
- **Distance: the endpoint is still live.** TP 743.80 had not printed at expiry (last 779.37, 4.6%
  above). The forecast's target zone (738–743) is the same demand the 6 Dec winner banked; the move
  may yet reach it — but the ticket is dead by its own miss condition, not by the target.
- **The miss is the ENTRY SEQUENCE, not the read.** Stage 0 expired it bare under the pre-committed
  miss condition ("if 787.14 breaks BEFORE any bounce to 810, the offer misses while the move runs"),
  naming the 23:33Z break (785.55) and the run to 766.44 (07:48Z). The reclaim at 23:34–23:36Z was
  correctly deferred last cycle; this cycle the reclaim failed and the condition fired.

### The priced dissent REALIZED — what it updates about deep vs near-market on THIS geometry

Last cycle stage 3 warned 810 sits in the **>1.5% deep-offer miss band**; the risk manager anchored
to the 808–814 ask walls (sweep-safe); the director followed the wall-anchor and **priced the miss**
("a miss is mandate-permitted absence"). The tape validated the dissent's fill probability exactly:
the bounce maxed at 799.44, the offer never filled, the market fell without us. **Third instance of
the deep-offer miss on this exact geometry** (28 Oct, 14 Dec, 27 Dec).

The update, stated cleanly — **entry depth decides FILL; SL width decides SURVIVAL; they are
separate levers:**

| Ticket | Entry depth | SL location | Outcome |
|---|---|---|---|
| ZEC 6 Dec WIN+8.90% | near-market +0.5% (816.5) | **wide**, 881 above the wick envelope (+7.9%) | filled 10 min, absorbed +5.2% MAE, TP 30h |
| ZEC 23 Nov LOSS-3.40% | near-market +0.42% (795) | **tight**, 822 BELOW the 5d/7d VWAP 828–853 (+3.4%) | filled 41 min, swept to 902.40 |
| ZEC 27 Dec EXPIRED | **deep** +1.66% (810) | wide, 848 sweep-proof | never filled; move ran without us |

The 6 Dec winner and the 23 Nov loser had **near-identical R:R (1.13 vs 1.11)** — the SL's location
relative to the demonstrated sweep range, not the R:R, decided. The 27 Dec deep offer was sweep-safe
but missed. So on a broken-floor retest in a trending flush, the record's reconciled shape is
**near-market entry (fills) + sweep-proof SL above the demonstrated reclaim range (survives)** — not
the deep wall-anchored offer (safe but absent), and not the near-market offer with a tight SL inside
the coil (fills but swept). The dissent was right about the fill; the wall-anchor was right about
the sweep; the synthesis is to take the fill near-market and put the stop where the 6 Dec stop sat.

**Convention correction (named, not smoothed):** the 27 Dec offer is **+1.66% above the placement
mark 796.8** (the recap/book_review convention) but **+0.62% above the walk-start bar open 805.01**
(place_at 23:37Z was mid-bar, after the 23:33Z break). Under the bar-open convention it falls in the
≤1% band and STILL missed — so the ≤1% band is not a guarantee. Also, the record's "ZEC deep offers
>1.5%: 0/3" phrasing is loose: **28 Oct was +1.15%** (the 1.0–1.5% band by the record's own bucket),
not >1.5%. The accurate uniform-sign claim is: **ZEC's three missed offers were +1.15% / +2.62% /
+1.66% (placement-mark), all while the market fell without us — n=3, anecdote, uniform sign.**

---

## 2. Q2 — entry-type base rates refreshed with the five new terminals

Re-derived from all 110 folders (0 PENDING; the five new terminals are 4 LIMIT fills + 1 bare EXPIRED
LIMIT). "Filled" = WIN/LOSS/EXPIRED±% or fill_price present.

| Bucket (resolved) | n | Filled | Fill rate | Wins among fills | Win rate |
|---|---|---|---|---|---|
| **LIMIT** | **71** | 54 | **76.1%** | 15 | **27.8%** |
| — LIMIT LONG | 34 | 28 | 82.4% | 7 | 25.0% |
| — LIMIT SHORT | 37 | 26 | 70.3% | 8 | 30.8% |
| **STOP_MARKET** | **37** | 26 | **70.3%** | 12 | **46.2%** |
| — STOP SHORT | 27 | 21 | 77.8% | 8 | 38.1% |
| — STOP LONG | 10 | 5 | 50.0% | 4 | 80.0% (n=5 fills, anecdote) |
| MARKET | 2 | 2 | 100% | 2 | 100% (n=2, anecdote) |

Delta vs last cycle (n=109): LIMIT 66→71 (the five new terminals are all LIMIT), fill 75.8→76.1%,
win-among-fills 28.0→27.8% (the BTC win + HYPE/AVAX/TAO losses net one win, three losses, one miss).
STOP_MARKET unchanged (no new stop terminals). The stop bucket's edge among fills (46.2% vs 27.8%)
is real on this record but **pays taker entry + slippage the ticket's R:R does not show** — this
cycle's stop exits slipped 0.046% (HYPE) and 0.158% (AVAX) beyond the level; the 23 Dec BTC/BNB stops
slipped 0.03% each.

### Near-market vs deep — SHORT LIMIT passive offers above market (resolved n=35)

| Distance above market | n | Filled | Fill rate | Wins among fills |
|---|---|---|---|---|
| **≤1.0%** (bar-open convention) | 22 | 20 | **90.9%** | 7 (35.0%) |
| **≤1.0%** (placement-mark; 27 Dec ZEC → deep) | 21 | 20 | **95.2%** | 7 (35.0%) |
| 1.0–1.5% | 3 | 1 | 33.3% | 0 |
| **>1.5%** (bar-open) | 10 | 4 | **40.0%** | 1 |
| **>1.5%** (placement-mark; +27 Dec ZEC) | 11 | 4 | **36.4%** | 1 |

The ≤1% retest offer is the record's best fill shape (95%) **and** its best win-among-fills shape for
shorts (35% vs the 27.8% LIMIT average). The seven wins: ASTER 27 Oct +1.26, XRP 25 Oct +1.76, ZEC
19 Nov +2.95, BTC 25 Dec +3.21, SOL 25 Dec +3.26, ZEC 26 Nov +5.76, ZEC 6 Dec +8.90. The deep band
fills ~40% and wins 1/4 — and the fills it does get are into rallies (HYPE 20 Dec +2.61% filled 10h
later into a rally; HYPE 21 Nov +2.2%, ETH 18 Oct +1.64%, UNI 26 Oct +1.7% — n=4, anecdote). **Deep
offers fill when the tape bounces, not because the level is right.**

### The fill-candle SL-only rule's bite — re-derived across all 82 filled terminals

`fillcandle_rule.py` scanned every filled terminal on its own outcome candles:
- **SL touched IN the fill candle: 0.**
- **TP printed IN the fill candle (ignored by the rule): 0.**
- **A candle touching BOTH TP and SL (graded LOSS): 0.**

**The rule has never changed a grade on this record (n=82).** It is a guardrail, not a recurring tax.
Its practical bite today is nil for the retest geometry (the TP is far below the entry and will not
print in the fill candle), but it carries one real risk: a near-market LIMIT that fills on a spike
candle counts ONLY the SL in that candle — so a **tight SL inside the fill candle's sweep range is an
immediate LOSS** even if the TP would later print. A sweep-proof SL above the demonstrated range
makes the fill-candle stop impossible. The five new terminals confirm: none had SL or TP in the fill
candle (BTC fill candle high 50060 < 50720; HYPE low 68.506 > 68.30; AVAX low 5.773 > 5.63; TAO low
179.11 > 178.4).

### Near-market LIMIT ~786–788 ZEC / ~59.2–59.38 SOL vs a continuation STOP below the flush low

- **The near-market LIMIT is the record's winning shape** (≤1% band, 95% fill, 35% win among fills;
  the four ZEC short wins and the SOL 25 Dec win were all near-market offers that filled in 9 min–1h).
  ZEC 786–788 is +0.64–0.90% above the 09:56Z last 780.99; SOL 59.2–59.38 is +0.80–1.11% above 58.73
  (market_read §4). Both sit in the fill band. The cost: maker entry, but the SL must be sweep-proof
  (§3) and the rejection must hold (SOL 18 Dec, §5).
- **The continuation STOP below 766.44 / 58.03 chases an already-printed flush.** The flush lows
  printed 07:48Z / 07:45Z, ~2h before the candidate write; a stop below them needs a NEW leg down.
  The record's breakdown-stop winner (ZEC 24 Nov WIN+4.54%, stop 738.5 below the fragile 739.08) was
  placed BEFORE the break, on a floor still being pressed — filled 57 min, MAE −0.87%, TP 6h. The
  23 Dec BTC+BNB stops filled on the coil-floor break and gave **all their MFE in the first hour**
  (+1.68% / +0.59%), then died in one bar — "the fill was a sweep, not a trend" (BNB lesson 1). The
  late-trigger decay (n=3: BNB 28 Nov 24h unfilled, SOL 6 Dec 14h55m late, ZEC 18 Dec 2.5 days late)
  is the named risk of a stop that waits; a stop placed now below a printed low is not "late" in that
  sense, but it IS chasing a move that already ran 2.6% (ZEC floor→low). The 27 Dec recap itself
  concedes a breakdown stop under 787.14 "would have caught the move — at taker cost and the
  late-trigger decay risk." **The fresh geometry is the retest, not a new break.** The stop bucket's
  46.2% win-among-fills is real but is earned on pre-break triggers, not on chasing a printed flush,
  and it pays taker.

---

## 3. Q3 — SL placement: what each placement deserves, and the R:R the wide sweep-proof SL leaves

### The three reference tickets

- **23 Nov ZEC LOSS-3.40% (the tight-SL-inside-the-sweep-range defect):** SHORT LIMIT 795 inside the
  44h 772–804 coil, SL 822 "above the morning 816 wick" but **BELOW the 5d VWAP 828.03 / 7d VWAP
  853.09**. Swept at 13:55Z on a 5m bar to 846.14, peaked **902.40** at 14:25Z, then collapsed through
  TP 765 to 704.82 — the thesis paid **+11.34% without us**. R:R 1.11. Lesson: an SL below an upper
  VWAP shelf inside a coil is swept before the breakdown; the stop must sit above the demonstrated
  sweep range, not above the last polite rejection.
- **6 Dec ZEC WIN+8.90% (the wide-envelope survival):** SHORT LIMIT 816.5 (+0.5%), SL **881 (+7.9%)**
  above the wick envelope, TP 743.8 interior. Filled 10 min; the adverse spike to **858.93 (MAE
  −5.20%)** left SL 881 untouched by 2.5%; TP printed 30h20m. R:R **1.13**. Lesson: scale the SL to
  the instrument's demonstrated range, not a percent template — "a 4% stop would have been swept at
  12:45Z." **Same R:R as the 23 Nov loser (1.13 vs 1.11); the SL location decided.**
- **18 Dec SOL LOSS-2.88% (the sub-0.6% wick-sweep inside the range):** SHORT LIMIT 55.60 (+0.98%),
  SL 57.20 **0.2% above the swing high 56.82** — JEV-flagged "not an invalidating level." The 16:00Z
  bar took out 56.82 and 57.20 in one hour; the 15:00Z close had already reclaimed the shelf ceiling
  one candle after the fill. R:R 1.59. Contrast **25 Dec SOL WIN+3.26%**: SL 62.70 (+2.03%) above the
  range ceiling, R:R **1.60** — near-identical R:R, opposite outcome; the winning stop sat above the
  ceiling, the losing stop 0.2% above a swing high the market traded through. (The 25 Dec trail to
  61.90 survived "by luck" — 0.07 above the highest print; the 1×ATR-outside stop was 62.18.)

**The clean natural experiments:** ZEC 6 Dec vs 23 Nov (R:R 1.13 vs 1.11) and SOL 25 Dec vs 18 Dec
(R:R 1.60 vs 1.59). In both pairs the R:R is essentially the same and the outcome opposite — **the
SL's location relative to the demonstrated sweep range, not the reward/risk ratio, is what the
record shows decides survival.**

### What today's placements deserve (market desk facts, not amendments)

- **ZEC SL 800–802 is INSIDE the sweep zone — the 23 Nov defect reproduced at the 48–72h horizon.**
  The 5d/7d VWAPs (779.21 / 754.69) are BELOW price (the 23 Nov 5d/7d mechanism does not reproduce),
  BUT the **24h VWAP 799.55 sits inside 798.4–802** and the **coil-anchored VWAP 803.15 just above**;
  the research desk's **48h/72h cluster 802.2–804.3** sits above the 798.40 reclaim high. The 03:00Z
  reclaim already swept 798.40 once; pre-break closes ran 802.48–804.78 (high 811.68). An SL at
  800–802 is **<1×ATR(1h 12.67) from the 798.40 print**, under the coil mean, in traded-through
  territory (7.5% of window volume 798.4–802; POC 802–810 = 38.2%). **Tape-clean air starts above
  811.68**, then 819 / 825.08, then 836.22 (0.0% acceptance above). A mean-reversion sweep to the
  803 coil VWAP takes an 800–802 stop out — exactly the 23 Nov mechanism.
- **SOL SL 60.5 is the 18 Dec geometry.** It is above EVERY VWAP (5d 60.16 / 7d 59.51 / 24h 59.82 /
  session 59.01 — the 23 Nov upper-shelf mechanism is absent), but only **+0.08–0.25% above the 60.45
  shelf high** — the sub-0.6% wick-sweep shape that died on 18 Dec. The demonstrated range extends to
  **61.32** (27 Dec 19:00Z lower high; 15% of volume 60.6–61.32). Aster asks above 60.45 are
  near-empty (~$2.4k to 61.32); Binance walls 60.0/60.2/60.4 cap the bounce BELOW the stop.
  **Sweep-proof per tape = above 61.32.** Venue constraint (stage-2 fact, for stage 4 to verify, not
  a decision here): SOL's PERCENT_PRICE band is **±3%**; a 60.5 SL is +2.99% above the 58.74 mark
  (band edge), 60.6 is **+3.18%**, 61.35 is **+4.46%** — a wider sweep-proof SL drifts further outside
  the band at the current mark; whether a stop-market SL is subject to the band is a venue question.
  ZEC's band is ±5%; an 812 SL is +3.97% above 780.99 (inside).

### The R:R the wide sweep-proof SL leaves (arithmetic input, NOT a decision)

**ZEC, entry ~787, TP 742.94 (interior demand; reward 44.06 = 5.60%):**

| SL | risk | R:R | location verdict |
|---|---|---|---|
| 800–802 | 13–15 (1.65–1.91%) | **2.94–3.39** | INSIDE the 24h/coil VWAP sweep zone (23 Nov defect) |
| **811.70–812** | 24.7–25 (3.14–3.18%) | **1.76–1.78** | above 811.68, the last demonstrated upward print |
| 815 | 28 (3.56%) | 1.57 | clears the secondary shelf |
| 819 / 825.08 | 32 / 38.08 | 1.38 / 1.16 | above the failed-breakout high |
| 836.22 | 49.22 (6.25%) | 0.90 | above the double top (0.0% acceptance) |
| 848 | 61 (7.75%) | 0.72 | last cycle's envelope (1×ATR above 836.22) |

**SOL, entry ~59.3, reward to 56.46 = 2.84 (4.79%); to 57.91 = 1.39 (2.34%):**

| SL | risk | R:R → 56.46 | R:R → 57.91 | location verdict |
|---|---|---|---|---|
| 60.45–60.6 | 1.15–1.30 (1.94–2.19%) | **2.18–2.47** | 1.07–1.21 | 18 Dec sub-0.6% wick-sweep geometry; ±3% band edge |
| 61.0 | 1.70 (2.87%) | 1.67 | 0.82 | inside the demonstrated range to 61.32 |
| **61.32–61.40** | 2.02–2.10 (3.41–3.54%) | **1.35–1.41** | 0.66–0.69 | above the last lower high (sweep-proof per tape); outside ±3% band at current mark |

**What the record says this means:** the wide sweep-proof SL cuts ZEC's R:R from ~2.9–3.4 (tight,
swept) to **~1.76 at 812**, and SOL's from ~2.2–2.5 (tight, swept) to **~1.35–1.41 at 61.32+**. That
is the price of survival, and the record has paid it before and won: **the 6 Dec ZEC winner carried
R:R 1.13 and banked +8.90%; the 25 Dec SOL winner carried R:R 1.60 and banked +3.26%.** A wide
envelope with a modest R:R is the shape that survived this record's sweeps; a tight stop with a fat
R:R is the shape that got swept (23 Nov, 18 Dec, BNB 23 Dec 0.34 ATR). The first SOL target 57.91 is
**sub-2×ATR and thin after fees** (R:R ~0.66–1.07 at a sweep-proof SL) — the "final step one shelf
too far" signature warns the real target is 56.46, but 57.91 may cap (it sits just above Binance's
57.6 $8.55M bid wall). The interior-target lesson (ZEC winners banked 0.72–0.73× / VWAP magnets)
argues for taking the shelf the tape can reach, not the extreme.

---

## 4. Q4 — same-bet concentration: both vs sizing the stronger one larger

**The verified one-bar kill (n=1 pair):** `LOSS-1.54%_2026-12-23T0936Z_BTCUSDT` +
`LOSS-2.34%_2026-12-23T0901Z_BNBUSDT` — both SHORT STOP_MARKET, filled on the coil-floor break
13:00Z / 14:00Z, MFE +1.68% / +0.59% (BNB's entire favourable excursion was one hour), then **both
stops printed in the SAME 24 Dec 05:00Z 1h bar** (BTC high 47880 → SL 47620; BNB high 458.73 → SL
458.5). **−3.88% gross combined = one bet, not two** (BTC recap lesson 1). The BNB autopsy adds: its
SL sat 0.34 ATR above the last post-fill high — "not an invalidation."

**Last cycle's application:** ZEC 0.500 (~405 notional) was sized alongside the live BTC short
(~499 notional) as ONE macro exposure (r 0.935, beta 1.56), not two independent edges — the director
followed the risk manager's concentration read.

**Today:** the book is FLAT (no live correlation constraint), but both candidates express the SAME
risk-off bet. Market desk re-measured: **r(ZEC,SOL) = 0.795 (24h, n=24) / 0.815 (48h, n=48)**;
β(ZEC~BTC) 1.47, β(SOL~BTC) 0.93; SOL is the most BTC-synced name (r 0.906). The simultaneous-stop
arithmetic (market_read §5): **ZEC SL 800–802 dies at BTC ~49136–49221 (+1.66–1.83%); SOL SL
60.5–60.6 dies at BTC ~49902–49991 ≈ the 49900 market-wide falsifier.** BTC to 49900 (+3.24%) prints
ZEC ~818 / SOL ~60.50 — **both stops are one event.** The ZEC stop dies ~680–765 BELOW the BTC
falsifier (a routine mean-reversion bounce kills it); the SOL stop's survival IS the macro falsifier.

**What the record says about taking BOTH vs one larger:**
- The record does **not** say "never take two." It says **two correlated shorts are one bet — size
  the macro exposure ONCE** (23 Dec; last cycle's ZEC+BTC). Taking both is legitimate (the operator
  asked for two; each has its own broken floor, falsifier and target), but they live or die together
  on a BTC reclaim, and the de-escalation wire cluster (Iran talks + Hormuz conditional reopening +
  Cuba "ready to talk", stage 2) is the shared squeeze trigger.
- The mandate explicitly allows concentration: "Refusing a good setup to spread risk over two
  mediocre ones is a way to lose slowly." **ZEC is the stronger expression** (record n=11 4W/2L vs
  SOL n=4 1W/1L/2EXPIRED; funding tailwind +0.0100% pin vs SOL headwind −0.0114% deepening; deeper
  interior target −5.6% vs SOL's thin first target −2.3%). If both are taken, the record's logic
  sizes the stronger one larger and treats the pair as one exposure — not two equal independent
  edges. If one is taken, ZEC is the record's better-supported expression. **The TAO mirror lesson
  (n=1):** a high-beta alt position died with BTC's roll, not on its own geometry — the book's net
  macro direction is the filter. Both shorts here are aligned with the risk-off tape (unlike the TAO
  long that fought it), so the concentration is a sizing question, not a direction veto.
- This is the director's call with the risk manager; the record supplies the correlation, the
  one-bar-kill precedent, and the relative strength — not the size.

---

## 5. Q5 — timing/horizon: enter the retest NOW vs wait for a deeper retest into the floor

**The tape state (market_read):** overnight flush 04:00–08:00Z liquidated LONGS 2.0:1 ZEC / 5.2:1
SOL / 2.7:1 BTC (the cascade printed). The bounce is **short-covering, not new buying** — ZEC OI not
building (Binance −0.08% off the low, Bybit −10.6% from the peak), 08:00Z bounce hour 80.8% taker BUY
with no OI build. **ZEC's retest already tagged and failed:** 09:27Z high 786.83, 09:28Z 100% taker
SELL, completed 09:00Z close **780.75 below the 787.14 floor**. **SOL's retest is pending:** high
58.89, zero 1m tags ≥59.2, ~$4.8M Aster asks (58.8–59.38) + Binance 59.2/59.0 walls in between.

**The record's retest-short geometry — name the folders and what happened:**

| Folder | Shape | Fill | What happened |
|---|---|---|---|
| ZEC 19 Nov WIN+2.95% | near-market +0.76% at stalled lower-high shelf | 22 min | MAE −0.12%, TP 1h40m |
| ZEC 26 Nov WIN+5.76% | near-market +0.24% | 9 min | MAE −0.59%, TP 5h05m |
| ZEC 6 Dec WIN+8.90% | near-market +0.5% | 10 min | absorbed +5.2% MAE, TP 30h20m |
| SOL 25 Dec WIN+3.26% | near-market +0.82% at range top | ~1h | endpoint to the tick, TP ~28h |
| **SOL 18 Dec LOSS-2.88%** | near-market +0.98% shelf retest | 3.8h | **shelf RELOADED** — 15:00Z close back above ceiling one candle after fill; SL swept |
| ZEC 23 Nov LOSS-3.40% | near-market +0.42% INSIDE coil | 41 min | swept to 902.40 (tight SL) |
| **ZEC 27 Dec EXPIRED** | **deep +1.66%** | never | bounce maxed 799.44, move ran without us |
| ZEC 28 Oct / 14 Dec EXPIRED | deep +1.15% / +2.62% | never | target printed without the entry |
| SOL 2 Nov EXPIRED | deep +1.98% | never | breakdown delivered TP without touching entry |
| TAO 26/27 Dec (3 EXPIRED) | deep bids −1.6/−5.7/−2.7% | never | target printed first; the fix (bid above retest low) filled then direction failed |

**What this supports:**
- **The winning retest shorts were NEAR-MARKET offers that filled in minutes to ~1h, not deep waits.**
  Every ZEC short win and the SOL 25 Dec win was a ≤0.82% offer. The deep waits (ZEC 28 Oct/14 Dec/
  27 Dec, SOL 2 Nov, TAO ×3) all missed while the move ran. **Waiting for a "deeper retest into the
  floor" (ZEC 793.75–798.40, SOL 59.38–60.45) is the deep-offer miss shape, 0/3 on ZEC.** The 28 Oct
  lesson: "if the thesis says the fade strengthens after the failed probe, the entry must not require
  the probe."
- **For ZEC the retest is NOW and already refused** (786.83 tag, 780.75 close below floor). A
  near-market ~786–788 offer is the shape that fills; the record does not support waiting for 793+
  (that is the 810 miss repeated one shelf lower). The risk is not the fill — it is the rejection
  holding and the SL surviving a covering bounce to the 802–804 VWAP cluster (§3).
- **For SOL the retest is pending** — the bounce is stalling at 58.8–59.2 supply BEFORE the 59.2–59.38
  zone. A near-market offer there is the right shape IF the bounce reaches it; the named risk is the
  2 Nov SOL / 28 Oct ZEC signature (the bounce dies at the supply below the zone and the target
  prints without the entry). The record's answer is to price the entry on the modal path the tape can
  reach, not on a retest the flush may have destroyed — and to accept the absence openly if it misses
  (mandate-permitted), not to chase.
- **A fill is not a win — the rejection must hold.** SOL 18 Dec is the caution: the retest offer
  filled, then the shelf reloaded and the first hourly close back above the ceiling answered the fade
  BEFORE the stop. The close-based falsifier (1h close above the floor that holds) is the record's
  own early-exit signal; the bracket is the backstop. And the covering bounce can extend (23 Dec BTC
  recap: "flat coin OI through a spike says covering happened, not that it is finished") — the 6 Dec
  winner absorbed +5.2% MAE, which is why the SL must be sweep-proof, not tight.
- **Horizon:** the record's retest shorts paid in 1h40m–30h (ZEC) and ~28h (SOL 25 Dec); the endpoint
  is the forecast, the path is usually wrong (SOL 25 Dec spent 22 of 28h in a band). The ~24–36h
  ticket life is consistent with the winning holds; the secondary in-life prints (Mon 13:30Z/15:30Z,
  auctions) and the live de-escalation wires are the timing risks, not a scheduled veto (stage 2).

---

## 6. Q6 — the stage-0 gate applied 9h13m late (TAO): the process defect and its cost

**The defect, named:** the director-signed gate on `LOSS-1.55%_2026-12-27T2150Z_TAOUSDT` was due at
the **00:00Z print of the 23:00Z bar** ("IF close ≥ 179.5, a venue placement may be considered ONLY
as a NEW recorded decision with SL 174.70; IF < 179.5, expire"). It was applied this run at **09:13Z
(fetches 09:17–09:20Z) — ~9h13m late.** The pre-committed print (181.80 ≥ 179.5) is fixed, so the
gate's ANSWER was unchanged (the ≥179.5 branch fired, premise not refuted at the gate); the delay
means the desk applying it was late, not that the print moved.

**What it cost:** **zero PnL this time.** The ticket was PAPER (the 181.2 bid was never placed —
prior-cycle signature failure). The gate kept the paper ticket alive at 00:00Z; the as-written SL
178.4 took it out at **04:20Z**, BEFORE any new stage-4 decision existed (this run is the first desk
since the gate). The ≥179.5 branch's venue option (SL 174.70) became **MOOT** — no live paper ticket
remained. The terminal event was the ticket's OWN BRACKET, not the gate's expiry branch.

**What it WOULD have cost:** had the ≥179.5 branch been acted on at 00:00Z with a venue placement at
SL 174.70, that ticket would ALSO have stopped — the **07:00Z bar low 174.00** took 174.70 at
**−3.59%**, MORE than the paper −1.55%. **Direction failure dominated the cushion debate:** the
breakout-continuation premise was wrong overnight as BTC rolled −3%; TAO last 175.44 sits below both
stops. The wider cushion would have lost more, not saved the ticket (one instance, not a rule — do
not generalize into "tight stops are fine"). So the latency happened to cost nothing because the
safe default (no venue placement, paper stands as written) is what played out — but that was luck of
the direction, not a designed safeguard.

**What the next cycle should do differently about gate latency:**
1. **Apply a pre-committed gate at its due print, or write the default branch into the gate itself.**
   A gate with a fixed decision moment is only as good as the desk's punctuality. If the desk cannot
   guarantee attendance at 00:00Z, the gate must state explicitly what happens if no desk is present
   ("if not applied by T, the paper ticket stands as written and NO venue placement occurs") — making
   the safe default a designed outcome, not an accident.
2. **Name gate latency as a process defect in the review, not a footnote.** It is the same family as
   the TAO 1600Z silently-dropped TP and the unrecorded ~18:59Z pulls — protective mechanisms the
   pipeline did not attend. The 16 Dec ZEC lesson ("close a resting order on a PRICE event, never a
   time event") is the inverse: a gate IS a time-event decision by design, so its punctuality or its
   explicit default is the fix.
3. **The paper-fill + pre-committed-print mechanism is validated and should be reused** whenever the
   venue cannot take a ticket the record wants to grade — it answered the cushion question honestly
   without venue risk, and the fixed print made the late application answer-preserving. Reuse it,
   but pair it with punctuality or an explicit default.
4. **The deeper TAO lesson is direction/beta, not the gate:** a high-beta alt long into a tape the
   fund's own macro leg was fading died with BTC's roll (n=1). The gate latency is a process defect
   to fix; the direction failure is the trade lesson. Both are recorded; neither is smoothed.

---

## 7. Cohort + strategies reference (a sample, never a benchmark) and corrections

**Cohort** (`reference/trades_100pct_nolosspct.csv`, 4,064 rows / 33 addresses, 5 Nov–25 Dec 12:01Z,
**selected on a 100% win rate** — it shows what worked and cannot show what fails): ZEC n=1,222
(1,195 long / 27 short; median gain 0.500%, median hold **10 min** — scalps, not the 24–36h horizon;
the 27 shorts median +1.3%, hold 34 min). SOL n=54 (43L/11S, median 0.964%, 240 min). TAO n=81 ALL
long (median 1.797%, 492 min). HYPE n=1,170, BTC n=171. The cohort ends 25 Dec 12:01Z and says
**nothing** about the 27–28 Dec breakdown. Watchlist only; no number in it decides anything.

**Strategies.md** read in full. The retest short is closest to setup 3 (discretionary: a written
reason, an invalidation, a max loss accepted before entry) and to the 6 Dec winner's trend-aligned
fade — **not** setup 6 (wick catch), whose trigger is the cascade itself: the cascade already printed
overnight, so entering now is not catching the spike, and setup 6's "never chase the spike once it
has turned" cuts against chasing the flush low with a continuation stop. Setup 1's break condition
("the move does not exhaust") is the named risk of fading a bounce that has not printed a lower high;
the market desk's covering-not-new-buying read (OI flat/down) is the evidence that the squeeze fuel
is largely spent, with residual risk in Binance top traders (61–62% long, holding). Setup 5 (funding
spread) is **not established** — ZEC is at the neutral +0.0100% pin on all venues, SOL's negative
rate is market-wide (Aster in line), not a venue dislocation.

**Corrections found this pass (named, not smoothed):**
1. The "ZEC deep offers >1.5%: 0/3" phrasing is loose — **28 Oct was +1.15%** (1.0–1.5% band). The
   uniform-sign claim holds (three missed offers while the market fell), the distance label does not.
2. The 27 Dec ZEC offer's distance is **convention-dependent**: +1.66% vs placement mark 796.8,
   +0.62% vs walk-start bar open 805.01 (mid-bar placement). Both reported; under either it missed.
3. The stage-0 outcome CSV's 09:00Z ZEC bar (H 781.04 / C 780.07) was FORMING at the 09:17:48Z fetch;
   the completed bar (market_read F57, 10:03Z) is H 786.83 / C 780.75. The retest high postdates the
   stage-0 fetch — both recorded, the completed bar is the grading reference for the close.
4. Carried, not re-litigated: `EXPIRED_2026-12-16T0951Z_ZECUSDT` still has no review.md (recap
   present); the ZEC/SOL 25 Dec stale trade.toml and the discarded amendment reasoning remain history.

---

## 8. Handover to stage 4 — decision-relevant lessons, ranked, each with its sample size

The record's evidence, no recommendation, no decision. Anecdotes are named.

1. **Near-market entry + sweep-proof SL is the reconciled winning shape on this geometry.** Entry
   depth decides FILL (≤1% offers 95% fill, n=21 placement-mark / 22 bar-open; deep >1.5% 36–40%,
   n=10–11); SL width decides SURVIVAL (6 Dec WIN R:R 1.13 absorbed +5.2% MAE vs 23 Nov LOSS R:R 1.11
   swept to 902.40 — n=2 natural experiment, near-identical R:R, opposite outcome). The 27 Dec deep
   wall-anchored offer missed exactly as the priced dissent said (ZEC deep offers 0/3, n=3 anecdote,
   uniform sign). **Do not require a retest the LTF declines to produce; do not park the SL inside the
   sweep range.**
2. **The tight SL is the record's most expensive recurring defect; the wide envelope is what
   survived.** ZEC 800–802 sits inside the 24h/coil/48–72h VWAP sweep zone (23 Nov mechanism at the
   48–72h horizon); sweep-proof air starts above 811.68. SOL 60.5 is the 18 Dec sub-0.6% wick-sweep
   geometry (SL 0.2% above the swing high died in one bar; SOL 25 Dec WIN R:R 1.60 vs 18 Dec LOSS
   R:R 1.59 — n=2, same R:R, opposite outcome); sweep-proof per tape is above 61.32. The wide SL cuts
   ZEC R:R to ~1.76 (at 812) and SOL to ~1.35–1.41 (at 61.32+) — the price of survival, which the
   6 Dec (1.13) and 25 Dec (1.60) winners paid and banked. SOL's ±3% venue band makes a 60.6+ SL a
   stage-4 venue-check item (60.6 = +3.18%, 61.35 = +4.46% above the 58.73 mark).
3. **Two correlated shorts are ONE bet — size the macro exposure once.** r(ZEC,SOL) 0.795/0.815
   (n=24/48); the 23 Dec BTC+BNB pair died in one 24 Dec 05:00Z bar, −3.88% combined (n=1 pair).
   ZEC SL dies at BTC ~49136–49221, SOL SL at ~49900 — both stops one event. ZEC is the stronger
   expression (record n=11 4W/2L vs SOL n=4 1W/1L/2EXPIRED; funding tailwind vs headwind; deeper
   target). Concentration is mandate-permitted; if both, size the stronger larger and treat as one
   exposure; the shared falsifier is a BTC 49900 reclaim that holds, and the live de-escalation wires
   are the squeeze trigger.
4. **The retest is the fresh geometry; the continuation stop chases a printed flush.** The winning
   retest shorts filled in 9 min–1h (ZEC 19/26 Nov, 6 Dec; SOL 25 Dec); the deep waits missed
   (ZEC 28 Oct/14 Dec/27 Dec, SOL 2 Nov, TAO ×3). ZEC's retest already tagged 786.83 and closed below
   the floor (780.75); SOL's is pending behind 58.8–59.2 supply. A fill is not a win — SOL 18 Dec's
   shelf reloaded one candle after the fill; the close-based falsifier is the early signal, the
   bracket the backstop. The stop bucket's 46.2% win-among-fills (n=26) is earned on pre-break
   triggers (ZEC 24 Nov), not on chasing a printed low, and pays taker (this cycle's stop exits
   slipped 0.046–0.158%).
5. **The endpoint is the forecast; the path is usually wrong; interior TPs bank.** Last cycle's ZEC
   path missed the entry sequence (direction right, bounce never came, break ran early); the BTC win
   delivered its endpoint a day late; SOL 25 Dec spent 22 of 28h in a band and paid to the tick.
   Interior targets (0.72–0.73× / VWAP magnets / the shelf the tape reaches) converted every ZEC
   short win; the "final step one shelf too far" signature (ZEC 844, HYPE 70.90, SOL 57.91-thin)
   warns against aiming only at the extreme. SOL's first target 57.91 is sub-2×ATR and thin after
   fees; 56.46 is the real one but may cap.
6. **The fill-candle SL-only rule has never changed a grade (n=82 filled terminals, 0 bite)** — but a
   tight SL inside the fill candle's sweep range is an immediate LOSS by the rule; a sweep-proof SL
   makes it impossible. The five new terminals confirm no SL/TP in any fill candle.
7. **Gate latency is a process defect to fix, not a footnote.** The TAO gate was applied 9h13m late;
   it cost zero PnL (paper, direction failure dominated — the counterfactual SL 174.70 also stopped,
   −3.59%, n=1). Apply gates at their pre-committed print or write the explicit default branch into
   the gate; reuse the validated paper-fill + fixed-print mechanism. The deeper TAO lesson is
   direction/beta (a high-beta alt long died with BTC's roll), not the cushion.

*Memory desk — read-only on the journal except the two IDEA research-log appends and this file.
Nothing placed, amended, canceled or renamed; no terminal folder edited; no forecast row written; no
venue call. Every finding cites its folder and its print; a bucket of four is called an anecdote
wherever it appears. The ticket decision and size are the director's; the macro bet is sized ONCE.*
