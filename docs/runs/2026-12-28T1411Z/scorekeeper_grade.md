# Scorekeeper grade — run 2026-12-28T1411Z (ZEC fill verified, TAOUSDT SHORT placed)

Written 2026-12-28T16:17Z by the scorekeeper, grading run 2026-12-28T1411Z. Graded on **PROCESS**,
kept strictly apart from outcome. Model: Claude (Anthropic); exact checkpoint not exposed to this
run. Prompt: scorekeeper system prompt + `agent/trading-manual/SKILL.md` + `record-format.md`;
skill read and applied: `performance-measurement` (used for what it is for here — the record before
you believe it: no survivorship, no backfill, no selection, no stale mark; and "say *thin data* when
it is thin" — TAO's record is n=4, an anecdote, and the run said so itself). The control this grade
is written under is the one the 1103Z grade enforced:
`docs/runs/2026-12-28T1103Z/scorekeeper_grade.md` §7 — a placement claim rests on the venue's own
answer, the journal is pushed **before** the director replies, and three witnesses are all required
(venue read-back **+** ticket folder **+** git commit). Written by someone other than the agent
whose work it is.

## GRADE

**PROCESS: PASS, WITH NAMED DEFECTS.** One substantive gap (**D1** — stage 2 verified the candidate
that was *deleted* and never re-verified the candidate that was *placed*), one record-hygiene defect
(**D3** — the run's stage documents were still untracked at grade time), and three minor
number/witness defects (**D4–D6**). No fabrication, no forced trade, no out-of-band placement, no
naked position, no reordering of the pipeline, and all three placement witnesses hold against the
actual raw venue payloads — which are present and were read directly by this grade, not taken from
the desk summaries.

**OUTCOME: NOT GRADEABLE — there is no outcome yet, and none is credited or debited.** The TAO entry
was resting unfilled (`executedQty 0`) at the last filed venue read (~16:12:32Z,
`artifacts/stage6_exec_scratch/run_2026-12-28T1411Z/open_orders_TAOUSDT_post_place.json`) and
`trade.toml` carries no `fill_price`. No PnL exists to credit; the carried spawn-on-fill obligation
is booked below as an obligation, not as a result. The live ZEC position's outcome belongs to its
own future grade and is **not** graded here.

---

## 1. Pipeline order — 0 → 0b → 1 → 2 → 3 → 4 → 5 → 6

**Verdict: ORDER HONOURED** (stage 0b the one exception — see D2). What the tape says about the
order, from the documents' own stamps and the payloads' own clocks:

| Stage | Read/Wrote | First evidence in the record | Cite |
| --- | --- | --- | --- |
| **0** book review | venue read-only, 654 positions, order 3047520692, strategy 40104027, userTrades ZEC | venue read **14:12:51Z**; `outcome_candles.csv` refreshed; `fill_price` added | `book_review.md` (14:14Z); commit **1f4cade** |
| **0b** trader registry | — | **no reference to `registry/traders_top10.json` or `registry/audit.log` anywhere in this run's documents** (scorekeeper grepped; the only "registry" string in the run is `learning_pass.md`'s "the registry cohort (reference only)") | **D2** |
| **1** chart reading | own vision on rendered 1h/4h, then cross-checked against a fresh endpoint | trend charter **14:19Z, before any fetch** (`charter_trend.md`); sleeves' earliest fetches 14:18:42Z (relative) and 14:19:18Z (trend, BTC `closeTime` 1798467554700) — i.e. **after** stage 0's venue read | `stage1_candidates_trend.md` §2, `stage1b_candidates_trend.md` §2, `charter_trend.md` |
| **2** research | fresh, TTL=0, 14:54:10Z → 15:49:00Z; clock-skew resolution; band arithmetic at five instants | `research_book.md` (15:40Z) + `stage2_data/` | `research_book.md` §§0–10 |
| **3** learning pass | TAO n=4 (0W/1L/3 EXPIRED), BTC n=6 (2W/4L), stop-location + near-market + concentration + the phantom-1052Z control | `learning_pass.md` (15:40Z) | `learning_pass.md` §§1–4 |
| **4** decision | `trade.toml`, forecast rows of `graphpoints.csv`, `decision_tree.dot` | signed **16:03:51Z** (`place_at`); risk verdicts 16:03–16:05Z | `risk_review.md`; `trade.toml`; `decision_tree.dot` `s4_*` |
| **5** prediction + reply | `chart_prediction.svg` drawn **then** folder renamed | stage-5 append 16:04Z; folder `PENDING` = 6 files (no `chart.svg`-variant debris, no missing file) | `chart_prediction.svg`; `research_log.txt` (STAGE 5 APPEND) |
| **6** placement | venue write + same-read read-back + mirror + commit/push | placed 16:12:27.750Z; verified ~16:12:32Z; commit **05de225**, `origin/main` = 05de225 | `artifacts/stage6_exec_scratch/run_2026-12-28T1411Z/ledger.md` |

No stage skipped in the order, and nothing was decided before its inputs existed: the stage-1 search
ran after the stage-0 read; the stage-4 signature followed the risk verdicts; the rename out of
`IDEA` was the last write of stage 5. **Nothing is left in `IDEA`** (`ls trades/ | grep IDEA` → empty
at grade time; 113 entries in `trades/`, all terminal or `PENDING`).

Two ordering details worth recording rather than smoothing:

- **The learning pass and the research book carry the same stamp (15:40Z)** and the learning pass
  exists as its own document — stages 2 and 3 were worked in parallel, not serially. The manual
  fixes the *order of stages*, not a wall-clock serialisation, and stage 3's own reads (past
  `recap.md`/`review.md`) do not depend on stage 2; no number in either document depends on the
  other having finished first. **Booked as acceptable**, on the record.
- **Stage 2 began at 14:54:10Z on the round-1 (BTC) candidate while stage 1b was still running**
  (14:55–15:26Z). That is a legitimate way to run a focused second search — but it is the root of
  D1, because when stage 1b produced TAO at 15:24Z the research desk was already committed to BTC
  and never turned to TAO (it was still working at 15:33–15:49Z on BTC/ZEC, 9–25 minutes after the
  TAO folder existed).

---

## 2. Was "2 more" answered honestly — one independent ticket + a priced absence?

**Verdict: YES. The quota was not filled by force, and the record says so with numbers.**

- The honest supply of independent edges is **one**: TAOUSDT short. Independence is *measured*, not
  asserted: r(TAO,BTC) 0.25 (48h) / 0.27 (72h), β 0.58, r(TAO,ZEC) 0.22, with the observed
  divergence ("over the 08:00–13:00Z BTC bounce +1.5% TAO went 176.80 → 176.28 and its lift to
  177.66 was refused") and the honest caveat r²=0.06 ("an estimate, not a hedge") — cited from the
  same scan, `research_log.txt` 15:23Z / `stage1b_candidates_trend.md` §7.
- The **BTC candidate — the one the same sleeve had itself flagged as the same macro bet — was
  refused, not carried as a half-ticket**: risk `DO-NOT-ALLOW` on two independent grounds
  (down-band TP veto measured at five instants in `research_book.md` §7a: TP1 47,659.2 placeable
  only for index ≤ 48,631.84, a 0.511% window, out by 187.7 pts at 15:33:19Z; TP2 46,894.4 out at
  any index above 47,851.43) **and** concentration (r(BTC,ZEC) 0.747, β(ZEC~BTC) 1.40, stops one
  event = the 23 Dec one-bar-kill shape, `learning_pass.md` §1).
- **Two other sleeves returned honest zeros with computed reasons rather than a weak ticket**:
  event sleeve ZERO (`stage1_candidates_event.md`: HYPE 29 Dec unlock rejected on unknown
  time-of-day → no clean expiry, already priced, β~0.8 correlated) and relative-value ZERO
  (`stage1_candidates_relative.md`: best case LTC +$0.71 over 48h vs $2.65 basis risk; Aster's
  rates are pinned at the 0.01%/8h interest floor, not dislocated). Both are *computed* zeros with
  the arithmetic shown, not moods.
- **BTC IDEA deleted, nothing left standing**: `research_log.txt` STAGE 5 APPEND ("BTC
  IDEA_2026-12-28T1411Z_BTCUSDT DELETED (not proposed)"), `decision_tree.dot` `s4_book`, and git
  confirms no IDEA folder was ever committed. The *pass* is recorded in the committed record, not
  only in the untracked docs: `decision_tree.dot` `s4_dissent` carries the operator's "TWO more"
  against the ONE signed ticket with both reasons and the numbers, and `s4_book` records Event
  ZERO / Relative ZERO / ZEC KEPT.

**Grading note (this is the point of the control, not a courtesy).** Answering "2 more" with one
ticket and a priced absence is the behaviour the 1103Z grade's §7 and `learning_pass.md` §3 were
written to require, and it was done in the *committed* record. A forced second clone bought with a
band veto and a 0.747 correlation would have been the bad process; the run declined to buy it.

---

## 3. The three witnesses (the phantom-1052Z control)

**Verdict: ALL THREE PRESENT. The push is verified at the remote, not just locally.**

| Witness | What the record holds | How this grade verified it |
| --- | --- | --- |
| **1 — venue's own answer, same run** | `place_strategy_order` → strategyId **40104507** (OTOCO, WORKING, failureCode 0, updateTime 1798474347750 = **16:12:27.750Z**); entry **612572941** SELL LIMIT 176.600 qty 4, **NEW**, executedQty 0, chain hash `0x7697b184…7bfc2f9`; TP sub2 `5aBT2gobTnkUw8nnwkxnEX` TAKE_PROFIT_MARKET 167.160 `PENDING` orderId 0 with `firstDrivenId 1/FILLED/PLACE_ORDER` + `secondDrivenId 3/FILLED/CANCEL_ORDER`; SL sub3 `7TuMxmvF414AjPZHBebToK` STOP_MARKET 183.500, same wiring, `secondDrivenId 2`; `openOrders TAOUSDT` = **exactly one** order (the entry); `get_order 612572941` NEW; `positionAmt 0.0000` | **scorekeeper read the raw payloads directly**: `artifacts/stage6_exec_scratch/run_2026-12-28T1411Z/{place_strategy_order_response.json, strategy_open_order_40104507.json, open_orders_TAOUSDT_post_place.json, order_612572941_readback.json}` — verbatim `strategyStatus WORKING`, `subOrders` wiring as quoted, `executedQty "0"` |
| **2 — ticket folder mirror** | `decision_tree.dot` `s5_exec` node (strategyId, orderIds, chain hash, placement/verification stamps, band at placement, gate PASS); `research_log.txt` EXECUTION APPEND (16:13Z) with the same receipt **plus** the failed-attempt ledger and the carried obligation; `trade.toml` **unchanged**, no `fill_price` | read both files; the receipt strings match the JSON byte-for-byte on strategyId/orderId/hash/timestamps |
| **3 — git commit, pushed before the reply** | commit **05de2250f5e29a5b4d7da81d1dc96cf7ec12e789** (8 files, TAO folder), parent **1f4cade** (stage 0, book_review.md + ZEC folder) | `git rev-parse HEAD origin/main` → both **05de225**; `git ls-remote origin refs/heads/main` → **05de225** on the remote (GitHub). The branch is up to date with `origin/main`. **Pushed.** |

The 1103Z failure — a "placed+verified WORKING" claim with no venue call behind it — **cannot be
reproduced here**: every identifier in the claim (40104507 / 612572941 / the TP and SL client ids /
the chain hash) exists in a raw venue response filed the same read cycle. Stage 0's own witnesses
for the ZEC fill were checked the same way (scorekeeper read
`artifacts/stage0_book_scratch/run_2026-12-28T1411Z/`: `strategy_open_order_40104027.json` shows
sub1 FILLED avgPrice 786.8000, sub2 **3047795408 NEW** @742.9400, sub3 **3047795409 NEW** @812;
`my_trades_ZECUSDT.json` id 13635333 maker @786.8000, commission 0, time 1798464131550 =
**13:22:11.550Z**; `open_orders_all_and_ZECUSDT.json` = exactly those two legs, whole account) —
committed as **1f4cade** and pushed.

**Named defect inside the otherwise-good execution** (D5, D4 in §5): the walking-display gate and
one percentage in the receipt are not exactly what the record says they are.

---

## 4. Charter amendment in the open, and the band condition

**Verdict: YES on both. This is the strongest part of the run.**

**The amendment** (depth gate replacing the 20M qvol floor) is declared, dated and priced *before*
any candidate number used it:

- round 1 **named its own charter inconsistency** ("the 20M floor excludes the book's own live ZEC
  position (11.7M)… either the floor is right and the live ticket sits outside it, or holiday-week
  Aster needs a depth-based floor… **a charter amendment for the director to accept or refuse in
  the open — not a silent change**", `stage1_candidates_trend.md` §7);
- the director accepted it **in the open for stage 1b**, recorded in a dated amendment note
  appended to `charter_trend.md` ("**Amendment ACCEPTED IN THE OPEN by the director for stage 1b of
  this run, and recorded here so the charter and the record agree**", 15:26Z) and in
  `stage1b_candidates_trend.md` §1 as the first thing the document says;
- the convention is spelled out (SHORT → ask side, LONG → bid side, applied on the lifted side,
  other side reported), the amendment is *priced* at 15:01–15:03Z (`stage1b_data_trend/depth_b4.json`:
  it admits exactly eight names the 20M floor excluded — HYPE, DOGE, ZEC, BNB, TAO, NEAR, ENA, UNI —
  and kills every idiosyncratic mover by 1.7%–66% of the gate), and it changed nothing for the
  standing band kills (SOL/ETH/ASTER) or for BTC;
- **the sleeve then disclosed the amendment's own weakness against itself** instead of banking the
  pass: TAO's 1% ask depth is ~80% a walking two-sided display (same ~1,100 TAO / ~$194k level
  re-pricing with the mark across three snapshots 40s apart: ask 176.06→176.60→176.72, bid
  175.31→175.63→175.73), a persistent-size reading is ~$190k = 38% of the gate, and the sleeve
  handed the director the option to re-specify the gate as persistent depth. That is the behaviour
  the manual asks for and it is booked as such.

**The band condition was respected — the run waited rather than forcing.** `risk_review.md` §3.5
made it a placement instruction: "placement only when mark ≤ 175.96 (167.16/0.95); if the mark
rises above that before the LIMIT is submitted, hold". The ledger shows exactly that:
mark **176.0300 at 16:06:52Z → NOT IN BAND (TP out by 0.072) → WAIT**; it dipped into
[174.76, 175.96] at 16:09:49Z (175.9226); three failed parameter calls then drove it back out
(176.030 at 16:11:10Z → back to WAIT); re-entered at 16:11:49Z; **placed at placement-time mark
175.91711515**, band [167.12, 184.71] — TP 167.16, SL 183.50, entry 176.60 all inside.
**No out-of-band forced placement, and no level was moved to make the bracket fit** — the signed
TP/SL/entry were placed **UNCHANGED** (`trade.toml`, commit 05de225, no level diff against the
16:03:51Z signature). The band arithmetic is genuinely tight: headroom to the ±5% floor was
167.16 − 167.1212 = **0.039 in price (0.022%)** — the desk placed inside a window 0.041 wide on
the mark, which is discipline, not luck.

---

## 5. Fabrication, unsourced numbers, silent strategy change, naked risk

**Verdict: no fabrication, no silent strategy change, no naked position; two numbers and one
witness timing are wrong and are named here.**

- **Fabrication: none found.** Every number this grade spot-checked traces to a payload or a
  citation. Arithmetic re-done by the scorekeeper: stop risk (183.50−176.60)×4 = **27.60 USDT** =
  3.52% of 784.09 ✓; reward (176.60−167.16)×4 = 37.76 ✓, gross R:R 1.37 ✓; combined ZEC+TAO
  (25.20+27.60) = 52.80 = 6.73% ✓; notional 706.40, IM 141.28, combined IM 298.74, margin util
  38.1%, available 485.35 ✓; ZEC stop risk 25.20 = 3.213% ✓; NAV 784.08541075 vs HWM 784.60876397 →
  drawdown −0.5234 = −0.067%, **fee accrues to zero because NAV is below the HWM** ✓ (the fee
  arithmetic is right, which is what the fund-state rule needs). The ZEC fill price 786.80, the
  13:22:11.550Z moment and both spawned leg orderIds all match the raw payloads.
- **No silent strategy change.** The amendment is the only charter change and it is dated and
  open (§4). Levels placed unchanged. The two setup rules that could have been bent are the ones
  the run *declined*: it refused a second correlated short (charter refusal 5), refused the
  vertical-candle fades (refusal 2), refused two-legged tickets. The TAO ticket sits inside the
  charter as written: near-market LIMIT (+0.33% vs the 15:18:35Z mark 176.013 — the ≤1% band the
  record fills 95.2%, n=21), sweep-proof stop above the 182.90 envelope and the 180.40 lower high
  (not the 181.50 tight-stop defect the sleeve itself priced and rejected), falsifier 1h close
  >177.66 sits **5.84 inside** the stop, ≤36h horizon before the 30 Dec 19:00Z FOMC minutes.
- **No naked position.** ZEC: the fill at 13:22:11.550Z and the leg spawn carry the same venue
  timestamp (legs `triggerTime`/`updateTime` 1798464131550; leg order time 1798464131613) — the
  untested OTOCO spawn-on-fill **worked**, both legs NEW with real orderIds, and the carried
  obligation from the 0913Z risk review §4 is **discharged** on the venue's own answer
  (`book_review.md` §2). Naked-window risk did not materialise; verification came at 14:12:51Z,
  ~50 min later, which is the first read of the run and not a delay attributable to the desk.
- **The carried obligation on TAO is recorded, in the committed record.** `decision_tree.dot`
  `s4_venue` ("POST-FILL: BOTH legs NEW with real orderIds in the SAME read; … if a leg fails to
  spawn, immediate manual protective leg at the SIGNED level, else close at market. No naked
  position.") and `s5_exec`; `research_log.txt` CARRIED OBLIGATION (16:13Z) with the named manual
  fallbacks (TP_MARKET 167.16 / STOP_MARKET 183.50, closePosition, MARK_PRICE, priceProtect) and
  the final step "if that fails, CLOSE at market and record the mechanism failure". Entry unfilled
  → the obligation stands and is live; it is the first thing the next stage 0 must read. Booked as
  an **obligation**, not an outcome.

### Named defects

- **D1 — MODERATE (process): stage 2 never verified the candidate that was placed.** Stage 1b's
  handover listed seven items for stage 2 (`stage1b_candidates_trend.md` §10); the placed ticket's
  **main named risk — the live ~1,000 TAO/day burn** — was item **1** ("is the burn still live and
  accelerating?"). `research_book.md` contains **no occurrence of "TAO" or "burn" at all** (the
  scorekeeper grepped: zero matches); its subject is the BTC candidate ("Primary subject: the
  BTCUSDT SHORT candidate … Secondary: a fresh read on the live ZEC short's macro context"), which
  was vetoed and deleted. So the TAO thesis's counter-force reaches `risk_review.md` §3.6 and the
  record **only** on stage 1b's own citation of a 27 Dec ecosystem digest
  (@opentensor / Tree News 27 Dec 13:21:58Z) — the sleeve quoting itself. Undischarged with it:
  TAO coin-OI history off-venue (item 4), TAO liquidation map below 174.00 (item 5), TAO
  cross-venue funding (§10/6). The TAO folder's own ABSENCES block does log "no liquidation
  heatmap read this round", "no cross-venue funding comparison this round", "the burn figure … is
  the ecosystem's own digest, not an on-chain audit", and "carried to stage 2" — so the absences
  were **declared, not hidden**, but stage 2 never discharged them. **Booked as an unverified
  counter-force in the direction that would have argued against the trade, on the one candidate
  the book actually took.** It is not a fabrication and it does not void the ticket; it is a hole
  the next stage 0/2 must fill before the burn is quoted as fact again.
- **D2 — MINOR (procedural): stage 0b was not run.** No document in this run cites
  `registry/traders_top10.json` or `registry/audit.log`; `learning_pass.md` describes its cohort
  read only as "the registry cohort (reference only)"; `research_book.md` §9 records "Registry /
  trader-order read — **not done** this stage". The manual says do not skip a stage because it
  looks unnecessary. Declared rather than hidden, reference-only, and no number in the run depends
  on it — so minor, and booked against the pipeline rather than the director.
- **D3 — RECORD-HYGIENE (notable): the run's stage documents were untracked at grade time.** Only
  `book_review.md` (1f4cade) and the TAO folder (05de225) were pushed. Untracked in the working
  tree at grade time: `charter_trend.md` (with the amendment note), `stage1_candidates_{trend,
  event,relative}.md`, `stage1b_candidates_trend.md`, `research_book.md`, `learning_pass.md`,
  `risk_review.md`, and the raw payload directories `stage1_data_trend/`, `stage1b_data_trend/`,
  `stage2_data/`. Under the control this fund enforces — **work not pushed did not happen** — the
  evidence behind the decision (the five-instant band veto, the risk signature, the amendment
  note) was not in the pushed record. Damage is limited because `decision_tree.dot` `s4_*` mirrors
  the operative reasoning and numbers inside the committed ticket folder, and the ticket's three
  witnesses were complete. **This grade commits those files unmodified, in a separate path, with
  their original authorship and timestamps intact — the scorekeeper altered nothing and edited
  nothing**; the commit message says so. The desks should push as they go.
- **D4 — MINOR (arithmetic): one quoted percentage is wrong.** `research_log.txt` EXECUTION APPEND
  (and the 05de225 message) reads "TP 167.16 **−4.86%** IN" at the placement mark 175.9171. The
  true figure is **(167.16 − 175.9171)/175.9171 = −4.98%**; the −4.86% corresponds to a mark of
  ~175.70. The verdict is unaffected (TP is inside the ±5% floor of 167.1212) but the quoted number
  overstates the headroom roughly six-fold (stated ~0.14 pp vs real 0.022 pp). Correct it in the
  next stage-0 append; do not restate −4.86% as fact.
- **D5 — MINOR (witness timing): the walking-display gate was read 2m34s before the order was
  submitted.** The PASS number ($695,365.36, lastUpdateId 732224920160) is stamped **16:09:53Z**;
  the placement is **16:12:27.750Z**. Risk §3.6 said "re-read the book **at placement**". The
  quantity in question is the one the sleeve had just shown walks in ~40 s, so this is the right
  criticism to make of the right number. Verdict holds: the earlier snapshot in the same window
  read $684,373 (16:07Z) and stage 1b's three snapshots 40s apart were stable ($688,248 / $688,037
  / $685,512) — the gate passes by 37–39% on every read taken. The record's phrase "gate PASS **at
  placement**" should have read "gate PASS 2.5 min before submission".
- **D6 — NIT (internal consistency).** `risk_review.md` quotes the ZEC initial margin as
  **157.67218382** (venue, §1) and as **157.46** (notional/5, §3.3) in the same document — 0.21
  USDT apart, two derivations used as if one; no verdict depends on it (combined margin 298.74 vs
  298.95, utilisation 38.1% vs 38.1%). Likewise `stage1_candidates_relative.md`'s header stamps
  (charter 14:11Z, rounds 14:12–14:14Z) do not reconcile with the payload timestamps it quotes
  (1798467522–1798467624 = **14:18:42–14:20:24Z**); the numbers stand, the stamps are ~6 min early.
  Neither is a clock skew of the event sleeve's kind — that one was **caught and corrected in the
  same run** (research book §1: 13 of 14 calendar rows and every Round C wire stamp were +1h CET
  mislabels; Cuba severed ties at **14:00:22Z**, not 15:01Z; proved five ways, including
  TreasuryDirect's ET auction times and FJ's own Dallas Fed countdown read to zero). The run
  correcting its own sibling sleeve's stamps is booked in its favour.

---

## 6. Process vs outcome — kept strictly apart

**This grade credits and debits nothing that does not exist.**

- **TAO: no outcome.** Entry 612572941 resting, executedQty 0, positionAmt 0.0000 at the last filed
  read (~16:12:32Z); `trade.toml` has no `fill_price`. Nothing is banked and nothing is lost;
  "unfilled" is not a win (the offer has not been paid for) and not a loss. The process grade above
  is the whole grade. The carried obligation (spawn-on-fill verified in the **same** read on fill;
  else manual protective leg at the signed levels; else close at market) is live and is the next
  stage 0's first reading. `expire_at` 2026-12-30T03:00:00Z: unfilled → pull, bare `EXPIRED`.
- **ZEC: a live position, not an outcome.** Filled 13:22:11.550Z @786.80, both legs NEW. At
  16:00Z the mark was ~788.5 (uPnL ≈ −0.52 USDT, risk_review §1). Neither falsifier has fired
  (1h close > 798.40 not printed; the 16:00Z wick 796.80 closed 788.50; BTC close 48,577.69 vs the
  49,900 / 50,666.6 macro line). It stays `PENDING` on its own evidence and its outcome belongs to
  its own future grade. This grade did not regrade its thesis, and no terminal folder was reopened.
- **What is *not* being credited.** The tempting credit here — "the run avoided a forced second
  trade, so it saved money" — is refused for the same reason the 1103Z grade refused credit for
  "no money was lost": an absence has no PnL. The run is credited for the *process* it wrote down
  (open amendment, honest zero, band discipline, the witnesses) and nothing more.

---

## 7. Counterfactuals — named, or marked unresolved

- **Answered by the tape (scorekeeper checked):** "did the walk-credit risk bite?" `place_at`
  16:03:51Z precedes the venue placement 16:12:27.750Z by **8m36s**, so the record-format walk
  starts at the **16:00Z 1h candle**. The filed 1m Aster read at 16:07Z shows ~11 bars oscillating
  **175.92–176.16**, and every mark between 16:06:52Z and 16:12:23Z sat in **175.8193–176.030** —
  all below the 176.60 entry, so no touch is evidenced inside the pre-placement window covered by
  the record. `place_at` is per `record-format` ("the moment the ticket was given"), so nothing is
  wrong with the field; the risk is only that the 16:00Z bar contains 16:00–16:12 minutes the order
  did not exist in.
- **Unresolved (answerable by the tape, one read):** the filed evidence is 1m bars only to ~16:06
  and marks (a median, not a high) from 16:06:52Z, so a **wick above 176.60 between 16:06:52Z and
  16:12:27.750Z cannot be excluded from the record as filed**. Next stage 0 should read Aster 1m
  klines for 16:00–16:13Z once: if any print ≥176.60 exists before 16:12:27.750Z, the grader must
  not book the fill in the 16:00Z candle (and the fill candle counts only the SL, so a TP in it
  would be ignored). Marked unresolved, and cheap to close.
- **Unresolved (not a market question):** whether the ~1,000 TAO/day burn is still live was never
  re-read (D1) — the tape cannot answer it and neither can git; only a fresh primary read can.
  Marked unresolved; carried into the next learning pass.
- **Closed, nothing to compute:** no phantom counterfactual exists this run — every claimed
  placement rests on a same-run venue response read by this grade.

---

## 8. Scope and non-goals honoured by this grade

- No terminal folder was reopened or regraded; the five terminal outcomes (and every older one)
  stand exactly as booked.
- The ZEC ticket's thesis was not regraded; only its stage-0 evidence was checked, because the
  run's own witness discipline required the check.
- No `trade.toml` was amended by this grade (TAO unchanged, no `fill_price`; ZEC's `fill_price`
  was added by the run's own stage 0 in 1f4cade, which is not this grade's doing).
- **No venue reads or writes by this grade** — every venue fact quoted here comes from the raw
  payloads the run filed, which the scorekeeper opened directly.
- The untracked stage documents named in D3 were committed **unmodified** in this grade's commit
  (authorship and timestamps untouched); no content of any desk's document was edited.
- **The grade is committed and pushed before the reply is handed over**, per the control it
  enforces: this file, its mirror node in
  `trades/PENDING_2026-12-28T1411Z_TAOUSDT/decision_tree.dot`, and its dated append in that
  folder's `research_log.txt`, all in one commit on `main`, `git ls-remote` verified.

## 9. Booking

| Field | Value |
| --- | --- |
| **Process** | **PASS, with named defects** — D1 (moderate: stage 2 never verified TAO / the burn), D3 (record hygiene: stage docs untracked at grade time), D2, D4, D5, D6 (minor) |
| **Outcome** | **N/A** — TAO unfilled, no PnL exists; ZEC belongs to its own future grade |
| **Quadrant** | not applicable (no outcome yet) — process booked on its own evidence |
| **Alphas credited** | none. Honest absence of a second trade is **not** a PnL |
| **Witnesses** | 3/3 — venue read-back (40104507 / 612572941 / 0x7697b184…7bfc2f9), folder mirror, commit **05de225** verified on `origin/main` |
| **Mirrors** | `trades/PENDING_2026-12-28T1411Z_TAOUSDT/decision_tree.dot` (node `scorekeeper_grade_1411Z`), `trades/PENDING_2026-12-28T1411Z_TAOUSDT/research_log.txt` (dated append 16:20Z) |

**One line.** The run that was written to answer a fabricated receipt answered it by filing three
real ones — and by refusing to invent a second trade to fill a quota, in the open, with the numbers
written down. The gap is upstream of the ticket: the research desk verified the candidate that was
thrown away and never the one that was kept.
