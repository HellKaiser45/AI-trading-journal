# Stage 1b candidate search — run 2026-12-28T1411Z (sleeve-trend, focused second round)

Written 2026-12-28T15:26Z (shell clock). Desk: **trend sleeve** — one book, judged on what it made,
what it risked, and whether it kept to what it said. This is the SECOND search of this run: round 1
(`stage1_candidates_trend.md`, 14:52Z) found one survivor (BTCUSDT short) which the sleeve itself
priced as the SAME macro bet as the live ZEC short. The operator asked for two more trades and for a
genuine search on the axes round 1 did not deeply explore: the long side / relative strength,
exhaustion (setup 1), the live cascade (setup 6), and non-BTC-correlated names. **The director
accepts one charter amendment in the open for this round — the liquidity gate — and it is declared
below before any number from it is used.** Everything else in the charter stands as written at
14:19Z. Companion files: `charter_trend.md` (charter + the dated amendment note appended this round),
`book_review.md` (stage 0: the live ZEC short filled 13:22:11Z @ 786.80, both legs spawned),
`stage1b_data_trend/` (raw payloads, fetch ledger `fetch_log_b.txt`, scans, renders, own-vision PNGs
in `views_b/`). Read before starting: `skills/strategy-charter/SKILL.md`,
`agent/trading-manual/{SKILL,record-format,strategies,sources}.md`,
`docs/runs/2026-12-28T0913Z/learning_pass.md`, round 1's doc, the four TAO folders, the live ZEC
folder. **No venue writes of any kind** (public market-data reads + two browser reads only); the ZEC
folder, the round-1 BTC IDEA folder and every terminal folder untouched; no git commit; no
`trade.toml`; **one** new IDEA folder.

---

## 1. The declared amendment (a charter change, in the open, before any number uses it)

Round 1 named an inconsistency in the sleeve's own charter: the **20M USDT 24h-quote-volume floor**
excludes the book's own live position (ZEC, 11.8M) and, on holiday-week Aster, every alt with
tradeable structure. Round 1 offered a depth-based floor as an amendment for the director to accept
or refuse. **The director accepts it for this round, in the open:** the liquidity gate is now the
R4-style **1000-level true cumulative quote depth ≥ $0.5M within 1% on the exit side**, and the 20M
quote-volume floor is reported but not used as a gate. Convention, stated: a SHORT exits by buying,
so its exit side is the ASK book (the side a stop-market exit lifts); a LONG's is the BID book; the
gate is applied on the lifted (conservative) side and the other side is reported too. A dated note
recording the acceptance is appended to `charter_trend.md` this round. What the amendment does,
priced at 15:01–15:03Z (`fetch_b4.py`, `depth_b4.json`):

- **Admits eight names the 20M floor excluded:** HYPE ($2.60M bid / $2.73M ask within 1%), DOGE
  ($0.95M/$0.69M), ZEC ($3.08M/$2.96M), BNB ($1.08M/$1.18M), **TAO ($0.625M/$0.688M)**, NEAR
  ($0.631M/$0.539M), ENA ($0.650M/$0.684M), UNI ($0.880M/$0.829M).
- **Kills every idiosyncratic mover the other axes flagged**, by 2–50×: SKYAI $10,596 thinner side
  within 1% = 2.1% of the gate; BTW $8,485 = 1.7%; BEL $7,676 = 1.5%; TRUST $5,710 = 1.1%; AIOT
  $5,521 = 1.1%; BAN $12,447 = 2.5%; BANK $20,413 = 4.1%; MAGMA $24,051 = 4.8%; RIVER $48,889 =
  9.8%; HOME $49,626 = 9.9%; LIT $99,878 = 20.0%; XMR $131,805 = 26.4%; ASTER $152,474 = 30.5%;
  AVAX $160,628 = 32.1%; STRK $225,228 = 45.0%; LTC $266,697 = 53.3%; LINK $280,382 = 56.1%; PUMP
  $297,697 = 59.5%; 1000PEPE $330,273 = 66.1%.
- **Changes nothing for the standing kills:** SOL/ETH/ASTER remain band-killed (their sweep-proof
  stops sit outside ±3%/±2%/±2% caps — unchanged arithmetic, not re-litigated here), and BTC remains
  round 1's survivor (not re-litigated here).

One finding about the amendment itself, named rather than smoothed: on TAO the gate passes on the
snapshot metric but **~80% of the 1% ask depth is a walking two-sided display** (§7, dissent 3). The
gate as declared is a snapshot test; a persistent-size test would read TAO at ~$190k. At this book's
ticket size (~$490–790 notional) the residual is ~240× the ticket, so the ticket is unaffected; as a
rule for larger sizes the amendment overstates exit depth on MM-quoted books. That is a finding for
the director, not a silent override: the sleeve applies the gate exactly as accepted and reports the
display.

## 2. Search rounds (every call in `stage1b_data_trend/fetch_log_b.txt` with per-call UTC)

- **B1 — 14:55:18Z** (venue clock anchor: `serverTime` 1798469718518 = **14:55:18.518Z**).
  `GET /fapi/v3/ticker/24hr` (649 symbols) + `/fapi/v3/premiumIndex` + `/fapi/v3/exchangeInfo`.
  520 TRADING non-RWA USDT perps. The union screen is built on **structure and motion, not volume**
  (top-45 up-movers, liquid names in the upper half of the 24h range, |chg| ≥ 8% both directions,
  the round-1 watch tier) = **71 symbols**. Raw: `ticker24hr_all_b1.json`,
  `premiumIndex_all_b1.json`, `exchangeInfo_b1.json`, `filters_b1.json`, `ranked_b1.json`,
  `union_b1.json`.
- **B2 — 14:56:00–14:57:10Z.** `GET /fapi/v3/klines` 4h(60) / 1d(30) / 1h(72) / 5m(60) for all 71
  (280 payloads, 4 failures — all four are the union member 我踏马来了USDT, whose symbol cannot be
  ASCII-encoded into the kline URL, logged FAIL at 14:57:10Z; a <$0.1M-qvol meme name that would fail
  the amended gate by three orders of magnitude, so its absence changes nothing). Mechanical
  pre-screen `scan_b3.py`
  (fractal pivots, ATR per timeframe, stretch vs ATR(1d), range position, 5m distance-in-window,
  1h-return correlation/beta vs BTC and ZEC) — **it chose what to read; it decided nothing.**
- **B4 — 15:01:00–15:03:36Z.** depth(**1000 levels**) for 31 names → the amendment, priced (§1);
  fresh mark/ticker per name for current PERCENT_PRICE caps.
- **B6 — 15:08:19–15:12:09Z.** Verification of the leading candidate: **three 1000-level depth
  snapshots ~40s apart** (setup 6's wall filter: real / display / iceberg), `openInterest` for
  TAO/ENA/BTC/ZEC, fresh 1m/5m/1h/4h bars, and the HYPE long-axis trigger re-checked.
- **B7 — 15:16:37Z render, 15:16–15:17Z READ.** `render_b.py` → SVG replicas of the fetched candles,
  `rsvg-convert` → PNG; the sleeve read **TAO 1h (48 bars) and 4h (42 bars)** and **ENA 1h (36) and
  4h (30)** with its own vision (`views_b/*.png`). No script read a chart; no pixels sampled; no OCR.
- **B8 — 15:18:05–15:19:16Z cross-check** (`cross_b8.py`): fresh 1h/4h/5m/1m + ticker + premiumIndex
  + depth1000 for TAO/ENA/BTC/HYPE/ZEC. The stamps quoted below are the payloads' OWN (TAO ticker
  `closeTime` 1798470293000 = **15:18:13Z**, TAO premiumIndex `time` **15:18:35Z**, BTC ticker
  closeTime 15:18:35Z, HYPE ticker closeTime 15:19:12Z, ZEC ticker closeTime 15:18:46Z).
- **Browser reads — 15:20–15:22Z** (public, read-only): Tree News coin page for TAO
  (`https://tree.news/coin/tao`) and the feed front page; DefiLlama unlocks
  (`https://defillama.com/unlocks`, page stamped "As of Dec 28, 2026").

## 3. Axis (a) — the LONG side / relative strength: no completed higher-timeframe reversal exists

A completed 4h higher-high **and** higher-low (fractal pivots, both closed), structure intact, 1d
close sequence agreeing, exists on **exactly ten names, none liquid**: BEL 1.39M qvol (and stretched
+2.42×ATR(1d) with a live +6.2% 15-min pump = a chase, charter refusal 2), UNI 0.32M, LTC 0.46M,
MRVL 0.41M (**an equity perp — outside this sleeve's universe**), ARC 0.03M, ARX 0.01M, BLESS 0.20M,
HOLO 0.03M, OKB 0.00M, SKY 0.02M, SQQQ 0.01M (**inverse-Nasdaq perp — out**). Every one of them fails
the amended depth gate except UNI, whose "HH+HL" is a pivot-ordering artifact (its last pivot LOW,
4.368 at 28 Dec 04:00Z, postdates its last pivot HIGH, 4.734 at 27 Dec 08:00Z — the flag is
mechanical noise, and UNI is −2.92% on the day at range position ~0.5 with r(BTC) 0.54). **No liquid
name on the venue has printed a higher-timeframe reversal; the long side is empty.**

**HYPE re-checked fresh, twice.** The named trigger is a **4h close above 69.777**. At 14:55Z the
forming 4h bar (opened 12:00Z, closes 16:00Z) had high 69.167 and close-so-far 68.442–68.496; at the
15:19:12Z cross-check HYPE last 68.657 with the forming 4h high still 69.167 — the trigger needs
+1.335 (+1.9%) and cannot print before 16:00Z. The last 4h close above 69.777 was **27 Dec 16:00Z**,
before the 68.561→68.168→67.194 ladder broke. So HYPE remains what round 1 called it: a 1h bounce
inside a 4h/1d downtrend (relative strength, not structure), plus a 29 Dec unlock inside a ≤36h
horizon. Watch trigger unchanged: a 4h close above 69.777 (then above 70.65 for the full HH+HL).

## 4. Axis (b) — EXHAUSTION (setup 1): four stretched names, none tradeable

| Name | qvol | 24h chg | stretch (×ATR1d) | pos in 20-bar 4h range | last 4h bar ÷ ATR4h | depth within 1% (thinner side) | kill |
|---|---|---|---|---|---|---|---|
| BAN | 0.49M | +39.1% | +3.26 | 1.00 | **3.56 (vertical)** | $12,447 (2.5% of gate) | vertical candle + gate |
| BANK | 0.13M | +40.5% | +2.69 | 0.96 | **2.88 (vertical)** | $20,413 (4.1%) | vertical candle + gate |
| HOME | 1.17M | +60.0% | +2.01 | 0.91 | 1.00 | $49,626 (9.9%) | gate |
| MAGMA | 9.67M | +42.2% | **+5.36** | 0.89 | 0.79 | $24,051 (4.8%) | gate + **no lower high printed** (the move has not exhausted = setup 1's break condition) + band (a sweep-proof stop above the 0.70227 parabola high vs the ±10% cap 0.70447 at the 15:01Z mark = 0.3% headroom) |

The genuine stretches are all UP-movers, so the fade would be a short into a parabola; three of the
four print vertical candles (charter refusal 2: a candle I would be buying at its print), MAGMA has
printed no lower high at all, and **all four fail the amended depth gate by 10–40×** — nobody can
leave at their own price, which is the one precondition setup 1 states ("enough depth that the
ladder will fill without you becoming the move"). The down-side stretches (SKYAI −24.3%, BTW −21.3%)
are at range position 0.14/0.11 with $8–11k of 1% depth and funding −0.12%/−0.08% (crowded shorts
paying): a fade there is a falling knife into a book with no exit. **No genuine exhaustion fade.**

## 5. Axis (c) — WICK CATCH (setup 6): no cascade is live; the spikes turned an hour or more ago

Setup 6's trigger is the cascade — price travelling a set distance in a brief window into
forced-close levels, on a move no scheduled event explains — and its rule is *never chase the spike
once it has turned*. The 04:00–07:00Z flush is **8h stale**. At the 14:57Z scan the names flagged
"live" are, on inspection, bounces off lows that already printed: BTW's low 10 minutes before the
scan with a +2.76% 15-min lift; SKYAI's low 65 minutes before with a +1.74% lift; BEL a +6.20%
15-min pump; MAGMA +2.79%; FRAX/BLESS/BAN lifts of +2.1–3.0% off lows 110–295 minutes old. The two
names with a genuine downside leg in the window (SKYAI max 14.08% in 60m, BTW 4.98% in 30m) had both
turned before the scan, sit at range position 0.14/0.11, and carry $10.6k/$8.5k of 1% depth. A
resting ladder into a panic that ended an hour ago is not a wick catch, and a knife-catch long is
also outside this charter as written (refusal 3). **No wick catch; the axis returns zero.**

## 6. Axis (d) — low beta × the amended gate: exactly one intersection

57 of the 71 names show |r vs BTC, 1h returns, 48h| < 0.45 — holiday-week Aster is full of
idiosyncratic movers. Intersecting that with the amended depth gate leaves **one** name:

| Name | r BTC 48h/72h | β72 | r ZEC 48h | qvol | depth within 1% (bid/ask) | verdict |
|---|---|---|---|---|---|---|
| **TAO** | **0.25 / 0.27** | 0.58 | **0.22** | 1.11M | $625,000 / $688,053 → **PASS** | the only low-beta name the gate admits |
| ASTER | 0.44 / 0.60 | 0.48 | 0.40 | 6.19M | $230,312 / $152,474 → FAIL | band-killed anyway; excluded by the brief |
| MAGMA | 0.09 / 0.06 | 0.86 | 0.12 | 9.59M | $24,051 / $32,983 → FAIL | §4 |
| SKYAI | 0.02 / −0.05 | −0.45 | −0.08 | 15.29M | $10,596 / $24,912 → FAIL | §5 |
| BTW | −0.02 / −0.00 | −0.00 | −0.02 | 5.06M | $8,485 / $41,420 → FAIL | §5 |
| BEL / TRUST / AIOT / RIVER / XMR / LTC / STRK / LIT | −0.07…0.39 | | | 0.46–3.16M | $5.5k–$267k → FAIL | gate |
| ENA | 0.50 / 0.52 | 0.95 | 0.57 | 1.69M | $649,731 / $683,784 → PASS | gate-passes but **not** low-beta = same-bet family (runner-up, §8) |
| UNI / NEAR | 0.54 | 1.04 / 0.83 | 0.48 / 0.55 | 0.32M / 1.32M | PASS / PASS | same-bet family; NEAR band-killed (stop above its 2.26 pivot high = +6% vs the ±2% cap 2.174) |
| XRP / DOGE / BNB / HYPE / SOL / ETH | 0.83–0.91 | | 0.67–0.81 | | PASS | the same macro bet; round-1 kills stand |

So the second round's honest arithmetic is: **the amendment admits eight names; seven of them are
the same macro bet or band-killed; one is genuinely independent — TAOUSDT.**

## 7. Survivor — one: `trades/IDEA_2026-12-28T1411Z_TAOUSDT` (TAOUSDT SHORT)

**Geometry (own-vision read of `views_b/TAOUSDT_4h.png` + `views_b/TAOUSDT_1h.png` at 15:16–15:17Z,
cross-checked 15:18:05–15:19:16Z).** 4h: the 21–25 Dec coil at 165–172 (23 Dec wick to 157.6); the
26 Dec 08:00–16:00Z expansion to **190.57** on the window's largest volume bar; a **double top
190.57 / 189.35** (27 Dec 12:00Z, long upper wick); then **six consecutive 4h lower highs**
189.35 → 188.32 → 187.36 → 182.90 → 180.40 → 177.66 and lower lows 183.70 → 179.11 → **174.00**;
the last two 4h bars are small dojis on the smallest volume since 25 Dec — the move is **resting,
not vertical**. 1h: the breakdown stair 187.3 → 174.00 (07:00Z bar, long lower wick, the volume
climax of the right half); then a **7h low-volume base 175.11–177.66** whose ceiling has been refused
**six times** (176.85 / 177.66 / 176.64 / 177.66 / 176.57, and 176.51 at 15:14Z on the cross-check)
and whose floor has been tagged four times (175.24 / 175.20 / 175.11 / 175.16); the 14:00Z bar is red
back at the floor. 1d: two red closes 181.80 / 175.26 giving back ~65% of the 26 Dec spike
(167.16 → 190.57). Every level above matches the fetched candles to the tick.

**The level that must hold:** 177.66 — the twice-tagged base ceiling (refused six times). Price stays
below it; the retrace holds above the prior lower low 174.00.

**Falsifier (written before any entry):** primary = a **completed 1h close above 177.66 that holds**
(a wick is not the falsifier; the 15:14Z 1m print of 176.51 is a refusal, not one); stronger = a
completed **4h close above 180.40** (the last 4h lower high = the LH+LL structure dead); market-wide
= the book's shared falsifier, **BTC reclaim of 49900 that holds / close > 50666.6** (NOT fired: BTC
last 48526.7 at 15:18:35Z, 14:00Z bar completed 48515.6).

**Thesis (charter schema; entry/stop/target ILLUSTRATIVE — stage 4 decides):**

```json
{ "sleeve": "sleeve-trend", "instrument": "TAOUSDT", "side": "short",
  "setup": "4h lower-high/lower-low unwind of the 26 Dec burn-driven spike (double top 190.57/189.35; six consecutive 4h lower highs 189.35->188.32->187.36->182.90->180.40->177.66; lower lows 183.70->179.11->174.00; 1d two red closes 181.80/175.26) resting in a 7h low-volume base 175.11-177.66 whose ceiling has been refused six times (176.85/177.66/176.64/177.66/176.57/176.51) and whose floor has been tagged four times; enter on the next lift into the ceiling zone, near-market, not on the print; target the spike's origin",
  "entry": 176.60, "stop": 183.50, "target": 167.16,
  "why": "The move has started (4h LH+LL, 1d agreeing) and is still going (last 4h bar 0.46x ATR4h, stretch -0.26x ATR1d, not vertical, not chased). The rest is real and repeatedly refused: a 7h low-volume base whose ceiling zone has been tagged six times in eight hours and refused each time, with the retrace holding above the prior lower low 174.00. A limit offer at 176.60 is +0.33% of the 15:18:35Z mark 176.013, inside the record's <=1% band that fills 95.2% (n=21 placement-mark) and wins 35.0% among fills for shorts; the tape has lifted into that zone six times, the last at 15:14Z. The stop at 183.50 sits above the demonstrated sweep envelope (the 28 Dec 00:00Z print 182.90, above the last 4h lower high 180.40 and above the 178.40 level that swept this record's own TAO long) = 1.6x ATR1h above the last 4h lower high, and it is inside the venue's +/-5% PERCENT_PRICE band (cap 184.81 at the 15:18:35Z mark 176.013) at placement AND at spawn (a fill at 176.60 puts the cap at 185.43) - the band test that killed SOL, ETH, ASTER, BNB and HYPE this cycle. Depth passes the accepted amendment: $630,497 bid / $692,173 ask within 1% at 15:18Z, stable across three snapshots 40s apart. The bet is independent of the book's live macro leg: r(TAO,BTC) 0.25/0.27, r(TAO,ZEC) 0.22, and TAO did not participate in the 08:00-13:00Z BTC bounce (176.80 -> 176.28 while BTC +1.5%); the stop dies at BTC ~51,800 at beta 0.58, above the fund's own macro falsifier, whereas the live ZEC stop dies at BTC ~49,700. Funding +0.0050%/8h (longs pay) = no carry headwind; OI/qvol 0.51x = not a crowded book.",
  "wrong_if": "a completed 1h close above 177.66 that holds (the twice-tagged base ceiling, refused six times) - inside the stop, so the sleeve exits on the reason before the venue exits on the price; stronger, a completed 4h close above 180.40 (the last 4h lower high = the LH+LL structure dead); market-wide, the book's shared falsifier, a BTC reclaim of 49900 that holds or a close above 50666.6",
  "expires": "2026-12-30T03:00:00Z" }
```

**Entry-type tension (the record's priced choice, quoted):** near-market **LIMIT 176.40–176.80** =
maker (0.00% on Aster per the record's stage-4 math), inside the ≤1% band that fills 95.2% (n=21
placement-mark) and wins 35.0% among fills for shorts; vs a **STOP_MARKET below the base floor
175.10** = a PRE-break trigger on a floor still being pressed (the record's honest stop shape, ZEC
24 Nov WIN+4.54%) but taker 0.04% plus this cycle's observed stop-side slip 0.046–0.158%, and it
requires a new leg down through an 8h-held low; vs a deep offer at the broken shelf 179.11–180.40
(+1.4–2.5%) = the miss band (>1% fills 33%, n=3; >1.5% 36–40%, n=10–11 — the ZEC 28 Oct / 14 Dec /
27 Dec signature). The record's reconciled shape on a resting base is the near-market offer with the
sweep-proof stop. Stage 4 decides; the sleeve states the tension and the cost.

**Venue filters for the illustrative prices (exchangeInfo, fetched 14:55Z; caps at the 15:18:35Z
mark 176.013):** TAOUSDT TRADING, tick 0.01, PERCENT_PRICE up 1.0500 / down 0.9500, minNotional 5.
176.60 / 183.50 / 167.16 are on-tick; a 4.5-unit ticket ≈ $795 notional ≥ minNotional. Band cap
184.81 → stop 183.50 in-band at +4.25% (headroom 0.7%); at spawn after a 176.60 fill the cap is
185.43 (headroom 1.0%). **Headroom arithmetic for stage 4:** a stop at S needs mark ≥ S/1.05 at
placement (174.76 for 183.50), so if the mark falls below 174.76 before placement the bracket is not
placeable as designed — the same defect family that killed SOL, arriving as a placement condition
rather than a structural kill. The live ZEC leg demonstrates the OTOCO/priceProtect mechanism working
with a STOP_MARKET at +3.2% on a ±5% symbol; +4.25% is thinner headroom and is a stage-4 venue check.
Illustrative R:R at 176.60/183.50/167.16 = **1.37**; to the first interior shelf 170.57 (the 26 Dec
1d low) = 0.87. The record's surviving shape is a wide envelope with a modest R:R (ZEC 6 Dec WIN
+8.90% at R:R 1.13; SOL 25 Dec WIN +3.26% at 1.60); the tighter stop at 181.50 (above the last 4h
lower high but INSIDE the 182.90 envelope) would give 1.23/2.05 and is the defect the record prices
most expensively (ZEC 23 Nov LOSS-3.40%, SOL 18 Dec LOSS-2.88%) — named so stage 4 chooses with the
arithmetic, not so the sleeve can pretend the choice is free.

**NAMED DISSENT — who may kill it, with what evidence:**
1. **The burn (Class 5, the thesis's main risk).** Bittensor burns ~1,000 TAO/day from subnet pools
   since 16 Dec; >10,000 burned by 27 Dec (@opentensor digest, Tree News 27 Dec 13:21:58Z); net
   issuance cut 3,600 → 2,600/day. That is a **live continuous structural bid** and the driver of the
   26 Dec spike. Right if the base is accumulation and the offer fills into a breakout — the SOL
   18 Dec shape (the shelf reloaded one candle after the fill). Stage 2 must re-read it fresh.
2. **The memory desk.** TAO n=4, 0W/1L/3EXPIRED, **all four longs**; the filled one (181.2 long,
   stopped 178.40 at 04:20Z) died with BTC's roll, and its counterfactual wider stop 174.70 also died
   at 174.00. A TAO short is untried on this record — an anecdote with a sign, and the sign is about
   longs; no veto, but no support either.
3. **The market desk.** The book is a **walking two-sided display**: across three snapshots 40s
   apart the same ~1,100 TAO (~$194k) level re-prices with the mark on both sides (ask
   176.06 → 176.60 → 176.72; bid 175.31 → 175.63 → 175.73), and ~80% of the 1% ask depth is four
   walking levels — per strategies.md setup 6 that is a display, not an absorber. The gate passes on
   the snapshot metric as accepted; a persistent-size reading is ~$190k. At ~$800 notional the
   residual is ~240× the ticket; at a larger size it is not. Also OI/qvol 0.51× means little
   forced-selling fuel below 174.00 — the target leg has no liquidation tailwind.
4. **The risk manager.** Directionally this is still short-crypto in a risk-off tape (r 0.25 is not
   0), so it adds directional exposure, not a hedge; and the squeeze wire is now **two-sided** —
   Tree News at 15:20Z carries "CUBA SEVERS DIPLOMATIC TIES WITH US" and "TRUMP — OUR STRIKE ON CUBA
   WAS COMPLETELY SUCCESSFUL…" (escalation, supporting the risk-off leg) alongside "IRAN'S STATE TV…
   NEGOTIATIONS WILL BEGIN AND THE STRAIT OF HORMUZ WILL BE REOPENED IF IRAN'S SEVEN CONDITIONS ARE
   MET" (conditional de-escalation = the squeeze trigger against every short in the book, this one
   included). Round 1's cluster ("Cuba ready to talk") has partly inverted; stage 2 re-reads it.
5. **The charter itself.** The trade needs a **new leg down through an 8h-held low (174.00)** — the
   same objection round 1 made to DOGE. The difference, stated not hidden: the offer leans on a
   ceiling refused six times in eight hours (a rest, charter rule 3), not on mid-base air; and the
   falsifier (1h close > 177.66) exits on the reason 5.84 before the stop exits on the price.

**Why this is not the ZEC bet again, with the numbers:** r(TAO,BTC) 0.25 (48h) / 0.27 (72h),
β(TAO~BTC) 0.58, r(TAO,ZEC) 0.22 on 1h returns; observed, not just measured — over the 08:00–13:00Z
BTC relief bounce (+1.5%, 48196.7 → 48920.0) TAO went 176.80 → 176.28 (−0.3%) and its 13:00Z lift to
177.66 was refused. Stop-event ordering: the round-1 BTC ticket's stop 49350 dies first; the live ZEC
stop 812.00 (+3.20% over its 786.80 fill) dies at BTC ≈ 49,670–49,713 at β 1.40; this ticket's stop
183.50 needs TAO +3.9% from a 176.60 fill, which at β 0.58 implies BTC ≈ +6.7% ≈ 51,800 — **above the
fund's own macro falsifier (close > 50666.6)**. Three stops, three different events, ordered.
Caveat stated: r² = 0.06, so the beta-implied BTC level is an estimate; the honest claim is "not the
same stop event", not "a hedge".

## 8. The honest zero on everything else, and the runner-up

- **Long side:** zero (§3). No liquid HTF reversal; HYPE's trigger unprinted and unprintable before
  16:00Z; the ten HH+HL names are ≤ $1.39M qvol or equity perps.
- **Exhaustion:** zero (§4). Four stretched names, all vertical-or-unexhausted and all gate-dead by
  10–40×; the down-side stretches are knife-catches into $8–11k books.
- **Wick catch:** zero (§5). The cascade printed 04–07Z and turned; every "live" 15-min move at the
  scan is a bounce off a 10–300-minute-old low. Setup 6 forbids chasing a turned spike.
- **Same-bet family, not re-proposed:** SOL/ETH/ASTER (band-killed, unchanged arithmetic, excluded by
  the brief), BTC (round 1's survivor, not re-litigated), XRP r 0.89 (no rest, pos 0.05), DOGE r 0.83
  (incomplete retest), BNB r 0.90 (the verified one-bar-kill pair with BTC; ±2% band), HYPE r 0.64
  (no trigger, 29 Dec unlock), NEAR r 0.54 (band-killed: sweep-proof stop above 2.26 = +6% vs the
  ±2% cap 2.174), UNI r 0.54 (pivot-artifact "HH+HL", same-bet).
- **Runner-up, reported with numbers, not proposed as the independent edge: ENAUSDT short.** Clean 4h
  LH+LL from the 27 Dec 16:00Z top 0.13307 (own-vision read of `views_b/ENAUSDT_{1h,4h}.png`); the
  bounce tagged **0.12312** at 13:00–14:00Z — the underside of the broken 0.1233–0.1246 shelf — and
  was refused to 0.12144; a base is forming at 0.120–0.123. Depth passes the amendment ($649,731 /
  $683,784 within 1% at 15:01Z; $655,194 / $655,294 at 15:18Z); band ±5% holds a sweep-proof stop
  above the last 4h lower high 0.12492 (cap 0.12793 at the 15:18Z mark 0.121968, +4.9% headroom is
  thin — a stop at 0.1255 is +2.9%); funding +0.0050%; OI/qvol 0.20×. **But r(BTC) 0.50 / r(ZEC) 0.57
  = half the macro bet**, and its −5.7% day is beta-plus, so it is a second expression of the risk-off
  leg, not an independent edge. If the director wants a second same-bet ticket sized against the ZEC
  leg, ENA is the better-supported expression of that family after BTC; that is a sizing decision,
  not this sleeve's, and the record's rule is to size the macro exposure once.

## 9. Watch list (no folders — a candidate the sleeve would not propose gets none)

- **HYPEUSDT long** — unchanged trigger: a 4h close above 69.777 (forming bar high 69.167 at
  15:19:12Z, closes 16:00Z), then above 70.65; funding flipping to pay longs; BTC holding above
  48090. Gate-passing depth ($2.60M/$2.73M within 1%) but the 29 Dec unlock sits inside a ≤36h
  horizon until the horizon rolls past it.
- **ENAUSDT short** — the runner-up above; becomes live only as a sized same-bet addition, or if BTC
  correlation breaks down further on fresh data.
- **DOGEUSDT short** — unchanged from round 1: needs the base ceiling 0.04748 to break DOWN with
  volume (a pre-break trigger) rather than retest up; gate-passing depth ($0.95M/$0.69M).
- **The amendment's own watch item:** re-read TAO's book at any placement — if the walking ~$194k
  levels pull and 1% ask depth falls below $0.5M, the gate fails at placement and no ticket goes.
  The director may also want the gate re-specified as *persistent* depth (size that stays while
  trades print) rather than snapshot depth; this round applied it exactly as accepted.

## 10. What stage 2 must verify for the survivor

1. **The burn, fresh** — is the ~1,000 TAO/day subnet burn still live/accelerating (the thesis's main
   risk is fading a continuous structural bid)? On-chain or the ecosystem digest, re-read.
2. **The wires, fresh** — the two-sided cluster (Cuba escalation vs conditional Iran/Hormuz
   de-escalation), the squeeze trigger against this ticket and the ZEC leg.
3. **Calendar inside 28 Dec ~15:25Z → 30 Dec ~03:00Z** — DefiLlama at 15:21Z shows no TAO unlock in
   the next 7 days (and none in the record's 27 Dec Class-2 check); re-verify, plus any dated
   Bittensor governance/subnet event in-window. Noted: the **Aster** cliff unlock (~29 Dec 22:00Z,
   $873,846 = 0.089% of float) lands inside a ≤36h horizon — irrelevant to TAO, one more reason
   ASTER stays out. FOMC minutes 30 Dec 19:00Z is outside the horizon.
4. **OI history off-venue** (Sharpe) — covering vs new shorts on TAO; Aster serves no
   openInterestHist (logged FAIL 14:30:41Z in round 1).
5. **Liquidation heatmap below 174.00** (Sharpe/CoinGlass) for the ladder 170.57 → 167.16 → 166.05.
6. **The band at placement AND at spawn** for the final bracket on the OTOCO mechanism the live ZEC
   leg used; a 183.50 stop needs mark ≥ 174.76 at placement (stop/1.05) and the spawn cap after a
   176.60 fill is 185.43.
7. **The book at placement** — the walking-display check (§7 dissent 3).

## 11. Handover and non-goals

- **Folders started this round: one** — `trades/IDEA_2026-12-28T1411Z_TAOUSDT` with `chart.svg` (the
  1h replica the sleeve read), `chart2.svg` (the 4h replica), `graphpoints.csv` (61 fetched 1h
  closes, UTC, last row the forming bar at the 15:18Z cross-check), `graphpoints2.csv` (42 fetched 4h
  closes), `research_log.txt` (classed, timestamped, linked, absences logged), `decision_tree.dot`
  (free-form reasoning + this run's model/prompt identity). **No `trade.toml`, no forecast rows, no
  `chart_prediction.svg`** — side/type/price/place_at are stage 4's; the rename to PENDING is stage
  5's last write.
- **Not done (non-goals honoured):** zero venue writes (public market-data reads + two read-only
  browser pages); the ZEC folder, the round-1 BTC IDEA folder and every terminal folder untouched; no
  git commit/push; no second new IDEA folder (the cut candidates were never foldered — a folder the
  sleeve would not propose is not started); SOL/ETH/ASTER and the BTC short not re-litigated.

**Verdict, in one line:** the second round searched four fresh axes across 520 perps and found
**exactly one genuine independent edge** — TAOUSDT short, the only name on the venue that is
low-correlated to the book's live bet (r 0.25 vs BTC / 0.22 vs ZEC), has completed 4h structure, a
six-times-refused rest, a band-passable sweep-proof stop and gate-passing depth — and honest zeros
on the long side, on exhaustion and on the wick catch.
