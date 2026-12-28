# STAGE 2 RAW — CALENDAR AND WIRES, run 2026-12-28T1411Z

## THE TIMEZONE PROBLEM, STATED ONCE, PRECISELY

The user's Chrome runs in **Europe/Paris = CET = UTC+1** (no DST in December). Proven four
independent ways, all captured live this run:

1. `eval new Date()` in the browser at 2026-12-28T14:58:56.625Z returned
   `{"tz":"Europe/Paris","offsetMin":-60,"local":"Mon Dec 28 2026 15:58:56 GMT+0100 (Central
   European Standard Time)","utc":"2026-12-28T14:58:56.625Z"}`. (JS `getTimezoneOffset()` is
   inverted: −60 means local = UTC + 60 min.)
2. FinancialJuice renders both its calendar rows and its headline stamps in that browser-local
   clock. Its own calendar row "15:30 Trump Speaks on Cuba" is annotated in the event sleeve's
   note as "(press conference Mar-A-Lago **09:30 ET**)". 09:30 EST = 14:30Z = **15:30 CET**. The
   displayed 15:30 is therefore CET, not UTC.
3. **Tree News proves it from inside one page.** It prints an absolute local stamp *and* a
   relative "Nh" label. At utc 15:01:00.942Z the item stamped "15:00:22" carried the label "1h".
   15:00:22 CET = 14:00:22Z, which is 1h00m48s before 15:01:00Z → "1h". If the stamp were UTC it
   would be 40 seconds old and would read "0m". Same test on the other two rows:
   "09:42:57" + "6h" → 08:42:57Z (6h18m); "08:08:59" + "7h" → 07:08:59Z (7h52m). All three fit
   CET and none fits UTC.
4. **CoinGlass prints "Updated 16:10" while the same page's `eval new Date().toISOString()`
   returned 2026-12-28T15:10:30.578Z.** A clean, same-instant +1h.
5. **TreasuryDirect settles it against a primary source.** Its `competitiveAuctionCloseTime` is
   printed in ET. Converting FJ's CET rows by −1h and then ET→UTC reproduces TreasuryDirect
   exactly, on all six auctions in the window (see below). Every other FJ row also lands on its
   textbook ET release time under the same −1h (Redbook 8:55 ET, Case-Shiller/FHFA 9:00 ET,
   Chicago PMI 9:45 ET, EIA 10:30 ET, Baker Hughes 13:00 ET, FOMC minutes 14:00 ET, S.Korean CPI
   00:00 CET Dec 31 = 23:00Z Dec 30 = 08:00 KST Dec 31). There is no row that fits better under
   any other offset.

**RULE APPLIED THROUGHOUT: displayed CET − 1h = TRUE UTC.**

---

## A. THE EVENT SLEEVE'S ROUND A TABLE, RE-DERIVED

Format: `sleeve label → TRUE UTC (= ET) [verdict] primary source`

| Sleeve label | Sleeve's claim | TRUE UTC | ET | Verdict | Primary source |
|---|---|---|---|---|---|
| A1 Mon 28 Dec **14:30Z** | Advance Goods Trade Balance −162.7B vs −146.4B fcst, PRINTED | **13:30Z** | 8:30 AM | **MISLABEL +1h.** Number and "printed" are CORRECT. | Census CB26-208 (below) |
| A2 Mon 28 Dec **14:30Z** | Wholesale Inventories MoM 0.2% vs 0.6% fcst, PRINTED | **13:30Z** | 8:30 AM | **MISLABEL +1h.** Number CORRECT. | Census CB26-208 |
| A3 Mon 28 Dec **14:30Z** | Retail Inventories Ex-Auto −0.3% vs prev 0.6%, PRINTED | **13:30Z** | 8:30 AM | **MISLABEL +1h.** Headline retail −0.1%; ex-auto −0.3% is FJ's ex-auto line. Both consistent with Census. | Census CB26-208 |
| A4 Mon 28 Dec **15:30Z** | Trump Speaks on Cuba, "(Mar-A-Lago 09:30 ET)" | **14:30Z** | 9:30 AM | **MISLABEL +1h, SELF-CONTRADICTING**: the sleeve's own "(09:30 ET)" = 14:30Z, not 15:30Z. | FJ calendar row + the live headline stamps |
| A5 Mon 28 Dec **16:30Z** | Dallas Fed Mfg Business Index, fcst 5, prev 6.80, "PENDING ~2h from now" | **15:30Z** | 10:30 AM | **MISLABEL +1h.** It was ~35 min away at 14:55Z, not ~2h. See §B for the print. | Dallas Fed TMOS page + FJ |
| A6 Mon 28 Dec **17:30Z** | US 2-Year Note / 6-Month Bill results, PENDING | **16:30Z** | 11:30 AM | **MISLABEL +1h — CONFIRMED EXACT BY TREASURYDIRECT.** | TreasuryDirect (below) |
| A7 Mon 28 Dec **19:00Z** | US 5-Year Note / 3-Month Bill results, PENDING | **18:00Z** | 1:00 PM | **MISLABEL +1h — CONFIRMED EXACT BY TREASURYDIRECT.** | TreasuryDirect |
| A8 Tue 29 Dec **14:55Z** | US Redbook YoY, prev 11.6% | **13:55Z** | 8:55 AM | **MISLABEL +1h.** | FJ calendar row |
| A9 Tue 29 Dec **15:00Z** | CaseShiller 20 YoY fcst 2.4% prev 2.6% / FHFA HPI | **14:00Z** | 9:00 AM | **MISLABEL +1h.** | FJ calendar row |
| A10 Tue 29 Dec **19:00Z** | US 7-Year Note auction result | **18:00Z** | 1:00 PM | **MISLABEL +1h — CONFIRMED EXACT BY TREASURYDIRECT.** | TreasuryDirect |
| A11 Wed 30 Dec **19:00Z** | FOMC Minutes | **19:00Z** | 2:00 PM | **CORRECT — the one row the sleeve converted.** FJ displays 20:00 CET. | FJ calendar row |
| A12 Wed 30 Dec **15:45Z** | US Chicago PMI fcst 56 prev 57.4 | **14:45Z** | 9:45 AM | **MISLABEL +1h.** | FJ calendar row |
| A13 Wed 30 Dec **16:30Z** | EIA Crude Oil Inventories | **15:30Z** | 10:30 AM | **MISLABEL +1h.** | FJ calendar row |
| A14 Tue 29 Dec ~00:00Z | HYPE unlock 14.18M / ~$970M | (unchanged) | — | Not a timezone item; the sleeve already flagged time UNKNOWN. Carried, not re-verified this stage (out of scope for a BTC ticket). | — |
| Round C **15:01Z** | "Cuba severs diplomatic ties with US — FM Rodriguez" | **14:00:22Z** | 9:00 AM | **MISLABEL +1h — the FACT IS CORRECT AND NOW CORROBORATED BY 10 INDEPENDENT OUTLETS.** | Tree News + Bloomberg/AP/Anadolu/ToI/Investing/NEWS.am/UkrMedia/INA/Shafaq |
| Round C 15:08 / 15:11 / 15:13 / 15:14 / 14:29 / 14:10 / 14:09 / 14:08 | the Cuba/NBC headline run | 14:08 / 14:11 / 14:13 / 14:14 / 13:29 / 13:10 / 13:09 / 13:08 | — | **ALL MISLABELLED +1h.** The facts stand; every stamp is one hour late. | FJ live feed |
| Round C 14:48 / 14:06 | Changxin 1260H removal; SPR record low 255.7M bbl | 13:48 / 13:06 | — | **MISLABELLED +1h.** | FJ live feed |
| Round C ~09:42 (Tree) | Iran state TV, Hormuz conditional reopening | **08:42:57Z** | 3:42 AM | **MISLABEL +1h.** Proven by Tree's own "6h" relative label. | Tree News |
| Round C ~07:00Z | Mt. Gox moves 34,358 BTC / $1.66B | **late Sun 27 Dec ET**, i.e. ~28 Dec 00:00-05:00Z | — | **TIMING CORRECTED.** Arkham/Cryptopolitan date the transfers to *late Sunday December 27 Eastern*, not ~07:00Z Monday. The 34,358 BTC figure was NOT re-verified from a primary chain source this stage — see the Mt. Gox section. | Cryptopolitan via CryptoPanic |

Also mislabelled and worth naming: the event sleeve's Round A note "Dallas Fed (16:30Z) is
secondary" and "7yr auction Tue 19:00Z is secondary" carry the wrong times into the assessment.
The **trend** sleeve's carried calendar (its research_log 14:40Z entry: "Mon 13:30Z US Advance
Goods (past), 15:30Z Dallas Fed Mfg, 16:30Z/18:00Z auctions, 21:15-21:30Z Fed H.8/H.10/H.4.1")
is **UTC-correct on the first three and contradicts the event sleeve**. Two sleeves in the same
run carried the same calendar one hour apart. The trend sleeve was right.

---

## B. PRIMARY SOURCES, VERBATIM

### B1. Census Bureau — CB26-208 (browser read 2026-12-28T15:05:16.697Z)
URL https://www.census.gov/econ/indicators/current/index.html
(scripted `web.fetch` of census.gov returned **len=0** three times — bot-blocked; the real
browser rendered it.)

> FOR IMMEDIATE RELEASE: MONDAY, DECEMBER 28, 2026
> Advance Economic Indicators Report - November 2026
> DECEMBER 28, 2026
> CB26-208
>
> Advance International Trade in Goods
> The international trade deficit was **$162.7 billion in November**, up $13.0 billion from
> $149.7 billion in October. Exports of goods for November were $210.9 billion, $6.6 billion
> less than October exports. Imports of goods for November were $373.6 billion, $6.5 billion
> more than October imports.
>
> Advance Wholesale Inventories
> Wholesale inventories for November ... were estimated at an end-of-month level of $1,028.0
> billion, **up 0.2 percent** (±0.4 percent) from October 2026, and were up 8.5 percent
> (±1.1 percent) from November 2025. The September 2026 to October 2026 percentage change was
> revised from the preliminary estimate of up 1.0 percent to **up 1.1 percent**.
>
> Advance Retail Inventories
> Retail inventories for November ... were estimated at an end-of-month level of $891.6 billion,
> **down 0.1 percent** (±0.2 percent) from October 2026, and were up 4.6 percent from November
> 2025. The September to October percentage change was revised from up 0.8 percent to
> **up 0.7 percent**.

**DID IT PRINT? YES. NUMBER: goods trade deficit $162.7B for November (wider than October's
$149.7B, and wider than FJ's consensus −146.4B).** Direction: a wider goods deficit is a
drag on the Q4 GDP nowcast → mildly growth-negative / risk-off. The two inventory lines
(wholesale +0.2% vs +0.6% consensus, retail −0.1%) are soft.

**ABSENCE, stated plainly:** the Census release page prints the DATE ("MONDAY, DECEMBER 28,
2026") but **no clock time**. The 13:30Z / 8:30 AM ET release time is NOT from Census. It rests
on (a) FJ's displayed 14:30 under the proven −1h CET conversion, (b) the standard AEI schedule,
and (c) the prior cycle's independent verification. Census's own economic-indicators calendar
page (browser read 15:14:15.400Z) likewise shows "Released December 28th, 2026 / Next Release
January 27th, 2027" with **no time**.

### B2. TreasuryDirect announced auctions (API read 14:58:56Z, re-parsed 15:03:55.291Z)
URL https://www.treasurydirect.gov/TA_WS/securities/announced?format=json — 200 OK, 250 rows.
`competitiveAuctionCloseTime` is printed in **ET**.

| Security | Offering | CUSIP | Comp. close (ET) | = TRUE UTC | Issue |
|---|---|---|---|---|---|
| **2-Year Note** | $69B | 91282CSC6 | 2026-12-28 **11:30 AM** | **28 Dec 16:30Z** | 2026-12-31 |
| 26-Week Bill | $82B | 912797XP7 | 2026-12-28 11:30 AM | 28 Dec 16:30Z | 2026-12-31 |
| **5-Year Note** | $70B | 91282CSD4 | 2026-12-28 **01:00 PM** | **28 Dec 18:00Z** | 2026-12-31 |
| 13-Week Bill | $95B | 912797WM5 | 2026-12-28 01:00 PM | 28 Dec 18:00Z | 2026-12-31 |
| **7-Year Note** | $44B | 91282CSE2 | 2026-12-29 **01:00 PM** | **29 Dec 18:00Z** | 2026-12-31 |
| 6-Week Bill | $90B | 912797WB9 | 2026-12-29 11:30 AM | 29 Dec 16:30Z | 2026-12-31 |

All six: `announcementDate` 2026-12-23, `highYield` and `bidToCoverRatio` **blank = NOT YET RUN**
at 15:03:55Z. Non-competitive closes 11:00 AM / 12:00 PM ET respectively.
FJ's calendar rows line up with these exactly under −1h: FJ 17:30 CET = 16:30Z = 11:30 ET
(2-Year + the 6-month/26-week bill); FJ 19:00 CET = 18:00Z = 13:00 ET (5-Year + the 3-month/
13-week bill); FJ Tue 19:00 CET = 18:00Z = 13:00 ET (7-Year). **The event sleeve's FJ-derived
auction times were right as CET and wrong as UTC.**

Note the sleeve's row labels are also slightly off against the primary source: it wrote
"6-Month Bill" for what TreasuryDirect lists as a **26-Week Bill** on the 28th, and "3-Month
Bill" for what is a **13-Week Bill** on the 28th. The 6-Week Bill is the one on the 29th.

### B3. Dallas Fed — Texas Manufacturing Outlook Survey
URL that works: https://www.dallasfed.org/research/surveys/tmos (browser read 15:14:36.571Z).
Three other URLs **HTTP 404**: /survey/manufacturing, /institute/survey/manufacturing,
/survey/manufacturing/release.
The page confirms the survey exists, lists 2026 months including **December**, and links
"2026 release dates". **It prints NO clock time.** FJ links its calendar row directly to
`https://www.dallasfed.org/research/surveys/tmos.aspx`.
FJ's row: displayed 16:30 CET → **TRUE 15:30Z = 10:30 AM ET**, Actual "−" (not yet printed),
Forecast 5, Previous 6.80.
**The print itself is recorded in §B4 below — I waited for it.**

### B4. THE DALLAS FED PRINT — WATCHED LIVE, AND THE SKEW PROVEN BY A COUNTDOWN

**The cleanest single proof of the +1h skew in this whole run.** I sat on the FinancialJuice
calendar and watched its own countdown timer, anchored against a browser `eval new Date()`:

| browser eval UTC | FJ row as displayed | FJ countdown cell | Actual cell |
|---|---|---|---|
| 2026-12-28T15:24:08.397Z | `16:30  Dallas Fed Mfg. Bus. Index` | (blank) | `-` |
| 2026-12-28T15:26:00.389Z | `16:30  Dallas Fed Mfg. Bus. Index` | (blank) | `-` |
| **2026-12-28T15:29:13.004Z** | `16:30  Dallas Fed Mfg. Bus. Index` | **`00:48`** | `-` |
| 2026-12-28T15:30:28.311Z | `16:30  Dallas Fed Mfg. Bus. Index` | (gone) | `-` |
| 2026-12-28T15:30:52.573Z | `16:30  Dallas Fed Mfg. Bus. Index` | (gone) | `-` |

At 15:29:13.004Z UTC the row displayed as **"16:30"** was counting down **48 seconds** — i.e. it
releases at **15:30:01Z**. A row displayed as 16:30Z would have had 60:48 left. **The displayed time
is CET; the true release is 15:30Z.** No inference, no textbook schedule, no prior cycle: FJ's own
timer, read against the browser's own UTC clock.

FJ never populated the Actual cell (still `-` at 15:30:52Z), so the number came from the primary
source.

**PRIMARY SOURCE — Dallas Fed, browser read 2026-12-28T15:32:45.830Z**
URL https://www.dallasfed.org/research/surveys/tmos/2026/2612 (reached via the "Current report"
link on https://www.dallasfed.org/research/surveys/tmos)

> **Dec. 28, 2026**
> **Texas manufacturing activity accelerates despite weakening perceptions of general business activity**
> Special questions: Wages, prices and outlook concerns
>
> Texas manufacturing output growth accelerated sharply in December ... The **production index**,
> a key measure of state manufacturing conditions, **jumped 16 points to 20.2**, a reading
> suggestive of a solid pace of output expansion.
>
> ... The **capacity utilization index rose eight points to 16.1**, and the **shipments index
> increased to 16.2 from 11.7**. The **new orders index moved up to 5.1 from -1.0**, returning to
> positive territory.
>
> Perceptions of broader business conditions were mixed. The **general business activity index
> fell nine points to -1.9, slipping into negative territory**, while the **company outlook index
> was relatively unchanged at 2.7**. The **outlook uncertainty index held steady at 18.0**.
>
> Labor market measures pointed to continued growth ... at a slower pace. The **employment index
> fell four points to 8.0**, while the **hours worked index moved down to 10.9 from 15.2**.
>
> Input price pressures increased, while selling price and wage pressures eased slightly. The
> **raw materials prices index rose to 45.8 from 41.7, well above its series average of 28.2**,
> while the **finished goods prices index fell four points to 25.7**. The **wages and benefits
> index edged down to 22.8 from 24.3**.
>
> Expectations are for continued growth ... The **future production index jumped 10 points to
> 48.6**, while the **future general business activity index fell to 23.9 from 30.3** but remained
> in solidly positive territory.
>
> **Next release: Monday, Jan. 25, 2027**
> Data were collected **December 14-22**, and **62 of the 114** Texas manufacturers surveyed
> submitted responses.

**THE NUMBER THE CALENDAR ROW MEANS.** FJ's row "Dallas Fed Mfg. Bus. Index" (fcst **5**, prev
**6.80**) is the **general business activity index**: **actual −1.9**. That is a **miss of −6.9
against consensus and −8.7 against the prior**, and it **slipped into negative territory**.

**Read for a risk asset: MIXED, netting to no veto in either direction.** The headline missed and
went negative (growth-negative); the internals accelerated hard — production +16 to 20.2, new
orders back positive at 5.1, shipments 16.2, capacity utilisation 16.1, future production +10 to
48.6 (all growth-positive); raw-materials prices 45.8 vs a 28.2 series average is an
**inflationary** input component that cuts against a dovish repricing, and it lands in a tape where
Polymarket prices an **88.5% chance of a January Fed HIKE** while Trump publicly calls the Fed the
"most dangerous enemy" and demands cuts. Secondary event, as the event sleeve judged — but at
**15:30Z**, not 16:30Z, and it **missed**, which the sleeve could not have known.

**Also corrected against the primary source:** the Dallas Fed's own name for this survey is the
**Texas Manufacturing Outlook Survey**; "Dallas Fed Mfg. Bus. Index" is FJ's label for its general
business activity index. Next release **Monday 25 Jan 2027** — far outside any ticket's life.
