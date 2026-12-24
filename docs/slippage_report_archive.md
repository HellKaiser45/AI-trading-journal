# Archive vs venue — model vs real Aster fills (whole journal, 18 Oct – 23 Dec 2026)

**Supersedes the earlier version of this file.** The previous report claimed only 14 of 65
resolved tickets were venue-verifiable. That was wrong: it was an artefact of my own
retrieval, not of the venue. `GET /fapi/v3/userTrades` rejects any window wider than **7
days** (`{"code":-4165,"msg":"Maximum time interval is 7 days."}`), and the script treated
that 400 as an empty result. `GET /fapi/v1/income` has no such window limit and returns the
full `REALIZED_PNL` ledger from **19 Oct 2026** onward, which covers the archive.

## Method

- Ledger: 195 `REALIZED_PNL` records, 19 Oct 02:49Z – 24 Dec 05:52Z, total **−106.99 USDT**.
- Income records with the same timestamp + symbol are one close → **123 clusters**.
- A cluster is paired to a resolved ticket when: same symbol, close at/after `place_at`,
  within 6 days, and implied notional (`pnl / booked%`) closest to the ~400 USDT clip the
  account uses (median implied notional 406 USDT). One cluster per ticket, one ticket per
  cluster.
- 195 raw records is the whole ledger for that span (not a 500-row truncation).

## Result

| | n | W/L | win% | net |
|---|---|---|---|---|
| journal, all resolved | 65 | 26/39 | 40.0 | +39.45% (≈ +157.80 USDT at 400/clip) |
| matched subset — journal | 58 | 22/36 | 37.9 | +24.54% (≈ +98.16 USDT) |
| matched subset — **venue** | 58 | **19/39** | **32.8** | **−90.85 USDT realised** |
| venue ledger, everything | — | — | — | **−106.99 USDT** |

**3 sign flips out of 58** (journal WIN, venue realised LOSS):

| ticket | model | venue |
|---|---|---|
| `WIN+15.70%_2026-12-03T0929Z_ASTERUSDT` | +15.70% | **−22.68 USDT** |
| `WIN+1.78%_2026-12-12T1024Z_BNBUSDT` | +1.78% | **−0.95 USDT** |
| `WIN+6.22%_2026-11-28T1040Z_HYPEUSDT` | +6.22% | **−0.79 USDT** |

Win rate after the flips: **35.4%** for the whole archive (23W/42L) versus the 40.0% booked.

The single largest divergence is the 3 Dec ASTERUSDT short. The journal replay has the stop
survived by 0.13% and TP printed on 4 Dec; the venue shows that position closed **on the
day it was placed** (3 Dec 16:05Z, 6 h after the 09:50Z fill) at **−22.68 USDT** after a
0.4908 limit was traded back — i.e. the stop was hit, the model's outcome was not.
`resolve_expired.py` graded it from candles, and the record still says `WIN+15.70%`.

## Unmatched

7 resolved tickets have no counterpart in the ledger: `WIN+5.64% 2026-11-30 ANTUSDT`,
`WIN+7.17% 2026-12-01 ANTUSDT`, `WIN+4.10% 2026-12-02 ANTUSDT`,
`LOSS-5.08% 2026-12-09 MUUSD1`, `WIN+7.23% 2026-12-13 ATOMUSDT`,
`LOSS-2.10% 2026-12-15 XRPUSDT`, `LOSS-2.05% 2026-12-21 ETHUSDT`.
65 unassigned clusters remain in the ledger (the earlier trades and sizing experiments that
are not in the journal).

## What this means

- The candle-replay grader **overstates** the archive. Booked +39.45% vs venue −90.85 USDT
  on the matched 58; the sign of the aggregate is wrong, not just the magnitude.
- The earlier "slippage drag −6.67 pts, zero flips" figure stands for the 14 tickets it
  covered, where each ticket was matched by hand against the exact fills — that sample is
  sound. It is the extrapolation to the other 51 that was invalid.
- Ticket-level size and slippage are not the problem (median implied notional 406 USDT,
  most tickets within ±1.5 USDT of `pct x 400`). The problem is outcome grading:
  candle replay assumes the stop was not taken when the venue says it was.
- `docs/slippage_report.md` (the 14-ticket session sample) is unaffected.
