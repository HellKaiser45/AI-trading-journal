# Stage 0 book review + stage 0b registry — run 2026-12-27T2220Z (memory desk)

Companion to `venue_audit.md` (execution desk, read-only, 22:19:58–22:22:39Z). This desk's
candle fetch: Aster fapi public 1h klines, **2026-12-27T22:28:02Z** shell clock, one GET per
symbol from the candle overlapping each ticket's `place_at`. The 22:00Z bar was still forming
at fetch; it is included in every `outcome_candles.csv` and flagged as forming in each log —
its close is the last print, not a final close, and all close-based falsification checks below
use completed bars only. No venue state was changed; nothing was placed, amended or canceled.

Grading per `agent/trading-manual/record-format.md`: LIMIT fills on touch; the fill candle
counts SL only; a candle touching both TP and SL is a LOSS; walk runs from the candle
overlapping `place_at` to the last available candle.

## Verdicts — all four KEPT PENDING, no terminal folders, no renames

### PENDING_2026-12-25T2050Z_BTCUSDT — KEPT PENDING (filled, bracket untouched)
- SHORT LIMIT 49,900, fill 49,900 (25 Dec 21:00Z candle, high 50,060.0; venue maker fill
  21:38:24.200Z). Fill candle counts SL only: 50,060.0 < 50,720, no stop.
- Walk 25 Dec 21:00Z → 27 Dec 22:00Z (forming), 51 candles: max high **50,409.2** (27 Dec
  17:00Z) < SL 50,720; min low **48,647.3** (26 Dec 10:00Z) > TP 48,300. No both-touch candle.
- Falsifiers: primary line "hourly close above 50,666.6" NOT printed (highest completed close
  50,183.7, 27 Dec 18:00Z). Secondary line "a reclaim of 49,900 that holds" fired a second
  time — 27 Dec 17:00/18:00/19:00 closes 50,159.4/50,183.7/50,180.1 — then failed inside one
  hour (20:00Z traded 49,660.0, closed 49,744.1), the same shape the 26 Dec 20:20Z read graded
  "half-falsified then re-confirmed". Wounded twice, not refuted.
- Flag for the director: the 25 Dec swing high 50,267.4 was taken out (50,409.2) — a higher
  high against the short, 0.51% under the 50,666.6 falsification print. The forming 22:00Z
  bar tagged 49,906.2; if it closes above 49,900 that starts a third reclaim — next stage 0
  checks it first. A completed close above 50,666.6 or a third reclaim that holds kills the
  premise and refers a market-close decision to the director (this desk cannot close: non-goal).
- Forecast vs tape: fill ~9h early; 26 Dec 12:00Z leg landed (49,229.9 vs 49,300); 18:00Z leg
  missed (49,609.6 vs 48,800); TP-by-27-Dec-00:00Z missed outright (49,211.6 vs 48,300; TP
  never printed). MFE +2.51% banked by nobody.
- Mark: last print 49,593.3 = +0.61% from fill (+3.07 USDT / 0.010); venue mark 49,861.91 =
  +0.08% (+0.38 USDT). Remaining R:R 1.15 (reward 2.61% / risk 2.27%).
- Own record before this ticket: BTCUSDT n=5, 1W/4L, −4.74% — an anecdote, not a bucket.

### PENDING_2026-12-25T2050Z_HYPEUSDT — KEPT PENDING (filled, bracket untouched)
- LONG LIMIT 68.70, fill 68.70 (26 Dec 04:00Z candle, low 68.506; venue maker fill
  04:07:20.700Z). Fill candle counts SL only: 68.506 above both the then-standing 67.30 and
  the later 68.30 — no stop under either version.
- Walk 26 Dec 04:00Z → 27 Dec 22:00Z (forming), 51 candles: max high **70.65** (27 Dec 19:00Z)
  < TP 70.90 (missed by 0.25 / 0.35%); min low **68.506** > SL 68.30 (closest approach 68.561,
  27 Dec 13:00Z, 0.38% above the stop). No both-touch candle.
- Falsifiers: "hourly close below 67.18" never printed (lowest completed close 68.795).
  "70.93 rejected a third time with a lower high below 69.95" — the third test (70.42) was
  followed by sub-69.95 closes (graded half-true on 26 Dec), then the tape answered with a
  fourth test at 70.65, a higher high, closes reclaiming 69.95. Last two completed closes
  69.947/69.887 sit back under 69.95 by 0.003–0.12; the higher-low ladder is intact
  (68.506 → 68.561 → 69.600 → 69.740). Discretionary 68.50-close exit line NOT triggered
  (lowest close 68.881).
- **Trail-time correction appended** (old lines stand): venue trail 67.30 → 68.30 executed
  **2026-12-26T20:25:14.269Z** (new leg) / **20:25:16.400Z** (old-leg cancel), not the
  "20:45Z" in the folder's 2026-12-27T09:55Z note. Venue timestamp is the truth.
- Forecast vs tape: fill ~4h early; TP-by-27-Dec-04:00Z missed (close 69.249 vs 70.9) but the
  path's shape (flush → base → return to the top) is occurring ~15h late; 70.65 now 0.35%
  from target. New MFE +2.84%.
- Mark: last print 69.833 = +1.65% (+8.24 USDT / 7.27); venue mark 70.188 = +2.17%
  (+10.82 USDT). Remaining R:R 0.70. Own record before this ticket: HYPEUSDT n=4, 2W/2L,
  +4.23% — an anecdote.

### PENDING_2026-12-26T0300Z_AVAXUSDT — KEPT PENDING (filled, resized, bracket untouched)
- LONG LIMIT 5.79, fill 5.79 (26 Dec 03:00Z candle, low 5.773; venue maker fill
  03:56:00.150Z). Fill candle counts SL only: 5.773 > 5.63, no stop.
- Walk 26 Dec 03:00Z → 27 Dec 22:00Z (forming), 44 candles: max high since fill **5.836**
  (27 Dec 18:00Z) < TP 6.06; min low **5.682** (26 Dec 10:00Z) > SL 5.63. No both-touch
  candle. Invalidation (hourly close below 5.648) never printed — lowest completed close
  5.698. Discretionary 5.648-close line not triggered.
- Resize graded as written (ticket has no size field): 34 of 69 units closed MARKET
  26 Dec 20:24:46.950Z avg 5.7355, net −1.9310028 USDT — already journaled, confirmed to the
  digit by the audit. Remaining 35-unit ticket graded on its unchanged levels. Audit pins the
  backfill's missing re-placement moment to **2026-12-24T10:21:54.681Z** (orderId 1689143389).
  Backfill's "20:45Z half-close" phrasing corrected by append (venue: 20:24:46.950Z).
- Forecast vs tape: the 27 Dec 10:00Z ladder (5.875 by 16:00Z → 5.945 by 22:00Z → 6.06 by
  28 Dec 08:00Z) is BEHIND SCHEDULE, not refuted — actual 16:00Z 5.756, 20:00Z 5.757, forming
  22:00Z 5.740; tape stalled 5.74–5.84, last hours back under the 5.79 fill. Horizon runs to
  28 Dec 08:00Z; base intact (higher lows 5.694 → 5.704 → 5.736 → 5.740). A stall is not a
  refutation; the 5.648 close line is what would refute it.
- Mark: last print 5.7400 = −0.86% (−1.75 USDT / 35); venue mark 5.77858707 = −0.20%
  (−0.399 USDT). Remaining R:R 2.91 — best of the three positional legs. Own record before
  this ticket: AVAXUSDT n=3 (1L, 2 bare EXPIRED) — an anecdote; pattern "bids too deep".

### PENDING_2026-12-27T2150Z_TAOUSDT — KEPT PENDING (paper-live resting bid, never placed)
- LONG LIMIT 181.2, TP 190.0, SL 178.4, no fill_price. Walk from the 21:00Z candle
  overlapping place_at 21:50Z, 2 candles: lows 182.670 / 183.510 (forming) — **bid never
  touched**, no fill, no SL/TP grade possible. Closest approach since place_at: 183.25 on the
  audit's 1m tape (1.13% above the bid). Final 21:00Z close 183.460 vs the 182.670 read while
  forming at 21:49Z — history row stands as read; final print logged.
- Forecast (drift to 181.2 by 28 Dec 00:00Z, climb to 190 by 28 Dec 12:00Z; invalidation 1h
  close < 179.5): ~40 minutes old, drift leg not started — tape went up first (185.48 high in
  the 21:00Z bar, forming 22:00Z close 183.84). NOT refuted: ~1.5h of drift window remain and
  the 179.5 line is 4+ points away. Venue absence is not an expiry reason (manual: expiry
  requires a refuted forecast, named level/print).
- **Place/not-place recommendation to the director: PLACE AS WRITTEN** (181.2 / 190.0 /
  178.4, bracket legs resting at placement), subject to the director's margin check.
  For: forecast stands; signed calls work this run (prior blocker does not reproduce); the
  bid is the record's own fix for 4 near-misses (3 TAO + AVAX 24 Dec, all bids too deep) —
  priced above the 179.58 retest low in the zone the tape respected; maker entry, R:R 3.14;
  an unplaced ticket teaches the record nothing except another absence.
  Against/risks: tape ~1.46% above the bid and rising — if the drift misses 28 Dec 00:00Z the
  ticket's timing is falsified though the idea survives to 179.5; book already net long
  (HYPE+AVAX) with BTC short the only hedge; negative USDT wallet (−45.34, available 566.55,
  audit D6) needs a margin check before sizing; bracket must rest immediately (record's named
  failures: BTC 15m33s, HYPE 5h09m53s naked; AVAX 81ms auto-spawn is the standard).
  No expire_at is written; the 00:00Z fill row is a forecast, not an automatic pull deadline.
  Decision and size are the director's; this desk placed nothing.

## Book as it stands (venue marks, audit §3)

3 filled positions, uPnL +0.38085452 (BTC) +10.81776000 (HYPE) −0.39945255 (AVAX) =
**+10.79916197 USDT** = USDT crossUnPnl, exact. AVAX half-close realized −1.9310028 USDT
already booked. TAO flat. 109 folders total: 4 PENDING, 28 WIN, 40 LOSS, 37 EXPIRED
(27 bare + 10 ±%). No folder expired this run: none had its forecast refuted by a named
level or print.

## Stage 0b — registry, reference only (writes nothing, decides nothing)

Read: `registry/traders_top10.json` (updated 2026-12-25T20:16:36Z — 2 days stale at this
run), `registry/audit.log` (two identical refreshes 34s apart on 25 Dec, no ranking change,
graveyard empty), `reference/trades_100pct_nolosspct.csv` (4,064 rows, 33 addresses,
5 Nov – 25 Dec 12:01Z). The cohort was selected on a 100% win rate: it shows what worked and
cannot show what fails. No number in it decides anything.

Relevant to the live symbols / tonight's candidate search:
- **HYPE**: cohort's second-most-traded coin (n=1,170; 1,169 long / 1 short; median gain
  0.849%, median hold 123 min). Rank-10 0xd0e3ffa9 is a HYPE specialist (117 trades, median
  0.854%, hold 249 min); rank-2 0x37707f0f (455 trades, long-only, median 1.108%, hold
  277 min) also trades HYPE. The cohort's HYPE gains are small and fast — our live ticket's
  +2.17% open excursion is already ~2.5x the cohort median; reference, not a ceiling.
- **BTC**: n=171 (122 long / 49 short; median 0.865%, hold 173 min). Rank-2 and rank-4
  (0xe791bd06, 290 trades) carry BTC. Cohort BTC shorts exist (49) but the long-only top
  addresses dominate — no support either way for our short; watchlist only.
- **TAO**: n=81, ALL long, median gain 1.797%, median hold 492 min (~8h) — the closest
  cohort analog to the live ticket's ~14h horizon and +4.86% target is rank-3 0x42b0578f
  (291 trades, long+short, median 1.80%, hold ~24.7h, coins include TAO and HYPE) and rank-5
  0x0f470237 (214 trades, median 1.76%, hold 962 min). Most recent cohort TAO entries:
  24 Dec 18:30/18:40Z longs held 791 min, exited 25 Dec 07:41/07:51Z (+0.83%, +1.60%) —
  BEFORE the 26 Dec expansion; the cohort ends 25 Dec 12:01Z and says nothing about the
  26–27 Dec breakout the live ticket trades.
- **AVAX**: n=1 in the whole cohort — a single 5-minute +0.43% scalp by rank-2 on 16 Dec.
  Evidence: none — thin data. The cohort cannot inform the AVAX leg.
- For tonight's candidate search (no ideas proposed this run — non-goal): cohort activity
  concentrates in ZEC (1,222 rows, rank-1's only coin) and HYPE (1,170); 180 HYPE and 18 BTC
  entries since 20 Dec, zero cohort entries after 25 Dec 12:01Z. Anything the search finds
  on these symbols is a watchlist entry, never a signal.

## Corrections made this run (append-only, old lines untouched)

1. HYPE trail time: 20:45Z (old note) → **20:25:14.269Z / 20:25:16.400Z** (venue), new line
   in the folder's research_log.txt.
2. AVAX half-close time: "20:45Z" (backfill phrasing) → **20:24:46.950Z** (venue), new line;
   re-placement moment pinned to 2026-12-24T10:21:54.681Z.
3. TAO 21:00Z final close 183.460 vs 182.670 forming-bar read — logged, history row stands.

## Files written this run

- `trades/PENDING_2026-12-25T2050Z_BTCUSDT/outcome_candles.csv` (51 rows, refreshed)
- `trades/PENDING_2026-12-25T2050Z_HYPEUSDT/outcome_candles.csv` (51 rows, refreshed)
- `trades/PENDING_2026-12-26T0300Z_AVAXUSDT/outcome_candles.csv` (44 rows, refreshed)
- `trades/PENDING_2026-12-27T2150Z_TAOUSDT/outcome_candles.csv` (2 rows, created)
- Stage-0 + learning-pass appends (forecast vs tape, named prints, sample sizes) in all four
  `research_log.txt` files.
- This report. No review.md/recap.md and no renames: no terminal folders this run.
