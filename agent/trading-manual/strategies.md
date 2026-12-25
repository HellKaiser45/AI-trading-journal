# Strategy families (stage 3b reference) — token-agnostic

Stage 3b reference. Every candidate ticket is classified into one family below **before** the
JEV brief. The families are written as measurable properties of the instrument and the ticket,
never as coin names: the same family is the same machine on any symbol that satisfies the screen.

The families were fitted on `agent/trading-manual/reference/trades_100pct_nolosspct.csv`
(33 addresses · 4,064 closed trades · 0 losses) and on the same rows joined to order-level data.
Numbers are the evidence, not the rule: JEV owns the decision, this file classifies it.

## The family selector (run this first)

Read three measured properties of the candidate symbol, then go down the list:

1. **venue class** — `24/7 crypto perp` (no session, oracle = index) or `session-bound perp`
   (stock / index / commodity: trades 24/7 but the oracle follows the equity or futures session,
   24/5, holiday closures, discovery bound ±2 %).
2. **1-day median range, last 10 days** (`r1d`, in %) — from `1d` klines. This sets the target.
3. **side rule** — long-only / short-only / both, and whether entries are re-posted lower
   (dip-buying) or higher (shorting up).

| # | family | venue class | r1d | side rule | target r | exit | stop | hold | concurrent |
|---|--------|-------------|-----|-----------|----------|------|------|------|------------|
| S1a | micro-tick, high-vol coin | 24/7 crypto | ≥ 8 % | long, re-enter lower | 0.50 % band | maker limit | none | min–h | 1 |
| S1b | micro-tick, mid-vol coin | 24/7 crypto | 5–12 % | long, re-enter lower | 0.84 % band | maker limit | none | 0.5–2 h | 1 |
| S1c | micro-tick, session perp | session-bound | 2–6 % | long | 1.00 % band | maker limit | wide, or none | 1–8 h | 1 |
| S1d | micro-tick, low-vol index | session-bound | 0.8–2 % | both | 0.15–0.25 % | maker limit | none | 1–3 h | 1 |
| S2 | ladder, multi-coin | 24/7 crypto | ≥ 5 % | both (79 % long) | 1.3–2.4 % rungs | maker limit | none | 3–9 h | ≤ 13 |
| S3 | dip-buy swing | 24/7 crypto | ≥ 4 % | long only | 1.0–1.2 % | maker limit | none | 1–4 h | ≤ 6 |
| S4 | short the pump | 24/7 crypto | ≥ 6 % | short only, re-enter higher | 5–15 % (med 7.8 %) | maker limit | none | 8–33 h | ≤ 6 |
| S5 | session-bound swing | session-bound | 2–6 % | both (86 % long) | 1.3–4.2 % | taker | wide 9–25 % | 5 h | ≤ 4 |
| S6 | crypto swing, tight band | 24/7 crypto | ≥ 5 % | long only | 2.4–2.6 % | taker | none | 4–12 h | ≤ 3 |
| S7 | majors short book | 24/7 crypto | any | short (89 %) | 0.8–1.0 % | mix | none | 4–8 h | ≤ 4 |
| S8 | discretionary multi-asset | both | any | both | 1.8–3.0 % | taker | sometimes | 4–6 h | ≤ 4 |

If the symbol satisfies none of these screens, the family field is `none` and the reason is
written down. JEV still decides; the record simply shows the ticket is outside the fitted set.

## S1 — micro-tick: a fixed small % of the entry, resting as a limit

*One machine, four variants by volatility and venue class.*

**Screen.** `r1d ≥ 20 × r` is the ceiling test (the observed cohort sits at 9×–22×), and
spread ≤ `r / 20`. Any hour: the loop is not session-bound.
**Build.** Entry limit (passive bid; a fill is the trade, no fill = no trade). Target
`round(entry × (1 ± r), tick)`; r = 0.50 (high-vol coin), 0.84 (mid-vol), 1.00 (session perp),
0.15–0.25 (low-vol index). No stop (S1a/b/d), or a wide 15 %-class stop in S1c.
Exit is a maker limit — 66 % of all cohort exits; in S1a 948/954, S1c 90/90.
**Re-entry.** After the exit, re-post lower (long): the cohort does it 45–79 % of the time.
**Evidence.** S1a 954 trades · median 0.50 % · median hold 5 min · y 483.8.
S1b 837 trades · median 0.84 % · 91 min · y 777.5. S1c 90 · 1.00 % · 385 min. S1d 106 · 0.18 %.
**Kills it.** A fee tier that does not pay maker (taker/taker costs 0.09 % = 18 % of a 0.50 % clip);
a trend that goes through the target (no stop); adverse selection on passive fills.

## S2 — the ladder

**Screen.** A basket of large-cap alts, each with `r1d ≥ 5 %`; one rung per coin at a time.
**Build.** Entry **taker** (282/291), exit **maker** at a rung — 1.3 %, 1.5 %, 2.0 %, 2.2 %
(the observed rungs), 1.8–3.6 % overall; no stop; hold median 6 h.
**Evidence.** 291 trades · median 1.80 % · y 527.9 · 13 coins · 79 % long.
**Kills it.** Taker entry on a 1.3 % rung (3.5 % of the rung); a trending market against a short rung.

## S3 — dip-buy swing

**Screen.** Any liquid 24/7 coin with `r1d ≥ 4 %`; the entry is a re-entry ~1 % below the last exit.
**Build.** Limit entry, target 1.0–1.2 %, no stop, exit limit, up to 6 concurrent positions.
**Evidence.** 984 trades · median 1.09 % · p90 2.04 % · hold 162 min · y 1,206.1 · 17 coins, long only.
**Kills it.** Long-only into a market-wide dump; six concurrent longs is one factor bet.

## S4 — short the pump

**Screen.** A coin that just printed a vertical move (the observed set: +20–100 % in a day).
**Build.** Short, target 5–15 % (median 7.8 %), re-enter **higher** (the only family that does),
no stop, exit limit, hold 8–33 h.
**Evidence.** 68 trades · mean 7.99 % · max 29.87 % · y 543.6 · 36 coins.
**Kills it.** The coin that keeps going: the fattest tail in the cohort.

## S5 — session-bound swing

**Screen.** Stock / index / commodity perps (`r1d` 2–6 %), traded around the US session; the
oracle follows the equity session, so gaps exist and are the risk.
**Build.** Limit or taker entry, target median 1.33 % (mean 2.15 %, p90 4.23 %), **taker exit**,
stop 9–25 % away (the only stop user in the cohort), hold ~5 h, fees at 2× standard on the
builder-deployed venue (growth mode −90 % on some markets).
**Evidence.** 259 trades · y 557.6 · 25 symbols · 86 % long.

## S6 — crypto swing, tight target band

**Screen.** Four large 24/7 coins (observed) with `r1d ≥ 5 %`; re-entry ~2–4 % below the last exit.
**Build.** Maker entry, target 2.4–2.6 % (a tight band), taker exit, no stop, hold ~8 h.
**Evidence.** 122 trades · median 2.40 % · y 263.7.

## S7 — majors short book

**Screen.** BTC/ETH-class majors, short book (89 % short), entered on strength.
**Build.** Target 0.8–1.0 % (mean 1.33 %), hold ~6 h, mixed exit, no stop.
**Evidence.** 114 trades · y 151.9 · one address.

## S8 — discretionary multi-asset

**Screen / build.** No quantised target and a taker exit: not a template to copy. Recorded so a
candidate that behaves this way is classified honestly instead of being forced into S1–S7.
**Evidence.** 239 trades · median 1.78 % · y 482.2.

## Record contract for the classification

- The family id (`S1a`…`S8`, or `none`) is written into `decision_tree.dot` (a first line
  `family: S3`) and quoted into the JEV brief with its band (`target band`, `hold`, `exit type`).
- A ticket that cites no family is legal but must say so: `family: none` plus one line of why.
- The family is evidence and classification, never a gate: it cannot remove a candidate from
  the `{LONG, SHORT}` set and it cannot replace a JEV decision.
- The numbers quoted are re-derivable from `agent/trading-manual/reference/trades_100pct_nolosspct.csv`.
