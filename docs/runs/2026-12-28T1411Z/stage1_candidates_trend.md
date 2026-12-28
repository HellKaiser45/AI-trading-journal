# Stage 1 candidate search — run 2026-12-28T1411Z (sleeve-trend)

Written 2026-12-28T14:52Z (shell clock). Desk: **trend sleeve** — one book, judged on what it made,
what it risked, and whether it kept to what it said. Companion files this run:
`charter_trend.md` (the charter, written 14:19Z **before** any fetch), `book_review.md` (stage 0,
execution desk: the live ZEC short filled 13:22:11Z @ 786.80, both legs spawned, book = 1 open
position), and `stage1_data_trend/` (raw payloads, fetch ledger, render + scan scripts, own-vision
PNG views). Manual read before starting: `agent/trading-manual/SKILL.md`, `record-format.md`,
`strategies.md`, `sources.md`, `docs/runs/2026-12-28T0913Z/learning_pass.md`, and the skill
`skills/strategy-charter/SKILL.md`. **No venue writes of any kind** (public market-data reads only);
the ZEC folder and all terminal folders untouched; no git commit; no `trade.toml`; one IDEA folder.

---

## 1. The charter (written first, 14:19Z — full page in `charter_trend.md`)

- **Universe** — liquid Aster USDT-margined perps (`fapi.asterdex.com/fapi/v3`, status TRADING) with
  24h quote volume ≥ **20M USDT**; a tick finer than 10% of the intended stop distance; `minNotional`
  5 respected; and a **PERCENT_PRICE band wide enough that a sweep-proof stop sits in-band at placement
  AND at spawn** (this cycle's binding venue constraint — it is what killed SOL at stage 4 this
  morning). RWA/equity/commodity perps out (Monday cash sessions reopen and gap; the stop cannot
  survive a gap it did not price).
- **Timeframe** — read on 1d (existence) and **4h (direction + structure)**, entered on the 1h rest;
  graded on the 1h candle; **dies on the 4h close** through the defended level.
- **Setup, as a rule** — all five, or no ticket: (1) the move has started (4h HH+HL for a long /
  LH+LL for a short within ~20 bars, 1d close sequence agreeing); (2) it is still going (no ≥2.5×ATR(4h)
  vertical bar in the trade's direction, not stretched >~1.5×ATR(1d) beyond its 20-bar 4h mean);
  (3) I enter on a **rest** — a pullback that did not break the trend, into a level defended ≥2×,
  priced **near-market (≤1% from spot)**: the record's ≤1% band fills 95.2% (n=21 placement-mark), the
  >1.5% band 36–40% (n=10–11), and every deep offer this family missed while the move ran (ZEC
  28 Oct / 14 Dec / 27 Dec, SOL 2 Nov, TAO ×3); (4) defended by a stop **outside the demonstrated
  sweep range** — beyond the last lower high / higher low, the VWAP shelf and the wick envelope; the
  record's natural experiments say the stop's *location*, not the R:R, decides survival (ZEC 6 Dec
  WIN+8.90% R:R 1.13 wide stop vs ZEC 23 Nov LOSS-3.40% R:R 1.11 stop under the VWAP shelf; SOL 25 Dec
  WIN+3.26% R:R 1.60 vs SOL 18 Dec LOSS-2.88% R:R 1.59 stop 0.2% above a traded-through swing high);
  (5) I leave when the reason is gone — a pre-committed **close-based falsifier inside the stop**, so
  the sleeve exits on the reason before the venue exits on the price.
- **Invalidation** — per ticket: a completed 4h close (or, on intraday geometry, a completed 1h close
  that holds) through the level that must hold; a wick is not a falsifier; the falsifier is a PRICE
  event, never a time event. Plus the book's carried market-wide falsifier: **BTC reclaim of 49900
  that holds / close > 50666.6** — NOT fired (latest completed 1h close 48600.2 at 13:00Z, forming
  48447.9 at the 14:41Z cross-check).
- **What I will NOT trade** — a flat market (the ETH chop veto: n=9, 0W/7L/2EXPIRED, net −12.74%,
  losers on both sides); a vertical candle I would be chasing, or a continuation stop under a flush low
  that already printed (the stop bucket's 46.2% win-among-fills, n=26, is earned on PRE-break triggers,
  not on chasing: 23 Dec BTC+BNB gave their whole MFE in one hour and died in one bar); a falling knife
  or an average-down; a symbol whose spread eats the stop or whose band cannot hold a sweep-proof stop;
  **the same bet again, silently** (see §6); a long with no structure into a risk-off tape (the TAO
  lesson: a high-beta alt long died with BTC's roll, not on its own geometry); a spent catalyst; two
  live legs or two venues.
- **Holding horizon** — **≤36h**, resolved before FOMC minutes Wed 30 Dec 19:00Z. From the record: the
  retest winners paid in 1h40m–30h (ZEC 19/26 Nov, 6 Dec) and ~28h (SOL 25 Dec); the endpoint is the
  forecast, the path is usually wrong.

## 2. Search rounds (every fetch in `stage1_data_trend/fetch_log.txt` with per-call UTC)

- **R1 — 14:19:18Z** (venue clock anchor: BTC `closeTime` 1798467554700 = **14:19:14.700Z**).
  `GET /fapi/v3/ticker/24hr` (all 649 symbols, one call) + `/fapi/v3/exchangeInfo` +
  `/fapi/v3/premiumIndex`. Raw: `ticker24hr_all.json`, `exchangeInfo.json`, `premiumIndex_all.json`;
  scan `fetch_round1.py` / `rank_round1b.py`.
- **R2 — 14:20:27–14:20:48Z.** `GET /fapi/v3/klines` 1h (120 bars) / 4h (90) / 1d (40) for 28 names
  (BTC, ETH, SOL, XRP, HYPE, DOGE, BNB, ASTER, ZEC, ENA, TAO, LTC, LINK, XMR, NEAR, MAGMA, TRUST,
  RIVER, BEL, SKYAI, BTW, STRK, LIT, UNI, AVAX, ATOM, PUMP, 1000PEPE). Mechanical pre-screen
  `scan_structure.py` (fractal pivots, ATR14 per timeframe, impulse leg, retrace fraction, stretch vs
  ATR(1d)) — **it chose which charts to render; it decided nothing.**
- **R3 — 14:27:01–14:27:20Z.** Per-symbol fresh ticker + premiumIndex + depth(50) for the narrowed
  ten; the full filter set read off `exchangeInfo.json` (`fetch_round3.py`).
- **R4 — 14:30:32–14:31:07Z.** depth(**1000 levels**) → true cumulative quote depth at 0.25/0.5/1/2%;
  `/fapi/v3/openInterest` per symbol; **`/futures/data/v1/openInterestHist` is NOT served by Aster
  (HTTP 404 with an HTML error body, logged FAIL at 14:30:41Z — absence carried to stage 2)**;
  1h-return correlations vs ZEC and BTC computed locally from the R2 klines (`fetch_round4.py`).
- **R5 — 14:35:52–14:37:16Z render, 14:36–14:55Z READ.** `render.py` → SVG replicas of the fetched
  candles, `rsvg-convert` → PNG, and the sleeve **read them with its own vision**
  (`stage1_data_trend/views/*.png`): read in full on both timeframes **BTC 1h+4h** (the survivor) and
  **ASTER 1h+4h**; read on the 1h **ETH, SOL, XRP, DOGE, HYPE, BNB, MAGMA, ZEC** (ZEC as book context;
  their 4h renders exist in `views/` but those cut decisions rest on the 1h read plus the fetched
  4h/1d tables in §2-R2). No script read a chart; no pixels sampled; no OCR.
  Vision confirmations behind the cut table: SOL's 13:00Z bar wick-tagged **59.40** (the broken floor
  59.38) and the 14:00Z bar is red at 58.97 — the retest this morning called "pending" has now tagged
  and been refused, with no change to the band arithmetic; XRP is a **bounce-less grind** at its own
  low (last eight bars 0.763–0.771, the 14:00Z forming bar red again) — there is no rest to enter on;
  ETH's bounce tagged **1551.0 and stopped short of the broken 1555.4–1566.9 shelf** — an incomplete
  retest on top of the record veto; BNB's bounce wick-tagged **460.39 inside the broken
  460.05–461.86 shelf** and refused to 458.16 — the cleanest tag in the set, cut on floor/record/band,
  not on geometry; MAGMA is a **live three-leg parabola now coiling at its highs** (0.62–0.68, forming
  bar at the top) with no lower high and no rejection candle — the move has not exhausted; ZEC's bounce
  wick-tagged **797.40** and the 14:00Z bar is red at 783.9 — the live macro leg's retest also just
  refused below its 798.40 falsifier, i.e. the book's risk-off budget is deployed and working, which is
  part of why a second same-bet ticket is an addition of concentration, not of edge.
- **R6 — cross-check, my calls 14:40:49–14:41:05Z (`crosscheck.py`, in `fetch_log.txt`) plus a manual
  curl re-read 14:41–14:42Z; the clock times quoted below are the payloads' OWN stamps** (BTC ticker
  `closeTime` 1798468898550 = 14:41:38.550Z, BTC premiumIndex `time` 14:41:43Z, DOGE ticker closeTime
  14:42:02Z, HYPE premiumIndex time 14:42:18Z). Fresh `/fapi/v3/klines?limit=5` + ticker + premiumIndex
  for BTC/DOGE/HYPE against the levels read off the images: BTC 13:00Z completed bar
  O 48298.9 **H 48920.0** L 48264.1 C 48600.2, 14:00Z forming O 48575.8 H 48640.0 L 48292.9 C 48447.9;
  ticker last 48480.0 / high 50409.2 / low 47659.2 (closeTime 14:41:38Z); mark 48482.33 / index
  48482.13 / funding +0.002381%/8h (14:41:43Z). DOGE last 0.047070 (14:42:02Z), HYPE mark 68.5349
  (14:42:18Z). Every quoted level matched the image to the tick.

## 3. The tape's one big fact

**The risk-off leg is intact and its relief bounce is being refused right now.** At the R1 sweep every
liquid name was red and sitting in the lower third of its 24h range (BTC −2.47% pos 0.30, ETH −3.21%
pos 0.18, SOL −2.19% pos 0.28, XRP −4.73% pos 0.03, HYPE −1.33% pos 0.37, DOGE −2.91% pos 0.14,
ZEC −2.72% pos 0.25, BNB −2.43% pos 0.30). The 04:00–07:00Z flush printed the lows (BTC 47659.2,
ETH 1521.11, SOL 58.03, XRP 0.7623, HYPE 67.194, DOGE 0.04669, BNB 451.61); the 08:00–13:00Z bounce
lifted BTC +2.64% to **48920.0 at 13:00Z — exactly the confluence of the broken 48647.3–48931.7 shelf,
the 24h VWAP 48901.7 and the 5d/7d VWAP 48935.2 — and closed back inside at 48600.2**; the 14:00Z
forming bar is red (48447.9 at 14:41Z). The same shape repeats name by name: SOL tagged its broken
floor 59.38 with 59.40 and fell to 58.87; BNB tagged 460.39 inside its broken 460.05–461.86 shelf and
fell to 457.54; DOGE's bounce died at 0.04748, short of its broken floor 0.04767. **The honest side of
this tape is still short-the-refused-retest; no liquid name has printed a higher-timeframe reversal.**
The counter-force is the wire cluster (Iran talks + Hormuz conditional reopening + Cuba "ready to
talk") = squeeze risk against every short in the book, this sleeve's included; first scheduled
catalyst FOMC minutes 30 Dec 19:00Z, outside a ≤36h life.

## 4. The candidate set and the filter

R1's 616 USDT pairs → 551 TRADING → **4 names clear the charter's 20M floor: BTC 561.8M, ETH 447.7M,
SOL 88.1M, XRP 22.3M.** That is a finding, not a convenience: holiday-week Aster is thin, and the
book's own live position (ZEC, 11.7M) sits **below** the sleeve's floor — a named inconsistency handed
to the director below (§7), not smoothed. The sub-floor tier (HYPE 16.1M, DOGE 14.8M, ZEC 11.7M,
MAGMA 10.1M, XAU 7.6M-RWA, BNB 6.8M, ASTER 5.9M, BTW 5.0M) was rendered and read anyway and is
reported as a **watch tier**, each with its shortfall stated. RWA/equity/commodity perps screened out
pre-R2 by the charter's universe rule.

| Candidate | Kill (specific, with the number) |
|---|---|
| **ETHUSDT short** (retest of the broken 1555.4–1566.9 shelf, tagged 1551.0 at 13:00Z) | **Record veto** — n=9, 0W/7L/2EXPIRED, net −12.74%, losers on both sides; the 21 Dec LOSS-2.05% was exactly this range-break short. Plus the band: a sweep-proof stop must clear the 24h/5d VWAP shelf 1569.3–1570.4 → 1572+, vs the ±2% cap 1572.6 at the 14:27Z mark = a band-edge stop (the SOL structural kill, arriving on ETH). Two independent kills. |
| **SOLUSDT short** (retest now tagged: 59.40 at 13:00Z vs the broken floor 59.38, refused to 58.87) | **Standing stage-4 kill from this morning, unchanged by the new tag**: sweep-proof stop >61.32 vs ±3% cap 60.79 at mark 59.02 → the bracket is not placeable as designed at placement AND spawn. Funding −0.0148%/8h shorts pay (deepened from −0.0106% at 09:59Z). r(SOL,ZEC) 0.807/0.811 = same bet. The director passed it 4h ago; re-proposing it on a tagged retest with no new band arithmetic would be re-litigating, not searching. |
| **XRPUSDT short** (weakest name, −4.92%, pos 0.03) | **No rest.** The bounce max 0.7710 never reached the broken floor 0.7780–0.7850; price is pinned at its own low (14:00Z forming L 0.7629). Entering = chasing the printed low (charter refusal 2); an offer AT the broken floor is +1.7–2.9% = the deep-miss band and outside ±3% anyway. Record shorts 2W/4L. |
| **DOGEUSDT short** (cleanest 4h LH+LL in the scan; 7h base 0.04684–0.04748) | Passes the five charter rules but **fails the sleeve's own universe floor** (14.9M vs 20M; depth $0.82M/$0.80M within 1%), and the **retest is incomplete** — the bounce high 0.04748 fell 0.4% short of the broken floor 0.04767–0.04786, so a near-market entry sells mid-base at the low of a base that is pressing its own floor (14:00Z forming L 0.04688 at the 14:42Z cross-check), while an offer at the floor is +1.2–1.6% = the deep-miss band. Untried symbol (no record support, no veto). β~BTC 0.98, r~ZEC 0.666 = same bet. **Watch tier.** |
| **BNBUSDT short** (the cleanest tag in the set: 460.39 inside the broken 460.05–461.86 shelf, refused to 457.54) | 6.8M qvol below the floor; depth $0.97M/$1.01M within 1%; ±2% band vs a stop at 466.5–467.0 (cap 467.7 at the 14:27Z mark) = 0.2% headroom; record 1W/3L/4EXPIRED with the 23 Dec sub-ATR stop lesson; and **BTC+BNB is the verified one-bar-kill pair** (−3.88% combined in one 24 Dec 05:00Z bar). |
| **HYPEUSDT long** (the only differentiated direction: 1h higher-low ladder 67.194→67.55→67.868→68.388, relative strength −1.34% vs −2.5/−3.7%) | **Charter rule 1 fails**: no higher high yet (needs >69.777 then >70.65 on the 4h); the 1d higher-low ladder broke today at 67.194 vs 68.506 and the 1d close sequence is down — a 1h bounce inside a 4h/1d downtrend is relative strength, not structure (the TAO lesson). 29 Dec unlock inside a ≤36h horizon (charter universe rule). Depth $0.91M/$1.24M within 0.5%; the fund's own HYPE long was stopped at 68.3 yesterday. **Watch with a named trigger (§7).** |
| **MAGMAUSDT** (+51.3% 24h, the loudest mover) | Vertical: stretch +5.91×ATR(1d), 1h ATR 9.02% — charter refusal 2. **$12.5k bid / $19.6k ask quote depth within 0.5%** = nobody can leave at their own price; spread 0.0865% (widest in the set); funding +0.0693%/8h longs crowded. Fading it is setup-1's break condition (the move does not exhaust: the 12:00–14:00Z 4h bars are still closing at their highs). |
| **ASTERUSDT short** (lowest beta in the set, 0.33–0.46 = the best diversifier on paper) | Sweep-proof stop 0.4050 (above the broken 0.3980–0.4027 shelf) > the ±2% cap 0.40064 at mark 0.39278 = **the SOL/ETH structural kill**; 6.1M qvol below the floor; depth $0.19M/$0.10M within 1%; OI/qvol 14.0× = a crowded thin book. |
| **TRUST / RIVER / BEL / HOME / AIOT / VVV / SKYAI / BTW / STRK / LIT / LINK / LTC / XMR / NEAR / TAO / ENA / UNI / AVAX / ATOM / PUMP / 1000PEPE** (none rendered; cut from the R1/R2 tables) | Pre-R3 screen-out, each with its number in `round1_ranked.json`: the up-movers (TRUST +20%, RIVER +12.9%, HOME +58%, AIOT +14.7%) are all <3.1M qvol and/or stretched >1.1×ATR(1d) with no defended level; the collapses (SKYAI −25.4%, BTW −17.5%, STRK −10.6%) are at pos 0.05–0.25 with no floor a stop can lean on; the mid-drift names (LINK, LTC, XMR, NEAR, TAO, ENA, UNI, AVAX, ATOM, PUMP) are <1.7M qvol with no fresh extreme; XMR/LTC/LINK also fail the depth test ($0.6–1.3M 24h). Nothing for stages 2–3 to say about any of them. |

## 5. Survivor — one, not two: `trades/IDEA_2026-12-28T1411Z_BTCUSDT` (BTCUSDT SHORT)

**Geometry (own-vision read of `views/BTCUSDT_1h.png` + `views/BTCUSDT_4h.png` at 14:36Z, cross-checked
14:41:38Z).** 4h: the 21–25 Dec uptrend 44444.4 → 50666.6 with rising lows; the triple ceiling
50129.6 / 50409.2 / 50666.6; the 27 Dec 20:00Z distribution bar (O 50173.8 H 50286.9 L 48896.6
C 49245.4, the window's largest 4h volume); the 28 Dec 00:00Z/04:00Z break of the 48647.3 shelf
(L 48415.1 then **L 47659.2**); the 08:00Z/12:00Z rest. Lower-high ladder **50409.2 → 49421.7 →
48920.0**, lower low **48415.1 → 47659.2**; 1d close sequence agrees (three red closes 49319.0 /
49245.4 / forming 48491.1, today's breaking the 48647.3 shelf low). 1h: the flush stair
27 Dec 20:00Z→28 Dec 07:00Z with the volume climax on the 07:00Z bar (47659.2); a five-bar base
08:00–12:00Z at 48090–48350 on dying volume; the **13:00Z bar O 48298.9 H 48920.0 L 48264.1 C 48600.2**
on elevated volume — its upper wick stopping exactly at the confluence of the broken shelf top
(48931.7), the 24h VWAP (48901.7) and the 5d/7d VWAP (48935.2) — then the red 14:00Z forming bar
(C 48447.9 at 14:41Z). **The rest is the bounce into a level defended three independent ways; the
rejection is in progress.** Below: interior demand 47659.2 (the flush low), then 46894.4 (24 Dec 1d
low), 46110.6 (23 Dec 1d low), the 22 Dec 4h gap zone 45410–45869.

**The level that must hold:** 48920.0 — the demonstrated reclaim high and the top of the broken shelf /
VWAP confluence. Price stays below it; the retrace holds above the prior lower low 47659.2.

**Falsifier candidates (written before any entry):** primary = a **completed 1h close above 48920.0
that holds** (the 13:00Z bar already wick-tagged it and closed inside — a wick is not the falsifier);
stronger = a completed 4h close above 49421.7 (the last pre-flush upward print); market-wide = the
book's shared falsifier, **BTC reclaim of 49900 that holds / close > 50666.6**.

**Thesis (charter schema; entry/stop/target ILLUSTRATIVE — stage 4 decides):**

```json
{ "sleeve": "sleeve-trend", "instrument": "BTCUSDT", "side": "short",
  "setup": "4h lower-high/lower-low risk-off leg (50409.2 -> 47659.2) resting into the broken 48647.3-48931.7 shelf + 24h/5d-7d VWAP confluence 48901.7/48935.2; the 13:00Z 1h bar tagged 48920.0 and closed back inside at 48600.2; enter on the re-lift into the shelf, near-market, not on the print",
  "entry": 48800, "stop": 49350, "target": 47659.2,
  "why": "The move has started (4h LH+LL, 1d three red closes breaking the 48647 shelf) and is still going (the 14:00Z forming bar is red at the 14:41Z cross-check; the last 4h bar's range is 1.18x ATR4h, not vertical; stretch -0.35x ATR1d, not chased). The rest is real and just refused: the bounce tagged a level defended by the broken shelf top, the 24h VWAP and the 5d/7d VWAP within 34 points and closed back inside. A near-market offer at 48800 is +0.66% of the 14:41:43Z mark 48482.33, inside the record's <=1% 95%-fill band. The stop at 49300-49350 sits 1.0-1.1x ATR1h (387.9) above the demonstrated 48920 print and above the VWAP shelf, and is inside the venue's +/-2% PERCENT_PRICE band (cap 49451.8 at the 14:41Z index) at placement AND at any spawn at or above the offer - the bracket is placeable as designed, which is exactly what SOL, ETH and ASTER failed this cycle. The book is deepest here ($29.25M bid / $27.20M ask within 1%, spread 0.0002%), which in holiday-week liquidity is where the sleeve can leave at its own price.",
  "wrong_if": "a completed 1h close above 48920.0 that holds; stronger, a completed 4h close above 49421.7; market-wide, a BTC reclaim of 49900 that holds or a close above 50666.6",
  "expires": "2026-12-30T03:00:00Z" }
```

**Entry-type tension (the record's priced choice, quoted):** near-market **LIMIT ~48800** = maker
(0.00% on Aster per the record's stage-4 math), inside the ≤1% band that fills 95.2% (n=21
placement-mark) and wins 35.0% among fills for shorts; vs a **STOP_MARKET below 47659.2** = taker
**0.04% one-way** plus this cycle's observed stop-side slip of **0.046–0.158%** beyond the level, and
it chases a flush that printed ~7h before the proposal — the late-trigger decay shape (n=3: BNB 28 Nov
24h unfilled, SOL 6 Dec 14h55m late, ZEC 18 Dec 2.5 days late) and the 23 Dec BTC+BNB signature ("the
fill was a sweep, not a trend"). The stop bucket's better win-among-fills (46.2%, n=26) is earned on
PRE-break triggers; there is no pre-break trigger left here — the break printed overnight. **The
record's shape for this geometry is the near-market offer with the sweep-proof stop, not the
continuation stop.** Stage 4 decides; the sleeve states the tension and the cost.

**Venue filters for the illustrative prices (exchangeInfo, fetched 14:19Z):** BTCUSDT TRADING, tick
0.1, step 0.001, minQty 0.001, minNotional 5, PERCENT_PRICE up 1.0200 / down 0.9800. 48800 / 49350 /
47659.2 are all on-tick; a 0.010 BTC ticket = 488 USDT notional ≥ minNotional 5; band cap at the
14:41:43Z index 48482.13 = 49451.8 → stop 49350 in-band (+1.79%), and in-band at spawn for any fill
≥ the offer (fill 48800 → cap 49776). Illustrative R:R at 48800/49350/47659.2 = **2.07**; to 46894.4
= **3.46** — the record's winning shape (wide envelope, modest-to-good R:R: 6 Dec ZEC banked +8.90% at
R:R 1.13; 25 Dec SOL +3.26% at 1.60).

**NAMED DISSENT — who may kill it, with what evidence:**
- **The risk manager**, on concentration (priced in §6): right if a de-escalation wire prints BTC
  49350 and the ZEC-implied 49670–49713 in the same 1h bar — the 23 Dec one-bar-kill shape (−3.88%
  combined, n=1 pair).
- **The memory desk**, on the record: BTC n=6, 2W/4L, net −1.53%, and the 23 Dec LOSS-1.54% is this
  family; right if a second BTC loss prints in the same geometry. (n=6 is an anecdote with a sign; it
  is evidence, not a veto — the ETH veto is the only symbol veto the sleeve carries, and BTC is not it.)
- **The market desk**, on the squeeze: funding +0.0024%/8h = **no carry for a short** (contrast ZEC
  +0.0100%); on-venue OI history is unserved so covering-vs-new-shorts is unreadable here; the
  de-escalation cluster is the two-way trigger. Right if Sharpe shows OI building into the bounce
  (new longs = squeeze fuel).
- **The charter itself**, on the stop/falsifier ordering: 49350 fires 550 **below** the fund's macro
  falsifier 49900 — the ticket can die on a routine mean-reversion bounce while the fund's thesis
  stands. That is the record's most expensive recurring defect family (a stop inside the reclaim
  range), priced here on the macro instrument. The mitigant, stated not hidden: for a BTC ticket the
  stop and the falsifier live on the same chart, so 49350 is an explicit *tighter* macro view than the
  fund's line — and the director may reject exactly that.

## 6. The same-bet question, answered plainly (the brief's central check)

**Yes — a BTC short is the ZEC bet again, and it is the most concentrated form of it.** r(BTC,ZEC) =
0.747 (24h) / 0.738 (48h) on 1h returns, and β(ZEC~BTC) = 1.40: the live ZEC short already carries 1.40
units of BTC-short per unit of size. The stops are **one event**: the live ZEC SL 812.00 is +3.203%
above its 786.80 fill; at β 1.40 from the 13:22Z fill-time BTC mark (~48600.2, the 13:00Z completed
close) that stop dies at BTC ≈ **49670–49713**; this ticket's stop 49350 dies ~0.7% earlier, in the
same rally. That is the 23 Dec BTC+BNB geometry (both stops in one 24 Dec 05:00Z bar, −3.88% combined)
reproduced on the macro anchor itself, with the shared squeeze trigger (the de-escalation wires)
hitting both legs at once.

**So why bring it at all — the priced answer.** As an **addition** to the ZEC leg: **it is not worth a
second ticket.** It adds ~zero independent edge (same stop event) and doubles the one-bar loss; the
mandate and the record both say size the macro exposure ONCE (23 Dec; last cycle's ZEC+BTC sizing at
0.500 alongside the live BTC short). As a **substitution / size-transfer**: it is worth the director's
and the risk manager's attention, and that is their call, not the sleeve's — BTC is where exit depth is
**12× better** ($29.25M/$27.20M within 1% vs ZEC's $2.57M/$2.86M) and the spread **80× tighter**
(0.0002% vs 0.0165%) in a holiday week when leaving at your own price is the binding constraint; its
structural stop is the tightest in the set (ATR1h 0.80% vs ZEC 1.36%); and its stop and the fund's
falsifier live on the same chart, which makes the macro view explicit rather than inherited through a
1.40 beta. **The sleeve therefore brings one thesis, states that it is the same bet, and attaches the
condition: if the macro budget is not re-sized across ZEC+BTC as one exposure, the correct answer is no
second ticket — a priced absence, not a hidden one.** The sleeve proposes; it does not sign risk and
does not decide permission.

## 7. Watch list (no folders — a candidate the sleeve would not propose gets none)

- **HYPEUSDT long** — the only differentiated direction on the tape. Trigger that would make it a
  ticket: a **4h close above 69.777** (completes the 1h/4h higher-high after the 67.194→67.55→67.868
  higher-low ladder) with funding flipping to pay longs and BTC holding above 48090; a 4h close above
  70.65 completes the full HH+HL. Until then it is a bounce inside a 4h/1d downtrend with a 29 Dec
  unlock inside the horizon — the TAO lesson, not a trend.
- **DOGEUSDT short** — if the base ceiling 0.04748 breaks DOWN with volume (a pre-break trigger, the
  stop bucket's honest shape) rather than retesting up, and if the sleeve's liquidity floor is
  re-priced by the director; the ±5% band is the one thing DOGE has that BTC lacks.
- **The floor inconsistency, named:** the charter's 20M floor excludes the book's own live ZEC
  position (11.7M) and every alt with tradeable structure today. The sleeve applied the floor as
  written and reports the tension: either the floor is right and the live ticket sits outside it, or
  holiday-week Aster needs a depth-based floor (the R4 1000-level read) instead of a volume one. That
  is a charter amendment for the director to accept or refuse in the open — not a silent change.

## 8. What stage 2 must verify for the survivor

1. **Fresh calendar inside the ≤36h life** (28 Dec ~15:00Z → 30 Dec ~03:00Z): Tue prints unverified by
   this sleeve; FOMC minutes 30 Dec 19:00Z confirmed outside. FinancialJuice via real browser.
2. **Wires**: the current state of the de-escalation cluster (Tree News, browser-only) — the squeeze
   trigger against both macro legs.
3. **OI history off-venue** (Sharpe open-interest, browser-only): Aster serves no openInterestHist
   (logged FAIL 14:30Z); covering-vs-new-shorts on BTC is otherwise unreadable.
4. **Liquidation heatmap** below 47659.2 (Sharpe/CoinGlass) for the interior target ladder
   47659.2 → 46894.4 → 46110.6.
5. **Cross-venue funding** (Sharpe): is Aster's +0.0024%/8h the out-of-line rate? (Strategy 5 is not
   established by one venue's rate.)
6. **The band at placement AND at spawn** for the final bracket, on the OTOCO mechanism the ZEC ticket
   used (spawn-on-fill verified working at stage 0 this run).

## 9. Handover and non-goals

- **Folders started: one** — `trades/IDEA_2026-12-28T1411Z_BTCUSDT` with `chart.svg` (the 1h replica
  the sleeve read), `chart2.svg` (the 4h replica), `graphpoints.csv` (60 fetched 1h closes, UTC),
  `graphpoints2.csv` (42 fetched 4h closes), `research_log.txt` (classed, timestamped, linked,
  absences logged), `decision_tree.dot` (free-form reasoning + this run's model/prompt identity).
  **No `trade.toml`, no forecast rows, no `chart_prediction.svg`** — side/type/price/place_at are
  stage 4's; the rename to PENDING is stage 5's last write.
- **Not done (non-goals honoured):** zero venue writes (public market-data reads only); the ZEC
  folder and every terminal folder untouched; no git commit/push; no second IDEA folder (the eight cut
  candidates were never foldered — a folder the sleeve would not propose is not started).
