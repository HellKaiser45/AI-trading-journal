# Stage 2 CLOSE-OUT (defect D1) — the KEPT TAOUSDT candidate — run 2026-12-28T1411Z

Written by the research desk, **2026-12-28T17:00Z**. Subject: the **kept and already-placed**
ticket `trades/PENDING_2026-12-28T1411Z_TAOUSDT` — TAOUSDT **SHORT LIMIT 4 @ 176.60, TP 167.16,
SL 183.50, 5x cross**, `place_at 2026-12-28T16:03:51Z`, `expire_at 2026-12-30T03:00:00Z`,
strategyId 40104507, entry orderId 612572941 resting unfilled.

**This is a POST-PLACEMENT VERIFICATION, and it is named as such.** The bracket was placed at
16:12:27.750Z and verified by the execution desk at ~16:12:32Z; the scorekeeper then booked **D1 —
MODERATE**: stage 2 had verified the *deleted* BTC candidate and never the *kept* TAO one
(`scorekeeper_grade.md` §"DEFECTS BOOKED"; `research_book.md` contains no occurrence of "TAO" or
"burn"). This document discharges stage 1b's handover list (`stage1b_candidates_trend.md` §10,
items 1–7, and this folder's `research_log.txt` "WHAT STAGE 2 MUST VERIFY" 1–7) **after the fact**.
It is not a re-order, not a re-decision, not a regrade, and it amends nothing. Had it been written
before 16:03:51Z it would have been the stage-2 input to the decision; it was not, and the record
should say so plainly.

This desk verifies. It does not decide the ticket, does not place, does not amend a level, and made
**ZERO VENUE WRITES** — every Aster call was a public market-data GET. No chart image was read, no
OCR, no pixel sampling: every number below comes from an endpoint payload or a page's own text.
Raw payloads, the verbatim browser captures and the per-call UTC ledger are in
[`stage2_data_tao/`](stage2_data_tao/): `fetch_log.txt`, `raw_browser_reads.md`,
`analysis_venue_tao.json`, `analysis_xvenue_tao.json`, `analysis_calendar_tao.json`,
`raw_subnetatlas_today_text.txt`, `raw_taostats_feature_voting_text.txt`, `news_burn_text.txt` and
~40 raw JSON/HTML payloads. **Everything is fresh (TTL=0). The 27 Dec digest was not reused as if
fresh; where a source's own stamp is older than my read, that staleness is named next to it.**

---

## 0. Clock anchors and the one-line answer

| Anchor | Value |
|---|---|
| Fetching runtime `date -u` | 2026-12-28T16:19:42.609Z |
| `GET fapi.asterdex.com/fapi/v3/time` | `serverTime 1798474782226` = 2026-12-28T16:19:42.226Z (agrees to 0.4s) |
| Browser `Intl…timeZone` / `.toISOString()` | `Europe/Paris` (CET = UTC+1) / 2026-12-28T16:24:29.816Z — re-confirmed 16:34:28.739Z (CoinGlass) and 16:35:22.472Z / 16:56:03.103Z (Tree News) |
| Close-out anchor | `serverTime 1798476887472` = 2026-12-28T16:54:47.472Z |
| Verification window covered | 16:19:42Z → 16:57:20Z (37m38s), against a ticket placed 16:12:27.750Z |

**ONE LINE: the falsifier has NOT fired, the entry has NOT filled, and the thesis's own MAIN RISK —
"this short fades a continuous structural bid" — is materially WEAKER than the record states.** The
burn is live (~1,046 TAO/day, 11,147 TAO cumulative at 27 Dec 11:21 UTC, rate still 1,800 bps), but
it is a proportional tax on subnet liquidity pools that the Foundation itself says leaves pool price
and balances unchanged, and the chain's own `TotalIssuance` accounting shows **net new TAO at exactly
3,600.0000 τ on every day from 18 Dec to 27 Dec** — the full gross emission, with no deduction. Two
independent cross-checks agree (+3,602 τ/day measured 27→28 Dec; +108,000.000 τ over 30 days on
DefiLlama = 3,600.00/day). The "net issuance cut 3,600 → 2,600/day" that reached `risk_review.md`
§3.6 is **not corroborated by any supply series I could read fresh**. And the base is distributing,
not accumulating: the ecosystem's own live network read has subnet capital flipping from +704 τ to
**−3.4K τ** overnight, regime **DEFENSIVE**, with the Musk-linked Subnet 3 (Teutonic) in its
**second consecutive day of net outflow**.

---

## 1. ITEM 6 FIRST — BAND, BOOK, TAPE, FALSIFIER, FILL (Class 1)

Item 6 is answered first because two of its sub-questions are binary and the director acts on them.

### 1a. Did the entry fill? **NO. Not at any point from 16:00Z to 16:54Z.**

Aster 1m tape, `GET /fapi/v3/klines?symbol=TAOUSDT&interval=1m` (three fetches covering
15:00Z→16:54Z; `klines_TAOUSDT_1m_1500_1601.json`, `klines_TAOUSDT_1m.json`,
`klines_TAOUSDT_1m_close.json`):

| 1m bar (UTC) | O | H | L | C | vol (TAO) | trades | takerBuy |
|---|---|---|---|---|---|---|---|
| 16:00:00 | 176.03 | 176.03 | 176.03 | 176.03 | 0.067 | 1 | 0.067 |
| 16:01 → 16:15 (15 bars) | 176.03 | 176.03 | 176.03 | 176.03 | **0.000** | **0** | 0 |
| 16:16:00 | 175.40 | 175.40 | 175.20 | 175.20 | 3.064 | 6 | **0.000** |
| 16:17:00 | 174.98 | 174.98 | 174.98 | 174.98 | 1.000 | 1 | 0.000 |
| 16:18:00 | 174.98 | 174.98 | 174.98 | 174.98 | 3.261 | 4 | 3.261 |
| 16:20 → 16:54 (35 bars) | — | **max H 175.80** | **min L 174.77** | last 175.80 | — | — | — |

- **The scorekeeper's open counterfactual (b) is CLOSED.** No wick above 176.60 exists in
  16:06–16:13Z: the window high is **176.03**, and in those thirteen minutes the venue printed
  **exactly one trade** (0.067 TAO at 176.03, in the 16:00:00Z bar) and then **nothing at all from
  16:01Z to 16:15Z**. The grader should **not** book a fill in the 16:00Z candle; the fill candle
  question does not arise.
- Cross-venue confirmation: Binance 1m 16:00Z→16:36Z (`xv_binance_klines_1m_TAOUSDT.json`) window
  high **176.34**, low 174.55 — also never 176.60. Binance 1h 16:00Z bar: O 176.08 H 176.34
  L 174.55 C 175.36.
- The entry is now **+0.50%** above the mark (176.60 vs 175.718 at 16:54:47Z), i.e. inside the
  record's ≤1% fill band, but it needs a bounce into the ceiling zone to fill.
- **Venue-tape finding worth its own line:** Aster's TAO tape is near-dead — 24h quote volume
  **$1,072,061.73 on 2,126 trades** (16:20:17Z) against Binance's **$107,715,901.46 on 806,472
  trades** (16:23:05Z) = **1.0% of Binance's volume on 0.26% of its trades**, with sixteen
  consecutive zero-trade minutes inside the placement window. The protective legs are
  `MARK_PRICE`-triggered and therefore index-driven, so they do not depend on this tape; **only the
  entry does.** A resting limit on a venue that prints once every few minutes is a materially
  different fill proposition from the same limit on the coin's main venue. Stated for the record,
  not as a complaint about the decision — the depth gate was measured on this venue, correctly.

### 1b. Has the falsifier fired? **NO.**

The falsifier as written: *"a completed 1h close above 177.66 that holds"*; stronger, *"a completed
4h close above 180.40"*.

| Bar | Venue | O | H | L | C | Status |
|---|---|---|---|---|---|---|
| **15:00Z 1h** | Aster | 175.12 | **177.89** | 175.12 | **176.12** | **COMPLETED 15:59:59.999Z — close BELOW 177.66** |
| 15:00Z 1h | Binance | 175.22 | **178.01** | 175.07 | **176.08** | completed — close BELOW |
| 16:00Z 1h | Aster | 176.03 | 176.03 | 174.77 | 175.80 @16:54Z | **FORMING, closes 17:00:00Z** |
| 12:00Z 4h | Aster | 175.68 | 177.89 | 175.12 | 176.12 | completed — close BELOW 180.40 |
| 16:00Z 4h | Aster | 176.03 | 176.03 | 174.77 | forming | closes 20:00:00Z |

- **There is no completed 1h bar after the placement moment** (16:12:27.750Z). The first one closes
  at **17:00:00Z**; at 16:54Z it stood at 175.80 and would need **+1.06% in six minutes** to close
  above 177.66.
- **The last completed 1h bar (15:00Z) WICKED THROUGH the falsifier level and closed back under
  it**: high **177.89** on Aster (178.01 on Binance), close **176.12** (176.08). The ceiling was
  pierced intrabar by 0.23 and refused. Named because it is the closest the level has come, and
  because it is exactly the distinction the falsifier's wording turns on — *close*, not *high*.
- The 1m tape dates that pierce: highs ≥176.60 at **15:28 (176.62), 15:29 (177.12), 15:30 (177.39),
  15:31 (177.89 — the max), 15:32 (177.49), 15:33 (177.12), 15:34/15:35 (177.02), 15:36 (176.89),
  15:37 (176.87)**. Every one of those minutes is **BEFORE the ticket was signed at 16:03:51Z and
  32–45 minutes before placement at 16:12:27.750Z** — so no order existed to fill, and stage 1b's
  own 15:18Z cross-check (which read the forming bar's high as 176.51) pre-dated the lift. Nothing
  was missed by the sleeve; the lift simply happened after its read.
- Historical context, so the level is not read out of context: completed 1h closes above 177.66
  exist only in the run **27 Dec 11:00Z → 28 Dec 06:00Z** (20 bars, the pre-breakdown stair). None
  since. Completed 4h closes above 180.40: last one **27 Dec 20:00Z** (C 181.80).

### 1c. Band status at the current mark — all three legs still compliant, and the binding side flipped

Aster TAOUSDT `PERCENT_PRICE ±5%` (unchanged; `exchangeInfo` read by the execution desk at 16:07Z).

| Mark instant | Mark | Band [−5%, +5%] | Entry 176.60 | TP 167.16 | SL 183.50 | Binding constraint |
|---|---|---|---|---|---|---|
| 16:12:23Z (placement, execution desk) | 175.91711515 | [167.12, 184.71] | +0.39% IN | −4.86%/-4.98% IN | +4.31% IN | TP side |
| **16:20:27Z (this desk)** | **174.87344563** | **[166.1298, 183.6171]** | +0.987% IN | −4.411% IN | **+4.933% IN — 0.117 (0.067%) of headroom** | **SL side** |
| **16:54:47Z (this desk)** | **175.71816731** | **[166.9323, 184.5041]** | +0.502% IN | −4.872% IN | +4.428% IN | TP side |

- The two arithmetic thresholds, restated: **TP 167.16 is in band only while mark ≤ 175.9579**
  (167.16/0.95); **SL 183.50 is in band only while mark ≥ 174.7619** (183.50/1.05). At 16:20:27Z the
  mark was **0.1115 above the SL floor** — the first time this cycle the *stop* side, not the target
  side, was the near constraint. It recovered by 16:54:47Z.
- **No action is implied and none was taken.** The order is already accepted and resting; the band
  binds at placement, amendment and spawn, not on a resting order. On a fill at 176.60 the spawn
  reference gives a cap of **185.43** and a floor of **167.77**, so both legs spawn in band — the
  stage-1b item-6 arithmetic re-checked and confirmed.
- Correction carried from D4: at the placement mark 175.9171 the TP is **−4.98%**, not the −4.86%
  the execution append quoted (headroom 0.039 = 0.022%). The verdict is unchanged; the number is
  restated here so the record holds the right one.

### 1d. Depth and the walking display — gate PASSES; the display has NOT pulled, it walked up

`GET /fapi/v3/depth?symbol=TAOUSDT&limit=1000`, two independent snapshots 34m20s apart:

| | 16:20:28.184Z (`lastUpdateId 732237589659`) | 16:54:48Z |
|---|---|---|
| mark | 174.87344563 | 175.71816731 |
| 1% ask ceiling / bid floor | 176.6222 / 173.1247 | 177.4753 / 173.9610 |
| **1% cumulative ASK depth** | **$689,560.09** (55 levels, 3,925.341 TAO) | **$635,243.83** (49 levels) |
| 1% cumulative BID depth | $629,716.33 (48 levels, 3,615.036 TAO) | $576,983.54 (46 levels) |
| **gate ≥ $0.5M** | **PASS, 1.38x** | **PASS, 1.27x** |
| top ask levels | 175.45 ×1,104.274 ($193,745); 176.28 ×939.406 ($165,598); 175.75 ×794.262 ($139,592); 175.27 ×283.21 ($49,638) | 176.19 ×1,099.772; 177.06 ×934.875; 176.69 ×790.108; 176.14 ×109.624 |
| top bid levels | 174.48 ×1,105.084 ($192,815); 173.69 ×939.057 ($163,105); 174.07 ×793.554 ($138,134); 174.64 ×283.174 ($49,454) | 175.33 ×1,108.443; 174.51 ×934.323; 174.96 ×790.401; 175.39 ×63.424 |
| top-4 share of the 1% side | ask **79.6%**, bid **86.3%** | ask **81.6%**, bid **87.8%** |
| residual ex-top-4 (ask) | **$140,986.97** = 28.2% of the gate | **$117,032.68** = 23.4% of the gate |

- **Answer to stage-1b item 7 / risk §3.6: the walking display has NOT pulled.** It is the same
  three signature sizes (~1,104 / ~939 / ~794 TAO) plus a ~283 TAO level, **mirrored on both sides
  of the same snapshot to within 0.1 TAO**, and it **walked up with the mark** between the two reads
  (ask 175.45→176.19, 176.28→177.06, 175.75→176.69; bid 174.48→175.33, 173.69→174.51,
  174.07→174.96) with the sizes essentially unchanged (1,104.274→1,099.772; 939.406→934.875;
  794.262→790.108). That is the fourth and fifth observation of the same behaviour (stage 1b's
  three snapshots at 15:10:46/15:11:27/15:12:09Z and its 15:18Z cross-check were the first three):
  size that reappears one level away as price approaches, on both sides at once = **a two-sided
  quoting display, not an absorbing wall**.
- **The gate as declared passes at both instants** ($689,560 and $635,244, both ≥ $500,000), so the
  amendment's condition holds post-placement and D5's "re-read AT placement" is now discharged with
  a read 42 minutes after placement as well.
- **The gate as a persistent-size rule would fail**, exactly as stage 1b named it: strip the four
  mirrored levels and the ask side is **$140,987 (16:20Z) / $117,033 (16:54Z)** = 28% / 23% of the
  gate. Calibration unchanged and still true: this ticket is 4 TAO ≈ **$703** notional, so the
  residual is **166x the ticket** at the tighter read — the finding binds the gate as a rule for
  larger size, not this trade.
- Cross-venue book check (CoinGlass orderbook heatmap, Binance perp, 16:33Z): last 175.54, bid depth
  1% below **$1.21M** (6.9K TAO), ask depth 1% above **$1.27M** (7.2K TAO), imbalance −2.4% (asks
  heavier; +7.1% five minutes earlier). Largest bid wall **173.2 ($410K)**, largest ask wall
  **177.0 ($324K)**; walls also at 177.8 ($311K), **176.6 ($313K — the ticket's own entry level)**
  and 174.6 ($317K). So on the coin's main venue there is resting supply exactly at 176.60 and a
  bid wall under the 174.00 rung.

### 1e. The base state now — the floor broke after placement

Stage 1b's base was **175.11–177.66**, ceiling refused six times, floor tagged four times
(175.24 / 175.20 / 175.11 / 175.16). **That floor gave way at ~16:16Z**, after the bracket was
placed: Aster traded 175.40 → 175.20 → 174.98 in the 16:16–16:18Z minutes, the 16:00Z 1h bar's low
is **174.77** (Binance's is **174.55**), and the mark printed **174.87344563** at 16:20:27Z —
**0.24 below the base floor**. Price has since recovered to 175.72–175.80 (16:54Z).

- This is what the short wanted, and it happened **without** the entry filling — the offer is now
  above the market rather than being lifted into.
- The 16:00Z candle's range so far (174.77–176.03) is the whole base plus a break of its floor, on
  **7.392 TAO of volume ($1,294.62)** at 16:20Z — the thinnest 1h bar in the fetched series. A floor
  breaking on almost no volume is a break, but it is not a cascade; the honest description is that
  the base has lost its downside edge on an empty tape.
- Venue-basis note, because a level in the ticket is venue-specific: the structural low stage 1b
  read as **174.00** is **174.000 on Aster** but **173.85 on Binance** (24h lows at 16:20:17Z /
  16:23:05Z) and CoinGlass' largest long-liquidation magnet *starts* at **173.9**. The first target
  rung 174.00 is therefore an Aster print, 0.09% above the coin's main-venue low.
- The 24h window on Aster: high 188.320, low 174.000, last 174.780, **−6.349%**, qvol $1,072,061.73
  (16:20:17Z). The 188.32 high is the post-spike high; the 190.57 double-top print is >24h old, as
  stage 1b already noted.

---

## 2. ITEM 1 — THE BURN (Class 5, the thesis's MAIN named risk)

### 2a. Is the burn still live? **YES — same rate, same mode, no acceleration.**

| Fact | Value | Source | Source's own stamp |
|---|---|---|---|
| Activation | V508 runtime upgrade, **20:52 UTC 16 Dec 2026** (CryptoBriefing: 20:53 UTC; ~262 TAO burned within hours) | CoinStats AI Bittensor page; CryptoBriefing | page **updated 28 Dec 2026 01:52 UTC**; article 16 Dec |
| Cumulative burned | **>10,000 TAO at 09:31 UTC on 26 Dec**; **11,147 TAO by 11:21 UTC on 27 Dec** | CoinStats, "on-chain data shows" | page updated **28 Dec 01:52 UTC** |
| Current rate | **~1,046 TAO/day** averaged over the past seven days; Foundation describes it as "about 1,000 TAO a day, not a fixed number" | CoinStats; coinranking (quoting OpenTensor via ChainCatcher) | 28 Dec 01:52 UTC; coinranking ~27 Dec |
| Mechanism status | "The rate is **still set at 1,800 basis points**, or 18% a year, and the chain is **still in burn mode rather than recycling** the TAO" | CoinStats | **28 Dec 01:52 UTC** |
| Where the TAO comes from | "a pool liquidity tax, **not from wallets or block rewards**"; an equal amount of the subnet's alpha is destroyed, so "both sides of the pool shrink together, the price and balance in the pools stay unchanged" | CoinStats; coinranking | as above |
| Foundation's own framing | "the burn **does not affect prices or anyone's balance**, since each subnet pool loses TAO and its subnet token in equal proportion. That makes the burn a long-term supply factor rather than a direct explanation for intraday selling." | CoinStats quoting OpenTensor | 28 Dec 01:52 UTC |

**So: live, unchanged at ~1,000–1,046 TAO/day, still 1,800 bps, still burn-mode not recycle-mode.
Not switched off. Not accelerating — the 7-day average (1,046) is the same figure the record carried
on 27 Dec (~1,000).** No change since 27 Dec in the *rate*; the *cumulative* moved 10,000 → 11,147
over 26→27 Dec, consistent with that rate.

### 2b. The on-chain check — and it does **not** corroborate the supply-cut claim

`bittensor.ai/explorer/stats`, read live in the browser 16:41–16:52Z, **every value block-stamped**:

- Latest finalized block **9,822,559 · 2026-12-28 16:26 UTC**.
- **Total issuance 11,880,210 τ.** Circulating 10,025,910 τ (84.39% of issued) = unstaked
  4,334,729 (36.49%) + staked on root 5,691,182 (47.90%). **In subnet pools 1,828,941 τ (15.39%)**
  — this is the bucket the liquidity tax draws from. **Held by the protocol 25,358 τ (0.21%)**,
  which the page defines verbatim as "subnet registration locks kept outside the pools, **TAO sent
  to the burn address**, crowdloan escrow, and rounding dust". Max supply 21,000,000 τ.
- Subnets **145** (block 9,822,529 · 16:20 UTC); validator keys **961** (block 9,822,549 ·
  16:24 UTC); TAO price **$174.67** (block 9,822,559 · 16:27 UTC); extrinsics 24h 107,753; active
  accounts 24h 5,641; fees 24h 15.7721 τ.
- **The decisive series.** The page's own metric **"Net new TAO per day"** is defined verbatim as:
  *"Newly minted TAO (0.5 τ a block, about 3,600 τ a day) **less the TAO taken out of supply**:
  transaction fees paid in TAO, which are burned, and the TAO recycled by subnet and root
  registrations and by key swaps. **TotalIssuance at the end of the day minus the day before**, so
  it can be lower than the emission and, on some days, below zero. … One UTC day per bar, finalized
  blocks only."* Opened as a table (30 days to 2026-12-27 UTC):

  | Day (UTC) | Net new TAO | | Day (UTC) | Net new TAO |
  |---|---|---|---|---|
  | **2026-12-27** | **3,600.0000 τ** | | 2026-12-12 | 3,585.1666 τ |
  | **2026-12-26** | **3,600.0000 τ** | | 2026-12-11 | 3,578.6514 τ |
  | **2026-12-25** | **3,600.0000 τ** | | 2026-12-10 | 3,580.6517 τ |
  | **2026-12-24** | **3,600.0000 τ** | | 2026-12-09 | 3,580.0146 τ |
  | **2026-12-23** | **3,600.0000 τ** | | 2026-12-08 | 3,579.1752 τ |
  | **2026-12-22** | **3,600.0000 τ** | | 2026-12-07 | 3,580.7747 τ |
  | **2026-12-21** | **3,600.0000 τ** | | 2026-12-06 | 3,584.7160 τ |
  | **2026-12-20** | **3,600.0000 τ** | | 2026-12-05 | 3,577.8531 τ |
  | **2026-12-19** | **3,600.0000 τ** | | 2026-12-04 | 3,576.1961 τ |
  | **2026-12-18** | **3,600.0000 τ** | | 2026-12-03 | 3,572.2782 τ |
  | 2026-12-17 | 3,596.5000 τ | | 2026-12-02 | 3,579.9603 τ |
  | **2026-12-16** ← burn live 20:52Z | 3,573.0651 τ | | 2026-12-01 | 3,581.6074 τ |
  | 2026-12-15 | 3,575.1321 τ | | 2026-11-30 | 3,581.0474 τ |
  | 2026-12-14 | 3,577.0498 τ | | 2026-11-29 | 3,583.5898 τ |
  | 2026-12-13 | 3,582.7659 τ | | 2026-11-28 | 3,581.5457 τ |

  **The burn went live 16 Dec 20:52 UTC. Every single day from 18 Dec through 27 Dec reads EXACTLY
  3,600.0000 τ — the full gross emission, with zero deduction. The pre-burn days ran slightly BELOW
  3,600 (3,572–3,585) precisely because fees and recycling were netted out.** On the chain's own
  `TotalIssuance` accounting, net supply growth did **not** fall from 3,600 to 2,600; it *rose* to a
  flat 3,600 and stayed there for the entire life of the burn.

- Two independent cross-checks of the same thing:
  1. **bittensor.ai's own two stamps**: total issuance **11,877,744.0587 τ** at the 27 Dec daily
     close → **11,880,210 τ** at 28 Dec 16:26 UTC = **+2,465.94 τ in ~16.4h = 3,602 τ/day.**
  2. **DefiLlama's Bittensor payload** (`defillama.com/unlocks` `__NEXT_DATA__`, curl'd 16:32:20Z;
     `supplyGeneratedAtSec 1798470254` = **2026-12-28T15:04:14Z**): `circSupply 11,856,392.998554`
     vs `circSupply30d 11,748,392.998554` = **+108,000.000 exactly over 30 days = +3,600.00/day.**
  3. **taostats tokenomics** (official Bittensor block explorer; page epoch `1798475863` =
     **16:37:43Z**): Circulating Supply **11,880,216**, Total Supply 21,000,000, In Circulation
     56.57%, current halving epoch "Issued This H **1,380,216**" at 0.5 τ/block, "The total issuance
     used in Taostats is taken directly from the substrate blockchain."

- **Reconciliation, stated honestly rather than smoothed.** bittensor.ai's "held by the protocol"
  bucket (25,358 τ) explicitly includes "TAO sent to the burn address", so burned TAO appears to be
  **parked in a protocol account that `TotalIssuance` still counts**, rather than removed from
  supply. That is consistent with all three series reading a flat +3,600/day, and inconsistent with
  "net issuance cut by ~28% to ~2,600/day". I **cannot** see the burn address balance itself —
  `api.taostats.io` needs a key, taostats' tokenomics page contains **zero occurrences of the string
  "burn"**, and bittensor.ai does not break the 25,358 τ bucket out — so I cannot say how much of it
  is burn-address TAO. **That is an ABSENCE and it is logged in §7.**
- One more unreconciled figure, noted not smoothed: DefiLlama's Bittensor `maxSupply` is
  **20,994,767.9985544** — 5,232 below the 21,000,000 hard cap. That is directionally consistent
  with coinranking's "the maximum supply drops below 21 million TAO", but the magnitude (5,232) does
  not match the claimed cumulative burn (~11,147). Different accounting; unexplained.

### 2c. Accumulation or distribution? **DISTRIBUTION — on a fresh live network read.**

`subnetatlas.com/today`, fetched 16:51:48Z, page's own stamp **"Live network read · 15:13 UTC"** on
**28 Dec 2026** (`raw_subnetatlas_today_text.txt`, `raw_browser_reads.md` [N]):

- **Atlas Regime: DEFENSIVE (High confidence)** — *"Capital is leaving subnets broadly — more subnets
  are being sold than bought."*
- Regime history 7d (Dec 22 → Dec 28): **RISK-ON, DEFENSIVE, DEFENSIVE, DEFENSIVE, DEFENSIVE,
  SELECTIVE, DEFENSIVE.**
- **What changed vs Dec 27:** *"The network tightened overnight SELECTIVE → DEFENSIVE. Net flow went
  from **+704 τ to −3.4K τ**, while buyers and sellers stayed close to balanced at **29 up / 68
  down**."*
- **The subnet the narrative is attached to is selling:** *"Outflow confirmed −1.8K τ — **Teutonic** —
  **Second day of selling** · Moderate outflow −1.4K τ yesterday, −1.8K τ today — the direction
  held."* Teutonic (market cap $24M) is **Subnet 3**, the subnet OpenTensor linked to Elon Musk's
  reply at **16:47 UTC on 26 Dec** — the catalyst behind the 26 Dec expansion to 190.57.
- Other outflows (mcap, net 24h flow): Kokoah $6.9M −849 τ; Hone $9.6M −832 τ; iota $22M −728 τ;
  Targon $50M −621 τ; Actual $3.9M −303 τ; Chutes $69M −284 τ; engy $36M −256 τ; Gittensor $4.9M
  −256 τ; Ingot $4.2M −247 τ; NOVA $14M −191 τ; Vanta $39M −168 τ; AdTAO $2.0M −173 τ; DaniLabs
  $2.7M −175 τ; and a long tail. Inflows are few and small: **ms.computer +388 τ** (flipped from
  −278 τ), **Liquidity +269 τ** (net-flow rank #114 → #5). 120 subnets mapped, 26 excluded for thin
  liquidity or no measured flow.
- Price and flow agree: TAO **−6.349%** on Aster, **−6.165%** on Binance, **−6.1713%** on Bybit,
  −5.53% on CoinGlass, −5.71% on taostats, −4.94% on Tree News' panel (all 16:20–16:56Z), **with
  coin-denominated OI falling on every venue that serves a history** (§3). Falling price + falling
  OI + subnet capital leaving = **deleveraging and distribution, not a burn-driven bid re-asserting.**

**Verdict on the SOL-18-Dec reload risk** (stage 1b's named fear: "if the burn-driven bid
re-asserts, the base is accumulation and the offer fills into a breakout"): **no fresh evidence
supports it today.** There is no fresh TAO wire at all (§4), the burn rate has not accelerated, the
narrative's own flagship subnet is in its second day of net outflow, the chain's supply accounting
shows no scarcity effect, and the mechanism is by its authors' description price-neutral. The risk
is not zero — a narrative bid does not need a mechanical one, and the 26 Dec expansion proves the
tape can move 14% in eight hours on a headline — but as of 16:56Z it is a **headline risk, not an
observed accumulation**.

---

## 3. ITEM 3 — OI HISTORY OFF-VENUE + FUNDING CROSS-VENUE (Class 1)

### 3a. Covering vs new shorts: **COVERING / DELEVERAGING, not new shorts.**

Aster serves no `openInterestHist` (round-1 FAIL, logged 14:30:41Z). Four substitutes were read
fresh, all direct venue APIs, all at 16:23Z:

| Venue | Series | Window | Coin OI start → end | Δ coins | Δ % |
|---|---|---|---|---|---|
| **Binance** | `/futures/data/openInterestHist` 15m ×96 | 27 Dec 16:30Z → 28 Dec 16:15Z | **219,851.978 → 211,317.708 TAO** ($40.78M → $37.12M) | **−8,534.27** | **−3.88%** |
| **Bybit** | `/v5/market/open-interest` 15m ×96 | same | 172,041.368 → 171,936.875 TAO | −104.49 | −0.06% (flat) |
| **OKX** | `/rubik/stat/contracts/open-interest-volume` 1H (ctVal 0.01 TAO) | 28 Dec 05:00Z → 16:00Z | 154,776.9 → 151,175.3 TAO | −3,601.6 | −2.33% |
| **Gate** | `/contract_stats` 15m ×48 | 28 Dec 04:30Z → 16:15Z | $19,832,000 → $19,366,202 | — | −2.35% |

Binance 4h path: 27 Dec 20:00Z **222,601.6** → 28 Dec 00:00Z 214,222.2 → 04:00Z 213,845.1 → 08:00Z
212,576.5 → 12:00Z **210,079.3** → 16:00Z **211,703.7** (a small +1,624 τ rebuild into the base).
Over the same 24h Binance price went **186.69 → 175.18 (−6.165%)**.

**Reading: price DOWN ~6% with coin OI DOWN ~4% = positions being CLOSED, not new shorts being
built.** Sharpe's own gloss on exactly this relationship, quoted from the page I read: *"open
interest rising as price falls suggests new shorts. A sharp drop in open interest during a fast move
usually marks a deleveraging flush."* OI fell → **this is a deleveraging flush**. The one
counter-signal is the last four hours on Binance (+1,624 TAO) plus the taker flip below: a little new
positioning into the 174–176 base.

Binance positioning ratios (15m ×48, 04:15/04:30Z → 16:00/16:15Z):
- `globalLongShortAccountRatio` **1.6413 → 1.6795** (peak 1.6954 at 13:30Z): retail accounts are
  long-biased and got **more** long into the fall.
- `topLongShortPositionRatio` **2.2624 → 2.2373** (peak 2.3689 at 07:30Z): top traders' books are
  long 2.2:1, easing slightly.
- `takerlongshortRatio` (buy/sell) 0.5234 (04:15Z) → **1.3935 (16:00Z)**; path 1.6752, 0.8114,
  1.4298, 1.3022, 0.7752, 0.8055, 0.9744, **1.3935**: aggressive flow turned **buy-side** in the
  last hour.
- Gate `contract_stats` at 04:30Z: `lsr_taker` **0.1275** (long_taker 9,399 vs short_taker 73,698 =
  taker flow 7.8x sell-side), `lsr_account` 1.2571, `top_lsr_size` 1.0845, long_users 484 /
  short_users 385. Over the whole 04:30–16:15Z window Gate recorded **long liquidations $650.75 and
  short liquidations $0.00** — one-sided, long-side forced closing, in absolute terms trivial.

**For the short:** a long-biased crowd (accounts 1.68, top positions 2.24, near-field liquidation
strength 76% long) below the price is *fuel*, but the move so far has been **unwinding**, not
short-building — so the down-leg has no fresh short momentum behind it, and the bounce already
visible at 16:54Z (mark 174.87 → 175.72, taker ratio 1.39) is the crowd leaning into it.

### 3b. Where TAO's leverage actually is — and a correction to the record's 0.51x

Sharpe `/futures/tao/open-interest`, page stamp **"Data last updated 2026-12-28 16:00 UTC"** (FRESH),
read 16:31Z — 22 tracked perp venues, USD notional, MEXC excluded from the total as unverified:

| Venue | OI | Share | | Venue | OI | Share |
|---|---|---|---|---|---|---|
| MEXC | $83.91M | *not in total* | | KuCoin | $8.25M | 6.5% |
| Binance | $37.14M | 29.2% | | Kraken | $3.41M | 2.7% |
| Hyperliquid | $20.74M | 16.3% | | Variational | $567.53K | 0.4% |
| Bybit | $15.21M | 12.0% | | **Aster** | **$560.87K** | **0.4%** |
| OKX | $12.24M | 9.6% | | Deribit | $539.54K | 0.4% |
| Gate.io | $9.68M | 7.6% | | Lighter / GRVT / HTX | $327.65K / $272.10K / $183.75K | 0.3/0.2/0.1% |
| WhiteBIT | $9.29M | 7.3% | | Extended / Crypto.com / Bitfinex | $104.23K / $64.65K / $45.32K | 0.1/0.1/0.0% |
| Bitget | $8.42M | 6.6% | | Pacifica / Backpack / ApeX | $39.83K / $39.14K / $2.68K | 0.0% |

**Tracked total (ex-MEXC) by session:** 19 Dec $134.97M · 20 Dec $126.84M · 21 Dec $125.09M ·
22 Dec $124.57M · 23 Dec $118.59M · 24 Dec $115.82M · 25 Dec $117.61M · **26 Dec $140.68M** ·
**27 Dec $133.92M** · **28 Dec $126.59M**. → **−4.8% on the day, −10.0% over the two sessions since
the 26 Dec spike.** Binance's own column: $42.56M → $38.99M → $37.14M. Aster's: $677.25K →
$612.70K → **$560.87K**.

- **The venue this ticket trades on holds 0.4% of TAO's tracked perp open interest.** Stage 1b's
  "OI/qvol **0.51x** = not a crowded thin book … little forced-selling fuel below 174.00" is an
  **Aster-only** statistic. Re-measured fresh it is **0.52x** (OI 3,190.3012 TAO = **$557,898.96** at
  the 16:20:27Z mark, over 24h qvol **$1,072,061.73**, OI stamp 16:18:55.538Z; 3,185.1172 TAO at
  16:48:18Z) — so the ratio is stable, but it describes 0.4% of the coin's leverage. The coin-wide
  OI picture is Binance + Hyperliquid + Bybit + OKX + Gate ≈ 75%. **This is a correction to the
  record, not a change to the ticket**, and it is the reason §4's answer differs from stage 1b's
  inference.
- Independent aggregate, different venue set: Coinperps reports TAO OI **$266.8M, −7.21% in 24h**
  (16:38Z read, page stamp 15:58 UTC). Both agree on the **direction and rough magnitude of the 24h
  fall (−4.8% / −7.2%)**; the level differs for a reason I could pin down (next bullet).
- **One-sided vs two-sided OI convention — reconciled to the dollar, so the table above is not
  misread.** Sharpe's per-venue figures are **one side** of the book; the raw venue feeds I called are
  mostly **both sides**. Dividing my raw reads by two reproduces Sharpe almost exactly:
  **Bybit** raw `openInterestValue` $30,054,993.69 ÷ 2 = **$15,027,497** vs Sharpe **$15.21M** (and
  Bybit publishes the split itself: `openInterest 171,595.739` vs `singleOpenInterest 85,797.871`,
  exactly half); **Gate** `contract_stats` `open_interest_usd` $19,366,202 ÷ 2 = **$9,683,101** vs
  Sharpe **$9.68M**; **OKX** rubik 151,175.3 τ × $175.2 = $26.5M ÷ 2 = **$13.2M** vs Sharpe
  **$12.24M**. **Binance** is the exception — its `openInterest` (211,131.249 τ = $36.99M) is already
  one-sided and matches Sharpe's **$37.14M** without halving. Coinperps' $266.8M is consistent with a
  two-sided aggregation over a wider venue set than Sharpe's one-sided $126.59M ex-MEXC. **Every Δ and
  every Δ% quoted in §3a is unaffected** — a constant factor cancels in a ratio.

### 3c. Funding cross-venue — **Aster is NOT out of line; Gate is the outlier. And the interval was mislabelled in the record.**

Direct venue reads, all fresh, each with the venue's **own** settlement interval:

| Venue | Rate | Interval | %/day | 8h-equiv | Stamp |
|---|---|---|---|---|---|
| **Aster** | **+0.003722%** | **4h** | +0.02233% | +0.00744% | 16:20:27Z (`premiumIndex`) |
| **Aster (close)** | **+0.001846%** | 4h | +0.01108% | +0.00369% | **16:54:47Z** |
| Binance | +0.005000% | 4h | +0.03000% | +0.01000% | 16:23:07Z |
| Bybit | +0.001177% | 4h (`fundingIntervalHour "4"`) | +0.00706% | +0.00235% | 16:23:09Z |
| OKX | +0.010000% | 8h | +0.03000% | +0.01000% | fundingTime 29 Dec 00:00Z |
| **Gate** | **−0.016800%** | 4h (`funding_interval 14400`) | **−0.10080%** | −0.03360% | 16:23:11Z |
| Bitget | +0.005000% | 4h | +0.03000% | +0.01000% | 16:23:12Z |

- **CORRECTION TO THE RECORD (Class 1, venue mechanics).** Stage 1b logged *"TAO funding
  +0.0050%/8h (the neutral pin; longs pay)"*. **Aster's own `GET /fapi/v1/fundingInfo` says
  `TAOUSDT fundingIntervalHours = 4`** (while `ZECUSDT` and `BTCUSDT` are 8). Binance's
  `fundingInfo` also says 4 for TAOUSDT, and Bybit/Bitget/Gate all report 4h. So the correct reading
  is **+0.0050% per 4h = +0.0300%/day ≈ +10.95%/yr**, i.e. **twice** the per-day carry the "8h"
  label implied — and it is paid **to** the short. The conclusion stage 1b drew ("a short carries no
  funding headwind") is right and now stronger; the number's unit was wrong. `nextFundingTime
  1798488000000` = **2026-12-28T20:00:00Z**, consistent with a 4h grid (00/04/08/12/16/20), which is
  the internal proof.
- **Is Aster out of line? No.** Aster +0.003722%/4h sits inside the six-venue range: below
  Binance/Bitget (+0.0050%) and OKX's 8h-equivalent (+0.0050%/4h), above Bybit (+0.001177%). The
  genuine dislocation is **Gate at −0.0168%/4h** (shorts pay longs) — a **0.1231%/day** spread vs
  Aster. That is a cross-venue carry trade, not a statement about TAO's direction, and the ticket
  lives on Aster where it collects **+0.0223%/day** (decaying to +0.0111%/day by 16:54Z as the rate
  eased).
- **The rate is easing with the bounce:** Aster +0.0050% (stage 1b, 15:18Z) → +0.003722% (16:20:27Z)
  → **+0.001846% (16:54:47Z)**. Binance's settled 4h history shows the same shape and the 27 Dec sign
  flip: 26 Dec 20:00Z +0.003864% → 27 Dec 00:00Z +0.0050% → 04:00Z +0.004747% → **08:00Z −0.00452%**
  → **12:00Z −0.004796%** → 16:00Z −0.000117% → **20:00Z +0.003705%** → 28 Dec 00:00Z +0.0050% →
  04:00Z +0.0050% → 08:00Z +0.001878% → 12:00Z +0.004759% → **16:00Z +0.0050%** (mark 176.08).
  → **TAO funding was NEGATIVE (shorts paying) through the middle of 27 Dec and has been positive
  since 27 Dec 20:00Z.** The crowded-short condition that existed during the spike has **unwound**.
- Sharpe's TAO funding page (29 venues) carries the page stamp **"Data last updated 2026-12-27
  13:00 UTC"** = ~27h stale, so it is **not** used as a fresh read; it is quoted only as the
  day-ago comparison, and it agrees with Binance's settled history: Aster −0.0017%/4h, Binance
  −0.0048%, Gate −0.0008%, Bybit −0.0003%, MEXC −0.0047%, edgeX −0.0048%, LBank −0.0049%, Kraken
  −0.0060%, Phemex −0.0398%, against HTX +0.0301% and OKX +0.0100%/8h.
- Sharpe CVD (Binance taker flow, page stamp "Data last updated 2026-12-27 00:00 UTC" = STALE):
  27 Dec buy $70.43M / sell $75.16M = **net −$4.73M**, 14-session cumulative **−$11.36M**; 26 Dec
  buy $89.52M / sell $90.36M. Direction only (sellers in control on 27 Dec), not relied on.

---

## 4. ITEM 2 — WIRES (Class 3)

### 4a. TAO-specific: **no fresh driver. Zero stories in 24h, verified twice.**

- `tree.news/coin/tao` read at **16:35:22.472Z** and again, independently, at **16:56:03.103Z**:
  **"STORIES · 24H  0"** at both. The latest TAO item is still the **27 Dec 13:21:58Z ecosystem
  digest** — *"Bittensor Ecosystem Highlights :: December 21–27, 2026 — This week, Bittensor passed
  10,000 TAO burned, less than ten days after the burn went live."* The 30-day top list is all spent
  catalysts: Coinbase TAO staking (1w, +1.44%), OpenTensor post-quantum keys (2w, −0.50%), BSCN
  post-quantum promise (3w, −2.78%).
- Tree News' own TAO perp panel at 16:56:03Z: **TAOUSDT · perp 176.06, −4.94% 24H, 24H HIGH 188.78,
  LOW 173.85, VOLUME $107.3M** (16:35:22Z read: 175.66, −5.42%, HIGH 188.78, LOW 173.85,
  VOLUME $107.2M). Feed-wide: **335 stories in the last 24 hours** (333 at the earlier read).
- **CryptoPanic could not be read: ABSENCE LOGGED.** At 16:54:57.603Z and again at 16:55:52.821Z the
  TAO story list rendered *"Panic Score (╯°□°）╯︵ ┻━┻ — Can't retrieve data. Possible maintenance.
  Please try again in a moment."* with one resource returning **HTTP 429**. Its ticker panel did
  load (TAO **$175.800001, −5.22953%**, mcap $2,062,620,313 #37, 24h vol $98,120,715, data by
  CoinGecko), as did its watchlist (BTC $48,513 −2.71%, ETH $1,542.6 −3.26%, ZEC $794.01 −2.09%,
  SOL $58.90 −2.74%, HYPE $68.42 −1.62%, XMR $388.16 −1.18%, LINK $7.45 −5.09%, total mcap $1.79T
  −0.97%). Scripted access separately blocked: `curl /news/tao/` → 0 bytes; the public API →
  Cloudflare "Attention Required!" challenge.
- **So the current unwind (190.57 → 174.00 → base → 174.77 → 175.80) still has NO fresh information
  driver** — the same finding stage 1b made at 15:22Z, re-verified 1h13m and 1h34m later. For a
  short, the absence of a driver is not neutral: it means the move is positioning-led, and §3 says
  the positioning is unwinding.

### 4b. The two-sided macro cluster, current state — **the squeeze trigger has WEAKENED**

**Cuba leg — real escalation, priced as contained.** CNBC, *"Oil futures stabilize after spike
following U.S. strike on Cuba"*, published **Mon 28 Dec 2026 6:17 AM EST = 11:17Z**, "Updated 5 Hours
Ago" (curl'd 16:43:47Z, `news_cnbc_oil_cuba.html`):
- *"Oil prices stabilized after a brief spike on Monday after the U.S. launched strikes on Cuba, as
  investors mulled the chances for a U.S.-Iran diplomatic breakthrough amid fresh attacks on oil
  assets in the Middle East."* Brent **+17c/+0.2% at $90.97**, WTI **+26c/+0.3% at $81.19**; both
  had spiked ~$1 above the prior close after Trump's Truth Social post, then returned to parity.
- Sparta Commodities (June Goh): *"Cuba being a country that has no oil production should not
  fundamentally impact oil prices. However, the strike on Cuba highlights the continued unpredictable
  geopolitical risk."* Saxo Bank (Ole Hansen): oil *"shrugged off the Cuba strike **as the U.S. said
  it is not planning further attacks**"*, and further Cuba escalation *"could prove bearish for oil
  if it draws U.S. military attention away from the Middle East."*
- Getty caption in the same piece: smoke from a Cuban navy base warehouse in Havana on 28 Dec after
  **U.S. Defense Secretary Pete Hegseth said U.S. F-35 stealth jets carried out the strikes**.
- Tree News carried **"CUBA SEVERS DIPLOMATIC TIES WITH US: RODRIGUEZ"** at 15:00:22 CET =
  **14:00:22Z** (2h old at my 16:35Z read) and Trump's *"At my direction, the United States Military
  and the United States Southern Command have launched a …"* ~9h earlier (≈07:35Z). USA Today live:
  Trump says he'll engage in diplomacy with Cuba *"for a short period"*. WSJ (via MSN): *"Oil Futures
  Fall as Market Shrugs Off U.S. Strike on Cuba."*
- Cross-asset: FXStreet 16:10Z — GBP slides as the strikes fuel **USD demand**; The National (16h) —
  *"Dollar gains and stocks falter as US strike on Cuba rattles investor sentiment"*, gold **fell more
  than 1%**; FXStreet 15:50Z — **gold below $3,600**; Economic Times liveblog — US stocks fall on
  **China chip curbs** plus Cuba; Coinperps header — **Fear & greed 12 = Extreme fear**, BTC ETFs
  **+$281.70M**, BTC $48,502 −2.79%, ETH $1,539.06 −3.68%, SOL $58.8 −3.10%, **ZEC $787.41 −2.88%**.
  Trump also said (19h, ≈21:35Z 27 Dec) he will **not** sign the Export Controls Modernization Act
  of 2026 because it *"does serious damage to our relationship with China"* — the chip-curbs story.

**Iran/Hormuz leg — the de-escalation has hardened into a rejection.** Same CNBC piece:
- *"U.S. Vice President JD Vance proposed direct talks with Iran in a message earlier this month to
  break a diplomatic stalemate and avert renewed fighting, a senior Iranian official told Reuters on
  Sunday. Tehran received a message from U.S officials three weeks ago but **there will be no
  negotiations with the U.S. unless Iran's clear demands are met**, Iranian Foreign Ministry
  spokesperson **Esmaeil Baghaei said on Monday**."*
- *"A tanker was struck by an unknown projectile 18 nautical miles northeast of Oman's Khasab, the
  United Kingdom Maritime Trade Operations said on Sunday, after **four tankers caught fire after
  hitting mines near the Strait of Hormuz on Saturday**, according to Iran's military."*
- Rystad Energy (Janiv Shah): *"Hormuz continues to be important as there are continued tanker
  strikes and **the market is pricing in a small chance of immediate resolution, pushing this well
  into the first quarter of 2027**."* Iran closed the Strait after the U.S.-Israeli attacks earlier
  this year; ~a fifth of world oil demand transited it pre-conflict.
- Same-day corroboration from the wire search (all dated within 21h of my 16:47Z search):
  Reuters/US News ~00:35Z *"Iran Says No Talks With US Unless Sanctions Lifted, Naval Blockade
  Ended"*; Around Prague ~16:10Z *"Iran Rejects U.S. Offer of Direct Talks: What Washington Proposed
  and Why Tehran Said No"*; SBS ~12:55Z *"Iran Confirms Message From US on Direct Talks, Slams Media
  Leak as Psychological Warfare"*; EnergyNow ~11:40Z *"Iran Says it Will Reply to US Response on
  Hormuz Proposal Once Review Over"*; EA WorldView ~14:40Z *"US War on Iran, Day 304: Vance and
  Bessent Seek Talks With Tehran"*; EnergyNow ~19:40Z 27 Dec *"TRUMP REJECTS PEACE PLAN"*.
  Xinhua 28 Dec yearend: diplomatic efforts and mediation continue *"alongside sporadic clashes
  between Iran and the United States in and around the Strait of Hormuz"*.

**Net for this short and for the live ZEC leg:** stage 1b read the cluster as two-sided with the
conditional Iran/Hormuz wire as *"the squeeze trigger against every short in the book, this ticket
included"*. **Fresh, that trigger has weakened, not strengthened**: Iran's public position on Monday
is *no talks* without sanctions relief and an end to the naval blockade, it has **rejected** the U.S.
offer of direct talks, tanker attacks continue in the Strait, and the market prices resolution
*"well into Q1 2027"*. The Cuba escalation is real but is being priced as contained (oil flat after
the spike, "not planning further attacks"). **What remains is a headline risk, not a scheduled one**:
an announced deal or a Hormuz reopening would hit this short and the ZEC leg simultaneously, and
nothing on the wires between 16:35Z and 16:56Z says one is imminent. Nothing here is a reason to
touch either ticket; it is the reason the squeeze scenario is priced small (§6).

---

## 5. ITEM 5 — CALENDAR IN-WINDOW (Class 2)

**Stated outright, as the manual requires: there is NO scheduled catalyst of any kind inside this
ticket's life** — from the verification moment (28 Dec ~16:20Z) to `expire_at`
**2026-12-30T03:00:00Z** (~34.6h ahead).

| Check | Result | Source + stamp |
|---|---|---|
| TAO token unlock | **NONE.** `unlockEvents: null`, `unlocksPerDay: 0`, `next24h {cliff 0, linear 0, total 0, unknownEventCount 0}`, `upcomingEvent: []`, `lastEvent: []`, `continuousYearlyPctOfFloat: 0`, `totalLocked 9,138,375`, `maxSupply 20,994,767.9985544` | DefiLlama `/unlocks` `__NEXT_DATA__`, curl'd 16:32:20Z; payload `generatedAtSec 1798470254` = **2026-12-28T15:04:14Z**, `pageClockSec` = **16:12:07Z**, Bittensor `supplyGeneratedAtSec` = **15:04:14Z** |
| TAO in the biggest upcoming unlocks | **NO** — top three are XDC Network, EigenCloud, Falcon Finance | same payload, `biggestUpcomingUnlocks` |
| Next-7-day unlock calendar | *"As of Dec 28, 2026, the largest scheduled token unlocks into circulation in the next 7 days: MemeCore (M) $20.76m on Jan 1, 2027; XDC Network (XDC) $19.91m on Jan 1, 2027; Falcon Finance (FF) $4.18m on Dec 29, 2026; Sui Foundation (SUI) $3.92m on Jan 1, 2027; Sui Foundation (SUI) $3.56m on Jan 1, 2027."* → **nothing TAO, nothing before 29 Dec** | same payload, `nextWeekUnlocksSentence` |
| Bittensor governance / BIP / vote in-window | **NONE FOUND — absence logged.** taostats "Feature Voting" (fetched 16:51:47Z) is a **product** feature-request board for the taostats *website* ("Vote for the features you want most on Taostats, or suggest your own"; top ideas "Group wallets in portfolio" 25 votes, "choose your validator on mobile" 21, "date range filter n explorer" 3) — **not chain governance, and it carries no deadline of any kind.** SubnetAtlas "What to watch today" (15:13 UTC) lists flow signals only, no dated event. A week-scoped search for a dated BIP / vote / subnet-registration event returned nothing inside the window (10 results, 8 undated). | `raw_taostats_feature_voting_text.txt`, `raw_subnetatlas_today_text.txt`, fetch ledger |
| Dated Bittensor chain events, all behind us | V508 burn activation **16 Dec 20:52 UTC**; Subtensor v501 required before **17 Dec 22:00 UTC**; post-quantum ML-DSA validator migration completed **17 Dec**; next halving **12 Dec 2029** at 15,750,000 τ (emission 0.5 → 0.25 τ/block) | CoinStats 28 Dec 01:52 UTC; taostats tokenomics 16:37:43Z; bittensorhalving.com |
| Macro prints in-window | **NONE found** between 16:20Z 28 Dec and 03:00Z 30 Dec. **FOMC minutes 30 Dec 19:00Z is OUTSIDE** the ticket's life (16h after expiry) — confirmed, unchanged from the record's 27 Dec and 28 Dec 15:21Z checks. | DefiLlama payload; record's prior Class-2 checks |
| Non-TAO items inside the horizon, for completeness | **ASTER cliff unlock ~29 Dec 22:00Z** ($873,846 = 0.089% of float) — irrelevant to TAO, lands 4h before expiry; **Falcon Finance $4.18m on 29 Dec**; Aster TAOUSDT **funding settlements 20:00Z 28 Dec / 00:00Z / 04:00Z / …** (4h grid); **1h closes 17:00Z, 18:00Z …** and the **4h close 20:00Z** — the bars the falsifier is measured on | stage 1b's Class-2 note re-verified; venue `nextFundingTime 1798488000000` = 20:00:00Z |

The absence of a scheduled catalyst is a fact for the decision, and it cuts both ways: nothing dated
can rescue the long side inside the ticket's life, and nothing dated can force the short's hand
either. What moves this ticket in-window is flow and headlines, both of which are covered above.

---

## 6. ITEM 4 — LIQUIDATION MAP BELOW 174.00 (Class 1)

**CoinGlass' forward liquidation heatmap for TAO is LOGIN-WALLED** — `coinglass.com/LiquidationHeatMap/TAO`
renders *"Display: Sign in to view the liquidation heatmap"* with "Key liquidation levels — From
price —" and "Market overview —" empty (read 16:33Z). **Not bypassed, not worked around; ABSENCE
LOGGED.** Two free substitutes were read fresh and one aggregate cross-check:

### 6a. CoinGlass `/liquidation-levels/TAO` — LIVE panel, read 16:34:28.739Z (browser UTC captured in the same call), last price 175.7

| Side | Magnet zone | Distance | Strength | Width |
|---|---|---|---|---|
| **Longs get liquidated** | **172.3 – 173.9** | **−1.40%** | **445** | 0.92% |
| Longs get liquidated | **169.9 – 171.1** | −2.93% | 268 | 0.70% |
| Longs get liquidated | **171.1 – 171.7** | −2.39% | 259 | 0.35% |
| Shorts get liquidated | **180.5 – 181.5** | +3.03% | 127 | 0.56% |
| Shorts get liquidated | **189.3 – 191.4** | +8.40% | **445** | 1.20% |
| Shorts get liquidated | 191.4 – 192.5 | +9.31% | 217 | 0.63% |

- Key open levels within ±2%: **longs 173.8 (64.4), 173.4 (68.9), 173.0 (37.0), 172.9 (51.4),
  172.8 (36.5)**; shorts 179.1 (21.8), 178.7 (12.3), **178.5 (40.4)**, 178.3 (9.7), 178.2 (13.1).
- Strength by distance (shorts · longs): 0–1% **2 · 69** | 1–2% 125 · **429** | 2–3% 213 · **479** |
  3–5% 274 · **522** | 5–10% **964** · 133. Totals shorts 1,578 / longs 1,632 / all 3,380.
- **Near-field balance ±3%: Longs 76% (977) vs Shorts 24% (307)**, with CoinGlass' own gloss:
  *"Heavier on longs: a down-move would be amplified by long liquidations · short share **−22 pts vs
  24h ago**."*
- CLLD +2,211, last turn *"▲ Bullish turn 12-25 23:38"* (CET → 22:38Z on 25 Dec, three days old),
  1 bullish turn / 0 bearish; the page's own caveat: *"CLLD moves with price, not ahead of it: in our
  backtest its turns called the next hours right about half the time."*

### 6b. Coinperps TAO liquidation heatmap — page's own stamp **"Updated 28 Dec 2026, 15:58 UTC"** (read 16:38Z; modelled on Binance + Bybit + Hyperliquid, 133 open levels, $0.18 price step, 5m candles)

- Headline: **short liquidations above $5.1M** (largest **$182.23, +3.5%, $222K**; then $184.05,
  +4.6%, $221K); **long liquidations below $1.9M** (largest **$173.68, −1.3%, $211K**; then
  $173.13 −1.6% $131K, $171.86 −2.4% $151K, $170.22 −3.3% $77K, $168.40 −4.3% $71K). Map balance
  **72% shorts**. Nearest shorts above **$178.59 (+1.5%, $44K)**; nearest longs below **$174.04
  (−1.1%, $90K)**.
- **Cumulative liquidation profile from $176.01 — this is the ladder, priced:**

  | Move | Price | Longs liquidated (cumulative) | | Move | Price | Shorts liquidated (cumulative) |
  |---|---|---|---|---|---|---|
  | −1% | $174.25 | ≈ nil | | +1% | $177.77 | ≈ nil |
  | **−2%** | **$172.49** | **$842K** | | +2% | $179.53 | $243K |
  | **−3%** | **$170.73** | **$1.3M** | | +3% | $181.29 | $821K |
  | **−5%** | **$167.21** | **$1.8M** | | **+5%** | **$184.81** | **$2.0M** |

- Realized: liquidated in 24h **$485K, 89% longs**. By exchange, 28 Dec UTC: Binance $248K (76%
  longs), OKX $84K (90% longs), Bybit $68K (70% longs), Bitget $30K (62% longs), HTX $16K (50%
  longs), Gate $5K (81% shorts), **Aster $198 (100% shorts)**. Three-month history: total $60.3M,
  **longs 88% ($52.9M)**, shorts 12% ($7.4M), daily average $685K, largest day 5 Dec $7.3M.
- Long/short 24h **44.8% long, ratio 0.81**; OI **$266.8M, −7.21% in 24h**.
- Coverage caveat, verbatim: *"TAO is the coin where the heatmap sees the least of the market. MEXC
  held about 25% of TAO perpetual open interest in October 2026 and Gate about 16%, while the three
  modelled venues (Binance, Bybit and Hyperliquid) held about a third between them. Use the heatmap
  for the structure of the levels, and **expect the true totals to be larger**."* And: *"TAO's books
  are thinner than the large caps', so a cluster of the same size moves its price further."*

### 6c. Aggregate cross-check — Sharpe market-wide liquidation heatmap, read 16:32Z

Last 24h in 4h UTC blocks, Binance + Bybit + Deribit, the **20 most liquidated coins**: BTC $54.10M
(longs $38.77M), ETH $31.55M, MAGMA $5.89M, **ZEC $4.52M (longs $2.59M / shorts $1.93M)**, HOME
$4.10M, SOL $3.91M, XRP $3.24M, DOGE $1.57M, BTW $971.98K, NEAR $868.91K, AIOT $833.11K, STRK
$828.53K, ENA $768.20K, PEPE $741.98K, BNB $715.95K, SKYAI $643.81K, RIVER $609.49K, PUMP $595.36K,
WLD $593.59K, **SUI $511.66K = the #20 cutoff**. **TAO does not appear.** Sharpe's own TAO
liquidation page (page stamp *"Data last updated 2026-12-27 14:00 UTC"* = ~27h STALE) shows 24h
Binance longs $209.01K / shorts $334.99K = $544.00K and Bybit $38.19K / $55.23K = $93.42K, and a
10-session series of $79.69K–$558.82K/day with the long share swinging 12.2%–98.6%.

### 6d. Verdict on the sleeve's "OI/qvol 0.51x = little forced-selling fuel below 174.00"

**PARTLY REFUTED, and the refutation matters — the inference was drawn from the wrong denominator.**

- The Aster ratio is real and stable (**0.52x** now, 0.51x at stage 1b), but **Aster holds 0.4% of
  TAO's tracked perp OI ($560.87K of $126.59M)** and recorded **$198** of liquidations on 28 Dec. It
  cannot speak for the coin.
- **Coin-wide, there IS long-liquidation fuel below 174.00, and it is long-side.** CoinGlass'
  **largest near-field magnet zone on either side** is longs at **172.3–173.9 (strength 445)**, with
  two more clusters at **169.9–171.1 (268)** and **171.1–171.7 (259)**; near-field ±3% strength is
  **76% long** and the short share has fallen **22 points in 24h**. Coinperps models **$842K by −2%,
  $1.3M by −3%, $1.8M by −5% ($167.21)**.
- **Mapped to the target ladder:**

  | Rung | Level | Fuel at/below it |
  |---|---|---|
  | 1 | **174.00** | the 172.3–173.9 magnet sits immediately under it (445); nearest open long level $174.04 (−1.1%, $90K); cumulative ≈ nil exactly at −1% ($174.25) |
  | 2 | **170.57** | inside the 169.9–171.1 (268) + 171.1–171.7 (259) pair; Coinperps cumulative **$1.3M by −3% ($170.73)** |
  | 3 | **167.16 (TP)** | beyond the modelled clusters: Coinperps **$1.8M by −5% ($167.21)**; CoinGlass' 3–5% band (longs 522) covers ~170.4–166.9 |
  | 4 | 166.05 | CoinGlass' 5–10% long strength is only **133** — the modelled fuel **thins out at and below the TP** |

- **Honest counterweights, all named:** (i) in absolute terms the fuel is small — 24h realized TAO
  liquidations are **$485K** on Coinperps' three modelled venues and TAO is **absent from Sharpe's
  top-20** (whose #20 is $511.66K), against BTC $54.10M and the book's own ZEC leg $4.52M; (ii) the
  models cover only **about a third** of TAO leverage (MEXC ~25% and Gate ~16% unmodelled) and are
  **estimates, not resting orders** — the coverage caveat says the true totals are larger, so the
  direction of the error is toward *more* fuel, not less; (iii) liquidation fuel is **directional** —
  it accelerates a move that has already started, it does not start one, and §3 says the move so far
  has been unwinding rather than new-short-building.
- **Net:** "little forced-selling fuel below 174.00" is **wrong as stated**. There is a real,
  long-side cluster immediately below the first rung and a second pair straddling the second rung,
  worth ~$1.3M modelled by 170.73 and ~$1.8M by the TP. It is not a cascade, and it does not thin
  out in the short's favour until below ~167. This is a **favourable** correction for a short that
  targets 167.16, obtained after placement, and it is stated as such without pretending it was known
  beforehand.

### 6e. New risk named for the record — the SL sits INSIDE the squeeze path

The short-side map is not symmetric with the long-side map, and the asymmetry is unfavourable:
- CoinGlass short-liquidation magnets: **180.5–181.5 (strength 127, +3.03%)**, then **189.3–191.4
  (strength 445, +8.40%)** and 191.4–192.5 (217). Coinperps: **$821K of short liquidations by +3%
  ($181.29)** and **$2.0M by +5% ($184.81)**, largest single short level **$182.23 ($222K, +3.5%)**.
- **The signed SL is 183.50 — above the first magnet (180.5–181.5) and below the big one
  (189.3–191.4).** So a squeeze that runs the *nearest* short magnet arrives within **1.2%** of the
  stop, and the largest short-liquidation cluster on the board sits **beyond** the stop, at the same
  prices as the 26 Dec double top (**190.57 / 189.35**). Fuel therefore exists to carry a squeeze
  *through* 183.50 and on toward 189–191.
- This is **not** an argument for moving the stop. The stop was chosen to clear the demonstrated
  sweep envelope (the 28 Dec 00:00Z print 182.90, above the last 4h lower high 180.40 and above the
  178.40 level that swept this record's own TAO long), it is director-signed, and this desk does not
  amend levels. It is stated because the record's honest sentence is now **"the stop is inside the
  squeeze path, with the largest squeeze fuel beyond it"**, not "the stop is above the danger".
  Consistent with that, the market-wide falsifier (BTC reclaim 49900 / close > 50666.6) still sits
  above the beta-implied BTC level for this stop (~51,800 at β 0.58), so the ordering stage 1b
  established is unchanged: BTC 49350-equivalent first, ZEC 812.00 second, TAO 183.50 third.

---

## 7. Class 4 — implied crowd probabilities (read because the squeeze trigger is a discrete outcome)

`gamma-api.polymarket.com/public-search`, read **16:57:00–16:57:20Z**. **No Polymarket market exists
on Bittensor or TAO** (`q=Bittensor` → `totalResults 0`; `q=TAO` → only a Counter-Strike match,
"QUINESCÊNCIA vs tao toma"). **Kalshi was not queried — absence logged.** The relevant crowd prices
are the macro ones that gate the squeeze trigger:

| Market | YES price | Volume | Read |
|---|---|---|---|
| **Strait of Hormuz traffic returns to normal by December 31?** | **0.25%** (0.0025 / 0.9975) | **$19,938,667** | the squeeze trigger, priced at ~zero inside the ticket's life |
| …by January 31, 2027? | 2.15% | $89,884 | still tiny |
| …by March 31, 2027? | 6.5% | $93,438 | |
| …by June 30, 2027? | 15.5% | $84,102 | |
| …by December 31, 2027? | 31.5% | $87,661 | |
| **US x Iran effective ceasefire continues through December 31, 2026?** | **90%** | $889,632 | status quo holds |
| …through January 15, 2027? | 61.5% | $153,762 | |
| …through January 31, 2027? | 43.5% | $251,295 | coin-flip beyond the ticket |
| **Will the U.S. invade Iran before 2027?** | **0.25%** | **$85,926,091** | the big escalation tail, priced at ~zero |
| US strike on Cuba by December 31? | 100% (settled) | $9,367,103 | it happened |
| **Will the U.S. invade Cuba in 2026?** | **5.05%** | $8,458,730 | escalation tail, small |
| Miguel Díaz-Canel out as leader of Cuba by December 31? | 4.65% | $1,724,532 | |
| …in US custody by December 31? | 1.95% | $607,945 | |
| Will 18+ / 22+ / 28+ ships transit Hormuz in the week of Dec 21? | 51% / 10% / 0.85% | $9,493 / $10,143 / $1,693 | transit still far below the ~a-fifth-of-oil norm |

**Read for this ticket:** the crowd puts **0.25%** on the Hormuz de-escalation resolving by 31 Dec
and **90%** on the U.S.–Iran effective ceasefire holding to 31 Dec, with both escalation tails small
(invade Iran 0.25%, invade Cuba 5.05%). That is a **two-sided dampener**: neither the squeeze this
short fears nor a fresh shock is priced. It agrees with the wires (§4b) and with Rystad's "small
chance of immediate resolution … well into Q1 2027". It is a crowd price on ship transits and
ceasefires, **not** on TAO, and it is not a forecast — filed as Class 4 with that limit stated.

---

## 8. Material changes to the thesis — said plainly

1. **The falsifier has NOT fired.** Last completed 1h close **176.12** (Aster, 15:00Z bar) /
   **176.08** (Binance) vs the required **>177.66**. That bar's *high* was **177.89 / 178.01** — the
   ceiling was pierced intrabar at **15:31Z** and refused. No completed 1h bar exists after the
   16:12:27.750Z placement; the first closes **17:00:00Z** and stood at 175.80 at 16:54Z. The 4h
   falsifier (>180.40) is further away still (last completed 4h close 176.12).
2. **The entry has NOT filled.** No Aster print ≥176.60 from 16:00Z through 16:54Z (window high
   **176.03**); no Binance print ≥176.60 from 16:00Z through 16:36Z (window high **176.34**). The
   scorekeeper's counterfactual (b) is **closed**: in 16:06–16:13Z the Aster tape printed **one trade
   of 0.067 TAO at 176.03** and then nothing at all from 16:01Z to 16:15Z. `executedQty` was 0 at the
   execution desk's 16:12:32Z read and no fill is evidenced on the tape since.
3. **The thesis's MAIN named risk is materially weaker than the record states.** The burn is live
   (1,800 bps, burn mode, ~1,046 τ/day, 11,147 τ cumulative at 27 Dec 11:21 UTC) but it is **a
   proportional tax on subnet liquidity pools, not a buy order** — the Foundation itself says it
   "does not affect prices or anyone's balance" — and **the chain's own `TotalIssuance` accounting
   shows net new TAO at exactly 3,600.0000 τ/day on every day from 18 Dec to 27 Dec**, corroborated
   twice (+3,602 τ/day measured across 27→28 Dec; +108,000.000 τ over 30 days on DefiLlama =
   3,600.00/day). **The "net issuance cut 3,600 → 2,600/day" carried into `risk_review.md` §3.6 is
   not corroborated by any supply series I could read fresh.** What the short is fading is a
   **two-day-old narrative bid**, not a mechanical structural one.
4. **The base is distributing, not accumulating.** SubnetAtlas' live 15:13 UTC network read:
   regime **DEFENSIVE**, subnet net flow **+704 τ → −3.4K τ** overnight, **29 up / 68 down**, and
   **Teutonic (Subnet 3, the Musk-linked subnet) in its second consecutive day of outflow**
   (−1.4K τ then −1.8K τ). Coin OI is down on every venue that serves a history while price is down
   ~6% = a deleveraging flush. The SOL-18-Dec reload shape has no fresh evidence behind it.
5. **The squeeze trigger has weakened.** Iran has **rejected** direct talks (Baghaei, Monday: no
   negotiations unless sanctions are lifted and the naval blockade ends); tanker attacks continue in
   and near the Strait; Rystad reads the market as pricing "a small chance of immediate resolution,
   pushing this well into Q1 2027"; Polymarket puts Hormuz-normal-by-31-Dec at **0.25%**. The Cuba
   leg is escalation in fact but contained in price (oil back to +0.2%/+0.3%, "not planning further
   attacks"). Residual risk is a headline, not a schedule.
6. **A number in the record was wrong and is corrected.** TAOUSDT funding is a **4h** interval on
   Aster (venue's own `fundingInfo`: `fundingIntervalHours 4`; ZEC and BTC are 8), **not 8h** as
   stage 1b logged. Correct carry to the short: **+0.0223%/day at 16:20Z, easing to +0.0111%/day at
   16:54Z** (rate +0.003722% → +0.001846%), not the +0.015%/day the "8h" label implied. **Aster is
   not out of line cross-venue** (it sits below Binance/Bitget/OKX-equivalent and above Bybit);
   **Gate at −0.0168%/4h is the outlier**, a 0.1231%/day spread. Funding flipped from negative
   (shorts paying, 27 Dec 08:00–16:00Z) to positive at 27 Dec 20:00Z — the crowded-short condition
   has unwound.
7. **"Little forced-selling fuel below 174.00" is refuted as stated.** There is a long-side magnet at
   **172.3–173.9 (strength 445, the largest near-field cluster on either side)** and a pair at
   **169.9–171.7 (268 + 259)** straddling the 170.57 rung; near-field strength is **76% long** with
   the short share **down 22 points in 24h**; Coinperps models **$842K by −2%, $1.3M by −3%, $1.8M by
   −5%**. It is small in absolute terms (24h realized $485K; TAO absent from Sharpe's top-20
   liquidated coins) and covers only ~⅓ of TAO leverage, and it thins out below ~167 — but it is
   there, on the side that helps this target ladder.
8. **New risk named: the SL is inside the squeeze path.** Short-liquidation magnets at 180.5–181.5
   (127) and **189.3–191.4 (445)** with $2.0M modelled by +5% ($184.81); the signed stop 183.50 sits
   between them, and the largest cluster coincides with the 26 Dec double top 190.57/189.35. Levels
   are **unchanged** — this desk does not amend — but the honest sentence is now "the stop is inside
   the squeeze path", not "above the danger".
9. **Band and depth are fine, and the binding side flipped once.** All three legs in band at both
   fresh marks (16:20:27Z mark 174.873 → SL +4.933% with **0.117 of headroom**, the SL side binding;
   16:54:47Z mark 175.718 → TP −4.872% binding). Thresholds: **TP needs mark ≤ 175.9579, SL needs
   mark ≥ 174.7619**; a fill at 176.60 spawns with cap 185.43 / floor 167.77, both legs in band.
   **1% ask depth $689,560 (16:20:28Z) and $635,244 (16:54:48Z), both ≥ the $0.5M gate**; the
   walking display has **not pulled** — same ~1,104/~939/~794 TAO sizes mirrored on both sides,
   walked up with the mark, top-4 concentration 79.6% → 81.6%, residual ex-display $140,987 →
   $117,033 = 28% → 23% of the gate (166x this ticket's ~$703 notional, so it does not bind here).
10. **The base floor broke after placement.** The 175.11–177.66 base lost its downside edge at
    ~16:16Z (Aster 1h low 174.77, Binance 174.55, mark 174.873 at 16:20:27Z) on an almost empty tape
    (the 16:00Z 1h bar had 7.392 TAO / $1,294.62 at 16:20Z), then recovered to 175.72–175.80 by
    16:54Z. The break is what the short wanted and it happened **without** filling the offer, so the
    ticket is now +0.50% above the market and needs a bounce into the ceiling zone to fill.
11. **No scheduled catalyst inside the ticket's life** (§5): no TAO unlock (DefiLlama fresh, payload
    stamped 15:04:14Z), no dated Bittensor governance/subnet event found, FOMC minutes 30 Dec 19:00Z
    outside by 16 hours. The in-window events that do exist are the 4h funding settlements
    (next **20:00Z**) and the candle closes the falsifier is measured on (**17:00Z, 20:00Z**).

**Nothing in this close-out requires the director to act, and nothing here is a fired falsifier.**
The two binary questions the director honours a fired falsifier on both answer **NO**. The material
change is that the ticket's own named main risk is weaker than the record said, and two of the
record's numbers (the funding interval, and "little fuel below 174.00") were wrong in directions that
happen to favour the trade — which is a reason to distrust the *process* that produced them more than
a reason to like the ticket more. That is D1's lesson, and it is why this is filed as a close-out
rather than a clean bill of health.

---

## 9. What I could not find — absences, logged not left blank

1. **No fresh (28-Dec-dated) cumulative burn counter from an on-chain source.** The newest figure is
   **11,147 TAO at 27 Dec 11:21 UTC** (~29h old at my read), from a CoinStats page updated **28 Dec
   01:52 UTC** that says it is reading on-chain data. `taostats.io/tokenomics` (official explorer,
   read 16:37:43Z) contains **zero occurrences of "burn"** and publishes no burn field;
   `taostats.io` and `/data` carry no burn counter; `api.taostats.io` needs a key; bittensor.ai does
   not break the burn address out of its 25,358 τ "held by the protocol" bucket. **The cumulative
   burn therefore remains the ecosystem's own reporting, not an on-chain audit by me** — exactly what
   stage 1b declared, and still true. What IS on-chain and audited here is the *supply* series, and
   it does not show the claimed reduction.
2. **CoinGlass' forward liquidation heatmap for TAO is login-walled** ("Sign in to view the
   liquidation heatmap", 16:33Z). Substituted with CoinGlass' free `/liquidation-levels/TAO` (live)
   and Coinperps (page stamp 15:58 UTC). `/pro/futures/LiquidationMap`, `/liquidation-maxpain` and
   `/legacy/liquidation-heatmap?coin=TAO` were identified but not read (pro/login tier).
3. **Sharpe has no forward TAO liquidation map at all** — its `/liquidation-heatmap` is market-wide
   by coin (TAO absent from the top 20) and `/futures/tao/liquidations` is *realized* liquidations
   only, on a page stamped **"Data last updated 2026-12-27 14:00 UTC"** (~27h stale). Its TAO funding
   page is stamped **27 Dec 13:00 UTC** and its CVD page **27 Dec 00:00 UTC** — all three stale, none
   used as a fresh read; the fresh funding read is my own direct six-venue API calls.
4. **CryptoPanic's TAO story list did not load** at 16:54:57Z or 16:55:52Z ("Can't retrieve data.
   Possible maintenance."; one resource HTTP 429). Scripted access blocked: `/news/tao/` → 0 bytes;
   `api/v1/posts/?currencies=TAO` → Cloudflare challenge page. Only its ticker panel was readable.
   Tree News (free tier, **5s delay**, no Headlines/court/SEC tier) was therefore the sole live wire
   source, and its feed is virtualised — scrolling past the head jumped to 18 Dec items, so the
   free-feed read covers the head of the feed only (4 items at 16:35Z, 335 stories/24h claimed).
5. **No dated Bittensor governance/subnet event in-window was found** despite checking taostats
   Feature Voting (a product board, not governance), SubnetAtlas, wutao.app/insights (JS shell, no
   data), Tree News (0 TAO stories), CryptoPanic (unavailable) and two week-scoped web searches.
   **An absence of evidence here is not evidence of absence**: Bittensor governance runs through
   Discord/X and the OpenTensor Foundation's channels, and **X is not reachable from this desk**, so
   a dated in-window vote or subnet event could exist unseen.
6. **Four burn-related articles could not be read**: `ainvest.com` "Bittensor's TAO Burn Is a Tax on
   Subnet Pools, Not a Buyback" → **0 bytes twice** (16:28:03Z, 16:44:50Z); `cryptonews.net/news/
   bittensor/` → **404**; `blockchainreporter.net` "Why Is Bittensor Up Today? TAO Burn And Musk
   Reply" → **404**; `energy-now.com` and `aroundprague.com` Iran pieces → **114 / 319 bytes**
   (blocked). `web.fetch` through the search proxy returned **len 0** for CNBC and US News and a
   **404** for Around Prague, so article bodies were read from curl'd HTML where possible. The
   ainvest headline (which makes the same "tax, not buyback" point §2 reaches independently) is
   therefore known **only from the search index** and is labelled unverified-by-page-read.
7. **No Polymarket or Kalshi market on TAO/Bittensor exists**; Kalshi was **not queried** this pass.
   Class 4 rests on Polymarket's macro markets alone, which price ship transits and ceasefires, not
   TAO.
8. **`api.llama.fi/emissions/bittensor` → "Route not found"; `api.llama.fi/protocol/bittensor` →
   636 bytes with no unlock block; `tokenomist.ai/bittensor` → 5,089-byte JS shell.** The calendar
   answer rests on DefiLlama's rendered `/unlocks` payload, which is the authoritative source for
   that question and was fresh (payload generated 15:04:14Z).
9. **`bittensorhalving.com` renders all values as "--"** client-side (42,559-byte shell) and
   `bittensor.ai/explorer/stats` returns a 5,265-byte JS shell to `curl` — both required the browser;
   the bittensor.ai browser read succeeded and is block-stamped, the halving tracker yielded nothing
   usable.
10. **Two venue-basis discrepancies, named not smoothed:** the 24h low is **174.000 on Aster** vs
    **173.85 on Binance** (and CoinGlass' largest long magnet starts at 173.9), and the 24h high is
    **188.320 on Aster** vs **188.78 on Binance/Tree News**. The ticket's first rung (174.00) and the
    structure stage 1b read are Aster-specific by ~0.09%.
11. **One figure unreconciled:** DefiLlama's Bittensor `maxSupply` 20,994,767.9985544 is 5,232 below
    the 21,000,000 cap, directionally consistent with "max supply below 21 million" but not with a
    ~11,147 τ cumulative burn. Different accounting; unexplained; not load-bearing here.
12. **One conversion is mine, not the venue's label:** OKX's
    `/rubik/stat/contracts/open-interest-volume` returns contract counts, and `ctVal = 0.01 TAO` came
    from a separate `/public/instruments` call, so OKX's 151,175.3 τ in §3a is my arithmetic. It
    reconciles with Sharpe's $12.24M only on the two-sided convention ($13.2M halved), which is
    stated in §3b rather than hidden. **No independent second source confirms the OKX series' unit**,
    so treat OKX's absolute level as the weakest of the four; its −2.33% intraday direction agrees
    with Binance (−3.88%), Bybit (−0.06%), Gate (−2.35%) and Sharpe (−4.8% on the day).
13. **Not done, declared:** no registry/trader-order read (stage 0b, D2, reference-only); no ZEC
    folder opened for write (non-goal honoured — ZEC appears here only as market context from public
    reads); no regrade of any document; no outcome grading (the entry is unfilled, there is no
    outcome to grade).

---

## 10. Handover

**To the decision desk / director:** the two binaries are NO and NO — falsifier not fired, entry not
filled — so nothing here forces an action. The material change is directional in the ticket's favour
and is stated without dressing: the thesis's main named risk (fading a continuous structural bid)
rests on a supply cut that the chain's own accounting does not show, and the ecosystem's live flow
read says distribution, not accumulation. Two of the record's numbers were wrong (the funding
interval; "little fuel below 174.00"), both in the direction that flatters the trade — which is an
argument for distrusting the process, not for liking the ticket. The one new adverse fact is that
**the signed SL 183.50 sits inside the squeeze path, with the largest short-liquidation cluster
(189.3–191.4, strength 445) beyond it**. Levels are unchanged and this desk changes none.

**Carried, still live, unchanged:** the entry is unfilled, so the **spawn-on-fill obligation** stands
— on fill, the same read must show **both** TP and SL NEW with real `orderId`s ≠ 0; if a leg fails to
spawn, immediate manual protective leg at the signed levels (TP_MARKET 167.16 / STOP_MARKET 183.50,
closePosition, MARK_PRICE, priceProtect), else close at market and record the mechanism failure. No
naked position. At `expire_at` **2026-12-30T03:00:00Z**, unfilled → pull, bare EXPIRED.

**Next stage-2 pass on this symbol should start from:** the 17:00Z and 20:00Z completed closes
against 177.66 / 180.40; whether the 174.77–175.11 broken floor now acts as the ceiling of a lower
base; whether Aster's 1% ask depth holds ≥ $0.5M or the display finally pulls; and whether any fresh
TAO wire appears (still 0 in 24h at 16:56:03Z).
