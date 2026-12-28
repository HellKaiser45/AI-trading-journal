# Risk review — run 2026-12-28T1411Z (risk manager, stage 4)

Written 2026-12-28T16:05Z. The risk manager prices the book and the new tickets, signs the loss,
and says keep / cut / do-not-add with the reason and the number. **Zero venue writes** — read-only;
no placement, amendment, cancel, or setting change. No git commit.

## 1. Fresh venue snapshot — marks, balance, equity, positions, open orders

All reads are fresh (TTL=0, not carried from stage 0). Binance CCXT reads proxy for
public marks (Aster data is carried from the research book's 15:33Z reads and the
administrator's 15:57Z venue read). Administrator provided the fund book at 15:57Z
from Aster fapi `/fapi/v3/` (read-only, account `main`).

| Item | Value | Source | Timestamp |
|---|---|---|---|
| **NAV / equity** | **784.08541075 USDT-eq** | Administrator (Aster fapi, `get_positions` + `get_balance`) | 15:57:21Z |
| **HWM** | 784.60876397 | Administrator (peak from 0913Z book_review) | — |
| **Drawdown** | −0.52335322 USDT (−0.067%) | NAV − HWM | 15:57:21Z |
| **Fee accrued** | 0.00000000 | NAV below HWM → base zero | — |
| **BTC** last | 48,577.69 | Binance CCXT, 16:00Z 1h close | ~16:00Z |
| **BTC** 24h | −2.66%, H 50,419.29 / L 47,676.34 | Binance CCXT | ~16:00Z |
| **ZEC** last | 788.50 | Binance CCXT, 16:00Z 1h close | ~16:00Z |
| **ZEC** 24h | −2.73%, H 836.0 / L 766.6 | Binance CCXT | ~16:00Z |
| **TAO** last | 176.30 | Binance CCXT, 16:00Z 1h close | ~16:00Z |
| **TAO** 24h | −4.39%, H 188.7 / L 174.1 | Binance CCXT | ~16:00Z |
| **Aster ZEC mark** | 787.32335322 | Administrator (Aster `get_positions`) | 15:57:21Z |
| **Aster BTC mark** | ~48,577 (Binance proxy) | Binance ≈ Aster within spread | ~16:00Z |

**Positions (Aster fapi, 15:57:21Z, from Administrator):**
- ZECUSDT SHORT −1.000 @ 786.80 (fill 13:22:11.550Z), mark 787.32335322,
  uPnL −0.52335322, notional −787.32335322, IM 157.67218382,
  liquidation 1548.24870146, marginType cross, leverage 5.
- Everything else FLAT (653 zero records).

**Open orders (Aster fapi, carried from stage 0 14:12:51Z, unchanged — no writes):**
- TP 3047795408: TAKE_PROFIT_MARKET stopPrice 742.94, NEW, workingType MARK_PRICE, priceProtect true, reduceOnly true, closePosition true.
- SL 3047795409: STOP_MARKET stopPrice 812.00, NEW, workingType MARK_PRICE, priceProtect true, reduceOnly true, closePosition true.
- Both OTOCO legs spawned at fill (13:22:11.550Z), OCO mutual-cancel intact. Stage 0 verified.

**ZEC position distance to bracket (at Binance 16:00Z close 788.50):**
- Distance to SL: 812.00 − 788.50 = 23.50 (2.98%)
- Distance to TP: 788.50 − 742.94 = 45.56 (5.78%)
- Distance to falsifier (798.40): 798.40 − 788.50 = 9.90 (1.26%)
- Stop risk from fill: 812.00 − 786.80 = **25.20 USDT = 3.213% of equity** (784.09)

**Completed 1h closes since the last read (Binance, latest completed):**
- ZEC: 14:00Z 789.10 → 15:00Z 786.60 → **16:00Z 788.50**. Highest close since placement: 789.36 (Aster 13:00Z). **Falsifier 798.40 NOT fired.**
- BTC: 14:00Z 48,620.70 → 15:00Z 48,532.14 → **16:00Z 48,577.69**. Highest close since the flush: 48,620.70 (14:00Z). **Falsifier 49,900 NOT fired.**
- BTC 16:00Z bar wick: H 48,957.08 — a third tag of the 48,920 zone, but close 48,577.69 below it.
- ZEC 16:00Z bar wick: H 796.80 — 1.60 below the 798.40 falsifier, close 788.50 below it.

**Macro context at 16:00Z:**
- Falsifier (BTC close > 49,900 / > 50,666.6): **NOT fired.** Latest completed close 48,577.69.
- Wires: Cuba severed ties (14:00:22Z), Iran hardened ("no talks unless"), Hormuz normalisation at 0.25%. Risk-off supported.
- FOMC minutes 30 Dec 19:00Z outside ≤36h life.

---

## 2. ZECUSDT SHORT — KEEP / CUT verdict

**VERDICT: KEEP.** Thesis alive, falsifier unfired, both protective legs spawned working, macro supportive.

**The number: stop risk 25.20 USDT = 3.213% of equity (784.09).** This is the fund's deployed macro
budget and it is already in the book — it is not a new risk, it is the existing risk.

**Evidence:**
- Primary falsifier (1h close > 798.40 that holds): NOT fired. Highest completed 1h close is
  789.36 (Aster 13:00Z). The 16:00Z bar's 796.80 high is a wick, not a close; its close at 788.50
  is 9.90 below the falsifier. However, this is the closest the tape has come to the falsifier
  since the fill — the 16:00Z bar's 796.80 high is 1.60 below 798.40, and the Aster 15:00Z
  forming bar had H=796.66 (1.74 below). The falsifier is being pressed but has not broken.
- Shared macro falsifier (BTC close > 49,900 / > 50,666.6): NOT fired. BTC 16:00Z close 48,577.69.
- BTC 16:00Z bar wicked to 48,957.08 — a third tag of the 48,920 confluence and the first
  *through* it, but no close above. The 48,920 shelf is being tested, not reclaimed.
- Both legs spawned NEW with real orderIds (stage 0 verified 14:12:51Z): TP 3047795408 @ 742.94,
  SL 3047795409 @ 812.00. OCO mutual-cancel intact. The untested OTOCO spawn-on-fill mechanism worked.
- The position is a small loser on mark: uPnL −0.523 USDT (−0.067% of equity). Trivial.
- Funding +0.0100%/8h: the short is paid ~0.030%/day. Small carry tailwind.
- expire_at 2026-12-29T22:00:00Z: ~30h remaining. Position, not resting order, so age doesn't kill it.

**Risk to the keep:**
- The falsifier is being tested from very close range (796.66–796.80 wicks, 1.60–1.74 below 798.40).
  A single 1h bar with a close above 798.40 would fire the falsifier and require an EXPIRED±% exit
  at market — the exit price would be worse than the stop (812.00) because the falsifier is tighter
  than the stop. That is the design: the sleeve exits on the reason before the venue exits on the price.
- The BTC 48,920 shelf is also being tested (three tags: 48,920.0 at 13:00Z, 48,934.3 at 15:00Z
  forming, 48,957.08 at 16:00Z). At β 1.40, a BTC reclaim of 48,920 → 49,105 (the $30.2M short-liq
  magnet) implies ZEC moving toward ~793–800, i.e. straight at the ZEC falsifier.
- Holiday-week thin books fatten tails: the 16:00Z ZEC bar on Binance had H=796.80, L=784.80 —
  a 12-point (1.52%) range in one hour. The bracket can gap.

**Why not cut:**
- Cutting a position whose falsifier has not fired is the record's most expensive error family:
  exiting on a wick that reverses pays twice (the exit loss + the missed reversal). The falsifier
  is a close-based rule for exactly this reason.
- The macro premise has *strengthened* since placement: Cuba severed diplomatic ties (14:00:22Z),
  Iran hardened to "no talks unless sanctions lifted" (Reuter's ≈12:15Z), January Fed hike at
  88.5% crowd probability, Strategy stopped buying BTC.
- The one real counterweight (BTC spot ETF +$141.34M inflow, record $2.52T cash in circulation)
  has not produced a close above 49,900 — it produced a wick to 48,957 that closed at 48,577.

**The signed loss: 25.20 USDT (3.213%).** I sign it. It is already deployed, the falsifier is the
named exit, and neither falsifier has fired.

---

## 3. TAOUSDT SHORT — priced verdict

**VERDICT: ALLOW.** The one genuine independent edge on the venue. r(TAO,BTC) 0.25, r(TAO,ZEC) 0.22 —
it is not the ZEC bet again and the stops are different events.

### 3.1 The ticket, as priced

| Field | Value |
|---|---|
| Symbol | TAOUSDT |
| Side | SHORT |
| Entry type | LIMIT |
| Entry price | 176.60 |
| Stop loss | 183.50 |
| Take profit | 167.16 (R:R 1.37); interior shelf 170.57 (R:R 0.87) |
| Leverage | 5x cross |
| **Size** | **4 TAO** |
| Notional | 706.40 USDT |
| Initial margin | 141.28 USDT |
| Falsifier | 1h close > 177.66 that holds |
| expire_at | 2026-12-30T03:00:00Z |

### 3.2 Stop risk — the number

| Scenario | Calculation | USDT | % of equity (784.09) |
|---|---|---|---|
| **Normal stop-out at 183.50** | (183.50 − 176.60) × 4 | **27.60** | **3.52%** |
| Gap tail +10% (stop fills at 201.85) | (201.85 − 176.60) × 4 | 101.00 | 12.88% |
| Gap tail +20% (stop fills at 220.20) | (220.20 − 176.60) × 4 | 174.40 | 22.24% |

The gap-tail numbers are holiday-week estimates. TAO's 1h ATR is ~1.89 (1.07% of 176.60), and
the 16:00Z bar range was 2.90 (1.64%) — normal for this volatility environment. A +10% gap would
require a ~6-bar ATR event; +20% would be a structural break (exchange halt, delisting, protocol
incident). Both are tails, not central cases.

### 3.3 Margin after

| Component | USDT |
|---|---|
| ZEC initial margin (5x, notional ~787.32) | 157.46 |
| TAO initial margin (5x, notional 706.40) | 141.28 |
| **Combined margin** | **298.74** |
| Available after both positions | 784.09 − 298.74 = **485.35** |
| Margin utilisation | 298.74 / 784.09 = **38.1%** |

Well within limits. Both positions on cross margin; the multi-asset collateral pool (700 USDC +
38.95 USD1 + 84.31 USDF) provides ample cushion above the IM.

### 3.4 Concentration with the live ZEC leg

| Metric | Value |
|---|---|
| r(TAO, BTC) 1h returns, 48h | 0.25 |
| r(TAO, ZEC) 1h returns, 48h | **0.22** |
| β(TAO ~ BTC) | 0.58 |
| Combined ZEC+TAO notional | 787.32 + 706.40 = **1,493.72** |
| Combined notional / equity | 1.91× |
| **Combined stop risk (normal)** | 25.20 + 27.60 = **52.80 USDT = 6.73% of equity** |
| Combined gap +10% | ~153 USDT = 19.5% |
| Combined gap +20% | ~276 USDT = 35.2% |

**The stop-event ordering makes this a genuine two-ticket book, not one bet:**

- TAO SL 183.50 (+3.91% from 176.60 entry) at β 0.58 implies BTC ~51,800 — **above the fund's
  macro falsifier (close > 50,666.6)**.
- ZEC SL 812.00 (+3.20% from 786.80 fill) at β 1.40 implies BTC ~49,670–49,713.
- Both ZEC and BTC-stops (the round-1 candidate's 49,350) die in the same BTC rally; TAO's stop
  requires a further +4.2% BTC move beyond the ZEC stop's implied level.

Three stops, three ordered events. r² = 0.05 means the beta-implied BTC level is an estimate, not
a certainty, but the direction is clear: the TAO stop is a genuinely separate event from the ZEC stop,
not a clone.

### 3.5 The band — placement condition

TAOUSDT PERCENT_PRICE: ±5% (multiplierUp 1.05, multiplierDown 0.95).

At Binance 16:00Z close 176.30 (mark proxy):
- Cap: 176.30 × 1.05 = 185.12. SL 183.50 **in band** at +4.08%, headroom 0.88%.
- Floor: 176.30 × 0.95 = 167.49. TP 167.16 **marginally out by 0.33 points (−5.24%)**.

| Condition | Threshold | Current | Status |
|---|---|---|---|
| SL band: mark ≥ SL/1.05 | mark ≥ 174.76 | 176.30 | ✅ PASS (headroom 0.87%) |
| TP band: mark ≤ TP/0.95 | mark ≤ 175.96 | 176.30 | ❌ MARGINAL FAIL (mark 0.34 above ceiling) |

**The TP is 0.33 points (0.19%) outside the ±5% down-band at the current mark.** This is not the
hard structural veto that killed BTC — it is a marginal, mark-sensitive condition. If the mark
falls 0.34 points to 175.96 or below before placement, the TP is in band. At a placement mark of
176.60 (the entry fill), the floor would be 167.77 and the TP 167.16 would be out by 0.61 points.

**HOWEVER — the ZEC precedent (stage 0, this run) establishes that Aster evaluates PERCENT_PRICE
against the placement-time reference, not the fill, and that OTOCO child legs are not re-checked
at spawn.** At placement time (order submission, not fill), the mark is the current spot. The
placement should be timed when TAO is at or below ~175.96 — a 0.19% move from 176.30, which
is within normal 1h noise. If the tape is at 176.30 and drifting lower (the 16:00Z bar closed
at 176.30 after a 178.10 wick rejection of the base ceiling), the window is open.

**Risk manager's instruction:** placement only when mark ≤ 175.96. If the mark rises above that
before the LIMIT is submitted, hold the ticket until a dip brings it back into the band window.
This is a soft constraint, not a hard veto.

### 3.6 The burn risk — priced, not hidden

Bittensor burns ~1,000 TAO/day from subnet pools (~$176k/day at current price). >10,000 TAO
burned by 27 Dec. This is a **continuous structural bid** and the driver of the 26 Dec spike to
190.57. The short is fading a live, ongoing bid.

**How it is priced in the stop:**
- The burn is a persistent bid, not a sudden event — it cannot gap through a stop the way a
  de-escalation wire can.
- The 183.50 stop sits above the demonstrated sweep envelope (182.90 on 28 Dec 00:00Z, 180.40
  last 4h lower high) and above the 178.40 level that swept this record's TAO long.
- A burn-driven breakout would have to clear the six-times-refused 177.66 base ceiling first,
  then the 180.40 structural level, then 182.90, then the stop at 183.50 — a layered defence.
- The falsifier (1h close > 177.66) exits on the reason at least 5.84 before the stop exits on
  the price, saving 5.84 × 4 = 23.36 USDT (2.98% equity) vs. waiting for the stop.

### 3.7 The base state at 16:00Z — falsifier check

TAO 16:00Z bar (Binance): O 175.30, H **178.10**, L 175.20, C **176.30**.

The 16:00Z bar **wicked through the 177.66 base ceiling** (high 178.10, +0.44 above) but
**closed at 176.30, inside the base**. This is the seventh ceiling tag and the seventh refusal
— a wick, not a close. **Falsifier (1h close > 177.66) NOT fired.**

The base is now ~8h old (09:00Z–16:00Z) with seven ceiling refusals at: 176.85, 177.66, 176.64,
177.66, 176.57, 176.51, and now 178.10 (close 176.30). The floor has been tagged at 175.24,
175.20, 175.11, 175.16 and the 16:00Z low of 175.20. The base is compressing — seven refusals
at the top, five tags of the bottom, and it is due to resolve.

### 3.8 Why not a larger size

At 5 TAO (~$880 notional):
- Stop risk: 34.50 USDT (4.40%)
- Combined ZEC+TAO: 59.70 USDT (7.61%)
- Margin: 176.50 + 157.46 = 333.96 (42.6% utilisation)

At 6 TAO (~$1,058 notional):
- Stop risk: 41.40 USDT (5.28%)
- Combined: 66.60 USDT (8.49%)
- Margin: 211.68 + 157.46 = 369.14 (47.1% utilisation)

**4 TAO is the right size.** It keeps combined stop risk under 7% (the fund's implicit single-ticket
cap from the ZEC leg's 3.2% stand-alone), leaves >60% of equity available, and respects the
~$190k persistent ask depth (at ~$706 notional, the residual is ~270× the ticket — the walking
display is not a constraint at this size).

---

## 4. BTCUSDT SHORT — priced verdict

**VERDICT: DO-NOT-ALLOW.** Hard structural veto from the ±2% PERCENT_PRICE band. As an addition,
it is the same macro bet as the live ZEC leg (r 0.747, stops one event). The band veto cannot
be solved at a placeable TP without gutting the thesis.

### 4.1 The band veto — measured, not theoretical

The research book measured the bracket at five instants across 55 minutes (14:54Z → 15:49Z).
The ±2% band requires all three legs to sit inside [0.98 × ref, 1.02 × ref]:

| Leg | Needs ref in | At Binance 16:00Z close 48,577.69 | Status |
|---|---|---|---|
| ENTRY 48,800 | [47,843.14, 49,795.92] | +0.46% | ✅ |
| SL 49,350 | ≥ 48,382.35 | +1.59% | ✅ |
| **TP1 47,659.2** | **≤ 48,631.84** | **−1.89%** | **✅ IN BAND (floor 47,606.14)** |
| **TP2 46,894.4** | **≤ 47,851.43** | **−3.47%** | **❌ OUT (726.26 pts below floor)** |

At the 16:00Z close of 48,577.69, the floor is 47,606.14. TP1 at 47,659.2 is in band by
53.06 points (0.11%). **TP2 at 46,894.4 is OUT by 726.26 points (1.50%).**

**The structural contradiction (research book §7a, verified five times):**

The bracket [entry + SL + TP1] is simultaneously placeable only inside the index window
**[48,382.35, 48,631.84] = 249.48 points wide = 0.511% of the index.** The entry is a LIMIT
at 48,800 that fills only if price RISES to it, but TP1 is placeable only while the reference
price is ≤ 48,631.84. **The rally that fills the entry is the same rally that pushes TP1 out
of the band.** At 15:33Z the index was 48,823.36 and TP1 was out by 187.7 points. At 16:00Z
the close is 48,577.69 and TP1 is barely in band (53 points of headroom).

**This is not a hypothetical — it moved in and out of band three times in one hour while the
research desk measured it:**

| UTC | Index | Floor | TP1 status |
|---|---|---|---|
| 14:54Z | 48,474.62 | 47,505.13 | ✅ IN (+154 pts headroom) |
| 15:33Z | 48,823.36 | 47,846.89 | ❌ OUT (−188 pts) |
| 15:49Z | 48,631.58 | 47,659.00 | ✅ IN (+0.2 pts) |
| **16:00Z** | **48,577.69** | **47,606.14** | **✅ IN (+53 pts)** |

**Any version of this ticket with the flush low as target is structurally unplaceable except in
a 0.511% window.** TP2 46,894.4 is not placeable at any index above 47,851.43 — **hard
arithmetic veto, no contradicting precedent.**

### 4.2 Can it be solved?

| Solution | Cost |
|---|---|
| Raise TP to ≥47,606.14 (the current floor) | TP is **above** the 47,659.2 flush low the entire thesis targets. The first tradeable level above the band-floor is ~47,780 (the $16.1M long-liq cluster), which gives R:R ~1.06 at 48,800/49,350 — below the record's worst winning ticket (1.13). |
| Lower entry to ~48,000 | Entry −1.19% from current = a deep offer that the record fills 36–40% (n=10–11) and misses while the move runs (ZEC 28 Oct / 14 Dec / 27 Dec, 0/3). The ≤1% band fills 95.2%. |
| Use a tighter stop | The $30.2M short-liq magnet at 49,105 is 245 below 49,350. A tighter stop sits inside the blast radius of the book's largest liquidation magnet (the 23 Nov VWAP-sweep defect, relocated to liquidation levels). |
| Drop TP2 entirely, run one target | TP1 47,659.2 is in band at 48,577.69 with 53 points of headroom. Any rally toward the 48,800 entry reduces that headroom toward zero. The bracket is placeable only during brief dips below 48,631.84. |
| Wait for a dip below 48,631.84, place, then hope | Turns a structural constraint into a timing gamble. The bracket can go out of band between placement and fill. |

**None of these solutions produce a bracket I would sign.** The ±2% band is the same structural
kill that vetoed SOL, ETH, ASTER, BNB, and NEAR this cycle. BTC's only difference is that its
band is tighter (±2% vs ±3–5%) and its thesis targets a level (47,659.2) that is farther below
the placement mark than the band allows.

### 4.3 Concentration — the addition case

| Scenario | Combined stop risk | % of equity |
|---|---|---|
| ZEC alone (live) | 25.20 | 3.21% |
| ZEC + BTC 0.010 (488 notional) | 25.20 + 5.50 = 30.70 | 3.91% |
| ZEC + BTC 0.020 (976 notional) | 25.20 + 11.00 = 36.20 | 4.62% |

r(BTC,ZEC) = 0.747, β(ZEC~BTC) = 1.40. Both stops die in the same BTC rally: the ZEC SL at
812.00 implies BTC ~49,670–49,713 at β 1.40; the BTC SL at 49,350 dies ~0.7% earlier. **This
is the 23 Dec BTC+BNB geometry (−3.88% combined in one 24 Dec 05:00Z bar), reproduced on the
macro anchor, with the shared squeeze trigger hitting both legs at once.**

The learning pass is explicit: "Two correlated post-squeeze shorts died in one impulse = ONE bet,
not two." Adding a BTC short to the live ZEC short violates the single most expensive lesson in
the record.

### 4.4 The substitution case — separate from my verdict

If the director wants to transfer the macro budget from ZEC to BTC:
- BTC has **12× better exit depth** ($30.62M/$27.38M within 1% vs ZEC's $3.16M/$2.74M) and
  **45× tighter spread** (0.0002% vs 0.0089%) — in holiday-week conditions where leaving at
  your own price is the binding constraint.
- BTC's structural stop is the tightest in the set (ATR1h 0.80% vs ZEC 1.36%).
- The stop and the fund's falsifier live on the same chart — the macro view is explicit rather
  than inherited through a 1.40 beta.

But the band veto means the substitution would need a TP at or above the current floor (~47,606),
not at the flush low 47,659.2 — and the thesis needs a TP below the flush low to have positive
expectancy. **A substitution that cannot place the target is not a substitution — it's a
different trade, and it is not the one the sleeve proposed.**

**My answer on substitution: the director chairs it, not me. I veto the addition; the substitution
is a separate sizing call with a band problem the director must solve or accept.**

---

## 5. The honest answer to "2 more"

**The honest answer is ONE ticket, not two.**

| Ticket | Verdict | Reason |
|---|---|---|
| TAOUSDT SHORT | **ALLOW** — 4 TAO, stop risk 27.60 USDT (3.52%) | Genuine independent edge: r=0.25 vs BTC, r=0.22 vs ZEC, own structure, six-times-refused base, band-passable (marginal on TP), gate-passing at 4 TAO. Untried on this record (n=4 all longs), so the record gives no support and no veto. |
| BTCUSDT SHORT | **DO-NOT-ALLOW** | Hard structural veto: the ±2% band makes the bracket unplaceable except in a 0.511% index window [48,382.35, 48,631.84], which the tape enters and leaves repeatedly. The LIMIT entry at 48,800 fills only in a rally that simultaneously evicts the target. As an addition: same macro bet as the live ZEC leg (r=0.747, stops one event = the 23 Dec one-bar-kill shape). The band veto cannot be solved without gutting the thesis. |

**The combined book with both ZEC + TAO:**

| Metric | Value |
|---|---|
| Total notional | 787.32 + 706.40 = **1,493.72 USDT** |
| Total initial margin | 157.46 + 141.28 = **298.74 USDT** |
| Total stop risk (normal) | 25.20 + 27.60 = **52.80 USDT = 6.73% of equity** |
| Total stop risk gap +10% | ~153 USDT = 19.5% |
| Available equity after margin | **485.35 USDT (61.9%)** |
| Correlation between positions | r = 0.22 (minimal overlap) |
| Stop-event ordering | TAO dies at BTC ~51,800, ZEC at BTC ~49,700 — separate events |

**What a priced absence looks like:** the round-1 BTC candidate is a same-bet clone of the live
ZEC leg AND carries a band veto the research desk verified at five instants. The record's 23 Dec
lesson prices a second correlated macro short at −3.88% combined. **The honest supply of
independent edges this cycle is ONE.** Forcing a second through a band veto and a concentration
warning to fill a quota of two is a bad process — the learning pass's own rule (§3): the
scorekeeper grades forced trades worse than honest absence.

---

## 6. Non-goals honoured

- **Zero venue writes** — read-only; no placement, amendment, cancel, or setting change.
- **No level amendment to the live ZEC ticket** — the ZEC bracket (TP 742.94 / SL 812.00) stands
  as placed.
- **No git commit/push.**
- **Terminal folders untouched.**
- **The ZEC IDEA folder is not re-opened** — it is PENDING, the position is live, and the ticket
  is unchanged.
- **TAO and BTC IDEA folders not renamed** — that is stage 5's last write, after the director
  chairs the decision.

---

## 7. Handover to the director

| Question | Answer |
|---|---|
| ZEC keep or cut? | **KEEP.** Stop risk 25.20 USDT (3.21%). |
| TAO allow or not? | **ALLOW — 4 TAO.** Stop risk 27.60 USDT (3.52%). |
| BTC allow or not? | **DO-NOT-ALLOW.** ±2% band veto + same-bet concentration. |
| Two more or one? | **ONE.** TAO is the only independent edge. BTC is a priced absence. |
| Total macro risk if both ZEC+TAO | **52.80 USDT = 6.73% of equity (normal).** |