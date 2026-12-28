# Stage 2 research book — run 2026-12-28T1411Z

Written by the research desk, 2026-12-28T15:40Z. Primary subject: the BTCUSDT **SHORT** candidate in
`trades/IDEA_2026-12-28T1411Z_BTCUSDT` (illustrative bracket LIMIT 48800 / SL 49350 / TP 47659.2,
then 46894.4). Secondary: a fresh read on the live ZEC short's macro context.

This desk verifies. It does not decide the ticket, does not place, does not amend a level, and made
**zero venue writes**. Raw payloads and the per-call UTC ledger are in
[`stage2_data/`](stage2_data/): `fetch_log.txt`, `raw_venue_and_positioning.json`,
`raw_oi_vwap_liquidations.json`, `raw_calendar_and_clock_skew.md`, `raw_wires.md`,
`raw_crowd_odds.json`, `raw_venue_band_arithmetic.json`. Everything is fresh (TTL=0 /
`maxAgeHours=0`); nothing was reused from the 1103Z or 0913Z cycles.

---

## 0. Clock anchors (taken first, because this run's first job is a clock-skew resolution)

| Anchor | Value |
|---|---|
| Fetching runtime `Date()` | 2026-12-28T14:54:10.037Z |
| `GET fapi.asterdex.com/fapi/v3/time` | `{"serverTime":1798469650180}` = 2026-12-28T14:54:10.180Z |
| Browser `eval new Date()` at 14:58:56.625Z | `tz "Europe/Paris"`, `offsetMin -60`, `local "Mon Dec 28 2026 15:58:56 GMT+0100 (CET)"` |
| Last market read of the stage | 2026-12-28T15:33:19.231Z |

---

## 1. THE CLOCK SKEW, RESOLVED

**The user's Chrome runs in Europe/Paris = CET = UTC+1** (no DST in December). FinancialJuice, Tree
News and CoinGlass all render in that browser-local clock. The event sleeve copied those wall-clock
values and stamped them `Z`. **True UTC = displayed − 1h.**

Five independent proofs, four of them captured live this stage:

1. **Browser timezone.** `Intl.DateTimeFormat().resolvedOptions().timeZone` = `Europe/Paris`,
   `getTimezoneOffset()` = −60 (JS inverts the sign: local = UTC + 60 min), local string carries
   `GMT+0100 (Central European Standard Time)`, and the same instant's `.toISOString()` is 14:58:56.625Z.
2. **The sleeve contradicts itself.** Its row `A4 Mon 28 Dec 15:30Z | Trump Speaks on Cuba (press
   conference Mar-A-Lago 09:30 ET)`. 09:30 EST = **14:30Z** = **15:30 CET**. The displayed 15:30 is
   CET; the sleeve's own ET annotation refutes its own `Z` label.
3. **Tree News proves it from inside one page.** It prints an absolute local stamp *and* a relative
   `Nh` label computed against true UTC-now. At `utc 15:01:00.942Z` the item stamped `15:00:22`
   carried the label `1h`. 15:00:22 **CET** = 14:00:22Z, which is 1h00m48s old → "1h". Read as UTC it
   would be 40 seconds old and would print "0m". The same test passes on `09:42:57`+`6h` (→08:42:57Z)
   and `08:08:59`+`7h` (→07:08:59Z).
4. **CoinGlass, same instant.** The page printed `Updated 16:10` while `eval new Date().toISOString()`
   on that page returned `2026-12-28T15:10:30.578Z`. A clean +1h.
5. **TreasuryDirect settles it against a primary source, and a live countdown finishes the job.**
   TreasuryDirect prints auction close times in ET; converting FJ's CET rows by −1h and then ET→UTC
   reproduces TreasuryDirect **exactly on all six auctions in the window** (table in §3). And I sat on
   the FJ calendar and watched its own timer: at browser-UTC **15:29:13.004Z** the row displayed as
   **`16:30 Dallas Fed Mfg. Bus. Index`** was counting down **`00:48`** → it releases at **15:30:01Z**.
   A row displayed as 16:30Z would have shown 60:48. No inference, no textbook, no prior cycle.

**Which sleeve was right.** The *trend* sleeve's carried calendar (its `research_log.txt` 14:40Z
entry: "Mon 13:30Z US Advance Goods (past), 15:30Z Dallas Fed Mfg, 16:30Z/18:00Z auctions") is
**UTC-correct**. The *event* sleeve's Round A table is **+1h on 13 of its 14 rows**. Two sleeves in
one run carried the same calendar one hour apart.

### 1a. The event sleeve's mislabels, re-derived

| Sleeve label | TRUE UTC | ET | Verdict |
|---|---|---|---|
| A1–A3 Mon 28 Dec **14:30Z** advance goods + both inventory lines | **13:30Z** | 8:30 AM | **MISLABEL +1h.** Numbers CORRECT (Census-confirmed, §3) |
| A4 Mon **15:30Z** Trump Speaks on Cuba | **14:30Z** | 9:30 AM | **MISLABEL +1h, self-contradicting** |
| A5 Mon **16:30Z** Dallas Fed ("PENDING ~2h from now") | **15:30Z** | 10:30 AM | **MISLABEL +1h.** It was ~35 min away at 14:55Z, not ~2h |
| A6 Mon **17:30Z** 2-Year Note / bill results | **16:30Z** | 11:30 AM | **MISLABEL +1h — TreasuryDirect-exact** |
| A7 Mon **19:00Z** 5-Year Note / bill results | **18:00Z** | 1:00 PM | **MISLABEL +1h — TreasuryDirect-exact** |
| A8 Tue **14:55Z** Redbook | **13:55Z** | 8:55 AM | **MISLABEL +1h** |
| A9 Tue **15:00Z** Case-Shiller / FHFA HPI | **14:00Z** | 9:00 AM | **MISLABEL +1h** |
| A10 Tue **19:00Z** 7-Year Note | **18:00Z** | 1:00 PM | **MISLABEL +1h — TreasuryDirect-exact** |
| **A11 Wed 19:00Z FOMC Minutes** | **19:00Z** | 2:00 PM | **CORRECT — the one row it converted.** FJ displays 20:00 CET |
| A12 Wed **15:45Z** Chicago PMI | **14:45Z** | 9:45 AM | **MISLABEL +1h** |
| A13 Wed **16:30Z** EIA crude | **15:30Z** | 10:30 AM | **MISLABEL +1h** |
| Round C **15:01Z** Cuba severs ties | **14:00:22Z** | 9:00 AM | **MISLABEL +1h — the FACT is correct and now corroborated by 10 outlets** |
| Round C 15:08/15:11/15:13/15:14/14:29/14:10/14:09/14:08 | −1h each | — | **ALL MISLABELLED +1h.** Facts stand; every stamp is an hour late |
| Round C **14:48Z** Changxin 1260H, **14:06Z** SPR | 13:48Z / 13:06Z | — | **MISLABELLED +1h** |
| Round C **~09:42** Iran/Hormuz state TV | **08:42:57Z** | 3:42 AM | **MISLABEL +1h**, proven by Tree's own "6h" label |
| Round C **~07:00Z** Mt. Gox move | **late Sun 27 Dec ET** | — | **TIMING CORRECTED** (Arkham/Cryptopolitan), §4c |
| Round A labels "6-Month Bill" / "3-Month Bill" on the 28th | — | — | **WRONG SECURITY NAMES**: TreasuryDirect lists a **26-Week** Bill and a **13-Week** Bill on the 28th; the 6-Week Bill is on the 29th |

---

## 2. CLASS 3 — UNSCHEDULED CATALYSTS AND WIRES. **The tape is risk-off. The squeeze trigger is not live.**

### 2a. Cuba — ESCALATING on the facts, de-escalating at the podium; the podium is the later evidence

**The severance is real.** Tree News (browser read 15:01:00.942Z), displayed `15:00:22` + relative
`1h` → **TRUE 14:00:22Z**, tags HEADLINES+/SAPLING:
> `CUBA SEVERS DIPLOMATIC TIES WITH US: RODRIGUEZ`

Corroborated by ten independent outlets (`search` scope=news freshness=day, ~15:19Z): **Bloomberg**
("Cuba Severs Diplomatic Ties With US After Airstrike on Havana"), **AP** live blog
`apnews.com/live/trump-says-us-has-launched-strikes-on-cuba-12-28-2026` — "President Donald Trump said
in a post on social media early Monday that the military facility and naval shipyard in the Port of
Havana had been destroyed" — **Anadolu**, **Times of India** ("orders officials to leave Havana"),
**Investing.com**, **NEWS.am**, **UkrMedia**, **Iraqi News Agency**, **Shafaq**, **Daily Mail**.

CryptoPanic (anchored 15:02:04.473Z), `@solidintel_x`:
- **~14:15Z** — "CUBA CUTS DIPLOMATIC TIES WITH THE US AFTER AIR STRIKES, **WILL SET DEADLINE FOR US
  DIPLOMATS TO LEAVE**"
- **~14:15Z** — "Foreign Minister Bruno Rodriguez announced the break on live TV in Havana. He warned
  that **Cuba will respond with military force to any aggression** and urged other countries to rein
  in the Trump administration."
- **~14:42Z** — "**US EMBASSY TELLS AMERICANS IN CUBA TO SHELTER AND STAY OUT OF SIGHT** AFTER US
  STRIKES ON HAVANA"; the alert cites "heightened tensions" and a situation that "can change quickly".

Trump's Mar-A-Lago press conference (FJ calendar row displayed `15:30` = **14:30Z** = 9:30 AM ET),
FJ live feed, all converted to true UTC:

| TRUE UTC | Headline (verbatim, FinancialJuice) |
|---|---|
| 14:29Z | Trump: **There could be more US strikes against Cuba** – NBC News |
| 14:50Z | Trump on Cuba: We sought to eliminate attack drones and the missile program. **Strikes were a complete success** |
| 14:51Z | Trump: The Cuban regime provided a foothold for our adversaries / Cuba allowed its territory to be used as a spy base |
| 14:53Z | Trump: The evolving nature of warfare created a deadly threat to the US |
| 14:54Z | Trump: Cuba has been covertly developing a weapons program… missiles, aerial drones, underwater drones, highly sophisticated torpedoes / Will find out where Cuba got its torpedoes from |
| **14:57Z** | Trump on Cuba: **Don't think more action would be necessary** · **We're ready to go if force is necessary** · To Cuba: **Would be foolish to retaliate** |
| 14:58Z | Trump: Rubio outlined our vision for a new, free future for Cuba |
| **14:59Z** | Trump: **Patience with Cuba is not unlimited** |

Earlier: 14:34Z Mexico's Sheinbaum offers to mediate; 14:14Z asked about more attacks, "We'll see";
14:11Z "nobody was shot"; 14:08Z Cuba's FM Rodriguez: "Cuba doesn't develop offensive weapon";
**07:08:59Z** (Tree, displayed 08:08:59) "OUR STRIKE ON CUBA WAS COMPLETELY SUCCESSFUL, AND ALL
OFFENSIVE WEAPONS… HAVE BEEN ELIMINATED AND DESTROYED".

FJ's own market-risk summary, same read:
> "Flaring geopolitical hostility jolted markets, with a **US airstrike on Cuba** and **rising trade
> tensions between the world's two largest economies** driving down stocks, emerging assets, and
> cryptocurrencies **while pushing the dollar higher**."

**Net:** the *state* is severed ties, diplomats being expelled, an explicit Cuban threat of military
response and a US embassy shelter-in-place order — that is escalation and it is risk-off. The
*marginal arrow* over the last hour points the other way ("complete success", "don't think more action
would be necessary", "foolish to retaliate") — that is the squeeze side. **Two-way, headline-driven,
with no dateable catalyst and no expiry that can be written.**

> **ABSENCE, logged.** A fresh 14:59Z FJ read plus `find "severs"` and `find "diplomatic"` over the
> rendered DOM returned **NO MATCHES**. FJ's visible feed window at that instant was 14:08Z–14:59Z;
> the wire broke at 14:00:22Z, just below it. The event sleeve sourced this "FJ, Tree". I corroborated
> it on Tree News and ten wire outlets, **but not on FinancialJuice.** The fact stands; that half of
> the sleeve's attribution does not.

### 2b. Iran / Hormuz — **HARDENED, not de-escalating. This reverses stage 1's carried read.**

Tree News displayed `09:42:57` + `6h` → **TRUE 08:42:57Z** (tags HEADLINES/SPROUT, ticker USO):
> `IRAN'S STATE TV CITING SECURITY OFFICIAL: NEGOTIATIONS WILL BEGIN AND THE STRAIT OF HORMUZ WILL BE REOPENED IF IRAN'S SEVEN CONDITION ARE MET`

That is a **conditional**, and the fresh mainstream wires frame the same conditions as a refusal:

| ≈TRUE UTC | Source | Headline |
|---|---|---|
| ~09:15Z | WANA News Agency | "US Seeks Direct Talks with Iran After Three Negotiation Rounds End in War!" |
| ~12:15Z | **Reuters** | "Iran says **no talks** with US **unless** sanctions lifted, naval blockade ended" |
| ~12:15Z | The Diplomatic Insight | "Iran **Rules Out** Talks with US Unless Sanctions Lifted and Naval Blockade Ends" |
| **~14:51Z** | Modern Diplomacy | "Iran **Sets Conditions** for US Talks, **Demands End to Sanctions and Naval Blockade**" |
| **~14:55Z** | qz.com | "Hormuz shapes oil prices as the U.S. seeks talks with Iran" |
| — | US News (dated 2026-12-28) | "negotiations would begin and the Strait of Hormuz would reopen **if Iran's seven conditions were met**" |
| — | Xinhua (yearend) | mediation continues "alongside **sporadic clashes between Iran and the United States in and around the Strait of Hormuz**" |

**Crowd cross-check (class 4):** Polymarket `strait-of-hormuz-traffic-returns-to-normal-by-december-31`
= **YES 0.25%** (last 0.003, volume $19,938,284).

> **VERDICT: the Iran de-escalation trigger that stage 1 named as its main squeeze risk IS NOT LIVE.**
> The newest wires (14:51Z, 14:55Z) are stalled-conditional, not breaking, and the crowd assigns 0.25%
> to Hormuz normalising inside the ticket's life.

### 2c. Mt. Gox — $1.66B moved, **no sign of a sale or an exchange deposit**

CryptoPanic article body read in the browser, `cryptopanic.com/news/33927189/…`, relative stamp
"**3h ago** by cryptopolitan.com" → published **≈12:04Z**:
> "A series of transactions sent about **$1.66 billion worth of Bitcoin (BTC) to unnamed wallets late
> Sunday (December 27) Eastern Time**, according to blockchain analytics firm **Arkham**. While these
> wallets may still belong to Mt Gox, **that does not prove the exchange sold or distributed any
> Bitcoin to creditors**."

Plus, found via `find "Gox"`: "**MT. GOX MOVES $1.66B REMAINING BTC TO FRESH LEGACY ADDRESSES** •
First move after 6 months of inactivity • **Creditor payments due by Nov. 2027**" (`@btc_archive`),
and a French duplicate.

"Fresh **legacy** addresses" is the opposite of an exchange deposit. **No sale, no creditor
distribution, no exchange deposit** appears on CryptoPanic, Tree News or a fresh day-scope news search
as of 15:20Z. The repayment deadline is **November 2027** — eleven months outside the life.

> **TIMING CORRECTED:** the sleeve put the move at "~07:00Z"; Arkham/Cryptopolitan date the transfers
> to **late Sunday 27 Dec Eastern** (≈ 28 Dec 00:00–05:00Z).
> **ABSENCES, named:** the sleeve's **34,358 BTC** figure was **not re-verified** from any chain or
> Arkham primary source — only the **$1.66B** figure, corroborated across three CryptoPanic items.
> `intel.arkm.com` was not opened and no block explorer was read. The **Unchained** article the sleeve
> cited was **not located**. The BTC count and that citation are logged as unverified and are **not**
> repeated here as fact.

### 2d. The rest of the unscheduled tape (CryptoPanic, anchored 15:02:04.473Z)

**Risk-off:** ≈14:17Z **Trump calls the Federal Reserve "most dangerous enemy"** as he renews his
rate-cut demand (en + fr duplicates) — directly against the crowd's 88.5% January HIKE, a live
Fed-independence headline. ≈14:01Z **China plans to adjust tariff rates and tariff items on some
commodities from January 1, 2027** (`@cointelegraph`) — matches FJ's "rising trade tensions between
the world's two largest economies". ≈13:06Z US SPR at a record low 255.7M bbl. ≈13:48Z US removes
Changxin Memory from the 1260H list (minor risk-on).

**Bearish BTC structurally (class 5):** ≈14:01Z **Strategy (MSTR) bought ZERO BTC last week**, ended
an eight-week buying streak, reserves unchanged at **855,000 BTC**, sold $300M of MSTR shares and
bought back $243M of preferred — **$1.17B spent on buybacks in four weeks**, paper loss >$23B.
**The largest recurring corporate BTC bid has stopped.**

**Risk-on counterweights, named against my own read:** ≈14:01Z **BTC spot ETF 1D netflow +2,912 BTC
(+$141.34M)**, 7D +1,039 BTC (+$50.45M) (`@lookonchain`) — institutional buying on a risk-off day.
≈13:02Z **US cash in circulation: biggest six-week jump since 2021, record $2.52T**. ≈14:01Z
Metaplanet wallets receive 10,627 BTC before a shareholder vote; Strive bought 94 BTC ($4.6M, holds
44,444). ≈14:01Z Lookonchain weekly (Dec 21–27): stablecoin supply only **+$24.51M**, DEX spot and
perp volume both **fell** = no fresh dry powder.

**Class 1/3 crossover:** ≈14:01Z `@lookonchain` — "**AguilaTrades** is back after a series of
liquidations! He deposited 172,980 USDC into Hyperliquid and opened a **40x LONG on 100 BTC ($4.85M)**.
Entry price **$48,249.6** Liq. price **$47,110.39**." A named liquidation magnet at **47,110.39** —
below TP1 47,659.2 and below CoinGlass's lowest mapped long-liq level (47,250).

**Unlocks:** ≈14:01Z `@coinmarketcal`'s week list — SODA migration completion 31 Dec, COTI/SHEN
wind-down 31 Dec, NMR merger signal 1 Jan, LDO 5.1% unlock 1 Jan. **No BTC-relevant unlock in-window.**

> **NET UNSCHEDULED TAPE: RISK-OFF.** Cuba severed ties and threatens military response; the US embassy
> ordered shelter-in-place; China tariff adjustments from Jan 1; Trump attacking the Fed while the
> crowd prices an 88.5% January hike; the largest corporate BTC bid has stopped; stablecoin supply is
> flat. Against it: +$141.34M of ETF inflows and record cash in circulation.

### 2e. A ZEC-specific wire exists — the event sleeve logged it as ABSENT. It is not absent.

- **crypto.news ≈12:15Z** — "Zcash miner poll sees all 45 early votes back Sapling withdrawal pause":
  "all 45 early ballots favor a **Jan. 12 pause on Sapling withdrawals**, but only **4.3% of the first
  1,053 blocks** carried a vote."
  `https://crypto.news/zcash-miner-poll-sees-all-45-early-votes-back-sapling-withdrawal-pause`
  (my first attempt at the `cryptonews.com` spelling returned **HTTP 404**; the working host is `crypto.news`)
- **coinpaprika ≈07:15Z** — "Zcash miners began signaling their views **on December 28** on a proposal
  to pause withdrawals from Sapling… **The poll leaves current withdrawal rules in place.**"
- **Pluang ≈09:15Z** — duplicate.

**Read:** the poll **opened today**; participation is 4.3%; nothing changes now; both milestones
(poll close Jan 5, activation Jan 12) sit **outside** the live ZEC ticket's `expire_at`
2026-12-29T22:00:00Z. **Not a veto — a correction of a logged absence.**

**Still absent after a fresh look:** no ZEC listing/delisting notice, no Aster notice affecting
BTCUSDT or ZECUSDT, no major-venue hack, no major-chain protocol incident, no BTC-specific regulatory
wire. BitMart/GBM court-takeover items are running, but the $319.5M shortfall "dates to the 2021 hack".

---

## 3. CLASS 2 — SCHEDULED CATALYSTS

### 3a. Advance goods — **it printed, at 13:30Z, and the number is confirmed at source**

**Census Bureau CB26-208**, browser read 2026-12-28T15:05:16.697Z of
`https://www.census.gov/econ/indicators/current/index.html` (scripted `web.fetch` of census.gov
returned **len=0** three times — bot-blocked; the real browser worked):

> **FOR IMMEDIATE RELEASE: MONDAY, DECEMBER 28, 2026** — Advance Economic Indicators Report – November 2026 — **CB26-208**
> **Advance International Trade in Goods:** "The international trade deficit was **$162.7 billion in
> November**, up $13.0 billion from $149.7 billion in October. Exports of goods for November were
> $210.9 billion, $6.6 billion less than October exports. Imports of goods for November were $373.6
> billion, $6.5 billion more than October imports."
> **Advance Wholesale Inventories:** $1,028.0B, **up 0.2 percent** (±0.4) from October, up 8.5 percent
> YoY; Sept→Oct revised from +1.0% to **+1.1%**.
> **Advance Retail Inventories:** $891.6B, **down 0.1 percent** (±0.2) from October, up 4.6 percent
> YoY; Sept→Oct revised from +0.8% to **+0.7%**.

FJ's rows (displayed 14:30 CET → **13:30Z**): Advance Goods **−162.7B** actual / −146.4B forecast /
−149.68B previous; Wholesale Inventories MoM Advance **0.2%** / 0.6% / 1.0%; Retail Inventories
Ex-Auto Adv. **−0.3%** / – / 0.6%. **The sleeve's numbers were right; only its stamp was wrong.**

**Direction:** a wider goods deficit is a drag on the Q4 GDP nowcast → mildly growth-negative /
risk-off; both inventory lines soft.

> **ABSENCE, stated plainly:** Census prints the **date** but **no clock time**, on either the release
> page or `census.gov/economic-indicators/calendar.html` (read 15:14:15.400Z, which confirms
> "Released December 28th, 2026 / Next Release January 27th, 2027 / Current November 2026 $891.6B /
> Difference October 2026 −0.1%"). The **8:30 AM ET / 13:30Z** time is **not** from Census — it rests
> on FJ's displayed 14:30 under the proven −1h conversion, the standard AEI schedule, and last cycle's
> verification.

### 3b. Dallas Fed — **printed at 15:30Z, and it MISSED**

Primary source, browser read **15:32:45.830Z**,
`https://www.dallasfed.org/research/surveys/tmos/2026/2612`:

> **Dec. 28, 2026 — Texas manufacturing activity accelerates despite weakening perceptions of general business activity**
> "The **production index** … **jumped 16 points to 20.2**" · capacity utilization **+8 to 16.1** ·
> shipments **16.2 from 11.7** · new orders **5.1 from −1.0** (back positive) · "**The general business
> activity index fell nine points to −1.9, slipping into negative territory**" · company outlook 2.7 ·
> outlook uncertainty 18.0 · employment **−4 to 8.0** · hours worked **10.9 from 15.2** · **raw
> materials prices 45.8 from 41.7, "well above its series average of 28.2"** · finished goods prices
> **−4 to 25.7** · wages 22.8 from 24.3 · future production **+10 to 48.6** · future general business
> activity 23.9 from 30.3 · **Next release: Monday, Jan. 25, 2027** · data collected **December 14–22**,
> **62 of 114** respondents.

The FJ row "Dallas Fed Mfg. Bus. Index" (fcst **5**, prev **6.80**) is the **general business activity
index**: **actual −1.9**. A miss of **−6.9 vs consensus and −8.7 vs prior**, into negative territory.

**Read: MIXED, netting to no veto either way.** Headline soft, internals strong, input prices hot
(45.8 vs a 28.2 average) — which cuts against a dovish repricing in a tape where the crowd prices an
88.5% January **hike** while Trump demands cuts. *(Also corrected: the survey's real name is the
**Texas Manufacturing Outlook Survey**; three other dallasfed.org URLs 404'd.)*

### 3c. The auctions — TreasuryDirect, all six pending, times confirmed in ET

`https://www.treasurydirect.gov/TA_WS/securities/announced?format=json` (200 OK, 250 rows),
`competitiveAuctionCloseDate` / `competitiveAuctionCloseTime` (ET), `announcementDate` 2026-12-23,
`issueDate` 2026-12-31 for all six, `highYield` and `bidToCoverRatio` **blank = NOT YET RUN** at
15:03:55Z:

| Security | Offering | CUSIP | Close (ET) | **= TRUE UTC** | In-life? |
|---|---|---|---|---|---|
| **2-Year Note** | $69B | 91282CSC6 | 28 Dec 11:30 AM | **28 Dec 16:30Z** | yes |
| 26-Week Bill | $82B | 912797XP7 | 28 Dec 11:30 AM | **28 Dec 16:30Z** | yes |
| **5-Year Note** | $70B | 91282CSD4 | 28 Dec 1:00 PM | **28 Dec 18:00Z** | yes |
| 13-Week Bill | $95B | 912797WM5 | 28 Dec 1:00 PM | **28 Dec 18:00Z** | yes |
| **7-Year Note** | $44B | 91282CSE2 | 29 Dec 1:00 PM | **29 Dec 18:00Z** | **yes — the one auction stage 1 flagged** |
| 6-Week Bill | $90B | 912797WB9 | 29 Dec 11:30 AM | **29 Dec 16:30Z** | yes |

FJ's rows line up exactly under −1h: `17:30` CET = 16:30Z = 11:30 ET (2-Year + 26-Week); `19:00` CET
= 18:00Z = 13:00 ET (5-Year + 13-Week); Tue `19:00` CET = 18:00Z = 13:00 ET (7-Year).

### 3d. The full in-life calendar (life = 28 Dec ~15:00Z → 30 Dec ~03:00Z)

| TRUE UTC | Event | Class | Weight |
|---|---|---|---|
| 28 Dec 16:00Z | Trump at Bill Signing Ceremony (FJ 17:00) | 3 | low |
| **28 Dec 16:30Z** | 2-Year Note $69B + 26-Week Bill $82B close | 2 | secondary, in-life |
| **28 Dec 18:00Z** | 5-Year Note $70B + 13-Week Bill $95B close | 2 | secondary, in-life |
| 29 Dec 13:55Z | US Redbook YoY, prev 11.6% | 2 | low |
| 29 Dec 14:00Z | Case-Shiller 20 YoY fcst 2.4% prev 2.6%; FHFA HPI YoY prev 2.5%, MoM fcst 0.1% | 2 | low |
| 29 Dec 16:30Z | 6-Week Bill $90B close | 2 | low |
| **29 Dec 18:00Z** | **7-Year Note $44B close** | 2 | secondary, in-life |
| 29 Dec ~00:00Z | HYPE unlock 14.18M / ~$970M, **time UNKNOWN** (carried, not re-verified) | 2/5 | out of scope for BTC |
| **30 Dec 04:59Z** | Polymarket **"Israel military action against Lebanon on December 29?"** resolves (`vol24 $692,077`) — **a dated risk-off catalyst ~1h59m before expiry that NEITHER SLEEVE LISTED.** Odds NOT captured → absence | 4/3 | unknown |
| *outside* | 30 Dec 14:45Z Chicago PMI fcst 56 prev 57.4; 15:30Z EIA crude; 18:00Z Baker Hughes; **19:00Z FOMC MINUTES** (confirmed outside by both the −1h conversion and the sleeve's one correct row); 23:00Z S. Korean CPI | 2 | — |

> **NO HARD VETO IN THE CALENDAR.** The three auction closes are the only scheduled prints with any
> duration reach; all secondary, all in-life. FOMC minutes confirmed outside.

**Holiday-week liquidity, independently re-verified this stage (not carried):** Aster BTCUSDT 24h
quote volume **$569,889,995** (ticker closeTime 15:33:10.700Z); depth within 1% **bid $30.62M / ask
$27.38M**, within 0.25% **$11.69M / $5.74M**, spread **0.1 = 0.0002%** (15:13:39Z). ZECUSDT by
contrast: **$12,093,144** 24h quote volume, depth within 1% **$3.16M / $2.74M**, spread **0.07 =
0.0089%**. BTC is **9.7× ZEC on depth and 45× tighter on spread** — still the only place this book can
leave at its own price.

---

## 4. CLASS 1 — POSITIONING AND PRICE GEOMETRY

### 4a. Cross-venue funding — **Aster is NOT out of line. Strategy 5 is not established.**

Six venues pulled directly at 14:54:58.903Z, then the 36-venue Sharpe map at 15:10Z
(`sharpe.ai/funding-rates`). All per-8h; positive = longs pay, so **a short RECEIVES**:

| Venue | Rate %/8h | Direct API raw |
|---|---|---|
| Bitget | **−0.0029** | `-0.000029` |
| OKX | +0.0020 | `0.0000201504204636` (prev settled `0.0000355983202000`) |
| Bybit | +0.0024 | `0.00002383` |
| **Aster** | **+0.0031** | `0.00003047` @14:54:59Z → `0.00003443` @15:16:40Z → `0.00003436` @15:20:09Z |
| Gate | +0.0037 | `0.0000368` (indicative identical) |
| Binance | +0.0049 | `0.00004866` |
| **Sharpe 36-venue average** | **+0.0069** | BTC OI across venues $21.27B, next settle "51m" = 16:00Z |
| Hyperliquid / Kraken / WhiteBIT / edgeX / Pacifica / ApeX / GRVT / Arcus / Ondo / Antarctic | +0.0100 each | the baseline pin |
| KuCoin | **+0.0548** | the only real outlier, and a small venue |
| Negatives elsewhere | HTX −0.0037, Backpack −0.0101, Crypto.com −0.0155 | |

Next settle **16:00Z on all six** (confirmed on each). **Aster at +0.0031% sits BELOW the +0.0069%
average and below the +0.0100% baseline cluster.** A BTC short is therefore paid
+0.0031%/8h ≈ **+0.0093%/day** — not zero, but trivial against a 0.04% taker fee, and **in line with
every major venue, so there is no dislocation to harvest.**

> **Refining stage 1's wording:** stage 1 said "no carry for a short". Precisely: there *is* carry, it
> is ~0.009%/day, and it is unremarkable. Contrast **ZEC +0.0100%/8h on Aster and on all 30 venues
> Sharpe lists** = **3.2× BTC's rate**, ~0.030%/day. The live ZEC short does have a real,
> venue-consistent tailwind; a BTC short does not.

### 4b. Coin-OI history, off-venue (Aster serves none) — **the answer is "both", and it matters**

**Aggregate (Sharpe `futures/open-interest`, "Data last updated 2026-12-28 15:00 UTC")** — BTC perp OI
tracked total by UTC session, $B:

`12-19 20.30 · 12-20 19.52 · 12-21 19.99 · 12-22 20.62 · 12-23 20.68 · 12-24 21.51 · 12-25 **22.35**
(peak) · 12-26 22.06 · 12-27 22.08 · 12-28 **21.27**`

**Today −3.67% (−$0.81B); −4.83% from the 25 Dec peak.** By venue 27→28 Dec: Binance 8.26→8.20B
(−0.7%), Hyperliquid 2.53→2.47B (−2.4%), OKX 2.18→2.18B (flat), **Gate 1.97→2.04B (+3.6%)**, Bybit
1.96→1.89B (−3.6%), WhiteBIT 1.13→1.21B (+7.1%), Aster 275.90→275.88M (flat), Kraken 115.5→136.9M
(+18.5%). Sharpe's Aster BTC figure ($275.88M) matches my direct Aster read (5,553.167 BTC = $269.8M
at 15:10:37Z; 5,540.764 BTC at 14:50:35Z, +0.22%).

**Coin-denominated intraday, three venues pulled directly:**

- **Binance** (`openInterestHist`, 96×15m, 27 Dec 15:00Z → 28 Dec 14:45Z): `119,363.3` BTC →
  **trough `117,035.9` at 06:00Z** → `118,954.0` at 14:45Z. **−0.34% on the day, but +1,918.1 BTC
  (+1.64%) off the trough.** The 5m series dates the rebuild to **06:00Z→10:30Z (+1,656.6 BTC,
  +1.42%)**; since 10:30Z it is **flat (+176.2 BTC, +0.15% over 4h25m)**. Critically, across the
  13:00Z bar that tagged 48,920, OI moved only **+139.6 BTC (+0.118%)** — **the 48,920 test was NOT
  funded by an OI surge.**
- **Bybit** (96 rows; note Bybit returns newest-first, re-sorted locally): `71,885.8` at 27 Dec 15:00Z
  → `67,492.8` at 28 Dec 14:55Z = **−6.11% on the day**. One **discrete** step-down 08:45Z→09:00Z of
  **−2,536.3 BTC (−3.66%)** with price **flat** across it (48,196.7 → 48,312.6) — a large position
  close or settlement artefact, **not** a price-driven unwind. Off the 10:15Z trough 66,969.9: +0.78%.
- **OKX** (rubik hourly, USD): peak **$2,487M at 27 Dec 19:00Z** → **$2,390M at 28 Dec 14:00Z =
  −3.90%**; +0.67% off the 28 Dec 01:00Z trough $2,374M.

> **VERDICT on the question as asked** — "is BTC OI building into the bounce (new longs = squeeze
> fuel) or falling (covering done)?" **ON THE DAY IT IS FALLING** (−3.67% aggregate, −6.11% Bybit,
> −3.90% OKX; Binance's +1.64% off-trough only partly retraces its own −1.95% drawdown): **the
> deleveraging has happened, the covering is largely done.** **INTRADAY SINCE THE 06:00–10:15Z TROUGHS
> IT IS MODESTLY REBUILDING** on Binance (+1.64%) and Gate (+3.6%), flat-to-down elsewhere, **and the
> rebuild is long-skewed** (§4c). So: no fresh cascade waiting to fire, and no large new-long pile
> either. **The market desk's named kill condition ("right if Sharpe shows OI building into the
> bounce") is HALF-MET** — OI is building off the trough, but not on the day, and it did **not** build
> through the 48,920 test.
>
> **And a correction the sleeve owes itself:** *new longs are not squeeze fuel.* A squeeze needs
> crowded **shorts** to cover. Binance short accounts are **36.89%** and top-trader short positions
> **35.05%** — **shorts are light.** New longs into a bounce are fuel for a further **long-liquidation
> leg down** if the shelf holds, and fuel for a melt-up only if a risk-on wire lands.
> `decision_tree.dot` phrased it backwards; the risk is real but the mechanism is not short-covering.

### 4c. Positioning ratios — the crowd is long and added into the bounce

Binance `futures/data` (15m and 5m), 14:56:01Z:

| Series | 03:00Z | 06:00Z | 10:00Z | 13:00Z | 13:30Z | 14:00Z | 14:45Z |
|---|---|---|---|---|---|---|---|
| globalLongShortAccountRatio | 1.4752 | 1.6076 | 1.6896 | 1.6660 | **1.7956** | 1.7533 | 1.7108 |
| topLongShortPositionRatio | 1.8205 | 1.8371 | 1.7695 | 1.7828 | — | **1.8579** | 1.8533 |

Long accounts **59.60% → 63.11%**; top-trader long accounts **64.55% → 64.95%**. Gate's own book,
same fetch: **long_users 17,725 vs short_users 13,034**.

`takerlongshortRatio` (buy/sell): 1.7416 (06:45Z) → 0.8670 (10:45Z) → **0.5678 (11:45Z)** → 0.7767
(12:45Z) → **0.6380 (13:45Z)** → 0.8558 (14:15Z) → **1.2104 (14:30Z)**.

**Read:** retail **and** top traders both added longs into the bounce **while takers were still net
sellers** through the base and the 48,920 test; buyers flipped dominant only in the last printed 15m
block. That is the classic late-cycle divergence — bearish if the shelf holds (more longs to purge),
and the fuel for a melt-up if a risk-on wire lands. **It is not a crowded-short squeeze setup.**

### 4d. Realized liquidation skew — longs already purged, the cascade is spent

Sharpe `liquidation-heatmap` (**Binance + Bybit + Deribit**, 4-hour **UTC** blocks — this page prints
UTC, unlike FJ/Tree/CoinGlass):

| Block (UTC) | 27 Dec 16–20 | 27 Dec 20–24 | 28 Dec 00–04 | **28 Dec 04–08** | 28 Dec 08–12 | 28 Dec 12–16 | **24h L / S / total** |
|---|---|---|---|---|---|---|---|
| **BTC** | $4.41M | $10.09M | $8.31M | **$19.50M** | $3.76M | $5.90M *(filling)* | **$38.43M / $13.54M / $51.97M** |
| ETH | $2.76M | $6.26M | $3.47M | $13.29M | $2.30M | $2.66M | $24.44M / $6.30M / $30.74M |
| **ZEC** | $1.05M | $663.13K | $381.03K | $1.70M | $291.48K | $375.66K | $2.58M / $1.88M / $4.46M |
| SOL | $391.08K | $815.21K | $319.40K | $2.00M | $78.92K | $217.39K | $3.12M / $695.80K / $3.82M |
| XRP | $84.90K | $739.51K | $289.19K | $1.72M | $71.45K | $142.18K | $2.91M / $132.87K / $3.04M |

- BTC 24h skew **longs $38.43M vs shorts $13.54M = 2.84× long-dominant.**
- **$19.50M of the $51.97M (37.5%) landed in the single 04:00–08:00Z block**, and 47,659.2 printed at
  07:00Z inside it. **Only $9.66M in the eight hours since.**
- Market-wide (Sharpe `market-brief`): liquidations 24h **$146.73M (+147.50%)**, **longs $108.46M vs
  shorts $38.26M = 2.84×**; Fear & Greed **13 = EXTREME FEAR**; market cap $1.75T −5.61%; avg RSI
  46.3; BTC dominance 55.20%; altcoin season 40; stablecoin supply $284.14B +0.10% 7d.
- CoinGlass's wider-coverage header at 15:10:30Z: **24h liquidation $305,959,945 (+169.62%)**, OI
  $96.39B (−2.35%), 24h long/short 49.92%/50.08%. Sharpe (3 venues) and CoinGlass (wider) disagree on
  the total and **agree on the skew**; the event sleeve's ~11:00Z "$319M / $242M longs" is consistent
  with CoinGlass's series.
- Sharpe `positioning-risk`: **neither BTC nor ZEC appears** in the top short-pressure list (BTW 7.4,
  MIRA 7.3, BARD 7.2, CVC 7.0, O 7.0, INIT 6.9 — all small caps with persistent **negative** funding).
  Both have positive funding so they do not qualify. **No BTC/ZEC-specific signal served.**

> **Read: the long side has already been purged and the cascade has largely exhausted.** That is the
> honest cost of entering a short ~8h after the flush — the easy liquidation fuel is spent. It is the
> same fact as the +0.118% OI move through the 48,920 test, seen from the other side.

### 4e. Forward liquidation levels — **the decisive finding for the stop**

CoinGlass `LiquidationHeatMap/BTC`, Binance BTCUSDT Model 1, 24h, from price **48,450** (page stamp
"Updated 16:10" CET vs eval **15:10:30.578Z**):

**ABOVE price — SHORT liquidations (the squeeze fuel)**

| Price | Size | From price | Note |
|---|---|---|---|
| **49,105** | **$30.2M** | **+1.30%** | **LARGEST SINGLE LEVEL ON THE WHOLE BOOK** |
| 49,944 | $22.7M | +3.03% | |
| 50,253 | $24.5M | +3.66% | |
| 50,430 | $15.1M | +4.03% | |

**BELOW price — LONG liquidations (the target-ladder fuel)**

| Price | Size | From price | Note |
|---|---|---|---|
| 48,133 | $30.2M | −0.71% | |
| **47,780** | **$16.1M** | −1.44% | just **above** TP1 |
| **47,559** | **$20.7M** | −1.89% | just **below** TP1 |
| 47,250 | $7.7M | −2.53% | **lowest mapped level** |

Overview: open levels total **$756.5M**; longs below **$322.0M (43%)**; shorts above **$434.5M
(57%)**; largest single level **$30.2M**; price step 44.16; column period 5m.

> ### ★ THE MOST IMPORTANT SINGLE FINDING OF THIS STAGE FOR THE STOP
> The largest liquidation pool on the Binance BTC book is **$30.2M of SHORT liquidations at 49,105** —
> only **+1.30%** above the mark, **185 points ABOVE** the demonstrated 48,920 reclaim high, and **245
> points BELOW the 49,350 stop**. Price needs to run **+1.30%** — *less than the +1.79% the stop
> allows* — to reach the biggest magnet on the book; once it starts, those forced buys carry toward
> and through 49,350. **The stop sits inside the blast radius of the book's own largest liquidation
> magnet.** That is the 23 Nov sweep mechanism, expressed in liquidation levels rather than VWAP —
> and it is **worse** than the VWAP version, because the magnet is only 245 points from the stop
> instead of sitting safely above it.
>
> The **second cluster** — 49,944 / 50,253 / 50,430 = **$62.3M** — is stacked right around the fund's
> shared falsifier **49,900** and the 50,409.2 / 50,666.6 ceilings. **A genuine reclaim of 49,900
> would be assisted by short covering**: the falsifier zone is itself a magnet.

**Target-ladder fuel.** TP1 **47,659.2** is bracketed by $16.1M at 47,780 above and $20.7M at 47,559
below = **$36.8M of mapped long-liq fuel straddling it**, plus CoinGlass's largest resting **BID wall
$11.70M at 47,500 (up 7.9h)** just under it, plus the AguilaTrades 40x long's **47,110.39** liquidation
below that. TP1 is well-fuelled. **TP2 46,894.4 is BELOW the lowest mapped level (47,250)** — no mapped
fuel between 47,250 and 46,894.4; **the second rung sits in a liquidity void on this map**, with
47,110.39 the only named thing down there.

**The orderbook side of the same zone** (CoinGlass `LiquidityHeatmap/BTC`, same read): last 48,450.2,
bid 48,450.0 / ask 48,460.0; bid depth 1% below **$108.2M** (2.2K BTC) vs ask depth 1% above
**$86.86M** (1.8K BTC); imbalance **+10.9% bids heavier** (5 min earlier **−9.3%**); **largest bid wall
47,500 $11.70M (−1.96%, up 7.9h)**; **largest ask wall 49,140 $10.52M (+1.42%, up only 28m)**. The
49,140 offer wall sits in the same 49,105–49,190 zone as the $30.2M short-liq magnet — **a wall AND a
magnet, 210 points below the stop.** The 28-minute age of that wall means it is fresh and pullable.

**My own Aster depth read at 15:13:39Z agrees independently.** Resting walls >$1.5M in 47,000–50,000:
asks at 48,796 / **48,872 ($3.16M)** / **48,988.9 ($3.24M)** / 49,089.4 / **49,184.3 ($4.51M — the
largest ask on the Aster book)** / 49,188.2 / 49,287.4 / 49,388.3 / 49,490.4 / 49,586.7; bids at
**48,308.5 ($3.28M)** / 48,181.9 / 48,085.3 / **48,068.6 ($4.52M — the largest bid)** / 47,989.2 /
47,893.2 / 47,806.9 / 47,706.4 / 47,613.7 — a ~$2M bid ladder all the way down to 47,613.7.

> **ABSENCES.** CoinGlass's "Liquidated in 24h" and its longs/shorts split render **"Sign in"** →
> behind login, not captured. CoinGlass serves **no ZEC liquidation map** at all —
> `LiquidationHeatMap/ZEC` renders "—" for every field (read 15:11:24.609Z). Sharpe's
> `liquidation-heatmap` page is a **realized**-by-coin table in UTC blocks, **not** a forward
> price-level heatmap, so it does not serve levels below 47,659.2 — CoinGlass did.

### 4f. VWAP shelves vs the 48,920 reclaim high and the 49,350 stop

Computed locally at **14:56:01Z** from fresh Aster klines (240×1h from 2026-12-18T15:00Z; 288×5m),
typical price (H+L+C)/3 weighted by base volume. Mark at capture 48,451.47.

| Window | VWAP | vs the 48,451 mark | vs the 49,350 SL |
|---|---|---|---|
| **48h** | **49,116.28** | **+1.37%** | **233.72 BELOW the stop** ← highest VWAP of any window |
| 24h (last 24 complete bars) | 48,939.03 | +1.01% | 410.97 below |
| 5d / 120h | 48,892.28 | +0.91% | 457.72 below |
| 24h incl. forming | 48,886.41 | +0.90% | 463.59 below |
| venue 24h `weightedAvgPrice` | 48,873.5 @14:54:54Z → 48,859.8 @15:20:05Z → 48,853.8 @15:33:10Z | +0.87% | ~496 below |
| **session since 28 Dec 00:00Z (5m)** | **48,406.72** | **−0.09%** (price was sitting ON it) | 943 below |
| 7d / 168h | 47,910.55 | **−1.12% (below price)** | 1,439 below |
| 10d / 239h | 47,477.70 | **−2.01% (below price)** | 1,872 below |

> ### ★ ANSWER TO THE QUESTION AS ASKED: **NO VWAP SITS ABOVE THE 49,350 STOP.**
> The highest VWAP of any window is the **48h at 49,116.28**, still **233.72 points BELOW** the stop.
> So the **23 Nov VWAP-sweep mechanism is ABSENT at this stop**: a rally to 49,350 would have to run
> through **every** VWAP resistance on the chart rather than being magnetised to one already sitting
> above the stop. The confluence stage 1 read off the image (broken shelf top 48,931.7 + 24h VWAP +
> 5d/7d VWAP) reproduces at **48,873–48,939**, inside 66 points, and the 13:00Z bar's **48,920.0** wick
> stopped inside it — **stage 1's geometry read holds.**
>
> **Method note, stated because the numbers differ:** my 24h/5d figures (48,939.03 / 48,892.28) are not
> identical to stage 1's (48,901.7 / 48,935.2, computed 14:24Z). Same tape, 32 more minutes of it, and a
> different window boundary; the difference is 37 and 43 points and moves no conclusion.
> **Caveat against my own read:** the **7d and 10d VWAPs sit BELOW price.** On a longer lookback this is
> a pullback inside an uptrend, not a downtrend. The short's VWAP case is a **24–48h case only.**

**So the sweep risk is not zero — it has just moved.** It is not above the stop in VWAP form; it is
245 points *below* the stop in liquidation form (§4e). Both mechanisms were tested; one is absent, one
is live and sharper.

### 4g. Options (Deribit, direct API, 15:15:37Z)

918 instruments, total option OI **317,549.70** contracts; put OI **139,601.90** / call OI
**177,947.80** → **put/call OI ratio 0.785** (the event sleeve's 0.78 corroborated). Deribit BTC index
**48,496.82** at 15:16:05.395Z.

Near-dated (28–31 DEC26, OI > 40): largest single strike **BTC-30DEC26-54000-C 300.5** (deep OTM, mark
0.0001). Largest put **BTC-29DEC26-47000-P 271.3** (mark 0.0019) — struck **below TP1**. Then
29DEC26-49500-P **179.2** (mark **0.0223**) struck just above the reclaim high and near the stop;
30DEC26-48000-P 158.1; 29DEC26-50000-P 123.9 (mark 0.0314); 29DEC26-48000-P 125.5; 48500-P 104.3;
49000-P 92.9; 47500-P 60.8; 30DEC26-49000-P 57.2. Call OI above 49,000 is thin and cheap:
29DEC26-49000-C 52.0 (0.0048), 50000-C 76.7 (0.0007), 51000-C 124.2 (0.0001).

> **ABSENCES.** `expiration_timestamp` was absent from all 918 rows, so **OI could not be aggregated by
> expiry** (the sleeve's per-expiry table is not reproducible from this endpoint).
> `get_volatility_index_data` returned **HTTP 400** on camelCase params; on snake_case it returned 200
> but the body was truncated in my capture — **THE LATEST DVOL VALUE WAS NOT CAPTURED.** The series I
> did get: 27 Dec 15:00Z 62.67 → 28 Dec 02:00Z 63.67 → 03:00Z 63.85 → 04:00Z 64.08 → 05:00Z 63.98 →
> 06:00Z [63.85, 64.80, 63.7x…]. **The sleeve's "DVOL 64.24" is plausible but UNVERIFIED by me and is
> not repeated as fact.**

---

## 5. CLASS 4 — IMPLIED CROWD PROBABILITIES

> **Method warning, recorded because it nearly produced a false number.** The bare slugs
> `bitcoin-above-on-december-{28,29,30,31}` **resolve to CLOSED 2025 MARKETS** (endDate
> 2025-12-28..31, `closed:true`, ladders at $78k–$100k, `lastTradePrice 1`). A prior-year slug
> collision. They were fetched first at 14:57:29.983Z, **recognised as stale, and discarded** — none of
> their numbers appear in any finding below. The live 2026 markets carry a `-2026` suffix, found via
> `public-search?q=bitcoin+above&events_status=active` at 14:57:51.898Z.
> **Resolution rule, verbatim:** "the Binance 1 minute candle for BTC/USDT 12:00 in the ET timezone
> (noon) on the date specified" → **noon ET = 17:00Z**, and the `endDate` fields confirm it. These are
> **point-in-time markets on the Binance SPOT 1m close at 17:00Z** — not touch markets, and not the
> Aster perp a ticket would trade. (Corroboration of the ET↔Z arithmetic from Polymarket's own slugs:
> `bitcoin-above-on-december-28-2026-10am-et` → endDate 15:00:00Z; `-11am-et` → 16:00:00Z. EST = UTC−5.)

### 5a. The BTC ladders, fresh at 14:58:12.366Z

| Strike | 28 Dec 17:00Z | 29 Dec 17:00Z | 30 Dec 17:00Z | 31 Dec 17:00Z *(outside life)* |
|---|---|---|---|---|
| >44,000 | 99.80% | 98.05% | 94.15% | 93.65% |
| >46,000 | 98.90% | 92.20% | 84.50% | 83.00% |
| **>48,000** | **79.00%** (bid .78/ask .80) | **64.00%** (.63/.65) | **60.00%** (.59/.61) | 59.50% |
| **>50,000** | **3.05%** (.030/.031) | **18.50%** (.18/.19) | **24.00%** (.23/.25) | 28.00% |
| >52,000 | 0.35% | 3.55% | 6.50% | 11.00% |
| >54,000 | 0.15% | 1.05% | 1.35% | 2.40% |
| event vol24 | $530,380 | $100,123 | $24,494 | $7,780 |

**"Bitcoin Up or Down on December 28?"** UP = **1.85%** (last 0.023, vol $55,430) → the crowd prices a
**98% chance the day closes RED**. The 29 Dec market is unpriced at 50/50 on **$2** of volume: **no
view on tomorrow.**

**Touch / range markets (December 2026):**

| Market | YES | bid/ask | volume |
|---|---|---|---|
| **"Will Bitcoin dip to $47,500 in December?"** | **72.5%** | .72 / .73 | $199,443 |
| "Will Bitcoin dip to $42,500 in December?" | 7.75% | — | $1,105,517 |
| "Will Bitcoin reach $52,500 in December?" | 16.5% | — | $965,972 |
| "Will Bitcoin reach $55,000 in December?" | 3.5% | — | $767,321 |
| "Will Bitcoin dip to $40,000 by December 31, 2026?" | 2.8% | — | $9,236,050 |
| "Will Bitcoin dip to $35,000 by December 31, 2026?" | 0.65% | — | $8,561,985 |
| "Will Bitcoin reach $90,000 by December 31, 2026?" | 0.15% | — | $5,827,630 |

> **Slugs tried and NOT FOUND** (absences, not estimates): `will-bitcoin-dip-to-46000-in-december-2026`,
> `will-bitcoin-reach-50000-in-december-2026`, `will-bitcoin-reach-49000-in-december-2026`, the 30 Dec
> up/down market, `bitcoin-up-or-down-december-{28,29}`, `will-bitcoin-reach-50000-in-2026`, `bitcoin-50k-in-2026`.

### 5b. ★ Is the BTC-49900-reclaim falsifier priced unlikely?

**Partly — and the slope matters more than the level.** Nothing is struck at 49,900; the nearest
tradeable strike is 50,000. The crowd prices BTC above 50,000 at 17:00Z on **29 Dec at 18.5%** and on
**30 Dec at 24.0%** — **roughly one chance in five, and rising.** That is **not** "unlikely" in the
sense that would make the falsifier a remote tail; it is a **live minority branch**.

Three qualifications, all cutting the same way (the falsifier is *less* likely than the raw number
suggests): **(a)** these are **point-in-time** markets on the Binance **spot** 1m close at exactly
17:00Z, so an intraday spike through 49,900 that does not survive to 17:00Z does not resolve YES — a
**touch** is priced much higher than a **hold**; **(b)** both dates sit **outside** the life, which ends
30 Dec 03:00Z — 14h before the 30 Dec resolution and 26h after the 29 Dec one; **(c)** the 48,000
strikes (64% on 29 Dec, 60% on 30 Dec) show the crowd's central case is BTC still hovering **just
under 49,000**, not reclaiming it.

> **BUT THE SLOPE IS THE PART THAT SHOULD WORRY A SHORT.** >48k decays only **79 → 64 → 60 → 59.5**
> across the four dates while >50k **rises 3.05 → 18.5 → 24 → 28**. The crowd's distribution is
> **WIDENING, not drifting down.** It expects a choppy, two-way holiday week, not a clean continuation.
> **That is a headwind for a directional ≤36h short, and it is the single most important class-4 fact
> for this ticket.**

**Corroboration from the book:** TP1 **47,659.2** sits only **158.8 above the 47,500 strike the crowd
prices at 72.5%**, and CoinGlass's largest resting **bid** wall is at exactly **47,500** ($11.70M, up
7.9h). Two independent instruments agree on where the demand is. The next rung the crowd will price is
**42,500 at 7.75%** — so **TP2 46,894.4 has no tradeable crowd market** and sits between a 72.5% level
and a 7.75% tail.

### 5c. ★ January Fed — the crowd prices a **HIKE at 88.5%**

Polymarket **"Fed Decision in January?"** (`fed-decision-in-january-20260729233815502`, endDate
2027-01-28T04:59:00Z, event vol24 $1,867,139):

| Outcome | YES | last | leg volume |
|---|---|---|---|
| **Increase 25 bps** | **88.5%** | 0.88 | $7,715,669 |
| No change | 10.5% | 0.11 | $6,197,548 |
| Increase 50+ bps | 0.85% | 0.008 | $4,271,906 |
| Decrease 50+ bps | 0.55% | 0.005 | $4,509,958 |
| Decrease 25 bps | 0.35% | 0.004 | $5,185,095 |

**Any cut = 0.90%.** The hike is priced as **persistent**, not a one-off: March 2027 +25bp **62.5%** /
no change 33.5% / −25bp 3.25%; April 2027 no change 63.5% / +25bp 26.0%. "Fed Funds Rate Hit In 2027?":
upper bound reaches 4.75%+ **72.5%**, 5.0%+ 24.0%, 4.0% or lower 27.5%. "How many Fed rate cuts in
2026?": **no cuts 99.75%**.

> **★ THE MOST SUPPORTIVE CLASS-4 FACT FOR A BTC SHORT IN THE WHOLE BOOK.** The crowd's macro base case
> is a **TIGHTENING** Fed, not an easing one — a structural headwind for a non-yielding risk asset and
> the reason a relief bounce has no macro fuel behind it. It also reframes the 30 Dec 19:00Z FOMC
> minutes (outside the life) as a **hawkish**-risk event rather than a dovish one, and it collides
> head-on with Trump's ~14:17Z demand for cuts and his calling the Fed the "most dangerous enemy".

**Geopolitics, class 4:** Hormuz normal by Dec 31 = **0.25%**; Bab el-Mandeb effectively closed by
Dec 31 = **0.4%**. Two Cuba events exist with large volume — "Will the U.S. invade Cuba in 2026?"
(vol24 **$1,870,787**) and "Cuban regime falls by December 31, 2026?" (vol24 **$581,674**) — **but
their odds were NOT captured.**

> **ABSENCES, logged rather than estimated.** The `events?tag_slug=bitcoin` call returned those events
> with **empty `markets` arrays**, so no `outcomePrices` were available; and `events?tag_slug=crypto`
> **failed outright** — `HostError: Sandbox limit exceeded: web.request returned 5.5 MiB of JSON;
> results over 4 MiB do not enter the sandbox`. Recovered what I could via the narrower
> `markets?tag_slug=bitcoin` call and the specific event slugs. **Not captured for the same reason:
> "Israel military action against Lebanon on December 29?"** (`vol24 $692,077`, endDate
> 2026-12-30T04:59:00Z) — a **dated risk-off catalyst resolving ~1h59m before the ticket's expiry that
> neither sleeve listed.**

---

## 6. CLASS 5 — STRUCTURAL AND ON-CHAIN

- **The largest recurring corporate BTC bid has stopped.** Strategy bought **zero** BTC last week,
  ended an eight-week streak, holds **855,000 BTC** unchanged, sold $300M of MSTR shares and spent
  **$243M** on preferred buybacks — **$1.17B in four weeks** — with a paper loss >$23B. Bearish BTC.
- **But institutions bought the dip.** BTC spot ETF **+2,912 BTC (+$141.34M)** on the day, 7D **+1,039
  BTC (+$50.45M)**. ETH ETF 1D +16 ETH (+$24.44K), 7D −5,974 ETH (−$9.2M). Risk-on, against the short.
- **Stablecoin supply is flat and dry powder is absent.** Sharpe: $284.14B, **+0.10% 7d**. Lookonchain
  weekly (Dec 21–27): total stablecoin market cap **+$24.51M** for the whole week, DEX spot volume
  **fell**, perp volume **fell**, public companies added only **138 BTC**.
- **Liquidity backdrop is loose.** US cash in circulation: **biggest six-week jump since 2021, record
  $2.52T**.
- **Other accumulators active, all small:** Metaplanet wallets received **10,627 BTC** before a
  shareholder vote; Strive holds **44,444 BTC** (+36,817 in 2026, +94 BTC for $4.6M).
- **New supply, small:** a holder redeemed 30 Casascius coins for **170 BTC** (4th wave in December,
  $46M total).
- **Mt. Gox's 34,358-ish BTC ($1.66B) is in fresh legacy wallets**, not on exchanges, with creditor
  payments due **Nov 2027** (§2c). An overhang with no date inside the life.
- **BTC dominance 55.20%, altcoin season 40, average RSI 46.3** (Sharpe market-brief) — a
  defensive-but-not-capitulatory regime.
- **Trade policy:** China adjusting tariff rates and items from **Jan 1, 2027**; US–China export-control
  friction (Trump vetoed the Export Controls Modernization Act, ~17h ago); the US removed Changxin
  Memory from the 1260H list (~13:48Z).
- **ZEC protocol:** the Sapling miner poll opened **today**, 4.3% participation, no rule change, Jan 5 /
  Jan 12 milestones outside both tickets' lives (§2e).
- **No DefiLlama unlock check was re-run for BTC** (PoW, none expected) — not fetched, so not claimed.

---

## 7. CLASS 1 — VENUE: the bracket, re-tested fresh

`exchangeInfo` re-read **14:54:58.903Z**, filters **unchanged** from stage 1: BTCUSDT `TRADING`,
`PERPETUAL`, PRICE_FILTER minPrice 1 / maxPrice 1000000 / **tickSize 0.1**, LOT_SIZE **stepSize 0.001**
/ minQty 0.001 / maxQty 1000, MARKET_LOT_SIZE maxQty 120, **MIN_NOTIONAL 5**, **PERCENT_PRICE
multiplierUp 1.0200 / multiplierDown 0.9800** (multiplierDecimal 4, lt 0/0), MAX_NUM_ORDERS 200,
MAX_NUM_ALGO_ORDERS 10, pricePrecision 1, quantityPrecision 3, maintMarginPercent 2.5,
requiredMarginPercent 5.0, triggerProtect 0.0200, liquidationFee 0.025, marketTakeBound 0.02,
imn 16000. orderTypes include `LIMIT`, `STOP_MARKET`, `TAKE_PROFIT_MARKET`; TIF `GTC/IOC/GTX/HIDDEN`.

**On-tick:** 48800, 49350, 47659.2 and 46894.4 are **all** on the 0.1 tick. **minNotional:** 0.010 BTC
at 48800 = **488.00 USDT ≥ 5** (and even 0.001 BTC = 48.80 ≥ 5).

### 7a. The band, recomputed at every fresh read — and it moved against the bracket while I worked

`cap = 1.02 × ref`, `floor = 0.98 × ref`:

| captured UTC | ref | cap | floor | ENTRY 48800 | SL 49350 | **TP1 47659.2** | TP2 46894.4 |
|---|---|---|---|---|---|---|---|
| 14:54:59Z | index 48,474.62 | 49,444.11 | 47,505.13 | +0.671% ✅ | +1.806% ✅ | −1.682% ✅ *(154.1 pts of headroom)* | −3.261% ❌ |
| 15:11:52Z | index 48,603.11 | 49,575.17 | 47,631.04 | +0.405% ✅ | +1.537% ✅ | −1.942% ✅ *(28.2 pts)* | −3.537% ❌ |
| 15:16:40Z | index 48,535.97 | 49,506.69 | 47,565.25 | +0.544% ✅ | +1.677% ✅ | −1.807% ✅ *(94.0 pts)* | −3.444% ❌ |
| **15:33:19Z** | **index 48,823.36** | 49,799.83 | **47,846.89** | −0.048% ✅ | +1.079% ✅ | **−2.384% ❌ OUT BY 187.7 PTS** | **−3.951% ❌ OUT BY 952.5 PTS** |
| 15:33:19Z | mark 48,796.51 | 49,772.44 | 47,820.58 | +0.007% ✅ | +1.134% ✅ | −2.331% ❌ | −3.898% ❌ |
| **15:49:00Z** | **index 48,631.58** | 49,604.20 | **47,659.00** | +0.346% ✅ | +1.477% ✅ | **−1.999% ✅ IN BAND BY 0.2 OF A PRICE POINT** | −3.653% ❌ |

*(The conclusion does not depend on whether the venue references index or mark — TP1 is out either way.)*

**The placement thresholds are the operative numbers.** A leg at price *P* is inside the ±2% band iff
`P/1.02 ≤ ref ≤ P/0.98`:

| Leg | ref must be | Comment |
|---|---|---|
| ENTRY 48800 | within **[47,843.14, 49,795.92]** | never binding |
| **SL 49350** | **≥ 48,382.35** | **binding on the DOWNSIDE.** The 14:00Z 1h bar traded to **48,292.9** and the 24h low is **47,659.2** — both below this. The tape has already spent time today where the stop would have been unplaceable |
| **TP1 47659.2** | **≤ 48,631.84** | **binding on the UPSIDE.** The index was **48,823.36** at 15:33:19Z = **191.5 points ABOVE the ceiling** |
| **TP2 46894.4** | **≤ 47,851.43** | the index must **FALL 972 points (−1.99%)** before this leg is placeable **at all**. Out of band at **every** snapshot this stage |
| **COMBINED: entry + SL + TP1** | **[48,382.35, 48,631.84]** = **249.48 pts wide = 0.511% of the index** | **At 15:33:19Z the index is 191.5 points ABOVE the top of it. THE BRACKET AS ILLUSTRATED IS NOT PLACEABLE.** |

> ### ★ THE STRUCTURAL CONTRADICTION, named
> The entry is a **LIMIT offer at 48,800 that fills only if price RISES to it**, but **TP1 is placeable
> only while the ref is at or below 48,631.84**. **The rally that fills the entry is the same rally that
> pushes TP1 out of the band.** The 47,659.2 target and the ±2% band are **mutually exclusive** at any
> ref above 48,631.84. To write a TP at the flush low, the index must already be within 0.51% of the
> stop's own floor — a narrow, quickly-closing window, which the tape left to the upside at some point
> between 15:16:40Z and 15:33:19Z.

### 7a′. The last read of the stage — the constraint is binding **to the tick**

Fresh `premiumIndex` at **15:49:00.000Z**: mark **48,590.51371015**, index **48,631.58260870**,
funding **+0.0022%/8h** (down from +0.0034% at 15:33:19Z), next settle 16:00Z. The ±2% band at that
index: cap **49,604.20**, floor **47,659.00**.

| Leg | vs the 15:49:00Z index | Verdict |
|---|---|---|
| ENTRY 48800 | +0.346% | ✅ in band |
| SL 49350 | +1.477% | ✅ in band (needs index ≥ 48,382.35) |
| **TP1 47659.2** | **−1.999%** | ✅ **IN BAND BY 0.2 OF A PRICE POINT (0.0004%)** — the floor is 47,659.00 |
| **TP2 46894.4** | −3.653% | ❌ **STILL OUT** (needs index ≤ 47,851.43; the index is 780 points too high) |

**The TP1 placement ceiling is index ≤ 48,631.84. The index at 15:49:00Z is 48,631.58 — 0.26 points
below the ceiling.** In 55 minutes the tape took this bracket from comfortably in band (14:54Z, 154 pts
of TP1 headroom) → **out of band by 188 points** (15:33Z) → **in band by two tenths of a point**
(15:49Z). That is not a rounding artefact and not a hypothetical: it is the ±2% filter doing exactly
what it says, on the exact prices in the illustrative bracket, measured **five times at five instants**.

> **CONSEQUENCE FOR THE DECISION: the TP leg, not the stop, is the binding venue constraint on this
> bracket.** Stage 1 tested the stop against the **up** band and stopped there. TP1 47,659.2 is
> placeable only while the index sits under a ceiling of 48,631.84 — a ceiling the tape has now crossed
> twice in one hour — and **TP2 46,894.4 is not placeable at any index above 47,851.43 at all.**

**Falsifier check at the same stamp** (fresh klines): completed 1h closes **12:00Z 48,300.3 / 13:00Z
48,600.2 / 14:00Z 48,515.6**; the **15:00Z bar is still FORMING at 15:49Z** with O 48,511.6
**H 48,934.3** L 48,436.2 C 48,640. **NO COMPLETED 1H CLOSE ABOVE 48,920.0 → stage 1's primary
falsifier HAS NOT FIRED** — though the 15:00Z bar's 48,934.3 high is the first print *through* the
level, and that bar completes at **16:00Z, which is also the funding settle**. ZEC at the same stamp:
completed closes 789.36 (13:00Z) / 786.48 (14:00Z); the 15:00Z bar forming O 786.43 **H 796.66**
L 784.80 C 787.68 — **no completed 1h close above 798.40, so the ZEC falsifier has not fired either**,
and its 796.66 high came within **1.74** of it.

### 7b. The mechanism — evidenced, not assumed, and the one thing I could not test

**Precedent:** the **live ZEC ticket** (`trades/PENDING_2026-12-28T0941Z_ZECUSDT`), evidence from
`docs/runs/2026-12-28T1411Z/book_review.md` §§1–2, written by stage 0 **this run at 14:14Z** from the
venue's own answers. ZEC LIMIT SHORT **786.80** filled **13:22:11.550Z** (order 3047520692,
`userTrades` id 13635333, maker); OTOCO **40104027** (`clientStrategyId ZEC-20261228T0941Z`,
`strategyStatus WORKING`) then spawned **both legs NEW with real orderIds in the same read** — TP sub2
**3047795408** `TAKE_PROFIT_MARKET` stopPrice **742.9400** `workingType MARK_PRICE` `priceProtect true`
`reduceOnly true` `closePosition true`; SL sub3 **3047795409** `STOP_MARKET` stopPrice **812**;
mutual-cancel OCO intact (TP→3, SL→2); account-wide `openOrders` = exactly those two. ZEC's band is
**±5%**.

The three arithmetic facts that make it a precedent:

| Measured against | Value | Inside ZEC's ±5%? |
|---|---|---|
| TP 742.94 vs the **fill** 786.80 | **−5.574%** | **OUTSIDE** |
| TP 742.94 vs the **placement-time index** (~777.59; the 10:00Z bar was O 780.86 H 781.56 L 775.91 C 777.59, `place_at` 10:41:18Z) | **−4.456%** | **INSIDE** |
| TP 742.94 vs the **mark at spawn** 789.33714792 (floor 749.87) | **−0.87% below the spawn floor** | **OUTSIDE — and it spawned anyway** |

**What the precedent establishes:** (a) Aster evaluates PERCENT_PRICE against the **placement-time**
reference, **not** the eventual fill price; and (b) **OTOCO child legs are NOT re-checked against the
band at spawn.** Both are required for this bracket's design to work at all, and both are **evidenced,
not assumed.**

> **WHAT I COULD NOT TEST:** whether Aster applies PERCENT_PRICE to a `TAKE_PROFIT_MARKET` leg **at
> placement** when that leg is *already outside* the band versus the placement-time reference. Proving
> it requires submitting an order — a **venue write**, explicitly out of scope ("no venue writes"). The
> ZEC precedent shows an **in-band-at-placement** leg spawning fine; it does **not** show an
> **out-of-band-at-placement** leg being accepted, because no such leg was ever submitted.
> **Honest status:** **TP2 46,894.4 is a HARD ARITHMETIC VETO** with no contradicting precedent.
> **TP1 47,659.2 is OUT OF BAND as of 15:33:19Z** and in band only for ref ≤ 48,631.84 — treat as a
> **live placement risk** requiring either a stage-4 test or a TP raised above the current floor
> (**47,846.9** at the 15:33:19Z index, rising with the index), **not** as a certainty either way.

### 7c. Mark / index / bookTicker, fresh

| captured UTC | mark | index | last | bookTicker bid × qty / ask × qty | funding %/8h |
|---|---|---|---|---|---|
| 14:54:59Z | 48,451.47 | 48,474.62 | 48,447.4 | 48,446.6 ×0.002 / 48,446.7 ×3.340 | +0.003047 |
| 15:11:52Z | 48,585.50 | 48,603.11 | 48,585.5 | — | +0.003060 |
| 15:13:39Z | — | — | — | 48,625.7 ×2.776 / 48,625.8 ×3.089 (spread 0.1) | — |
| 15:16:40Z | 48,518.10 | 48,535.97 | — | — | +0.003443 |
| 15:20:09Z | 48,542.40 | 48,564.21 | 48,542.4 | 48,554.3 ×3.037 / 48,554.4 ×0.797 | +0.003436 |
| **15:33:19Z** | **48,796.51** | **48,823.36** | **48,789.8** | — | **+0.0034**, next settle **16:00Z** |

24h at 15:33:10.700Z: **−2.239%**, high **50,409.2**, low **47,659.2**, venue 24h VWAP **48,853.8**,
quote volume **$569,889,995**. Aster OI **5,553.167 BTC = $269.8M** at 15:10:37Z.

**Completed 1h bars (Aster), all fresh:**

| bar | open | high | low | close | status |
|---|---|---|---|---|---|
| 12:00Z | 48,143.0 | 48,350.0 | 48,090.0 | **48,300.3** | complete |
| 13:00Z | 48,298.9 | **48,920.0** | 48,264.1 | **48,600.2** | complete |
| 14:00Z | 48,575.8 | 48,640.0 | 48,292.9 | **48,515.6** | **complete — 404.4 below the 48,920 falsifier** |
| **15:00Z** | 48,511.6 | **48,934.3** | 48,436.2 | **48,768.4** | **FORMING at 15:33:19Z — high is 14.3 ABOVE 48,920.0, close is 151.6 BELOW it** |

> **NOTE FOR THE DECISION.** At 15:33:19Z the mark is **48,796.51** and the illustrative entry
> **48,800 is +0.007% away** — stage 1's "+0.66% near-market offer" is now an **at-the-market offer**;
> price came to the entry while this stage was running. And the 15:00Z bar has tagged **48,934.3**, the
> **second** touch of the 48,920 level and the first *through* it. Its close at 15:33:19Z was 48,768.4,
> so stage 1's primary falsifier ("a completed 1h close above 48,920.0 that holds") **HAS NOT FIRED** —
> but the level is being **pressed**, not merely tagged. The 15:00Z bar completes at 16:00Z, which is
> also the funding settle.

---

## 8. THE LIVE ZEC SHORT — macro context only (one paragraph; the position is stage 0's and is NOT amended)

ZECUSDT SHORT **1.000** filled **786.80** at 13:22:11.550Z, TP **742.94**, SL **812.00**,
`expire_at` 2026-12-29T22:00:00Z. At **15:33:19Z**: mark **793.20**, index 793.31, last 793.20, 24h
**−2.190%** (high 835.57 / low 766.44), venue 24h VWAP 793.0793, quote volume **$12,093,144**, funding
**+0.0100%/8h** (the neutral pin, unchanged, and **3.2× BTC's rate**, so the short is still paid
~0.030%/day), next settle 16:00Z; Aster OI **4,745.805 ZEC = $3.74M** at 15:09:48Z (4,713.15 at stage
1's 14:30Z, **+0.69%**). Depth within 1% **bid $3.16M / ask $2.74M**, spread 0.07 = 0.0089% (15:13:39Z).
**The position is a small loser on mark: −6.40 USDT per unit** (793.20 vs the 786.80 fill), **−6.336% to
TP and +2.370% to SL.** Its primary falsifier — a completed 1h close **above 798.40** — **HAS NOT
FIRED**: completed 1h closes since placement are 777.59 / 776.62 / 782.10 / 789.36 / **786.48**, and the
15:00Z bar is forming at **793.20 with a high of 796.66**, i.e. **1.74 below 798.40 and pressing it.**
The **shared macro falsifier** — a BTC reclaim of **49,900** that holds / a close above **50,666.6** —
**HAS NOT FIRED** either: BTC's latest completed 1h close is **48,515.6** (14:00Z), its 15:00Z forming
bar is 48,768.4 with a high of **48,934.3**, and the mark is **48,796.51** — **1,103 below 49,900 and
1,870 below 50,666.6.** The macro context moved **in the position's favour** this stage on the wires
(Cuba **severed ties** at 14:00:22Z and threatens military response; the US embassy ordered
shelter-in-place at ~14:42Z; the Iran channel **hardened** to "no talks unless sanctions lifted and
naval blockade ended" with Hormuz normalisation priced at **0.25%** by 31 Dec; the January Fed **hike**
is priced at **88.5%**; Strategy has **stopped buying BTC**) and **against it** on flows (BTC spot ETF
**+$141.34M** on the day, record **$2.52T** US cash in circulation) and on structure (**Fear & Greed 13
EXTREME FEAR** is a contrarian floor risk, and **BTC's largest short-liq magnet sits at 49,105** — at
β 1.40 a BTC run to 49,105 is a ZEC move toward ~793–800, i.e. **straight at the ZEC falsifier 798.40**,
which the 15:00Z bar's 796.66 high is already testing). **One new ZEC-specific wire the event sleeve
logged as absent:** the Sapling miner poll **opened today 28 Dec**, all 45 early ballots favour a
**Jan 12** pause on Sapling withdrawals, but only **4.3% of the first 1,053 blocks** carried a vote and
"the poll leaves current withdrawal rules in place" — both milestones (**Jan 5** close, **Jan 12**
activation) sit **outside** `expire_at`. **Not a veto.** CoinGlass serves **no ZEC liquidation map**
(every field renders "—"), and Sharpe's realized table gives ZEC 24h **longs $2.58M vs shorts $1.88M**
(total $4.46M, $1.70M of it in the 04:00–08:00Z block).

---

## 9. WHAT COULD NOT BE FOUND — the honest list

**Blocked / failed / empty:**

| Source | Result |
|---|---|
| `fapi.binance.com/fapi/v1/allForceOrders` | HTML body, not JSON (`SyntaxError: unexpected token '<'`) → the public liquidation tape is not served to this client. Realized skew taken from Sharpe instead |
| `fapi.asterdex.com/futures/data/v1/openInterestHist` | (carried from stage 1: 404 HTML) → Aster serves **no** OI history. All coin-OI history here is off-venue |
| `census.gov` via scripted `web.fetch` | **len=0** × 3 (bot-blocked) → used the real browser, which worked |
| `dallasfed.org/survey/manufacturing` + `/institute/survey/manufacturing` + `/survey/manufacturing/release` | **HTTP 404** × 3 → correct path is `/research/surveys/tmos` |
| `sharpe.ai/open-interest`, first attempt | `net::ERR_CONNECTION_RESET`, `document.body === null`, `readyState` stuck `"loading"` across two tries; loaded on the third after `/market-brief` warmed the session |
| `coinglass.com/LiquidationHeatMap/ZEC` | renders "—" for every field → **no ZEC liquidation map served** |
| CoinGlass `LiquidationHeatMap/BTC` — "Liquidated in 24h" + longs/shorts split | behind **SIGN IN** → not captured |
| Deribit `get_book_summary_by_currency` — `expiration_timestamp` | absent from all 918 rows → **OI could not be aggregated by expiry** |
| Deribit `get_volatility_index_data` | HTTP 400 on camelCase; snake_case returned 200 but the body was truncated in capture → **THE LATEST DVOL WAS NOT CAPTURED** |
| Polymarket `events?tag_slug=crypto&limit=60` | `HostError: web.request returned 5.5 MiB of JSON; results over 4 MiB do not enter the sandbox` |
| Polymarket Cuba-invasion / Cuban-regime-falls / Israel-Lebanon-Dec-29 | events exist with large volume but `markets` arrays came back **empty** → **odds NOT captured, not estimated** |
| Polymarket slugs `dip-to-46000`, `reach-50000-in-december-2026`, `reach-49000-in-december-2026`, 30 Dec up/down | **do not exist** |
| Polymarket bare slugs `bitcoin-above-on-december-{28,29,30,31}` | resolve to **closed 2025 markets** → recognised and **discarded** |
| `cryptonews.com/...` Zcash article | **HTTP 404** → working host is `crypto.news` |
| Census + Dallas Fed release **clock times** | neither primary source prints one. 13:30Z / 15:30Z rest on the FJ CET conversion (proven five ways), the standard schedules, and — for Dallas Fed only — **FJ's own live countdown watched to zero** |
| Mt. Gox **34,358 BTC** and the **Unchained** article | **not verified.** Only **$1.66B** is corroborated (3 CryptoPanic items). `intel.arkm.com` not opened; no block explorer read |
| HYPE unlock **time of day** | still **UNKNOWN** (carried, not re-verified; out of scope for a BTC ticket but in-life) |
| DefiLlama unlock check for BTC | **not re-run** this stage (PoW, none expected) — not fetched, so not claimed |
| Registry / trader-order read | **not done** this stage (a watchlist item, never a signal) |
| The 15:00Z 1h bar | **FORMING at every fetch in this stage.** Its 48,934.3 high is a print, not a completed candle. All completed-bar claims use the **14:00Z** bar (C 48,515.6) or earlier |

---

## 10. SYNTHESIS FOR THE DECISION

### 10.1 Is the BTC short's macro premise supported, or is the squeeze trigger live?

**The macro premise is SUPPORTED, and better than stage 1 could see. The squeeze trigger stage 1 named
is NOT live.**

**Supporting the short:**
- **The wires are risk-off and escalating, not de-escalating.** Cuba **severed diplomatic ties** at
  **14:00:22Z** (Tree News, proven by its own absolute-vs-relative stamps; corroborated by Bloomberg,
  AP, Anadolu and seven more), **will set a deadline for US diplomats to leave**, its FM warns of a
  **military response to any aggression**, and the **US embassy ordered Americans in Cuba to shelter
  and stay out of sight** at ~14:42Z. FJ's own risk summary: geopolitical hostility plus US–China
  trade tension is "driving down stocks, emerging assets, and cryptocurrencies while pushing the
  dollar higher."
- **The Iran de-escalation leg has REVERSED.** The 08:42:57Z conditional is now reported by Reuters
  (≈12:15Z) and Modern Diplomacy (≈14:51Z) as "**no talks unless** sanctions lifted and naval blockade
  ended" / "Iran **rules out** talks". Polymarket prices **Hormuz traffic returning to normal by
  31 Dec at 0.25%.** **The single trigger stage 1 named as its main squeeze risk is priced at
  essentially zero inside the ticket's life.**
- **The macro regime is tightening, not easing.** Polymarket prices a **January Fed HIKE at 88.5%**
  (any cut 0.90%), persistent into March (62.5%). Trump is publicly calling the Fed the "most
  dangerous enemy" and demanding cuts (~14:17Z) — a live Fed-independence headline, and a reason a
  relief bounce has no macro fuel.
- **The largest recurring corporate BTC bid has stopped** (Strategy: zero BTC last week, 855,000 BTC
  unchanged, $1.17B redirected to buybacks in four weeks), and **stablecoin dry powder is absent**
  (+$24.51M for the whole week; Sharpe stablecoin supply +0.10% 7d).
- **The crowd expects a red close today** (Up-or-Down 28 Dec: UP **1.85%**) and prices a **72.5%**
  chance of a touch of **$47,500** in December — **158.8 below TP1**, and the same number as
  CoinGlass's largest resting bid wall ($11.70M, up 7.9h). Two independent instruments agree on where
  the demand is.
- **The tape itself:** BTC −2.239% on the day, **range position low** (mark 48,796.51 inside a 24h
  range of 47,659.2–50,409.2), Fear & Greed **13 EXTREME FEAR**, realized 24h liquidation skew
  **2.84× long-dominant**, aggregate perp OI **−3.67%** on the day and **−4.83%** from the 25 Dec peak.

**Against the short — stated at full strength, because a one-sided book is not a book:**
- **The crowd's distribution is WIDENING, not drifting down.** >48k decays only **79 → 64 → 60 → 59.5**
  across 28/29/30/31 Dec while >50k **rises 3.05 → 18.5 → 24 → 28**. That is a choppy two-way holiday
  week, not a clean continuation — a headwind for a directional ≤36h ticket.
- **The 49,900 falsifier is NOT priced unlikely**: **18.5%** at 29 Dec 17:00Z, **24.0%** at 30 Dec.
  Roughly one chance in five, rising. (Qualifications: point-in-time on the Binance **spot** close, not
  a touch; both resolutions fall **outside** the life; nothing is struck at 49,900.)
- **The long liquidation cascade is already SPENT.** $19.50M of BTC's $51.97M 24h total (37.5%) landed
  in the single 04:00–08:00Z block; only **$9.66M in the eight hours since**. Entering ~8h after the
  flush means the easy fuel is gone — which is exactly what the **+0.118%** OI move through the 48,920
  test says from the other side.
- **The bounce is being funded by new longs.** Binance OI **+1.64% off the 06:00Z trough**, Gate
  **+3.6%** on the day, retail long/short **1.475 → 1.753**, top-trader **1.820 → 1.858**, taker
  buy/sell flipping to **1.2104** at 14:30Z. Not a crowded-short squeeze setup (shorts are only
  **36.89%** of accounts), but the bounce has conviction behind it.
- **BTC spot ETFs bought the dip: +$141.34M** on the day; **US cash in circulation at a record $2.52T**
  with the biggest six-week jump since 2021. Both liquidity tailwinds.
- **Trump's marginal tone at the podium was de-escalatory** — "strikes were a complete success", "don't
  think more action would be necessary", "would be foolish to retaliate", "nobody was shot", plus
  Mexico offering to mediate. In a headline-driven tape with no dateable catalyst, that is the squeeze
  side, and it is the **later** evidence.
- **On a 7d/10d lookback this is a pullback inside an uptrend**: the 7d VWAP (**47,910.55**) and 10d
  VWAP (**47,477.70**) both sit **below** price. The short's VWAP case is a **24–48h case only.**
- **No carry.** Funding **+0.0031%/8h** on Aster ≈ **+0.0093%/day**, in line with every major venue
  (Sharpe average +0.0069%). ZEC's short is paid 3.2× that.

### 10.2 The clock-skew resolution, in one line

**The event sleeve's browser read CET (Europe/Paris, UTC+1) and stamped it `Z`: 13 of its 14 calendar
rows and every Round C wire stamp are one hour late.** True UTC = displayed − 1h, proven five ways —
the browser's own timezone, the sleeve's self-contradicting "(09:30 ET)" annotation, Tree News'
absolute-stamp-vs-relative-label contradiction, CoinGlass printing "Updated 16:10" at 15:10:30Z, and
**TreasuryDirect's ET auction times matching all six rows exactly under −1h** — and finished by
**watching FJ's own Dallas Fed countdown read `00:48` at browser-UTC 15:29:13.004Z** for a row it
displays as `16:30`. So: **advance goods printed at 13:30Z** (Census CB26-208: goods deficit
**$162.7B**, wholesale **+0.2%**, retail **−0.1%**); **Dallas Fed printed at 15:30Z** (general business
activity **−1.9** vs 5 fcst / 6.80 prev — a miss, but production +16 to 20.2 and new orders back
positive, so mixed and no veto); the **auctions close 16:30Z and 18:00Z today and 16:30Z/18:00Z
Tuesday** (2yr $69B, 26wk $82B, 5yr $70B, 13wk $95B, **7yr $44B**, 6wk $90B — all six still pending at
15:03:55Z); and **Cuba severed ties at 14:00:22Z, not 15:01Z** — a fact that is correct and now
corroborated by ten outlets, but which I could **not** corroborate on FinancialJuice itself. **The one
row the event sleeve got right is the FOMC minutes: 30 Dec 19:00Z, confirmed outside the life.** The
**trend** sleeve's carried calendar was UTC-correct all along.

### 10.3 The BTC OI / funding / VWAP verdict, in one line

**Funding is not out of line anywhere** (Aster **+0.0031%** vs a **+0.0069%** 36-venue average and a
+0.0100% baseline cluster; ~0.009%/day of carry for a short; Bitget −0.0029% is the only major
negative; KuCoin +0.0548% the only outlier) — **Strategy 5 is not established and there is no
dislocation to harvest.** **OI is FALLING on the day** (Sharpe tracked total **$22.08B → $21.27B**,
−3.67%; Bybit −6.11%; OKX −3.90%) so **the covering/deleveraging is largely DONE**, but it is
**modestly rebuilding off the 06:00–10:15Z troughs** on Binance (**+1.64%**) and Gate (**+3.6%**) and
the rebuild is **LONG-skewed** (retail L/S **1.475→1.753**, top-trader **1.820→1.858**) — **half** of
the market desk's named kill condition, and **not** squeeze fuel, because a squeeze needs crowded
shorts and shorts are only **36.89%** of accounts. **NO VWAP SITS ABOVE THE 49,350 STOP** (the highest
of any window is the **48h at 49,116.28**, still **233.72 below** it; the 24h/5d/venue-24h confluence
reproduces stage 1's shelf at **48,873–48,939**, and the session VWAP 48,406.72 had price sitting on
it) — so **the 23 Nov VWAP-sweep mechanism is ABSENT** at this stop, and stage 1's geometry read holds.
**But the sweep risk has moved rather than vanished:** CoinGlass's **largest single liquidation level
on the whole Binance BTC book is $30.2M of SHORT liquidations at 49,105** — **+1.30%** from the mark,
**185 above** the 48,920 reclaim high and only **245 BELOW the 49,350 stop** — with its largest
resting ask wall at **49,140** ($10.52M, up 28m) and the Aster book's largest ask at **49,184.3**
($4.51M) in the same zone, and **$62.3M more** short-liq stacked at **49,944 / 50,253 / 50,430** right
around the fund's **49,900** falsifier. **Below**, TP1 **47,659.2** is bracketed by **$36.8M** of
mapped long-liq fuel (**$16.1M at 47,780**, **$20.7M at 47,559**) plus the **$11.70M bid wall at
47,500** and the AguilaTrades 40x long's **47,110.39** liquidation — **well-fuelled**; **TP2 46,894.4
is below the lowest mapped level (47,250), in a liquidity void on this map**, with no tradeable crowd
market between the 72.5% ($47,500) and 7.75% ($42,500) strikes.

### 10.4 Any hard veto?

**YES — ONE, AND IT IS STRUCTURAL, NOT MACRO.** It is a venue fact, verified four times at four
different instants this stage, and it was **not** in stage 1's analysis: stage 1 checked the stop
against the **UP** band only (cap 49,451.8 at its 14:41:43Z index) and concluded "the bracket is
placeable as designed". **The DOWN band was never checked.**

> At the **15:33:19Z** index of **48,823.36** the ±2% `PERCENT_PRICE` floor is **47,846.89**. Therefore
> **TP1 47,659.2 is OUT OF BAND by 187.7 points** and **TP2 46,894.4 is OUT OF BAND by 952.5 points.**
> Entry + SL + TP1 are simultaneously placeable only inside a **249.48-point (0.511%)** index window
> **[48,382.35, 48,631.84]** — **and the tape has left that window to the upside.** The structural
> contradiction is that **the entry is a LIMIT at 48,800 that fills only if price rises to it, while
> TP1 is placeable only while the index is at or below 48,631.84: the rally that fills the entry is the
> same rally that evicts the target.** TP2 has been out of band at **every** snapshot this stage and
> needs the index to **fall 972 points (−1.99%)** before it is placeable at all — a **hard arithmetic
> veto** with no contradicting precedent. Separately, the **SL 49,350 is binding on the downside**
> (needs index ≥ 48,382.35), and the 14:00Z bar's **48,292.9** low and the 24h low **47,659.2** are
> both below that, so the tape has already spent time today where the stop itself would have been
> unplaceable.
>
> **What the live ZEC precedent establishes** (from stage 0's own venue reads at 14:14Z this run):
> Aster checks `PERCENT_PRICE` against the **placement-time** reference, not the eventual fill, and
> **OTOCO child legs are not re-checked at spawn** — ZEC's TP 742.94 was −5.574% vs its 786.80 fill
> (outside ±5%) yet spawned `NEW` with orderId 3047795408, because it was only −4.456% vs the
> placement-time index. **What it does NOT establish** is whether an *out-of-band-at-placement* leg is
> accepted, because no such leg was ever submitted — and testing it needs a **venue write**, which is
> out of scope for this stage. So: **TP2 = hard veto. TP1 = out of band right now, in band only for
> index ≤ 48,631.84; a live placement risk requiring either a stage-4 test or a TP raised above the
> current floor of 47,846.9 — which is above the 47,659.2 flush low the entire thesis targets.**

**Everything else is a cost or a tension, not a veto:**
- **No hard calendar veto.** Dallas Fed printed −1.9 at **15:30Z** (missed; internals strong; raw
  materials 45.8 vs a 28.2 average → mixed). The 28 Dec auctions close **16:30Z** and **18:00Z**, the
  29 Dec **7-Year $44B** closes **18:00Z** — all in-life, all secondary. Redbook **13:55Z** and
  Case-Shiller/FHFA **14:00Z** on the 29th are low impact. **FOMC minutes 30 Dec 19:00Z confirmed
  OUTSIDE.** One dated in-life catalyst **neither sleeve listed**: Polymarket's **"Israel military
  action against Lebanon on December 29?"** resolves **30 Dec 04:59Z**, ~1h59m before expiry (odds not
  captured).
- **No macro veto.** The premise is supported (§10.1); the squeeze trigger is not live.
- **No falsifier fired.** Stage 1's primary falsifier (a completed 1h close above **48,920.0** that
  holds) has **not** fired: the **14:00Z bar completed at 48,515.6**, and the 15:00Z bar is forming at
  48,768.4 with a high of **48,934.3** — a second tag, the first *through* the level, but no close
  above it. The shared falsifier (**49,900 / 50,666.6**) has not fired. The **ZEC** falsifier
  (**798.40**) has not fired either, though the 15:00Z bar's **796.66** high is 1.74 below it.
- **A timing fact, not a veto:** at 15:33:19Z the mark is **48,796.51** and the illustrative entry
  **48,800 is +0.007% away**. Stage 1's "+0.66% near-market offer" is now an **at-the-market offer** —
  price came to the entry while this stage was running, and it did so by lifting **through** the
  48,631.84 TP1 placement ceiling. **The 15:00Z bar completes at 16:00Z, which is also the funding
  settle.**

### 10.5 What the decision should take from this desk

1. The **macro premise stands** and the **squeeze trigger stage 1 feared is not live** — Iran hardened,
   Cuba escalated, Hormuz normalisation at 0.25%, January Fed hike at 88.5%.
2. **One hard veto, structural:** the ±2% band. As of 15:33:19Z the bracket as illustrated **cannot be
   placed** — TP1 is 187.7 points outside the floor and TP2 is 952.5 outside. The window that made it
   placeable was **249.48 points (0.511%)** wide and the tape left it upward. Any version of this ticket
   needs either a TP raised above **47,846.9** (which is above the 47,659.2 flush low the thesis
   targets) or a stage-4 placement test — and **TP2 46,894.4 is not placeable at any index above
   47,851.43, full stop.**
3. **The stop's real exposure is not VWAP, it is liquidation:** **$30.2M of short liquidations at
   49,105**, 245 points below the 49,350 stop and only +1.30% from the mark, with a $10.52M ask wall at
   49,140 and $4.51M at 49,184.3 in the same zone. **No VWAP sits above the stop** — the 23 Nov
   mechanism is absent in that form and present in a sharper one.
4. **The crowd is not with a clean continuation.** Its distribution is widening (50k: 3.05% → 18.5% →
   24% → 28%) and it prices the 49,900 falsifier's nearest proxy at **~1 in 5 and rising**. But it
   prices a touch of **$47,500 at 72.5%** — right under TP1 — and a **red close today at 98%**.
5. **The fuel is spent, on both sides.** Aggregate OI **−3.67%** on the day, the long-liquidation
   cascade **37.5% concentrated in one 4-hour block 8h ago**, only **$9.66M since**, and **+0.118%** of
   OI through the 48,920 test. The deleveraging has happened; what is left is a chop, which is exactly
   what the crowd's widening distribution says.
6. **Two corrections the record owes itself**, both filed above and neither a veto: the **event sleeve's
   calendar and wire stamps are +1h** (13 of 14 rows), and its **"no ZEC-specific wire"** absence is
   **wrong** (the Sapling miner poll opened today).
