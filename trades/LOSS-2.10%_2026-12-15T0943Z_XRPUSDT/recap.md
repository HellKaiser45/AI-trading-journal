# Recap — LOSS-2.10%_2026-12-15T0943Z_XRPUSDT
**TL;DR** LOSS-2.10% · The breakdown trigger worked (fill 26h after placement, `MFE +2.02%`), the target was too far, and the stop took it 12h later with no clock and no ladder.

`XRPUSDT 1h · SHORT STOP_MARKET 0.7295 · TP 0.7085 (+2.88%) / SL 0.7448 (−2.10%) · RR 1.37 · 2026-12-15T12:00Z→ — · P(fill) 0.80 · P(TP|fill) 0.50`

## Plan / predicted
Sell the loss of `0.7295` with an `STOP_MARKET` (the stop only fills on confirmation), target the interior magnet `0.7085`, stop above `0.7448`.

## Why (chart input)
HTF downtrend with the last quarter chopping below the prior shelf — a breakdown trigger rather than a limit.

## What happened
Filled `2026-12-16T14:15Z`, 26h after placement. The move stalled at `0.7148` (`MFE +2.02%`, i.e. `70%` of the planned TP distance — it did **not** reach `TP 0.7085`) and reversed to `0.7448`, stopping the position at `2026-12-17T03:30Z`, 13h after the fill. From there the market kept going the other way (another `+5.17%` beyond the stop by `10:30Z`).

## Right / wrong
Right: the `STOP_MARKET` trigger converted a falling-knife bid into a confirmed breakdown, and the entry filled. Wrong: the target sat on the far side of what this wave delivered — `MFE` reached only `0.70 × TP`, exactly the median of the journal's own MFE distribution, and the reversal came from there.

## Right trade
The same entry with the target at `0.7 ×` the planned distance (`0.7318`, i.e. `0.7085` scaled in) would have been banked on the `0.7148` wave for about `+1.4%` instead of `−2.10%` — a `+3.5pp` swing on the same read.

## Lesson
1. `MFE` of `0.70 × TP` is the archive's median; a target at `1.0 ×` the outer magnet is a coin flip on this journal (45% hit rate).
2. Scale `TP` in to `~0.70–0.75 ×` the interior magnet and the same trade wins; leave it at the outer level and it loses.
Evidence: `review.md` `trade.toml` `outcome_candles.csv`
