# LOSS -3.21% — ZECUSDT SHORT, stop 812.00 hit

**Outcome: LOSS-3.21%.** Entry 786.80 (fill 2026-12-28T13:22:11Z), exit 812.00 (stop), +25.20 USDT on one unit against the short.

## What was walked

The ticket was placed 2026-12-28T10:41:18Z (SELL LIMIT 786.80, TP 742.94, SL 812.00, 1h interval). The venue's own 1h klines from Aster (`/fapi/v1/klines`, symbol ZECUSDT), overlapping candle 10:00Z through the forming 22:00Z candle read at 22:03Z, are in `outcome_candles.csv`.

- 10:00Z–12:00Z: order resting, pre-fill. Max high 786.83 (09:00Z candle) — the limit was not touched until 13:00Z.
- 13:00Z candle: high 797.40, close 789.36 — touch, **fill at the limit 786.80 at 13:22:11Z** (execution desk read-back; `fill_price = 786.80` in `trade.toml`). Fill candle counted SL only, and its low 780.00 touched neither level.
- 14:00Z–19:00Z: six candles, price 781.20–799.00. The position was never in profit beyond ~0.9%; the 798.40 falsifier level was approached but never closed above on any completed 1h bar (max completed close 796.56). Bracket untouched through this window.
- **20:00Z candle: high 819.04, close 811.84.** The 15m bar 20:15Z printed 819.04. The 812.00 stop was crossed at that print → stop hit, graded at 812.00.

## Why it ended

The 812.00 stop was touched — that is the whole reason. The invalidation the ticket named (a completed 1h close above 798.40 that holds) did *not* have to print before the stop: the stop sits above it (812 vs 798.40), so the trade was stopped on a wick through both levels in the same hour. That is the stop doing its job, not a defect in the level.

The 20:00Z hour traded 1,873 contracts against a 200–480/hr afternoon baseline — roughly a 4–9x volume expansion in one hour, with the 21:00Z hour following at 884. This was a real, volume-backed reclaim of the range, not a thin squeeze that immediately reversed: price is 801.52 at 22:03Z, still above the 798.40 level the ticket leaned on.

## What the ticket paid

Gross −3.21% (25.20 USDT/unit). No fees or funding booked, per the record's grading rule. Away-excursion: the forecast's first target zone (766.44 / 742.94) was never reached after the fill — the minimum post-fill low was 780.00, so the trade never went more than ~0.9% in favour.
