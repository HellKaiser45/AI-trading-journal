# Recap — SOLUSDT LONG 60.10, LOSS-0.44%

## Did the price follow the forecast?
No. The forecast (`graphpoints.csv`) leaned on the 1h higher-low ladder 59.44/59.49/59.84/60.10/60.57 carrying price back toward 63.00. The fill at 60.10 (14:30Z Jan 1) was correct and the position was briefly green (post-fill high 61.06), but the ladder inverted overnight: 60.57 → 58.93 → 58.53 → 58.30 → 57.16. The 200h low 58.03 the stop sat below broke at 00:00Z Jan 2. Direction wrong after the fill; the geometry (higher lows) was real until the macro catalyst removed it.

## What was right
- The entry level: 60.10 filled on a 0.08-point wick (L 60.02) and was never deeply underwater before the crash.
- The stop move to 57.90: the original 58.40 was illegal (inside triggerProtect 3%); 57.90 below the 200h low 58.03 was structurally honest and venue-legal at fill (3.66%). The move was the right call even though it widened R to -1.29.
- The size (1.5% × 8x) kept the realized loss to -0.44% equity (~-$9) on a -3.66% price move.

## What was wrong
- The thesis was a continuation long into a tape that was about to gap down on a geopolitical catalyst. The higher-low ladder is a fair-weather structure; it does not survive a market-wide liquidation cascade. The Dec 19 SOL recap lesson repeated: "the book's live longs topped in consecutive hours and all hit SL within 30h" — here SOL topped at 61.06 (17:00Z Jan 1) alongside the other longs, then the cascade took them all.
- No catalyst filter: the run placed continuation longs without checking the macro event risk (Iran escalation was building Jan 1 evening). The session lens (strategy 2) should have flagged the weekend/holiday thin tape + geopolitical headline risk.

## Lesson (with sample size)
SOL archive now includes Dec 19 LOSS-2.63% (continuation long, ladder broke) and this LOSS-0.44% (same pattern). n=2 recent continuation longs, both lost to a ladder break — an anecdote, but the pattern is consistent: a higher-low ladder long is only as good as the macro tape under it. When the whole book's longs top in the same 1-2 hours and a geopolitical catalyst is live, the ladder is a liability, not an edge. The stop move to clear triggerProtect was correct process; the loss was the market disagreeing with the continuation premise.

## Quadrant
Wrong with a good process on the stop/size; the entry premise (continuation into event risk) was the flaw. Do not undo the triggerProtect-honest stop move. Add a macro-event filter to continuation longs.