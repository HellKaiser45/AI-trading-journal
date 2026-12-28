# Scorecard — run 2026-12-28T0913Z

Grader: the scorekeeper (memory desk). Written 2026-12-28, after the stage-0 walk that
terminated all five live folders (`docs/runs/2026-12-28T0913Z/book_review.md`, commit `0804579`)
and the execution desk's verified ZEC cancel (commit `e5b7c69`).

**Subject:** the LAST cycle's decisions — run `2026-12-27T2220Z`, director-signed ~23:37Z,
ZEC executed 23:50:48Z — judged against the record that followed (27 Dec 22:00Z → 28 Dec 09:35Z).

Method: `agent/trading-manual/record-format.md` grading rules (LIMIT fills on touch; fill candle
counts SL only; both-touch candle is a LOSS; walk from the candle overlapping `place_at`; booked %
is the gross price move on one unit, fill→exit, at the LEVEL; unfilled-and-pulled = bare EXPIRED,
no %) and the `postmortem-protocol` quadrants. **Process and outcome are graded separately and
never merged. A win from a bad process is booked as a bad process; a loss from a good process is
not a defect.** Every grade cites the folder and the print. The reason given for each process
grade is the reason that was available at the decision moment — it does not lean on what the tape
did next. Counterfactuals the tape can still answer are named; ones it cannot are marked UNRESOLVED.

Sources read: the five terminal folders in scope (`decision_tree.dot`, `review.md`, `recap.md`,
`trade.toml`, `research_log.txt`, `outcome_candles.csv`); the director's signed 23:37Z KEEP lines
appended to the BTC/HYPE/AVAX `research_log.txt`; the TAO `s4_update` and ZEC `s4_ticket`/`s4_dissent`/
`s4_falsifier`/`s5_exec`/`s6_exec_cancel` nodes; last cycle's `book_review.md`, `venue_audit.md`,
`market_read.md`, `research_book.md`, `learning_pass.md`, `risk_review.md`, `scorecard.md`; this
cycle's `book_review.md`, `stage1_candidates.md`, `market_read.md`; the two live
`IDEA_2026-12-28T0941Z_{ZECUSDT,SOLUSDT}` trees; `git log`. No venue calls were made; no trade
folder was edited; no ticket is decided here (non-goal).

---

## Ledger

| # | Decision (folder) | Decided ~23:37Z 27 Dec | What the tape did | Process grade | Thesis / outcome | Quadrant |
|---|---|---|---|---|---|---|
| 1 | BTC SHORT keep — `WIN+3.21%_2026-12-25T2050Z_BTCUSDT` | KEEP; 3rd 49900 reclaim failed on 22:00Z close 49547.7; rem. R:R 0.44 | TP 48300 filled 04:09:31Z, +3.21%, +16.00 USDT; falsifier never printed | **GOOD** | Right | Right for the right reason |
| 2a | HYPE LONG keep — `LOSS-0.58%_2026-12-25T2050Z_HYPEUSDT` | KEEP, weakest leg, 1.10 ATR to stop, do not add | SL 68.3 fired 05:17:55Z, −0.58% (net −3.335) | **GOOD** | Wrong | Wrong with a good process |
| 2b | HYPE trail 67.30→68.30 (26 Dec 20:25Z, same folder) | Trail under the 68.506 higher low; written back | Converted −2.04% (untrailed) into −0.58%; exited ~2h earlier | **GOOD** | Right (the trail's own claim) | Right for the right reason |
| 3a | AVAX LONG keep — `LOSS-2.76%_2026-12-26T0300Z_AVAXUSDT` | KEEP; 0.88 ATR to stop; 5.648 close line live; horizon 28 Dec 08:00Z | SL 5.63 fired 02:51:30Z BEFORE the 5.648 close printed (03:00Z); −2.76% | **GOOD** (keep) | Wrong | Wrong with a good process (keep) |
| 3b | AVAX origin (same folder) | Leg opened 24 Dec with NO written reason/folder | Whole-leg −7.92 USDT incl. halving | **POOR** (origin) | Wrong | Wrong with a bad process (origin) |
| 4a | TAO do-not-place-now — `LOSS-1.55%_2026-12-27T2150Z_TAOUSDT` | Option (c): mark 179.99 = 0.27% above 179.5 falsifier, bar closing 00:00Z | Gate 181.80 ≥ 179.5; paper SL 178.4 touched 04:20Z, −1.55% paper; venue flat | **GOOD** (skip) | Wrong (direction) | Wrong with a good process; skip avoided the loss |
| 4b | TAO gate design (SL 174.70 / R:R 1.35 option, same folder) | Pre-committed 00:00Z gate; widen-or-expire rule | ≥ branch fired; option moot (paper stopped first); alt SL 174.70 ALSO stopped −3.59% | **GOOD** (design) | — | Design sound; direction dominated the cushion |
| 4c | TAO gate-application latency (same folder) | Gate due 00:00Z | Applied 09:13Z, ~9h13m late; print fixed, answer unchanged | **DEFECT** (scheduling) | — | Process defect, named with a fix (§4.3) |
| 5a | ZEC SHORT LIMIT 810 level — `EXPIRED_2026-12-27T2239Z_ZECUSDT` | Wall-anchor 810 over stage-3 fill-band dissent; miss pre-priced | Never filled (max 799.44); move ran to 766.44; bare EXPIRED | **GOOD** (level) | Right (direction) | Right for the right reason, with a priced miss |
| 5b | ZEC placement timing (same folder) | Placed as signed 23:50:48Z after 787.14 broke 23:33Z + reclaimed | Break-and-reclaim at placement; miss condition fired at stage 0 | **GOOD** (timing) | — | Re-price not obligated on a reclaimed wick |
| 6 | Execution desk placement + cancel (ZEC folder `s5_exec`/`s6_exec_cancel`) | −1102 diagnosed via docs; same levels/protection via `place_strategy_order`; verified | Placement verified same-read; cancel verified with strategy dissolution | **GOOD** | — | Standard met (AVAX 81ms bar) |

Book-level: **+6.69 USDT net** since 27 Dec 22:00Z, equity **784.61**, venue **FLAT**. The green
number is an outcome, not a process grade — see §7.

---

## 1. BTC SHORT keep — `WIN+3.21%_2026-12-25T2050Z_BTCUSDT`

**Decided (director line, research_log.txt 2026-12-27T23:37Z):** KEEP. "The number that decided
it: the third 49900 reclaim FAILED ON THE CLOSE — 22:00Z completed close 49547.7 < 49900 (the
22:16Z wick 49906.2 did not hold); falsifier 1h close > 50666.6 not printed. A winning short whose
falsifier just failed, in a risk-off tape, is not a cut. Remaining R:R from the 23:26Z mark 49039.7
is 0.44 (the cost of having been right early); optional trail toward the 50183.7 reclaim high is
management, not a cut. Levels UNCHANGED (49900 / 48300 / 50720)."

**Thesis/falsifier as written at placement (decision_tree.dot, research_log.txt):** short a bounce
into the vwap12 49,918 / 50,000 round number, target the vwap72 48,280 / 24 Dec shelf; "an hourly
close above 50,666.6, or a reclaim of 49,900 that holds" falsifies; SL 50,720 above the 25 Dec high
50,666.6 so only a new high kills it.

**Outcome (review.md + outcome_candles.csv + venue receipt):** TP 48300 first touched 28 Dec 04:00Z
1h bar (low 48225.4); first 1m bar ≤ 48300 = 04:09Z; venue TP orderId 35589290072 FILLED
04:09:31.150Z, avgPrice 48300.0000, maker, realizedPnl **+16.00000000 USDT**. (49900−48300)/49900
= **+3.21%** gross. Highest completed close of the whole walk 50183.7 (27 Dec 18:00Z) < 50666.6 —
the primary falsifier NEVER printed. Max high 50409.2 (27 Dec 17:00Z) < SL 50720. SL leg
35589290073 auto-EXPIRED reduceOnly at the SAME ms as the TP fill — no orphan. Post-exit the tape
ran to 47659.2 (07:45Z 1m low), 1.33% below the exit.

**Process — GOOD, and the reason does not depend on the win:**
- The decision was made on a **completed-bar print**, not a forming bar: the 22:00Z close 49547.7
  was final at 23:00Z, ~37 min before the signature. The stage-0 read (22:28Z) had explicitly
  flagged "if the forming 22:00Z bar closes above 49,900 that starts a third reclaim — next stage 0
  checks it first"; the director checked it on the finalized close and it had failed. That is the
  falsifier framework applied to the right print, not a guess.
- The primary falsifier (close > 50666.6) was **named, specific, and unprinted** (3.3% away at the
  mark). The secondary line ("a reclaim that holds") had fired twice and failed twice — the premise
  was "wounded twice, not refuted," and the director said so with the numbers rather than smoothing
  it. Holding a position whose written falsifier has not printed is the repeatable call.
- The **0.44 remaining R:R was correctly reframed**, not hidden: it is "the cost of having been
  right early," a property of an existing winning position, NOT the R:R of a new entry. Cutting a
  live, falsifier-unprinted short because its remaining reward/risk is thin would be path-driven
  management — the record's own warning ("the endpoint is the forecast; do not size, trail or
  abandon on the path," SOL 25 Dec recap). The director separated "should I hold this?" from
  "would I enter this here?" and answered the first.
- The risk-off context was **sourced, not asserted**: research_book.md's Middle-East escalation
  cluster (Hormuz tanker hit 21:31Z, Trump Iran warning 20:55Z), Polymarket Jan +25bp hike 90.5%,
  F&G 16, BTC dominance rising — all carried in the same run's documents. The optional trail was
  labelled management, not a cut, and left to the director's discretion.

**Was it luck? No.** The win came from the original ticket's structure (stop above the falsification
print, TP on fetched structure) plus a KEEP that respected the falsifier framework on a completed
print. The same call from the same information would be made again. The ~28h TP-timing miss
(forecast 27 Dec 00:00Z, actual 28 Dec 04:09Z) is a **path-honesty note, not a decision defect** —
the bracket, not the path, banked the money, and the standing stop was never in danger after the
KEEP (the highest high after the signature was 49627.7, the 27 Dec 23:00Z bar — far below the
50183.7 trail level and the 50720 stop; every later bar's high was lower, price only fell).

**Counterfactuals (answerable from the tape):**
- *Cut at the 23:37Z mark ~49039.7* would have banked ~+8.6 USDT (0.010 × 860.3) vs the +16.00
  realized — the KEEP added ~+7.4 USDT. The cut would have been a process error (falsifier
  unprinted) that happened to lock a smaller profit.
- *Optional trail to 50183.7:* after 23:37Z price never traded above 49627.7 (the 23:00Z bar high;
  every later bar's high was lower), far below 50183.7, so a 50183.7 stop would never have fired —
  the TP filled first. Trail and no-trail give the SAME exit here.
  The no-trail KEEP was not penalized by the tape; the trail was moot, not wrong.

**Grades:** process GOOD; thesis RIGHT. **Quadrant: right for the right reason.** BTCUSDT own
record after: n=6, 2W/4L, −1.53% gross — an anecdote, not a symbol edge (see §9).

---

## 2. HYPE LONG — `LOSS-0.58%_2026-12-25T2050Z_HYPEUSDT` (keep and trail graded apart)

### 2a. The keep (23:37Z)

**Decided (director line, research_log.txt 23:37Z):** KEEP — the weakest keep. "1.10 ATR to the
stop (0.939% / 1.101 ATR, ATR14(1h) 0.5877, mark 68.947 at 23:26Z) — the tightest live cushion; the
position round-tripped uPnL +10.818 → +2.108 as HYPE fell 70.19 → 68.99. Falsifier 1h close < 67.18
never printed; discretionary 68.50-close line not triggered. DO NOT ADD. A 68.50 close (discretionary)
or the 68.3 stop exits. Levels UNCHANGED (68.7 / 70.9 / 68.3)."

**Outcome (review.md + venue receipt):** SL 68.3 first touched 28 Dec 05:00Z 1h bar (low 68.168);
first 1m bar ≤ 68.3 = 05:17Z; venue SL orderId 2946406531 triggered 05:17:55.150Z, 10 taker fills,
VWAP 68.268561, realizedPnl −3.13656, commission 0.19852494, **net −3.33508494 USDT**. Booked at
the SL LEVEL: (68.3−68.7)/68.7 = **−0.58%**. TP 70.9 never touched (max high 70.65, 27 Dec 19:00Z,
missed by 0.25/0.35%). Falsifier 1h close < 67.18 never printed even post-exit (07:00Z low 67.194,
close 67.909). The higher-low ladder broke overnight (68.561 → 68.168 → 67.194).

**Process — GOOD, reason independent of the loss:**
- At 23:37Z the written falsifier (close < 67.18) was **unprinted**, the discretionary 68.50-close
  line was **untriggered** (lowest completed close 68.881), and the higher-low ladder was **intact**
  (68.506 → 68.561 → 69.600 → 69.740). The keep respected the lines the read itself had written.
  Nothing in the written framework said exit at 23:37Z.
- The **round-trip was named honestly** (+10.818 → +2.108, ~8.7 USDT of open profit given back) —
  not smoothed. The 1.10 ATR cushion was flagged as the tightest live, and "DO NOT ADD" correctly
  refused to increase correlated risk-on exposure on the weakest leg of a net-long book (the TAO
  beta lesson, §4).
- The tight cushion was a **priced, written acceptance, not a silent defect**: the 27 Dec 09:55Z
  read had already measured "68.30 is only 0.51 × ATR14(1h) (0.406) under the 68.506 low, so it is
  inside a sweep's reach," weighed widening to 68.10 (cost 1.9 USDT extra open risk, R:R 2.87→2.2),
  and chose to hold with the 68.50-close backstop. That is one of the record's three sanctioned
  answers — "widen, accept the sweep risk explicitly in writing, or skip" (learning_pass §4). The
  keep is the "hold with a written backstop" branch, decided on the merits.

**Outcome vs process:** the ladder broke and the stop fired — the thesis was wrong, the process
was right. **Quadrant: wrong with a good process.** Do not change the method because a good call
lost. The stop was taken by a genuine structural break (the 05:00Z bar low 68.168 broke the 68.506
low and kept going to 67.194), not a wick sweep — so the exit was the framework working, not noise.

**One design limitation named (not a keep defect):** the discretionary 68.50-close line could not
beat the stop in a fast flush — it needs a completed hourly close, and the 05:00Z close 68.442
printed at 06:00Z, AFTER the 05:17:55 exit. The line is a backstop for a slow grind, structurally
slower than a resting stop. See §3 for the same pattern on AVAX and the general lesson.

**Original-ticket target defect (separate from the keep):** TP 70.90 sat 0.03 under the 70.93
double top that had already rejected twice, then a third and fourth time (70.65). The recap names
it: a target INSIDE the rejection zone (70.4–70.65) would have banked the +2.84% MFE instead of
round-tripping it. That is the "exit at the shelf, not above it" lesson (25 Dec ZEC long recap) —
a level-honesty miss on the ORIGINAL target, not on the keep or the trail. It does not contaminate
the keep grade.

### 2b. The trail 67.30 → 68.30 (26 Dec 20:25:14Z) — graded separately

**Decided (research_log.txt 2026-12-26T20:20Z read):** "TRAIL THE STOP 67.30 → 68.30, just under
the 68.506 higher low made after the fill — the low the whole 'higher low every day since 22 Dec'
read stands on. Open risk falls from 16.9 USDT to 9.6 USDT, and the dollar risk from the entry falls
from 10.2 USDT to 2.9. TP 70.90 UNCHANGED. Why trail this one and not BTC or ZEC: 0.55 of remaining
R:R against 0.78 and 1.20, and the 70.90 target is 0.6% from a level (70.93) that has already
rejected twice. A third rejection pays nothing if the stop is still 3.3% away." Executed on the
venue 20:25:14.269Z (new leg 2946406531) / 20:25:16.400Z (old leg 2945264683 canceled); written
back to trade.toml in the 27 Dec 1000Z run (the only leg corrected at the time); the "20:45Z"
phrasing corrected append-only to the venue's 20:25Z.

**Process — GOOD, and explicitly NOT the SOL luck-trail pattern:**
- The trail sat under a **structural level the thesis stood on** (the 68.506 higher low), argued
  from the remaining R:R and the twice-rejected target — not parked ticks above the highest print.
  Contrast the prior scorecard's SOL 25 Dec trail (61.90, 0.07 above the highest print 61.83,
  inside noise, "survived by luck," booked as luck). This trail was reasoned, structural, recorded.
- It was **written back to trade.toml** (the stale-toml defect the prior scorecard named on ZEC/SOL
  was repaired here) and the venue timestamp was corrected append-only. The record-keeping is clean.
- The sub-ATR cushion (0.51 ATR under the low) was **flagged honestly the next read** and a backstop
  added rather than silently widened — a priced acceptance, not a hidden defect.

**Counterfactual (answerable from the tape, review.md):** under the ORIGINAL 67.30 stop, the 07:00Z
bar (low 67.194) would have taken it out at (67.30−68.70)/68.70 = **−2.04%**. The trailed 68.30
exited 05:17Z at **−0.58%**. The trail converted −2.04% into −0.58% and exited ~2h earlier — it
saved ~1.46pp = ~1.00/unit × 7.27 units ≈ **7.3 USDT** gross (the same 7.3 as the open-risk cut
16.9→9.6 and the from-entry risk cut 10.2→2.9 the 26 Dec read named).

**Grades:** trail process GOOD; the trail's own claim ("the 68.506 low holds; if it breaks, exit
small") was RIGHT — the low broke and the exit was small. **Quadrant: right for the right reason.**
The outcome validates the trail, but the grade stands on the reasoning, not the saving. **Do NOT
undo the trail because the thesis lost** (recap's own instruction). Caution against overlearning:
the trail saved money HERE because the market kept falling past 67.30; a trail inside noise can be
stopped by a wick the original stop survives. The process lesson is "trail under structure with a
backstop and write it back," not "trails always save money" (§9).

---

## 3. AVAX LONG — `LOSS-2.76%_2026-12-26T0300Z_AVAXUSDT` (keep, origin, line, halving)

### 3a. The keep (23:37Z) — GOOD

**Decided (director line, research_log.txt 23:37Z):** KEEP. "0.88 ATR to the stop (0.670% / 0.878
ATR, ATR14(1h) 0.0433, mark 5.668 at 23:26Z) — the closest live position to its exit; the 5.648
close line is LIVE (invalidation 1h close < 5.648 never printed, mark 0.35% above it). Behind
schedule, not refuted; horizon 28 Dec 08:00Z; higher-low ladder intact. A 5.648 close exits at
market ahead of the 5.63 stop. DO NOT ADD. Levels UNCHANGED (5.79 / 6.06 / 5.63); legs resting
MARK_PRICE + priceProtect. Already halved 69 → 35 (−1.931 realized, booked)."

**Outcome (review.md + venue receipt):** SL 5.63 first touched 28 Dec 02:00Z 1h bar (low 5.621);
first 1m CONTRACT touch 02:46Z (low 5.6300 exactly); the MARK_PRICE trigger fired **02:51:30.200Z**
(orderId 1692305053, priceProtect=true), 2 taker fills, VWAP 5.621086, realizedPnl −5.91200,
commission 0.07869520, **net −5.99069520 USDT** on the 35-unit remainder. Booked at the SL LEVEL:
(5.63−5.79)/5.79 = **−2.76%**. The first completed hourly close below 5.648 was the 02:00Z close
**5.635, printed at 03:00Z — AFTER the 02:51:30 stop exit** (01:00Z close 5.667 still above). TP
6.06 never touched (max high since fill 5.836). Every forecast ladder row missed; horizon 28 Dec
08:00Z passed at close 5.544. Whole-position net: −1.9310028 (halving) − 5.9906952 (stop) =
**−7.9216980 USDT**, plus funding paid −0.01997466.

**Process of the KEEP — GOOD, reason independent of the loss:** at 23:37Z the written invalidation
(1h close < 5.648) was **unprinted** (lowest completed close 5.698), the higher-low ladder was
**intact** (5.694 → 5.704 → 5.736 → 5.740), and the horizon (28 Dec 08:00Z) was **live**. "Behind
schedule, not refuted; a stall is not a refutation" is the correct application of the record's own
rule — a folder never expires for being old, only for a refuted forecast naming a level/print. The
keep respected the written invalidation and the resting bracket. The tape broke the base within ~4h
— the thesis was wrong, the keep was right. **Quadrant (keep): wrong with a good process.**

### 3b. The origin — POOR (the expensive defect, separate from the keep)

The leg was **opened on the venue 24 Dec 10:21:54.681Z (orderId 1689143389) with NO written reason,
no folder, no thesis, no falsifier, no size argument.** The backfill (27 Dec 10:00Z,
decision_tree.dot `backfill`/`facts` nodes) reconstructed the thesis from venue data and labelled
it RECONSTRUCTION; place_at set to the earliest provable moment (the fill candle 26 Dec 03:00Z).
The recap grades it plainly: "a reconstructed thesis is not a decision made with a falsifier in
hand. Judged on what was knowable AT PLACEMENT, the process was wrong — there was no written claim
to check." **Quadrant (origin): wrong with a bad process.** The −7.92 whole-leg loss is the origin
defect's price; the halving and the bracket capped it. The good keep at 23:37Z does NOT retroactively
repair the bad origin — they are graded apart. This is the cycle's one genuinely poor process, and
the green book (§7) does not erase it.

### 3c. Was the discretionary 5.648 close line redundant? — NO (answered by mechanism, not outcome)

The bracket (5.63 MARK_PRICE stop) fired 02:51:30Z; the 5.648 close line first printed 03:00Z
(02:00Z close 5.635). The line never got ahead of the stop **in this tape**. But the two cover
**different failure modes**:
- The **stop** (5.63 touch, MARK_PRICE) fires intrabar on a fast flush through 5.63, before any
  close — exactly what happened (02:00Z bar low 5.621, below both levels).
- The **line** (1h close < 5.648) fires on a slow grind where the close prints below 5.648 but the
  low stays ABOVE 5.63 (e.g. close 5.640, low 5.635) — the stop untouched, the line exits at market
  ahead of it.

In the actual bar the low was 5.621 (below both), so the stop fired first; the line would only have
mattered if the bar had closed below 5.648 with a low above 5.63. The line is a **backstop for the
slow case, complementary not redundant**. The recap's lesson is right: "the discretionary close
line is a backstop the bracket can beat; keep it as a backstop, not a substitute for the stop." Do
not remove the stop because the line exists; do not remove the line because the stop fired first
once. **Sample-size note:** the bracket has now beaten a discretionary close line twice (AVAX 5.648,
HYPE 68.50) — both fast flushes. The slow-grind case where the line adds value has NOT occurred in
the record: **evidence: none — thin data** for the line's distinct payoff. That is a finding about
the record, not a verdict that the line is useless.

### 3d. The halving verdict — RESOLVED (prior scorecard §7 left it open)

The prior scorecard left the 26 Dec 20:24:46.950Z half-close (34 of 69 @ 5.7355, net −1.9310028)
UNRESOLVED because the remainder was live. It is now settled: the trim sold 34 @ **5.7355**; the
remainder 35 stopped @ **5.621086** VWAP. **The sold half exited higher than the kept half.**
Counterfactual (answerable): holding all 69 to the 5.63 stop would have lost ~69 × (5.79−5.63) =
**~11.04 USDT gross** on the stop alone, vs the actual −1.931 (trim) − 5.99 (stop on 35) = **−7.92**.
The halving removed half the dollar risk before the break and saved ~3.1 USDT vs holding the full
leg to the stop. The cut was a reasoned book-tilt reduction (prior scorecard graded the process
RIGHT: alternatives weighed, line stated, "refused to cut at the bottom of an intact structure");
the tape now confirms it reduced damage. **Quadrant: right for the right reason.** The −1.931 is a
cost that bought a smaller loss, not a verdict against the cut.

---

## 4. TAO — `LOSS-1.55%_2026-12-27T2150Z_TAOUSDT` (skip, gate design, latency)

### 4a. The do-not-place-now skip (23:37Z) — GOOD

**Decided (decision_tree.dot `s4_update`, research_log.txt 23:37Z):** the director accepted risk
option (c) DO NOT PLACE NOW. "Mark 179.99 is 0.27% (0.49 pts) above the 179.5 falsifier with the
23:00Z bar closing 00:00Z — buying the falsifier test is not a setup; the mandate permits absence."
Paper fill 181.2 recorded (the bid was traded through on the 23:00Z bar, 10×1m ≤ 181.2 since
23:11Z); venue FLAT (the bid was never placed — prior-cycle signature failure). SL 178.4 STANDS AS
WRITTEN for the paper ticket (no post-fill amendment — thesis contract), "the twice-rejected 0.44
ATR cushion, kept so the paper grade answers the defect honestly."

**Outcome (review.md):** gate print 23:00Z close **181.80 ≥ 179.5** → premise alive, ≥ branch
fires. Paper SL 178.4 first touched 28 Dec 04:20Z (1m low 178.36), inside the 04:00Z 1h bar (low
177.69, close 179.01). (178.4−181.2)/181.2 = **−1.55% PAPER**. TP 190 never touched (max post-fill
high 182.90). Venue flat re-confirmed (positionAmt 0, openOrders [], userTrades []). The idea's own
invalidation (1h close < 179.5) first printed on the SAME 04:00Z bar (close 179.01), after the SL
touch — one event, the stop is the grade.

**Process — GOOD, reason independent of the avoided loss:**
- At 23:37Z the **entry geometry was already invalidated by the tape**: mark 179.99 was BELOW the
  181.2 bid (swept through 23:11–23:25Z), and the read sat **0.49 pts / 0.27% from its falsifier**
  with the deciding bar closing in ~34 min, into an hourly range of 1.38% (fresh ATR 2.4771).
  Placing a long there is "buying the falsifier test itself," with the as-written stop (178.4) in
  the sweep zone the record rejected twice (risk_review §3, learning_pass §4).
- The **mandate permits absence**, and the director chose it ON THE MERITS — the prior scorecard's
  named defect (overriding do-nothing because "the run must leave a ticket," 2025Z TAO) was **NOT
  repeated**. The disagreement with stage-0's "PLACE AS WRITTEN" (22:28Z, pre-cushion-finding) was
  named and carried, not smoothed: "the two reads of this run disagree and both are carried; the
  director chose." That is the thesis contract working.
- The skip's goodness does not depend on the paper loss: even if the tape had rallied, placing at
  0.27% from the falsifier with a sub-ATR stop would still have been a weak setup. The reason is the
  geometry at the decision moment, not the outcome.

**Counterfactual (answerable, review.md):** the pre-committed alternative SL 174.70 would ALSO have
been taken — 07:00Z bar low **174.00** — at (174.70−181.2)/181.2 = **−3.59%**. The skip avoided a
loss the pre-committed alternative would also have taken, and a BIGGER one. The wider cushion lost
more because the direction failure (BTC rolled −3% overnight, taking high-beta TAO with it) ran
past both stops. **Quadrant: wrong with a good process** (the direction call was wrong; the skip
was right). The fund stayed out of a losing direction — mandate-permitted absence validated.

### 4b. The gate design (SL 174.70 / R:R 1.35 option) — GOOD

**Decided (s4_update):** "00:00Z RE-EVALUATION: if the 23:00Z bar closes ≥ 179.5, a venue placement
may be considered ONLY as a NEW recorded decision with SL 174.70 (1.0 ATR below the verified 177.18
floor, R:R 1.35); if it closes < 179.5 the premise is refuted — next stage 0 closes the paper ticket
at market (EXPIRED±%) naming the 23:00Z close."

**Process — GOOD:** the gate **pre-committed the decision rule before the outcome**, named the exact
print (the 23:00Z close), widened the stop outside the noise (1.0 ATR below the verified 177.18
floor = 26 Dec 17:00Z 1h low — NOT the 0.44 ATR defect, NOT the 177.02/177.22 floor sweep trap that
risk_review §3 priced), and priced the R:R honestly (1.35 from 181.2, ~1.89 from an actual ~180
fill). The ≥ branch kept the paper ticket alive and pre-committed the only acceptable placement
geometry; the < branch would expire naming the close. This is the thesis-contract discipline:
pre-commit the rule, do not rewrite after the outcome. The design is sound regardless of what the
tape did.

**Outcome of the gate:** the ≥ branch fired (181.80), but the paper ticket stopped at 04:20Z BEFORE
any new stage-4 decision existed (this run is the first desk since the gate), so the new-ticket
option is **MOOT** — nothing to flag for stage 4. The counterfactual SL 174.70 also stopped (−3.59%).
**The direction failure dominated the cushion debate.** The gate's widened stop was the
record-consistent choice; the tape just ran past it too. **Do NOT overlearn "tight stops are fine"**
from the tight stop losing less here — that is one instance where direction dominated, not a rule
(recap says exactly this; §9).

### 4c. The 9h13m gate-application latency — PROCESS DEFECT, named with a fix

**The defect:** the gate was due **00:00Z** (the 23:00Z bar close). It was applied **09:13Z** this
run (fetches 09:17–09:20Z) — **~9h13m late** (review.md names it honestly). The pre-committed print
(181.80) was used as the gate moment, not any later price, so **the delay did not change the gate's
answer** — the print is fixed. The memory desk applied it correctly and named the delay.

**Whose defect:** NOT the memory desk's application (it used the pre-committed print and flagged the
latency). The defect is at the **gate-design / pipeline-scheduling layer**: the director pre-committed
a **time-specific appointment** ("at 00:00Z, next stage 0 does X") but the pipeline runs on
**operator-initiated cycles, not a clock** — no desk ran between 00:00Z and 09:13Z, and there is no
automated trigger to apply a gate at its due moment. The director knew the run cadence (the
prior-cycle signature failure, the ~11h gap between runs) and still wrote a time appointment the
system cannot keep. The defect is shared between the gate's design (time-specific without a
scheduler) and the pipeline's scheduling (no clock-driven execution).

**Why it was harmless HERE, and why it still must be fixed:** the gate was written BOTH ways — "when
the 23:00Z bar closes at 00:00Z" AND "next stage 0" — and the print was fixed, so the next run could
apply it correctly. The paper ticket also stopped (04:20Z) before any new decision existed, so the
≥ branch's option was moot regardless. **But in a LIVE venue ticket a 9h delay could mean the
difference between placing at the gate and missing the move** — the ZEC miss (§5) is the cautionary
tale, and the ZEC offer's stale-trigger exposure (§5b) is the same scheduling cost realized
(the offer rested ~7h35m after the 02:00Z close printed below the floor until the 09:35Z cancel).

**The fix (concrete, pointed at something the fund controls):**
1. **Write gates as price-event checks, not time appointments.** "The next stage 0 checks the 23:00Z
   close print and applies the ≥/< rule" is robust to run timing — the print is fixed, so any later
   run applies the same answer. This is what actually saved the TAO gate. Make it the standard form.
2. **Price the latency risk explicitly** when a gate is time-critical: name what could happen between
   the due moment and the next run (a fill, a miss, a stale trigger), and pre-commit the response.
3. **For genuinely time-critical gates, add a scheduling mechanism** — a cron-like trigger, an alarm,
   or an operator reminder — so the gate is applied at its due moment, not at the next arbitrary run.
   The pipeline currently has none; that absence is the defect.

The same fix applies to the ZEC miss-condition delegation (§5b): it was written as a price-event
check ("if 787.14 breaks before any bounce to 810... next stage 0 expires"), which is robust — but
the offer rested ~7h35m after the 02:00Z close printed below the floor (the condition effectively
satisfied) until the 09:35Z cancel, a stale-trigger exposure the scheduling gap created. Price-event
form + latency pricing + a scheduler for time-critical cases.

---

## 5. ZEC SHORT LIMIT 810 — `EXPIRED_2026-12-27T2239Z_ZECUSDT` (level, timing, miss)

### 5a. The level choice (810 wall-anchor over the fill-band dissent) — GOOD ex-ante

**Decided (decision_tree.dot `s4_ticket`/`s4_dissent`, research_log.txt 23:37Z):** SHORT LIMIT
0.500 @ 810.00, TP 743.80, SL 848.00, 5x cross. The director FOLLOWED the risk manager's wall-anchored
810 over stage-3's fill-band dissent, and RECORDED the dissent: "Stage 3: 810 is +1.66% above the
fresh mark 796.76 = the >1.5% deep-offer band that fills 4/10; ZEC's own deep offers went 0/2 while
the market fell without us. Director FOLLOWED the wall-anchored 810 because (1) the 808–814 walls
are tonight's DEMONSTRATED supply (they capped the 22:16Z bounce); (2) a mid-coil offer ~804 fills
more often but at R:R ~1.42 in the 23 Nov inside-coil entry shape (the shape that got swept to
902.40); (3) a miss is mandate-permitted ABSENCE — the live BTC short already carries the risk-off
bet, so a missed ZEC fill is not a lost edge, it is the fund staying out at a bad price. What would
make stage 3 right: the tape breaks 787.14 without bouncing to 810. That miss is priced, not hidden."

**Outcome (review.md + venue receipt):** never filled — NO 1m bar ≥ 810 since placement; max high
since the break **799.44 at 01:06Z** (1.31% below the offer). The move RAN: 02:00Z hourly close
786.01 below the floor, 06:00Z low 773.28, **07:48Z 1m low 766.44** (5.38% below the offer). Bare
EXPIRED by the pre-committed miss condition; entry orderId 3045943463 CANCELED 09:35:20.600Z,
executedQty 0. Primary falsifier (1h close > 836.22) never printed. **Direction RIGHT** (price 30.63
below the offer at expiry; a fill would be +3.78% open), **entry sequence MISSED** — the priced
dissent realized.

**Process — GOOD, reason independent of the miss:**
- The **810 wall-anchor was demonstrated supply**: the 808–814 ask walls (~$1.4M, market_read F5
  22:49Z) capped the 22:16Z bounce to 811.68. The level was read off fetched structure, not a fib.
- The **dissent was priced, not hidden** — the thesis contract working as intended. The director
  gave three reasons and named the exact condition that would make stage 3 right. The miss was
  anticipated in writing before the outcome.
- The **mandate permits absence**, and the BTC short already carried the risk-off bet (r 0.935,
  beta 1.56; size 0.500 argued as ONE macro exposure, correlated stop-out named at 35.97 USDT =
  4.59% of equity). A missed ZEC fill was the fund staying out at a bad price, not a lost edge.
- The **SL 848 was sweep-proof** (1.006 ATR above the 836.22 falsification print, above the 844.40
  ceiling), the **TP 743.80 interior** on fetched structure (measured move 738.06, demand 742.94),
  the size argued. Every level traces to a fetched source.

**Was following the wall-anchor good process ex-ante? Yes.** The near-market alternative (~804) was
the 23 Nov inside-coil shape that got swept to 902.40; the breakdown STOP_MARKET under 787.14 was
R:R ~0.71 to 743.8 (thin, taker, late-trigger decay n=3). None of the alternatives was clearly
superior ex-ante. The director chose absence over a bad price and priced the miss. **The realized
miss is the priced risk firing, not a process failure.** The stage-3 dissent was a well-calibrated
risk assessment the director knowingly accepted — its realization does not make the director's
process bad. **Quadrant: right for the right reason, with a priced miss** (direction right, process
right, entry sequence missed as anticipated; nothing banked, so NOT "right by luck").

**Sample-size caution:** ZEC deep offers (>1.5% above spot) are now **0/3** while the market fell
without us (28 Oct +1.15%, 14 Dec +2.62%, 27 Dec +1.66%) — n=3, an anecdote, but the sign is uniform
and it is the THIRD time this exact geometry missed. The next cycle's ZEC retest candidate prices
NEAR-MARKET (~786–788, ≤1%, the 95%-fill band) — the record's fix applied (§8). Do not overlearn
"deep offers always miss" into a law (§9).

### 5b. The placement timing (separate from the level) — GOOD; re-price not obligated

**The question:** the 787.14 coil floor BROKE at **23:33Z** (1m low 785.55), ~4 min BEFORE the
director's 23:37:14Z signature (whose freshest data was the 23:26Z mark 796.76). Did that break
obligate a re-price before placing?

**The record's answer (execution append, research_log.txt 23:33Z observation + s5_exec):** the break
was **RECLAIMED 23:34–23:36Z** (1m closes 787.76 / 790.11 / 792.00); at placement (23:50:48.200Z)
the mark was 797.72, the floor reclaimed. "This is a break-and-RECLAIM, not a running breakdown...
The ticket's s4_falsifier MISS CONDITION delegates the expiry judgment to the NEXT stage 0... the
move did NOT run (price reclaimed), so this desk placed the signed ticket as-is and flags the print
for stage 0's decision."

**Process — GOOD:**
- The miss condition's trigger is "if 787.14 breaks BEFORE any bounce to 810 the offer misses
  **while the move runs**." At placement the move had NOT run (price reclaimed within 3 min). A
  wick break that reclaims inside the coil's demonstrated two-way range (787–836) is NOT a running
  breakdown — it is exactly the two-way behavior the ticket's forecast explicitly drew ("the bracket
  must survive the coil's demonstrated two-way range without leaning on the path").
- The director had **already pre-committed the response** to a floor break: the miss condition
  delegates the judgment to stage 0 rather than requiring an immediate re-price. The execution desk
  honored that pre-commitment, placed as signed, and **flagged the print honestly** — a reasoned,
  recorded judgment, not a silent omission. Re-pricing on every reclaimed wick would be path-driven
  management, the very thing the record warns against.
- The 11-min data gap at signature (23:26Z mark → 23:37Z sign) and the 13m34s signature→placement
  lag (23:37:14Z → 23:50:48Z, spent diagnosing the −1102 wrapper defect, §6) are **minor freshness
  costs, not grade-changing defects**: the pre-check mark 795.14 (23:41:56Z) and placement mark
  797.72 were both below 810 and inside the ±5% band; the geometry was intact at placement.

**Outcome:** the reclaim FAILED overnight (max bounce 799.44/798.40, never near 808–814), the 02:00Z
close 786.01 printed below the floor, the move ran to 766.44. The miss condition fired at stage 0
(this run), which walked the 1m tape and correctly found it satisfied. **The pre-committed mechanism
worked as designed.** The placement timing was good process; the miss is the priced risk.

**The residual scheduling cost (named, same fix as §4c):** the offer rested unfilled from the move
running until the cancel (09:35:20Z) — **stale-trigger exposure** of ~7h35m from the 02:00Z close
below the floor (786.01), or ~1h47m from the 07:48Z flush low (766.44), to the cancel (a later
bounce to 810 could have filled inside possibly-reclaimed structure, the 18 Dec / 16 Dec lessons).
No fill occurred (max bounce 799.44 < 810), so it was harmless THIS time, but it is the same
pipeline-scheduling gap as the TAO latency: a price-event condition was satisfied hours before the
next run could act. The miss condition was written as a price-event check (robust), but the fund
carried the stale-trigger risk until the next run. Fix: price the latency, and for resting offers
whose invalidation has effectively printed, consider a scheduler or a pre-committed auto-pull (§4c).

---

## 6. Execution desk — placement standard adherence + cancel — GOOD

**Decided/done (ZEC folder `s5_exec` + `s6_exec_cancel`, research_log execution appends):**
- The `place_bracket_order` MCP wrapper was REJECTED: HTTP 400 **−1102** "Mandatory parameter
  'secondDrivenId' was not sent, was empty/null, or malformed." Diagnosed against the **official
  docs** (github.com/asterdex/api-docs, cloned to `artifacts/aster-api-docs`) + iterative −1102 field
  errors. Correct schema found: firstDrivenId AND secondDrivenId PRESENT on every sub-order (docs
  say optional; venue validator requires them; sentinel "0" = no driver); closePosition = JSON
  BOOLEAN; priceProtect = STRING (opposite of closePosition); exits mutual-cancel wired
  (TP→"3"/SL→"2", secondDrivenOn FILLED, secondTrigger CANCEL_ORDER), closePosition=true, no qty.
- Placed via **`place_strategy_order`** (the documented escape hatch for custom trigger wiring) —
  **SAME OTOCO, SAME levels, SAME protection, NOT a naked-leg fallback.** Five rejected −1102
  attempts placed NOTHING (parameter validation precedes placement; ZEC openOrders [] confirmed
  between attempts); accepted on the 6th call. strategyId 40103034, OTOCO WORKING, failureCode 0,
  entry orderId 3045943463 NEW resting @810, TP/SL PENDING spawn-on-fill (MARK_PRICE + priceProtect,
  closePosition=true). Placed 23:50:48.200Z, **verified same read 23:50:57.773Z** (~9.5s later).
- Cancel this run (09:35:20.600Z) **verified with strategy dissolution**: openOrders ZECUSDT = [];
  get_strategy_open_order(OTOCO,40103034) → −2013 "Order does not exist."; get_strategy_history_order
  → strategyStatus EXPIRED at the SAME ms 09:35:20.600Z (sub1 CANCELED, TP/SL subs PENDING orderId 0
  — never spawned, placeholders in the terminal record, named not smoothed); get_order read-back
  CANCELED; positionAmt 0.000. The stale-trigger risk removed.

**Process — GOOD, the standard met:**
- The record's named execution failures are all naked-window / dropped-leg / orphan / unplaced:
  **BTC naked 15m33s**, **HYPE naked 5h09m53s**, TAO 1600Z TP silently dropped (4h no target), SOL
  orphan stop, cycle-002 TAO not placed (prior scorecard §8). The bar the fund already met: **AVAX
  bracket auto-spawned 81ms after fill** (26 Dec 03:56:00.231Z, web-UI placed). The ZEC OTOCO
  spawn-on-fill mechanism **structurally eliminates the manual-leg naked window** — the legs spawn
  automatically on fill, verified at placement with the wiring intact. This meets the AVAX 81ms bar.
- The wrapper bug was **diagnosed against official docs and reported, not silently worked around**;
  the five rejected attempts were verified to place nothing; the fallback preserved the SAME
  protection (not a naked leg). The receipt was mirrored into decision_tree.dot + research_log.txt
  in the same run (the stale-toml / unrecorded-action defects repaired).
- The cancel was verified on the venue's own answer with full strategy dissolution — no orphan, no
  improvisation, the OTOCO dissolved exactly as predicted.

**One honest limit (evidence: thin):** the ZEC TP/SL legs NEVER SPAWNED (the entry never filled), so
the **API spawn-on-fill mechanism was verified at PLACEMENT (wiring intact, PENDING legs) but NOT
exercised on a live API fill.** The AVAX 81ms spawn was web-UI placed (web_st_ ids); the ZEC API
`place_strategy_order` schema is discovered and placement-verified, but the actual spawn-on-fill is
untested. The next cycle's ZEC/SOL tickets, if placed via this API mechanism and filled, will be the
first live test — the s5_exec note already requires "NEXT RUN must verify the TP/SL legs spawned
(status NEW, real orderIds) after the entry fills." Carry that verification requirement (§8).

---

## 7. Book-level outcome vs decision quality — the green number does not grade the process

**Outcome (book_review.md, income reconciled to the digit):** REALIZED_PNL +6.95144 (BTC +16.00,
HYPE −3.13656, AVAX −5.912) + COMMISSION −0.27722014 + FUNDING_FEE +0.01576741 = **+6.68998727 USDT**
net since 27 Dec 22:00Z. USDT wallet −45.34257584 (22:20Z) → −38.65258857 (09:17Z) = +6.68998727,
exact. Equity (sum of the four stable wallet balances) **784.60876397 ≈ 784.61**. Venue **FLAT**
(zero non-zero positions across 654 symbols); one resting ZEC order flagged and cancelled. TAO loss
is PAPER (no venue PnL); ZEC miss is ABSENCE (no PnL).

**The decision quality, kept apart:** the book is green because the **BTC win (+16.00) outweighed
the HYPE (−3.335) + AVAX (−5.99) stops** — not because every decision was good. The process grades
stand independent of the +6.69:
- BTC keep GOOD (right for the right reason) — the win was skill, not luck.
- HYPE keep GOOD + trail GOOD (wrong with a good process / right for the right reason) — the losses
  were the thesis failing, not the method.
- AVAX keep GOOD but **origin POOR** (wrong with a bad process at the origin) — the −7.92 whole-leg
  loss is the origin defect's price. **The green book does not erase the bad origin.** A position
  opened with no written reason lost money; that is the cycle's one genuinely poor process, and it
  is booked as such even though the account ended up.
- TAO skip GOOD + gate GOOD, **latency DEFECT** — the skip avoided a venue loss, but the 9h13m gate
  delay is a real process defect that was harmless here only because the print was fixed and the
  paper ticket stopped first.
- ZEC level GOOD + timing GOOD — the miss was the priced risk, mandate-permitted absence.
- Execution GOOD — the standard met.

**The protocol's rule applied:** "a win from a bad process is booked as a loss." The AVAX origin is
the bad process that lost; it is not redeemed by the BTC win elsewhere in the book. Conversely, the
HYPE/AVAX good-process keeps that lost are NOT defects — do not change a method because a good call
lost. The +6.69 is an outcome; the ledger above is the process. They are not merged.

---

## 8. Carry-forward — what the NEXT cycle (ZEC/SOL short-retest candidates) should carry as graded lessons

Each lesson points at the ticket that earned it. These are evidence with sample sizes, not rules;
the allocator prices, the director decides (non-goal: no ticket decision here).

1. **Price the entry near-market where the tape can reach it, or accept absence openly.**
   ZEC deep offers (>1.5%) are 0/3 while the market fell without us (28 Oct / 14 Dec / 27 Dec,
   `EXPIRED_2026-12-27T2239Z_ZECUSDT` + the two prior EXPIRED folders). The next ZEC candidate
   (`IDEA_2026-12-28T0941Z_ZECUSDT`) prices ~786–788 (≤1%, the 95%-fill band) — the fix applied.
   The wall-anchor 810 was good process ex-ante but missed; the near-market retest is the record's
   winning shape (every ZEC short winner offered ≤0.76%). n=3 deep-offer anecdote, uniform sign.

2. **The SL must sit above the DEMONSTRATED sweep range, not the last polite rejection — and the
   next ZEC SL zone is NOT clean air.** The 23 Nov sweep ran to 902.40 far above the 816 wick the
   SL leaned on (`LOSS-3.40%_2026-11-23T1054Z_ZECUSDT`); the ZEC 848 SL sat 1.006 ATR above 836.22
   (sweep-proof). But this cycle's market_read §2a flags the next ZEC SL ~800–802: the 24h VWAP
   799.55 sits INSIDE it, the coil-anchored VWAP 803.15 just above, 7.5% of volume accepted 798.4–802,
   and the 03:00Z reclaim already swept 798.40 once. An SL at 800–802 is <1×ATR (12.67) from the
   sweep print and under the coil mean — a mean-reversion sweep to 803 takes it out. Tape-clean air
   starts above 811.68, then 819/825.08, then 836.22. The SOL SL ~60.5–60.6 is the 18 Dec sub-0.6%
   wick-sweep geometry (`LOSS-2.88%_2026-12-18T1012Z_SOLUSDT`); sweep-proof per tape is above 61.32.
   Price the SL above the demonstrated sweep, not at the coil mean.

3. **Interior TP on fetched structure, never at the extreme; "exit at the shelf, not above it."**
   Every ZEC short winner's TP was interior (VWAP magnet or 0.72–0.73×); the HYPE TP 70.90 sat above
   the twice-rejected 70.93 top and missed by 0.25 at the fourth test (`LOSS-0.58%` recap); the 25
   Dec ZEC long TP 844 was one shelf too high. The "final forecast step one shelf too far" signature
   is the record's recurring distance miss. The next ZEC TP ~743–748 is interior on the 742.94/738.06
   structure; the SOL first target 57.91 is only −2.3% (fees eat more) — the thin-R:R caution stands.

4. **One macro bet, size ONCE.** ZEC+SOL shorts are correlated (r 0.795 24h / 0.815 48h, this
   cycle's market_read §5; β ZEC~BTC 1.47, SOL~BTC 0.93). The 23 Dec BTC+BNB shorts died in ONE
   24 Dec 05:00Z bar, −3.88% combined (`LOSS-1.54%_2026-12-23T0936Z_BTCUSDT` +
   `LOSS-2.34%_2026-12-23T0901Z_BNBUSDT`). The beta math: ZEC SL 800–802 dies at BTC ~49136–49221 (a
   routine mean-reversion bounce, NOT the 49900 falsifier); SOL SL 60.5–60.6 dies at BTC ~49900–49990
   (≈ the falsifier itself). Taking both is legitimate (the operator asked for two) but the director
   must size the macro exposure ONCE, not as two independent edges. The shared market-wide falsifier
   is a BTC reclaim of 49900 that holds.

5. **Falsifier discipline: keep while unprinted, cut when printed; the remaining R:R is the cost of
   being right early, not a cut reason.** The BTC KEEP (`WIN+3.21%`) held a 0.44-R:R short whose
   falsifier never printed and won; the HYPE/AVAX keeps respected unprinted lines and lost when the
   structure broke. The bracket, not the path, banks the money; "the endpoint is the forecast; do
   not size, trail or abandon on the path" (SOL 25 Dec recap, re-confirmed BTC/HYPE). Decide "should
   I hold this?" separately from "would I enter this here?"

6. **No position opens without a written, falsifiable thesis and a size argument BEFORE placement.**
   The AVAX origin (`LOSS-2.76%` recap) is the evidence: a leg opened with no written reason lost
   −7.92 whole-leg; the backfill reconstructed the thesis but "a reconstructed thesis is not a
   decision made with a falsifier in hand." This is the cycle's one poor process and the rule it
   earns. A position the record cannot see is a position the record cannot learn from.

7. **Discretionary close lines are backstops the bracket can beat — keep them as backstops, not
   substitutes for the stop.** AVAX 5.648 and HYPE 68.50 lines were both beaten by fast flushes
   (the stop fired intrabar before the close printed). They cover the slow-grind case (close below
   the line, low above the stop), which has NOT occurred yet — evidence: none, thin data. Do not
   remove the stop because the line exists; do not remove the line because the stop fired first.

8. **Trail under structural levels with a backstop, and write it back.** The HYPE trail
   (`LOSS-0.58%`, 26 Dec 20:25Z) was reasoned, structural, recorded, written back to trade.toml,
   and converted −2.04% into −0.58%. Contrast the SOL 25 Dec luck-trail (inside noise, survived by
   luck). Do NOT undo a good trail because the thesis lost. The sub-ATR cushion must be priced
   explicitly in writing (the HYPE 09:55Z read did), not silent.

9. **Fix the gate-scheduling defect (§4c).** Write gates as price-event checks (robust to run
   timing), price the latency risk, and add a scheduler for time-critical gates. The TAO 9h13m
   delay was harmless (print fixed) but a live ticket could miss the move; the ZEC stale-trigger
   exposure (offer rested ~7h35m after the 02:00Z close below the floor until the 09:35Z cancel) is
   the same gap. The next cycle's resting ZEC/SOL offers should carry an expiry/invalidation and a
   pre-committed pull response (the 18 Dec freshness lesson).

10. **Execution standard: OTOCO spawn-on-fill, MARK_PRICE + priceProtect, verify same-read, mirror
    the receipt.** The AVAX 81ms auto-spawn is the bar; the ZEC API placement met it (§6). The API
    spawn-on-fill is UNTESTED on a live fill (the ZEC entry never filled) — the next run MUST verify
    the TP/SL legs spawned (status NEW, real orderIds) after the entry fills, and cancel/dissolve
    cleanly if it expires. The −1102 wrapper schema is now documented in the ZEC folder; reuse it,
    do not re-discover it.

11. **The skip is a valid answer; do not override do-nothing because "the run must leave a ticket."**
    The TAO do-not-place (`LOSS-1.55%`) and the ZEC priced absence (`EXPIRED`) both honored the
    mandate's permission to be absent. The 2025Z TAO defect (overriding the JEV's top do-nothing
    option for pipeline compliance) was NOT repeated this cycle. Keep it that way.

---

## 9. What NOT to overlearn from single outcomes (sample sizes!)

- **"Tight stops are fine" — NO.** The TAO tight stop (178.4, 0.44 ATR) lost LESS than the widened
  174.70 (−1.55% vs −3.59%) only because the direction failure ran past BOTH stops. n=1, direction
  dominated. The gate's widened stop was the record-consistent choice; the record has rejected the
  sub-ATR cushion twice and paid for it twice more (BNB 0.34 ATR, SOL 18 Dec 0.2%, the 2025Z TAO
  rejections). Do not generalize one instance into "tight stops are fine." (`LOSS-1.55%` recap.)

- **"Deep offers always miss" — not a law.** ZEC deep offers 0/3 is an anecdote with a uniform sign,
  not a base rate. The near-market fix is supported (every ZEC winner offered ≤0.76%; the ≤1% band
  fills 19/20), but the deep-offer bucket is n=10 overall (4 filled) and ZEC-specific n=3. Price the
  entry near-market as the record's leaning, not as a rule that forbids a deep offer when the
  geometry genuinely demands it. (`EXPIRED_2026-12-27T2239Z` + learning_pass §2.)

- **"Trails always save money" — NO.** The HYPE trail saved 1.46pp HERE because the market kept
  falling past the original stop. A trail inside noise can be stopped by a wick the original stop
  survives (the SOL 25 Dec luck-trail is the counter-example). The process lesson is "trail under
  structure with a backstop and write it back," not "trails always save money." (`LOSS-0.58%`.)

- **"The green book means good process" — NO.** The +6.69 is the BTC win outweighing the stops. The
  AVAX origin (no written reason) is a POOR process that lost money; the TAO latency is a defect
  that was harmless here. The green number does not redeem them. (§7.)

- **"Discretionary close lines are redundant" — not yet.** The bracket beat the close line twice
  (AVAX, HYPE), both fast flushes. The slow-grind case where the line adds value has not occurred:
  evidence: none — thin data. Keep the line as a backstop; do not delete it on n=2 fast-flush
  instances. (§3c.)

- **"BTC shorts always win" / "ZEC is the best bucket, size up" — NO.** BTCUSDT is n=6, 2W/4L,
  −1.53% gross; ZEC SHORT n=11, 4W/2L/1 EXPIRED+1.14%/4 bare EXPIRED. Both are anecdotes. The BTC
  win was good process, not a symbol edge; the ZEC bucket's uniform sign is real but n=11 is small
  and the deep-offer misses are part of it. Carry the evidence with its sample size; do not size by
  a bucket of four. (book_review stage-0b; learning_pass §1.)

- **"The API bracket is proven" — not yet.** The ZEC OTOCO was verified at PLACEMENT but never
  spawned on a live fill (entry unfilled). The AVAX 81ms spawn was web-UI. The API spawn-on-fill is
  untested; the next live fill is the first test. Verify, do not assume. (§6.)

---

## 10. Unresolved register

**Resolved this cycle (the tape answered):**
- **AVAX half-close verdict** (prior scorecard §7, was UNRESOLVED): RESOLVED — the trim sold 34 @
  5.7355, the remainder 35 stopped @ 5.621086; the sold half exited higher; the halving saved ~3.1
  USDT vs holding all 69 to the stop. Right for the right reason. (§3d.)
- **Cycle-002 TAO 181.2 outcome / stop-cushion question** (prior scorecard §6, was open): RESOLVED —
  paper fill 181.2, SL 178.4 touched 04:20Z (−1.55% paper); the counterfactual SL 174.70 also stopped
  (07:00Z low 174.00, −3.59%); direction dominated the cushion; the skip avoided the venue loss.
  (§4.)
- **ZEC 810 miss condition** (delegated by s4_falsifier): RESOLVED — 787.14 broke 23:33Z before any
  bounce to 810, max bounce 799.44, move ran to 766.44; condition satisfied, bare EXPIRED, cancelled
  + verified. (§5.)

**Still UNRESOLVED (prior-cycle items, out of this cycle's scope; no new venue history fetched —
non-goal no venue calls):**
- **ZEC 25 Dec amendment placement time / order type** (prior scorecard §1): the 844→826 amendment's
  reasoning was discarded by the repo owner; the 17:00Z candle crossed 826 before the 18:59:28 fill.
  Needs ZEC venue order history. The amendment remains an unverified decision that paid — do not
  credit it as repeatable skill.
- **ZEC instructed SL trail 771→790.5** (prior scorecard §1): whether executed, and the exit-time SL
  order level, not in the record.
- **SOL 25 Dec trail venue timestamp** (prior scorecard §2): logged "20:45Z," probably ~20:25Z (the
  HYPE/AVAX correction), unverified.
- **TAO 18:59Z pull actor/ground** (prior scorecard §5): no surviving decision record for the
  cancellation of the 179.7 ticket.

**New thin-data findings (this cycle):**
- The **API spawn-on-fill** mechanism is untested on a live fill (§6, §9) — the next ZEC/SOL fill is
  the first test.
- The **discretionary close line's slow-grind payoff** has no instance in the record (§3c, §9) —
  evidence: none.
- The **ZEC entry updateTime advance** (07:00:02.650Z with status NEW / executedQty 0, no fill) —
  cause not diagnosed by stage 0 or the execution desk; named, not smoothed. A venue reporting
  artifact, harmless (executedQty 0 and cumQuote 0 confirm no fill), but unexplained.

---

*Every grade above cites its folder and its print. Process and outcome are kept apart: the BTC win
is booked as skill (right for the right reason), the AVAX origin as a bad process that lost, the TAO
latency as a defect with a fix, the ZEC miss as a priced mandate-permitted absence. The green +6.69
does not grade the process. No ticket is decided, no venue call made, no other desk's file edited.
The graded cycle is handed to the record and to the next cycle's learning pass.*
