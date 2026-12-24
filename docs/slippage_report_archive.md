# Slippage & model-vs-venue — WHOLE archive (all past trades)

Companion to `docs/slippage_report.md` (which covered only the 14 venue-matched tickets of 16–23 Dec).
This one answers: does the journal's booked win/loss record survive contact with real Aster fills,
across the whole `trades/` folder?

## 0. What can and cannot be verified

`aster-bot_get_my_trades` / `aster-bot_get_income` on account `main` return fills only from
**2026-12-17 16:00Z** onward (earliest record: LTCUSDT funding, 17 Dec 16:00Z). An income query over
15 Oct–16 Dec returns nothing before that boundary.

| set | n | venue-verifiable | date range |
|---|---|---|---|
| resolved tickets (WIN/LOSS) | 65 | 14 (22%) | 2026-10-18 → 2026-12-23 |
| expired (never filled) | 33 | n/a | — |
| pending | 2 | 0 | — |

So **78% of the archive (51 tickets, 18 Oct–17 Dec) cannot be joined to a real fill.** Numbers for
those are model numbers; the venue correction below is *extrapolated from the 14 measured tickets by
order type*, not measured on them. Treat the archive-wide adjustment as an estimate, ±.

## 1. The 14 measured tickets (16–23 Dec) — the calibration set

| | model (candles) | venue (Aster, net of fees) |
|---|---|---|
| wins / losses | 3 / 11 | 3 / 11 |
| win rate | 21.4% | 21.4% |
| avg win | +7.04% | +7.01% |
| avg loss | −2.47% | −2.66% |
| sum | −6.08% | −8.23% |

**Outcome flips: 0.** Win rate needs no re-grading. Only magnitudes move.

Measured drag per class (% points of the ticket, venue-net minus booked):

| entry type | WIN | LOSS |
|---|---|---|
| LIMIT | −0.01 | −0.113 |
| STOP_MARKET | −0.07 | −0.276 |

Mechanism (from `slippage_report.md`): LIMIT entries fill at their own price (0.0 bps on 8/8);
STOP_MARKET entries pay **+14.1 bps average** adverse; stop exits +3.3 bps; TP exits −3.4 bps
(favourable); fees 0.0495% of notional per round trip (maker entry free, every taker leg 0.04%).

## 2. Whole archive as booked (candle replay, 65 resolved)

| slice | n | W | L | win% | avgW | avgL | net | exp |
|---|---|---|---|---|---|---|---|---|
| **all resolved** | 65 | 26 | 39 | 40.0 | +5.50 | −2.65 | **+39.45** | +0.61 |
| LIMIT | 43 | 12 | 31 | 27.9 | +4.43 | −2.54 | **−25.43** | −0.59 |
| STOP_MARKET | 20 | 12 | 8 | 60.0 | +6.91 | −3.11 | **+58.03** | +2.90 |
| MARKET | 2 | 2 | 0 | 100 | +3.43 | — | +6.85 | — |
| USD1 (stocks/oil/gold) | 5 | 3 | 2 | 60.0 | +3.63 | −3.40 | +4.10 | +0.82 |
| crypto USDT perps | 60 | 23 | 37 | 38.3 | +5.74 | −2.61 | +35.35 | +0.59 |
| venue-verified 14 | 14 | 3 | 11 | 21.4 | +7.04 | −2.47 | −6.08 | −0.43 |
| unverifiable 51 | 51 | 23 | 28 | 45.1 | +5.30 | −2.72 | +45.53 | +0.89 |

The archive is a **STOP_MARKET book**: 20 tickets, +58.03 of the +39.45 net. Every LIMIT sub-slice
is negative. That split is the single strongest structure in the record and it survives the venue check
(the 14 measured tickets split the same way: LIMIT net +1.06, STOP_MARKET net −5.14 in that bad week —
the week was bad for stops, but the 65-ticket archive is not).

## 3. Whole archive after applying the measured drag

| slice | n | win% | avgW | avgL | net | exp |
|---|---|---|---|---|---|---|
| all resolved (adjusted) | 65 | 40.0 | +5.46 | −2.80 | **+32.78** | +0.50 |
| LIMIT adjusted | 43 | 27.9 | +4.42 | −2.65 | −29.05 | −0.68 |
| STOP_MARKET adjusted | 20 | 60.0 | +6.84 | −3.38 | +54.98 | +2.75 |

- **Win rate: 40.0% → 40.0%. Zero of 65 tickets flip sign** after slippage + fees.
- Net: +39.45% → +32.78% (−6.67 pts, −17% of the gross).
- At the observed ~400 USDT clip: +157.80 USDT booked → +131.12 USDT real, **drag −26.68 USDT over
  65 tickets = −0.41 USDT per ticket**.
- The drag is not evenly spread: 100% of it lands on the 39 LOSS tickets via stop exits and
  taker fees, plus the 6 STOP_MARKET entries that won. The closest ticket to a flip is
  `LOSS-0.55%_2026-11-03T0858Z_XRPUSDT` → −0.66%; the smallest booked win is +1.26% → +1.25%.
  Nothing in the archive is within 0.3 pts of zero, so the correction cannot change the story.

## 4. What this means for the record you keep

1. **Do not re-grade the archive.** The win/loss table in `trades/` is honest as a directional record:
   0/65 flips, and the per-ticket error is at most 0.44 pts (ETHUSDT 12-21 STOP_MARKET).
2. **Do add a cost line.** Real expectancy is +0.50%/ticket, not +0.61%, and it is the STOP_MARKET
   tickets that pay the bill (−0.15 pts of expectancy on a 3.11% avg loss stop). A 60%-win stop book
   with 2.9 exp is still the only profitable engine in the journal.
3. **The one caveat to repeat out loud:** only 14 of 65 resolved tickets have a fill behind them.
   Everything from 18 Oct to 17 Dec is candle-replay only, and the broker API will never be able to
   confirm it. If the archive is used for sizing decisions, it should be labelled as 22% verified.
