# Recap — WIN+4.31%_2026-12-25T2050Z_ZECUSDT

**TL;DR** WIN +4.31% · A long limit at 793 filled on placement and the position exited
via an amended venue TP at 826 (avg 827.2076) on 27T18:59Z; the original 844 target was
never reached (max high 836.22).

Forecast path (graphpoints.csv, drawn in chart_prediction.svg): dip toward 793 by
2026-12-26T06:00Z, then climb 806 → 822 → 836 → 844 by 2026-12-27T10:00Z.

## What happened

From `outcome_candles.csv` (49 × 1h): the entry at 793 was live; price's first move was
an early spike to 836.22 (25T22:00Z), then it worked down to a low of 789.15 on
26T04:00Z — near the forecast's 793 dip, and a touch lower and earlier than the forecast
timing. From there it ground back up: 806.4 (26T08:00Z), 816.48 (26T13:00Z), 818.96
(27T08:00Z), 832.21 (27T17:00Z), 835.57 (27T18:00Z). The amended 826 TP filled at
827.2076 during the 18:00Z candle, then price faded to 804.40 by 20:00Z.

## Right / wrong

Right: the directional shape — dip first, then a sustained climb — was forecast
correctly, and the dip landed within a few dollars of the 793 forecast trough. The
upward leg played out as drawn, one leg later than the forecast had it.

Wrong: the 844 target was over-optimistic. Price topped twice at 836.22 and 835.57 and
never printed 844; the forecast's final 836→844 step did not occur. The book was
actually closed at an amended 826 — about 2% below the recorded target — which is the
realistic outcome given the repeated failure under 836.

## Lesson

1. The path was right but the last forecast step was one shelf too high — 836 acted as
   supply twice, so a target parked above it (844) never filled. When the forecast's
   final leg sits above a level price has already rejected, the exit belongs at the
   shelf, not above it.
2. The record gap (amended TP 844→826 never written back into trade.toml) is the cost
   of a discarded prior cycle; the ticket must carry the venue's live TP or the book
   review has to reconstruct it from the venue read, as was done here.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv` `graphpoints.csv`
