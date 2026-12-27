# Scorecard — run 2026-12-27T2220Z

Grader: the scorekeeper (memory desk). Written ~22:45Z 27 Dec 2026.
Method: `agent/trading-manual/record-format.md` grading rules (LIMIT fills on touch; fill
candle counts SL only; both-touch candle is a LOSS; walk from the candle overlapping
`place_at`; booked % is gross price move on one unit, fill→exit; unfilled-and-pulled =
bare EXPIRED, no %) and the `postmortem-protocol` quadrants. **Process and outcome are
graded separately and never merged. A win from a bad process is booked as a bad process.**
Every grade cites the folder and the print. Counterfactuals the tape can still answer are
named; ones it cannot are marked UNRESOLVED.

No earlier scorecard exists in `docs/runs/` (only this run folder, with `venue_audit.md`
and `book_review.md`). This is the first scorecard; it starts the ledger.

Sources read: the five terminal folders in scope (review.md, recap.md, trade.toml,
decision_tree.dot, outcome_candles.csv, research_log.txt, graphpoints.csv), the two live
folders `PENDING_2026-12-27T2150Z_TAOUSDT` and `PENDING_2026-12-26T0300Z_AVAXUSDT`, this
run's `venue_audit.md` + `book_review.md`, and `git log` (to test the "discarded record"
claim). No venue calls were made; no trade folder was edited; no new trade idea is proposed.

---

## Ledger

| Folder | Decided | Outcome | Process grade | Thesis grade | Quadrant | Luck / skill |
|---|---|---|---|---|---|---|
| `WIN+4.31%_2026-12-25T2050Z_ZECUSDT` | LONG LIMIT 793 / TP 844 / SL 771; venue TP later amended 844→826 | WIN +4.31% (venue avg 827.2076) | **Mixed** — original ticket good; amendment reasoning UNRESOLVED (discarded); record-keeping WRONG (stale toml) | Right (dip-then-climb); TP one shelf too high | thesis right / process mixed | original entry = skill; the banked exit = unverified decision that paid (do not credit as repeatable skill) |
| `WIN+3.26%_2026-12-25T2050Z_SOLUSDT` | SHORT LIMIT 61.45 / TP 59.45 / SL 62.70; stop trailed 62.70→61.90 | WIN +3.26% (TP 59.45 to the tick) | **Right** on the ticket; the trail sub-decision WRONG (stop inside noise) | Right (direction, entry, exit all to the tick) | right for the right reason (ticket); the trail = right by luck | ticket = skill; trail survival = luck (recap says so itself) |
| `EXPIRED_2026-12-26T1600Z_TAOUSDT` | LONG LIMIT 175.5 / TP 190 / SL 168.3 | EXPIRED, no % (low 177.18, TP printed 190.57) | **Right** on the decision; execution WRONG (TP silently dropped, 4h no target) | Right (breakout real, target printed) | wrong-with-good-process on participation; execution defect separate | read = skill; non-participation was a stated risk that fired |
| `EXPIRED_2026-12-26T2025Z_TAOUSDT` | LONG LIMIT 178.2 / TP 189.5 / SL 174.3 | EXPIRED, no % (low 179.58, 0.77% too deep) | **Wrong** on entry depth (knowingly against the record; do-nothing overridden for pipeline) | Right (structure held, direction up) | thesis right / process wrong — no participation, so no luck paid | read = skill; entry pricing = the defect, cheap version (nothing earned) |
| `EXPIRED_2026-12-27T1000Z_TAOUSDT` | LONG LIMIT 179.7 / TP 189.5 / SL 174.3 (re-priced UP) | EXPIRED, no % (low 183.70, high 189.35 shy of TP) | **Mixed** — fix direction right, falsifier stated; still a passive bid in an expanding leg; expiry reason under-named, pull actor unrecorded | Right (rally to ~189 real) | thesis right / process mixed | re-price = skill applied; miss = the same non-participation cost |
| `PENDING_2026-12-27T2150Z_TAOUSDT` (cycle-002) | LONG LIMIT 181.2 / TP 190 / SL 178.4 | UNKNOWN — never placed (signature failure); bid untouched | **Strong reasoning, one unpriced risk** (stop cushion ~0.5 ATR); execution gap = not placed | Not yet testable | open — outcome unknown | reasoning graded now; no outcome to separate yet |
| AVAX half-close (in `PENDING_2026-12-26T0300Z_AVAXUSDT` + `EXPIRED_2026-12-26T2025Z_TAOUSDT`) | 34 of 69 closed MARKET 26T20:24:46Z @5.7355, −1.931 USDT net | Realized −1.931; remainder 35 live, bracket untouched | **Right** — reasoned, recorded, alternatives weighed, line stated | UNRESOLVED (remainder hasn't reached TP/SL) | process right / outcome unresolved | cut = skill (reasoned); −1.931 is a cost, not a verdict |

---

## 1. ZEC — `WIN+4.31%_2026-12-25T2050Z_ZECUSDT`

**Decided (trade.toml):** LONG LIMIT 793.0, TP 844.0, SL 771.0, place_at 2026-12-25T20:53:23Z,
fill_price 793.0. **Thesis as written (research_log.txt):** bid the 792.96–796.28 five-hour
shelf; recovery works back through the 826.84 double top to the 844.4 spike high.
**Falsifier as written:** "an hourly close below 772.6 (vwap48) or a failure of the 826.84
double top followed by a lower high"; hard stop 771 = the 764–773 vwap48/72 band gone.
The decision_tree.dot shows a two-pass JEV: pass-1 stop 779 was flagged CONTRADICTED (inside
the vwap band), pass-2 moved it to 771 below vwap48 772.6 — the falsifier was repaired before
placement, not after the outcome. Evidence gathered with links (Aster klines, CoinGlass,
Binance coin-OI showing short-covering, calendar, CryptoPanic whale wire), counter-case
quoted (covering rally, 13:00Z distribution bar, LIMIT worst bucket, ZEC 4 losses in 13).

**Outcome (outcome_candles.csv + review.md):** fill 793; max high since placement 836.22
(25T22:00Z) < recorded TP 844; min low 789.15 (26T04:00Z) > SL 771 — the recorded bracket
was never touched. The venue position went FLAT through an **amended** TP 826 (order
3041391073), 0.630 @ avgPrice 827.2076190, 2026-12-27T18:59:28.250Z; attached SL 3044040759
EXPIRED at the same updateTime. Booked (827.2076190 − 793)/793 = **+4.31%**. Price then faded
to 804.40 by 20:00Z. The review correctly grades the venue-reality exit, not the untouched
recorded bracket.

**Process — three separate things, graded apart:**
- *Original ticket:* good. Falsifier stated and repaired pre-outcome, levels honest, evidence
  sourced, counter-case quoted. The one flaw the recap itself names: TP 844 sat above the 836
  shelf that rejected twice (836.22 pre-fill, 835.57 at 27T18:00Z) — "the exit belongs at the
  shelf, not above it." That is a level-honesty miss on the target, not on the stop.
- *The amendment 844→826:* **UNRESOLVED — reasoning not in the record.** review.md: "the
  previous cycle's record of that amendment was discarded by the repo owner; the amendment
  never made it into trade.toml." `git log` confirms it: between `9e63d30` (10:00Z run, which
  logged "TP 844 UNCHANGED" and instructed only a stop trail) and `51ffcaa` (21:00Z book
  review that found the venue flat) there is **no commit carrying the amendment decision**.
  The level choice (826, just under the 826.84 double top and below the twice-rejected 836
  shelf) is consistent with the recap's own lesson and the outcome was good — but a decision
  whose reasoning was discarded cannot be graded as skill. It is an unverified decision that
  paid. Do not book it as a repeatable habit.
- *Record-keeping:* **WRONG.** trade.toml still reads tp 844 / sl 771. The 09:55Z read
  instructed "TRAIL SL 771 → 790.5 … TP 844 UNCHANGED" and said the file would be updated
  "when it is [executed]"; neither the trail nor the amendment was ever written back. Whether
  the 790.5 trail was even executed is not in the record (the exit-time SL order 3044040759
  is unnamed as to level). The HYPE folder did write its trail back (10:00Z run corrected
  sl 67.3→68.3); ZEC did not. Same defect, inconsistent repair.

**Record defect in the terminal write-up (named, not smoothed):** review.md states "Fill:
LIMIT at 793 (candle 2026-12-25T20:00:00Z)" and recap.md TL;DR says "filled on placement."
Both contradict the folder's own outcome_candles.csv — the 25T20:00Z candle low is **799.60**,
above 793; the first touch of 793 is the **26T04:00Z** candle (low 789.15). The 26T20:20Z
stage-0 log already had it right ("Fill located at 26 Dec 04:00Z") and warned "the 836.22 high
… is a PRE-FILL print … Do not credit the ticket with 836." The booked % is unaffected (fill
price 793 either way), but the terminal review misstates the fill candle and the recap repeats
it. A grader reading only review.md would credit the ticket with the pre-fill 836 spike.

**Grades:** thesis RIGHT (shape and dip correct; target one shelf high). Process MIXED —
original ticket right, amendment UNRESOLVED, record-keeping wrong. **Quadrant:** thesis right /
process mixed; the paid exit sits in "right by luck" *to the extent the amendment was not a
reasoned, recorded call* — which the record cannot confirm either way. **Luck vs skill:** the
793 entry and the dip-then-climb read are skill; the +4.31% banked at 827.21 is an unverified
amendment that happened to fill into a rising tape before the fade. Book the win, do not credit
the amendment as skill until its reasoning is recoverable.

**Counterfactuals:**
- *Answerable from the tape:* holding for the recorded 844 would have left the position open
  through the fade to 804.40 (20:00Z close, +1.44% from fill) — the amendment banked ~+4.31%
  where holding round-tripped most of the 18:00Z peak (835.57, +5.37%). The amendment's
  *outcome* was good.
- *UNRESOLVED (needs venue order history, not fetched; non-goal no venue calls):* the 27T17:00Z
  candle high 832.21 already crossed 826. A resting 826 TP placed before ~17:45Z would have
  filled an hour earlier at 826. The observed fill at 18:59:28 at avg 827.21 (> 826) is
  consistent with a late placement into a rising tape (or a late-triggered TP_MARKET). The
  amendment's placement time and order type are not in the record; the 2-second proximity to
  the TAO pull (18:59:26.150Z) suggests one unrecorded ~18:59Z execution moment did both.

**What would have made it better:** target at the 826–836 shelf, not above it; write every
venue amendment and instructed trail back into trade.toml in the same run; keep the amendment's
reasoning in the folder so the next cycle can grade it; fix the fill-candle line in the review.

---

## 2. SOL — `WIN+3.26%_2026-12-25T2050Z_SOLUSDT`

**Decided (trade.toml):** SHORT LIMIT 61.45, TP 59.45, SL 62.70, place_at 2026-12-25T20:53:29Z,
fill_price 61.45. **Thesis/falsifier as written (decision_tree.dot):** entry = vwap24 61.42 +
15m vwap48 61.44 confluence (a sale into strength); TP = vwap168 59.44; "invalidation: a move
to 62.70 = the 62.24/62.46/62.64 triple top broken, the fade is wrong." Evidence sourced;
counter-case quoted (SOL own record 0W/3L −7.08%, two of those losses shorts into this exact
fade; LIMIT worst bucket; squeeze risk with F&G 15 and 1.44:1 short liquidations). JEV
short p=0.85 vs long p=0.15.

**Outcome (outcome_candles.csv + review.md):** fill 61.45 in the 25T22:00Z candle (five hours
ahead of the forecast's 26T03:00Z fill row); highest post-fill print 61.83; TP 59.45 touched
27T02:00Z (low 59.38) and again 03:00Z (low exactly 59.45). Booked (61.45 − 59.45)/61.45 =
**+3.26%** gross; venue 8.13 SOL = +16.26 USDT before fees. The market spent 22 of 28 hours
in 59.6–60.6 and delivered the whole move in the final two hours.

**Process:** RIGHT on the ticket. Falsifier stated before outcome, levels honest (entry and
exit both named VWAP/shelf levels, both traded to the tick), evidence gathered, counter-case
quoted, size argued from the archive's profitable short side. The forecast *path* (a one-way
24h drift) was wrong, but the recap correctly separates it: "the endpoint is the forecast …
do not size, trail or abandon on [the path]." That is the protocol's own discipline applied.

**The trail sub-decision — graded apart, and it is luck:** the 26T20:45Z trail 62.70→61.90
put the stop **0.07 above the highest print of the whole trade (61.83)**. With ATR14(1h) 0.35
(0.57%), a stop satisfying the record's own "1×ATR outside the swing" rule was 62.18. recap.md
says it plainly: "It survived because SOL never retested 61.8, not because 61.90 was outside
the noise." So the trail was process-weak (stop inside the noise) that happened to survive.
**Book the trail as luck, not skill.** The original 62.70 stop was never in danger (1.9% above
the high); the trail cut open risk 10.2→3.7 USDT for free *in this instance*.

**Record hygiene:** the trail was never written back — trade.toml still reads sl 62.70. The
review records the discrepancy rather than editing it away (grade unaffected, exit was TP).
Same stale-toml pattern as ZEC; HYPE was the only leg corrected. The "20:45Z" trail timestamp
is the same phrasing the venue audit corrected on HYPE (actual 20:25:14Z) and AVAX (actual
20:24:46Z) from the same management batch; SOL's venue trail time is **UNRESOLVED** (no SOL
order history fetched) but is probably ~20:25Z, not 20:45Z. Minor — grade unaffected.
Execution hole named honestly: the orphan reduce-only stop 61.90 (order 5570537758) stayed
resting after the TP fill with no position behind it; cancelled 27T10:00Z. Harmless
(reduce-only on flat cannot open), but a hole the next read had to explain.

**Grades:** thesis RIGHT; process RIGHT (ticket). **Quadrant: right for the right reason.**
**Luck vs skill:** the ticket is the call the fund wants to repeat — direction, entry, exit
all to the tick against a mixed tape (BTC +1.7%, ZEC +1.1% over the window). The trail's
survival is luck and the recap books it as luck. The path forecast was a second, wrong
forecast that the bracket ignored.

**What would have made it better:** trail in ATR-to-swing distance, not ticks (the recap's own
falsifiable proposal); write the trail back to trade.toml; cancel the protective leg when the
TP fills so no orphan rests.

---

## 3. TAO 175.5 — `EXPIRED_2026-12-26T1600Z_TAOUSDT`

**Decided (trade.toml):** LONG LIMIT 175.5, TP 190.0, SL 168.3, place_at 2026-12-26T16:02:11Z.
**Thesis/falsifier as written:** 50% retrace (175.39) of the 170.60→180.18 leg, inside the
174.6–176.7 shelf; coin-OI +9.5% with price up = new longs; "hourly close below 170.60
falsifies the breakout read; 168.3 stop is the hard end." The risk node named the
non-participation falsifier **before** the outcome: "if TAO runs to 180.18 without a 1.6%
pullback the order never fills and expires (the AVAX failure mode)." JEV two-pass: pass-1
stop 169.8 flagged inside one ATR of the retest low, pass-2 moved to 168.3 (1.3×ATR).

**Outcome (review.md + outcome_candles.csv):** never filled — lowest print 177.18 (17:00Z),
0.96% above the bid; the 190.0 target printed at 190.57 (19:00Z, 923.2 contracts, the largest
hour of the day) while the bid sat 6.5% below. Pulled 20:25Z. Bare EXPIRED, no %.

**Process — decision RIGHT, execution WRONG:**
- *Decision:* good. The read was right (breakout real, new longs, target printed in 3h), the
  falsifier was stated, the stop was placed outside the noise, and the exact failure mode
  (expansion-first, no pullback) was named in advance. This is **wrong-with-a-good-process**
  on the participation question: a stated risk materialized. Nothing to fix in the read.
- *Execution:* **WRONG, and it is the venue's named habit.** review.md: the temporary
  reduce-only TAKE_PROFIT_MARKET 190 (order 608725727) attached at 16:03Z "is not in the book
  any more" at the 20:15Z read — the ticket rested **four hours with a stop and NO target**,
  found by a snapshot, not the pipeline. Had the entry filled at 18:30Z the position would
  have been long into a 190.57 print with no upside exit. The mandate explicitly warns this
  venue silently drops protective legs; the bracket was not verified in the read that verified
  the order. The review names it honestly rather than smoothing it.

**Grades:** thesis RIGHT; decision process RIGHT; execution process WRONG (unverified bracket).
**Quadrant:** wrong-with-good-process on participation, with a separate execution defect.
**Luck vs skill:** the read is skill; the miss was a pre-named risk, not bad luck; the dropped
TP is a process failure that *could* have been expensive and was cheap only because the entry
never filled. The recap's counterfactual (a bid at the 18:00Z breakout-bar low 177.22 would
have filled and paid +7.5% into 190.57) is correctly labelled hypothetical — nothing earned.

**What would have made it better:** verify entry+TP+SL resting in the same read (the recap's
lesson 2); in an expanding leg (volume + coin-OI rising) a passive retracement bid is a bet
against the expansion — the entry shape, not the depth, is the question (recap lesson 1).

---

## 4. TAO 178.2 — `EXPIRED_2026-12-26T2025Z_TAOUSDT`

**Decided (trade.toml):** LONG LIMIT 178.2, TP 189.5, SL 174.3, place_at 2026-12-26T20:25:00Z.
**Thesis/falsifier as written:** 61.8% retrace (178.21) of 170.57→190.57, inside the
177.18–179.52 afternoon shelf; SL 174.3 = 1.0×ATR under the shelf floor; "an hourly close
below 177.18 kills the breakout read; the bid comes out, not the stop."

**Outcome (review.md + outcome_candles.csv):** never filled — the pullback came and stopped at
**179.58** (27T06:00Z), 0.77% above the bid, then ran to 184.94. Target 189.5 never printed
(high 189.01, 0.26% short); invalidation 177.18 never printed (lowest close 180.35). Pulled
27T10:00Z, re-priced UP to 179.7. Bare EXPIRED, no %.

**Process — WRONG on the entry, and the tree knows it:**
- The JEV's highest single option was **do-nothing at 0.47**; the placed option (LONG LIMIT
  178.4 geometry) was 0.27. The override reason is written verbatim: "WHY NOT THE DO-NOTHING
  OPTION: **the run must leave a ticket**, and the read itself has not been refuted." That is
  a pipeline-compliance reason, not an argument that won on the merits. The mandate permits
  absence ("permission … to be absent when [the reason] is not"); the manual's "a run does
  not end with none" is being read as a requirement to place. Naming it honestly is to the
  fund's credit; doing it is the defect.
- The ticket went **deeper, not shallower**, against the record's fresh same-day lesson. The
  "where" node admits it: "The record's own TAO ticket from 4h ago is the counter-example to
  this one … This ticket is deeper, not shallower." The stated constraint (every shallower
  entry puts the stop inside 1×ATR of the shelf floor) was real — but it was solvable by
  moving the entry up and keeping the 174.3 stop, which is exactly what the next two runs did
  (179.7, then 181.2). The 178.2 fib bid was chosen over the JEV-supported 178.4 and the
  record-supported absence.
- Falsifier stated, levels honest, evidence gathered, size argued (2.80 TAO, 1.4% of equity).
  The book-tilt concern was real and was acted on the same run via the AVAX half-close (§7).

**Grades:** thesis RIGHT (structure held, direction up); process WRONG on entry depth and on
overriding absence for pipeline compliance. **Quadrant:** thesis right / process wrong — but
nothing was earned, so this is the *cheap* version of the "right by luck" cell: the same
defect that would book a lucky win if it filled produced a non-participation instead.
**Luck vs skill:** the read is skill; the entry pricing is the defect. The third consecutive
too-deep miss (AVAX 5.79 → TAO 175.5 → TAO 178.2) is the record's own evidence, n=3, an
anecdote with an identical sign — not a law, but the sign the next run correctly acted on.

**What would have made it better:** bid the level the tape makes (the retest low), not the
calculated fib; allow absence when the JEV's top option is do-nothing and the read offers no
edge over waiting; if a shallower entry forces a stop inside the noise, change the
invalidation structure rather than burying the entry deeper.

---

## 5. TAO 179.7 — `EXPIRED_2026-12-27T1000Z_TAOUSDT`

**Decided (trade.toml):** LONG LIMIT 179.7, TP 189.5, SL 174.3, place_at 2026-12-27T10:00:00Z.
**Thesis/falsifier as written (research_log.txt):** unchanged read, re-priced; "bid the LEVEL
the pullback actually respected (179.58, the 27 Dec low) rather than the level calculated
from the leg (178.21 = 61.8%)"; entry = 179.58 + 0.12. Falsifiers stated before outcome:
"an hourly close below 177.18 pulls the resting bid"; "If this third TAO bid misses while
189.5 prints, the conclusion is that TAO does not offer retracement entries at this volatility
and the next TAO idea must use a different entry shape." Disagreement named: the LIMIT bucket
says a 2.83%-under bid is a coin-flip; "FOLLOWED THE LEVEL, not the distance."

**Outcome (review.md + outcome_candles.csv + venue_audit.md §4.4):** never filled — lowest
print in the ticket's life **183.70** (15:00Z), ~4 points above the bid; price rallied first to
**189.35** (13:00Z), 0.15 shy of TP 189.5, then chopped. All three orders CANCELED
2026-12-27T18:59:26.150Z (venue-confirmed: entry 610295155, SL 610295308, TP 610295344; zero
TAO fills in 24h). Bare EXPIRED, no %.

**Process — MIXED:**
- *The fix direction is skill applied:* this is the record's own lesson executed — bid above
  the retest low, not under it; one order changes, bracket left resting; falsifier and the
  "change the entry shape next" conclusion stated in advance. The run was honest that it had
  **no authenticated access** ("No authenticated Aster endpoint is reachable … aster-trader
  must re-read the account before it acts") — a stated limitation, not a hidden gap.
- *Still a passive bid in an expanding leg:* the recap names the tension — "if the thesis is a
  rally to 189.5, the dip-to-179.7 fill is in tension with it." The 179.7 miss is a slightly
  different signature from 175.5/178.2: those had a retest that stopped short; this one had
  **no retest at all** (the rally ran first). Same root: a resting retracement bid in a leg
  that is still expanding. The pre-named conclusion now fires: TAO at this volatility is not
  offering a retracement entry; the next idea must change shape, not depth.
- *Expiry reason under-named (record-format gap):* the manual requires the expiry to "name the
  level or the print that refuted" the forecast. The forecast's fill row was **17:00Z @179.70**
  (graphpoints.csv); the 17:00Z candle low was 184.18 — the fill-by row passed unfilled. That
  is the nameable timing falsifier, and the pull came at 18:59Z after it. But review.md/recap.md
  describe the sequence inversion generally and never cite the 17:00Z fill row as the refuting
  print. The reason is implicit, not named as the format demands.
- *Pull actor unrecorded:* the 18:59:26Z cancellation has no surviving decision record (same
  unrecorded ~18:59Z moment as the ZEC amendment, §1). Who pulled it and on what stated ground
  is not in the folder.

**Grades:** thesis RIGHT (the rally to ~189 was real); process MIXED (fix applied well,
falsifier stated; passive-bid tension unresolved; expiry reason under-named; pull unrecorded).
**Quadrant:** thesis right / process mixed — non-participation, no luck paid. **Luck vs skill:**
the re-price is skill; the miss is the same non-participation cost the record has now paid four
times. The 0.15-shy-of-TP print is the clearest version of the adverse-selection cost of a far
passive limit (recap lesson 2) — it is evidence about the entry shape, not about the read.

**What would have made it better:** name the 17:00Z fill-row miss as the expiry print; record
the pull decision; accept the pre-written conclusion and change the entry shape (pay up for
continuation, priced for taker) rather than re-price a fourth passive bid.

---

## 6. Cycle-002 decision — `PENDING_2026-12-27T2150Z_TAOUSDT` (graded NOW, outcome unknown)

**Decided (trade.toml):** LONG LIMIT 181.2, TP 190.0, SL 178.4, place_at 2026-12-27T21:50:00Z,
no fill_price. R:R (190−181.2)/(181.2−178.4) = **3.14**.

**Reasoning quality (decision_tree.dot + research_log.txt), judged on what was knowable at
21:50Z:**
- *Read:* 26 Dec expansion to 190.57 on the largest 4h volume since 4 Dec took out the ~5-week
  base and the 19 Dec high 182.81; 27 Dec retest low 179.58 held the breakout shelf 179.77;
  two pushes (189.35, 188.32) rejected. Level the idea leans on: 179.6–180.0. **Falsifier
  stated before outcome: "1h close below 179.5."**
- *Research:* funding +0.005%/4h (23rd pctile, below norm), basis −10.2 bp perp discount,
  cross-venue OI +5.6% coins / +9.4% USD into a −1.54% day, taker 0.60 (sellers hitting bids),
  86.6 pctile of 30d range; FOMC minutes 30 Dec sits after the forecast TP; TAO burn tokenomics.
  The perp discount and below-norm funding are noted as leaning mildly against a crowded long —
  the counter-evidence is carried, not hidden.
- *Learning pass:* n=3 TAO anecdote named as an anecdote; LIMIT n=66 (76% fill, 28% win among
  fills, 24% never filled) vs STOP_MARKET n=37 (70% fill, 46% win) quoted with sample sizes;
  the fix applied = "bid ABOVE the retest low (179.58), not under it." Entry 181.2 sits in the
  desk's 180.8–181.5 zone, 1.6 pts above the retest low — the first TAO bid priced where the
  tape turned, not where the fib says.
- *Venue filter:* exchangeInfo checked (tick 0.01, minQty/step, MIN_NOTIONAL 5, PERCENT_PRICE
  0.95–1.05 — entry −1.5%, TP +3.3%, SL −2.9% all inside); sides correct (TP>entry>SL).
- *Disagreement check:* chart, research and record align; the one change the record asks for
  (bid higher) is the change made.

This is a strong, checkable decision on paper: evidence sourced, falsifier pre-stated, levels
honest, the record's lesson applied, sample sizes attached, counter-evidence carried.

**The one unpriced risk — name it now, before the outcome can flatter or condemn it:** the stop
178.4 is **1.2 pts below the 179.58 retest low and 1.4 pts below the 179.5 invalidation**. The
10:00Z research_log measured ATR14(1h) = **2.28 pts (1.23%), falling** as the spike bars leave
the window. A 1.2–1.4 pt cushion is therefore **≲0.6 ATR** — inside one hour of noise by the
record's own standard. The record has rejected exactly this twice: the 2025Z `tighten-to-5.66`
option ("inside one hour of noise") and the 2025Z LONG 181.0/175.9 option (stop 0.07 ATR under
the shelf floor, flagged CONTRADICTED). The 21:50Z tree states the cushion as a fact ("SL 178.4
is 1.4 pts below the 179.5 invalidation and 1.2 pts below the 179.58 low") but does **not** price
it against that precedent. A wick to 178.4 without a close below 179.5 stops the position
without falsifying the read — the same "stop inside the level" defect the ZEC pass-1 repaired.
This is the reasoning gap to resolve before placement: either widen the stop outside the noise
or accept the sweep risk explicitly and in writing. It is a grading finding on the reasoning,
not a verdict on the trade (outcome unknown).

**Execution gap — a process finding, not an outcome:** the ticket was **NOT placed**.
decision_tree.dot: "SIGNED CALLS UNAVAILABLE this run (no key, signature fails) -> ticket NOT
placed." venue_audit.md §4.4 confirms: TAO positionAmt 0, openOrders [], userTrades [], no
order at 181.2/190.0/178.4 ever existed in the window. The blocker does not reproduce this run
(signed calls work). The honest logging of the failure is to the fund's credit; the failure
itself is the execution-layer defect (§8). A PENDING folder for a never-placed ticket is a
format tension (PENDING = "the order rests or the position is running"); the book review kept
it PENDING as "paper-live, never placed" and ruled venue absence is not an expiry reason — a
defensible reading, but the ticket teaches the record nothing except another absence until it
rests. Since place_at the tape went up first (21:00Z final close 183.46, forming 22:00Z 183.84;
1m low 183.25, 1.13% above the bid) — the drift leg has not started, ~1.5h of drift window
remain, invalidation 4+ pts away. NOT refuted.

**Grades (provisional, outcome unknown):** process STRONG on reasoning, with one unpriced
stop-cushion risk; execution WRONG (not placed). Thesis NOT YET TESTABLE. **Quadrant:** open.
**Luck vs skill:** no outcome yet to separate. The reasoning is skill; whether the tight stop
is a defect or a correct tight-thesis choice will be answered by the tape — name it now so the
answer is not rewritten after the fact.

---

## 7. AVAX half-close — 34 of 69 closed 2026-12-26T20:24:46Z @5.7355, −1.931 USDT

**Was the cut reasoned and recorded? YES.** The decision lives in
`EXPIRED_2026-12-26T2025Z_TAOUSDT/decision_tree.dot` (nodes `avax`, `avax_thesis`), and the
realized cost is journaled in `PENDING_2026-12-26T0300Z_AVAXUSDT/research_log.txt` ("The 26 Dec
half-close, graded honestly"). venue_audit.md §4.3 confirms it to the digit: order 1692304843
(`avax_halve_34`), SELL MARKET reduceOnly 34, avgPrice 5.7355, realizedPnl −1.853, commission
0.0780028 → **net −1.9310028 USDT**, fill time 2026-12-26T20:24:46.950Z.

**The reasoning as written (2025Z tree, jev_decide 20:19Z, 5 candidates, 3 requirements):**
trim-half **0.82** selected; hold-bracket 0.13 flagged CONTRADICTED (the action must reduce the
book's tilt into unhedged alt-beta); cut-all 0.03; tighten-to-5.66 0.00 (contradicted twice —
day low 5.684, ATR ~0.05, so 5.66 is inside one hour of noise); harmonise-trigger 0.00. The
read was **not dead by its own written invalidation**: the parent ticket's line "an hourly
close below 5.648" never printed (26 Dec low 5.684, lowest close 5.700). So the cut was NOT a
falsifier-driven exit — it was a **book-tilt** decision: AVAX was the only unhedged directional
position in a near-dollar-neutral book (longs ZEC+HYPE vs shorts BTC+SOL), the weakest name of
the day (−2.61% vs BTC +0.07%), and "the one leg with no written reason anywhere in the record."
Action: keep TP 6.06 / SL 5.63 exactly, close half at market (dollar risk 11.04→~5.5, margin
freed ~20 USDT, target alive on the remainder), and write a discretionary line — "an hourly
close below 5.648 exits at market, ahead of the MARK_PRICE stop." Alternatives weighed and
rejected with reasons; the safer MARK_PRICE+priceProtect triggers deliberately kept (not
harmonised). That is a reasoned, recorded, falsifiable cut.

**Outcome so far — UNRESOLVED, and the record says so:** the trim sold 34 @5.7355 for −1.931
net. At the 09:55Z backfill read price was 5.777 (0.72% above the trim price); at this run's
22:28Z read the last print is 5.7400 (≈+0.08% vs the trim price, −0.86% vs the 5.79 fill). The
remainder 35 is live, bracket untouched (TP 6.06 / SL 5.63), invalidation 5.648 never printed
(lowest completed close 5.698), higher-low ladder intact, forecast ladder BEHIND SCHEDULE not
refuted (horizon runs to 28 Dec 08:00Z). The backfill's own words: "Whether it was right cannot
be settled yet … Recorded as observation, not as a verdict." Correct discipline — the −1.931
is a realized cost, not a verdict on the cut.

**Grades:** process RIGHT (reasoned, recorded, alternatives weighed, line stated, size argued
from book tilt). Thesis/outcome UNRESOLVED (remainder hasn't reached TP or SL). **Quadrant:**
process right / outcome unresolved — cannot be placed finally until the remainder settles.
**Luck vs skill:** the cut is skill (a reasoned tilt reduction, not a panic at the low — it
explicitly refused to "cut at the bottom of an intact structure"). Whether it was *profitable*
skill is open: the sold half is roughly flat-to-slightly-underwater vs the sold price at the
latest print, while the kept half retains the better R:R (2.91 from the mark, best of the three
positional legs).

**Upstream defect (named, repaired):** the original AVAX entry was opened with **no written
reason and no folder** — "a position the record cannot see is a position the record cannot
learn from." The backfill repairs it honestly, labelling the thesis a RECONSTRUCTION and
setting place_at to the earliest provable moment (the fill candle 26T03:00Z) rather than
inventing an earlier one. The audit then pinned the missing re-placement moment to
**2026-12-24T10:21:54.681Z** (order 1689143389), inside the reconstruction window the backfill
named. The backfill's "20:45Z half-close" phrasing was corrected by append to the venue's
20:24:46.950Z (old line stands). Record-format note: the ticket shape has no size field and
"one ticket is one full position"; the fund journaled the 69→35 resize as venue history outside
trade.toml and graded the remaining 35-unit ticket on unchanged levels — a reasonable,
honestly-labelled accommodation of a partial close the format does not model.

---

## 8. Cross-cutting finding — the execution layer is the weak link, not the reads

The reads across this book are consistently good (falsifiers pre-stated, levels named, evidence
sourced, counter-cases quoted). The recurring failures are all at the venue-leg layer, and the
record names them with timestamps:

- **BTC naked 15m33s** — fill 25T21:38:24.200Z → protective legs 21:53:57.175Z (venue_audit D2).
- **HYPE naked 5h09m53s** — fill 26T04:07:20.700Z → first legs 09:17:13.073Z (venue_audit D3).
- **TAO 1600Z TP silently dropped** — four hours resting with a stop and no target (§3).
- **SOL orphan stop** left resting after the TP fill, cancelled a run later (§2).
- **Cycle-002 TAO not placed at all** — signature failure, ticket written-not-placed (§6).
- **Stale trade.toml** — ZEC tp 844/sl 771 (amendment + instructed trail never written back),
  SOL sl 62.70 (trail never written back); HYPE was the only leg corrected (sl 67.3→68.3).
- **Unrecorded venue actions** — the ~18:59Z moment that amended ZEC's TP and pulled TAO has no
  surviving decision record; the ZEC amendment record was discarded by the repo owner (§1, §5).

The standard the record itself holds up: **AVAX's bracket auto-spawned 81 ms after the fill**
(26T03:56:00.231Z, venue_audit §4.3). Protective legs resting immediately and verified in the
same read is the bar the fund already knows how to meet. The mandate is explicit that whether a
protective leg will actually rest "is a fact about the trade, not a health warning" — this venue
has silently dropped them. Every grade above that touches execution points at this one finding.

A second systemic pattern: **three consecutive TAO tickets each overrode a do-nothing/absence
option** (2025Z JEV do-nothing 0.47 overridden because "the run must leave a ticket"; 1000Z
do-nothing "overridden only because the read is intact and the re-price is nearly free"; 2150Z
agrees with the desk). The mandate permits absence; the pipeline's "does not end with none" is
being read as a requirement to place. The 2025Z override produced a third too-deep miss. This
is a process habit to watch, cited to the 2025Z folder — not a rule, an observation with n=3.

---

## 9. Lessons tonight's new ticket must respect

1. **Rest and verify the protective legs at placement/fill, and write the venue state back to
   the ticket in the same run.** The record's named failures are all here: BTC 15m33s and HYPE
   5h09m53s naked, TAO's TP silently dropped, SOL's orphan stop, cycle-002 not placed at all,
   ZEC/SOL stale trade.toml. AVAX's 81 ms auto-spawn is the standard. Verify entry+TP+SL resting
   in the same read that verifies the order; mirror the live bracket into trade.toml; an
   unplaced or unprotected ticket teaches the record nothing and risks the whole position.
   (Cites: venue_audit D2/D3/§4.3; EXPIRED_2026-12-26T1600Z_TAOUSDT review; WIN+4.31% ZEC review;
   WIN+3.26% SOL review.)

2. **Bid the level the tape makes, not the fib you calculated — and in an expanding leg a
   passive retracement bid is a non-participation bet.** Four near-misses on the same geometry
   (AVAX 5.79, TAO 175.5 / 178.2 / 179.7), all with the read right and zero P&L. The 179.7
   ticket's own pre-written conclusion now fires: TAO at this volatility does not offer a
   retracement entry — change the entry SHAPE (pay up for continuation, priced for taker), not
   the depth, or accept absence. The 181.2 bid is the record's fix (above the 179.58 retest
   low); respect it, but **price the stop cushion**: 178.4 is ≲0.6 ATR under the retest low, the
   exact sweep zone the record rejected twice (2025Z tighten-to-5.66 and LONG 181.0/175.9).
   Widen it outside the noise or accept the sweep risk in writing. And do not override a
   do-nothing option merely because "the run must leave a ticket" — the mandate allows absence.
   (Cites: EXPIRED_2026-12-26T2025Z_TAOUSDT tree; EXPIRED_2026-12-27T1000Z_TAOUSDT log;
   PENDING_2026-12-27T2150Z_TAOUSDT tree.)

3. **Keep the decision and the record together — a management action with no surviving record
   cannot be graded as skill and must not be repeated as habit.** The ZEC amendment banked
   +4.31% but its reasoning was discarded, so it is an unverified decision that paid, not a
   repeatable call; the instructed ZEC trail and the SOL trail were never written back; the
   ~18:59Z TAO pull has no recorded ground. Write every amendment, trail and pull into the
   folder with its reason and its falsifying print, name the level/print when expiring (the
   TAO 17:00Z fill-row miss was the nameable falsifier and went uncited), and fix the ZEC
   review's fill-candle line (fill was 26T04:00Z, not the placement candle). A win from an
   unrecorded process is booked as a bad process. (Cites: WIN+4.31% ZEC review/recap +
   research_log; EXPIRED_2026-12-27T1000Z_TAOUSDT review/graphpoints; git log 9e63d30→51ffcaa.)

---

## 10. Unresolved register (counterfactuals the tape cannot yet answer)

- **ZEC amendment placement time / order type** — the 17:00Z candle crossed 826 before the
  18:59:28 fill at avg 827.21; a resting 826 TP placed earlier would have filled ~17:xx. Needs
  ZEC venue order history (not fetched; non-goal). The amendment's *reasoning* is discarded and
  unrecoverable from the repo.
- **ZEC instructed SL trail 771→790.5** — whether it was executed, and the level of the
  exit-time SL order 3044040759, are not in the record.
- **SOL trail venue timestamp** — logged "20:45Z"; the same phrasing was corrected to ~20:25Z
  on HYPE/AVAX. Probably ~20:25Z; unverified (no SOL order history). Grade unaffected.
- **TAO 18:59Z pull actor/ground** — no surviving decision record for the cancellation.
- **Cycle-002 TAO 181.2 outcome** — never placed; bid untouched; forecast ~40 min old at the
  read, drift not started, not refuted. The stop-cushion question (§6) will be answered by the
  tape if/when it rests.
- **AVAX half-close verdict** — remainder 35 live, bracket untouched, invalidation 5.648 never
  printed; cannot be placed in a final quadrant until the remainder settles (horizon 28 Dec
  08:00Z). The −1.931 is a cost, not a verdict.

*Every grade above cites its folder and its print. Process and outcome are kept apart; the
wins from unverified or weak process (ZEC amendment, SOL trail) are booked as such, not as
skill. No new trade idea is proposed; no trade folder was edited; no venue call was made.*