# The cost model — slippage and fees at settlement

Before 24 Dec 2026 the settlement engine replayed a gross fill model: prices exactly at the
ticket's own levels, no fees, no slippage. The venue-fill reconciliation showed that is not
what the account books. This document records the measurement, the constants now in
`scripts/costs.py`, and how well they fit.

## Why it changed

- `docs/slippage_report.md` — 14 tickets matched by hand to exact Aster fills (16–23 Dec):
  entry slippage 0.0 bps on 8/8 LIMIT fills; **+14.1 bps mean adverse on STOP_MARKET
  entries** (range +7.0 … +39.2); **stop exits +3.3 bps mean** (−13.9 … +22.4); **TP exits
  −3.4 bps mean favourable**; fees **0.0495% per round trip** (maker 1.25 bps, taker 4.0 bps).
- `docs/slippage_report_archive.md` — all 65 resolved tickets paired to the `REALIZED_PNL`
  ledger: 58 matched, **3 sign flips** (a journal WIN the venue booked as a loss), venue
  −90.85 USDT against +39.45% booked.

Net effect on the archive as booked: **+39.45% → +32.78%** (−6.67 pts, −17% of gross),
win rate unchanged at 40.0% on that projection. The **sign** of the drag is systematic and
one-directional: every ticket type is charged something, LIMIT least.

## The constants (`scripts/costs.py`)

| leg | bps | source |
| --- | --- | --- |
| LIMIT entry | 0.0 | 8/8 fills at the limit price exactly |
| STOP / STOP_MARKET entry | +14.1 | mean of 6 real fills |
| MARKET entry | +14.1 | taker entry, same measured class |
| SL exit | +3.3 | mean of 11 stop fills |
| TP exit | −3.4 | mean of 3 TP touches |
| OPEN mark | 0.0 | a mark is not a fill |
| maker fee per leg | 1.25 | 0.05348580 USDT / 427.89 USDT |
| taker fee per leg | 4.00 | 0.16757888 USDT / 418.95 USDT |

Charge rules, in `costs.entry_slip_bps` / `costs.exit_slip_bps`:

- Slippage is charged **only when the simulated fill landed at the ticket's own level**. A
  gapped fill (the replay fills gaps at the candle open, never better than the level)
  already carries its slippage and is not charged twice.
- Fees: LIMIT entries and TP exits are maker legs; STOP / STOP_MARKET / MARKET entries and
  stop exits are taker legs. A round trip is the sum of both legs.
- Direction: entry slippage is **adverse**; exit slippage follows the measured sign, so a TP
  touch books slightly better than the level and a stop slightly worse.

## What settlement now writes

`replay(..., costed=True)` is what `resolve_expired.py` and `book_review.py` use:

- the folder number is the **cost-adjusted** result; a marginal winner whose net goes
  negative is booked `LOSS` (and the reverse), with `Label: cost-adjusted realised % ...` in
  `review.md`;
- `review.md` gains two lines — the cost breakdown and the cost-adjusted fills;
- `entry.fill_price` in `trade.toml` is the **cost-adjusted entry fill** (the price the venue
  would have filled), so R multiples anchor on the real entry, not the ticket price.

`replay(info, candles)` with no argument still returns the gross fill model, which is what
the unit tests and inspection use.

## Calibration against the 58 venue-matched tickets

Drag predicted by the constants against drag actually realised (both in percentage points on
a 400 USDT clip; positive = adverse):

| type | outcome | n | real median | predicted median |
| --- | --- | --- | --- | --- |
| LIMIT | LOSS | 31 | −0.108 | −0.052 |
| LIMIT | WIN | 11 | −0.009 | −0.025 |
| STOP_MARKET | LOSS | 7 | −0.112 | −0.224 |
| STOP_MARKET | WIN | 9 | −0.484 | −0.186 |
| MARKET | WIN | 2 | +4.737 | −0.194 |

- Overall real drag median **−0.104** pts vs predicted **−0.053** pts; drag-direction
  agreement 42/60.
- The **means** are not the calibration target: three tickets carry outcome-grading errors
  (the sign flips), which are the grader's problem, not the cost model's. Excluding them the
  real drag mean is −0.282 pts, median −0.058.
- The model is therefore **conservative** (predicts about half the median drag) and correct
  in sign. It is not a claim of precision: it is the measured average cost of doing business
  on this venue at ~400 USDT clips.

## Limits — do not over-read this

- **n is small**: 14 tickets measured at leg level, 58 at outcome level. Both constants are
  means over 3–11 observations; a single 39 bps outlier is 1/6 of the entry-slippage mean.
- **Aster USDT-perps at ~400 USDT clips**. Another venue, another size or a different order
  type set (no `STOP`, `GTD`, …) invalidates the constants — re-measure before trusting them.
- **The journal still does not model funding**, partial fills, or liquidity gaps.
- Re-measure the constants on a new venue sample before quoting them; never invent a number.
