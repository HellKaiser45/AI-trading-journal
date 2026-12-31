# Recap — WIN+5.10%_2026-12-06T1959Z_SKHYNIXUSD1

Written 2026-12-31T23:15Z by the book-review pass of run 2026-12-31T2307Z; this file was missing from the terminal folder and is added now. review.md and the folder name are untouched.

## Did the price follow the forecast?
Direction yes, pace no — the record's recurring signature, in its strongest form yet. The forecast rows in graphpoints.csv drew a slow grind: 978 by 07 Dec 00:30Z, 958 by 06:00Z, 942 by 14:30Z, 930 not until 08 Dec 03:00Z. What printed: the tape was already 977.8 at the window open (06 Dec 22:00Z), and the entire move happened in the first three hours — 968.9 by 23:00Z, 947.0 by 00:15Z, 936.4 by 00:30Z (forecast said 978 there, a 42-point miss), and 919.1 low by 01:05Z. The endpoint 930 was delivered ~17 hours early.

One honest discrepancy, logged not edited: review.md records the TP settlement at 07 Dec 10:15Z, but the outcome tape in this folder first pierces 930 at 00:45Z (low 927.5); the 10:15Z candle trades 943.4–945.5, nowhere near the target. The manual settlement lagged the first touch (or mis-dated it). The WIN grade and the +5.10% are unchanged either way — 930 printed inside the window, far from the 1012 stop. Future book reviews should grade from the tape's first touch.

## What was right
- The sign and the trigger: a breakdown short under the 980 shelf, filled at 980 as the level gave way (the window opens already below it).
- The interior TP 930: it banked at 00:45Z, twenty minutes before the 919.1 flush low and a full bounce before the tape mean-reverted. After the low, price bounced 919.1 → 958.6 by 03:00Z (+4.3%). An outer-low target near 919 would have round-tripped most of the win; the 0.72-interior target is what made this a clean WIN. Same lesson as SNDK 08 Dec, opposite side of the same coin.
- The envelope stop 1012: window high after fill was 982.4 (23:50Z) — never threatened. The stop sat above the 980 trigger shelf with room, and the bounce never came close.

## What was wrong
- The path's timing, badly: the forecast spread over 30 hours what the tape did in 3. The flush front-loaded into the KRX cash open — 00:00Z is 09:00 KST, and the acceleration (974 → 919 in 65 minutes) starts exactly there. The session lens (technique 2) was the missing input: on a Korean equity perp, the home cash open is where the liquidity event lives, not a slow overnight grind.
- The forecast's intermediate levels (978/958/942) were all above the actual closes at those timestamps; every leg was late.

## Lesson (sample size attached)
n=1 for SKHYNIXUSD1 — an anecdote, not a bucket. Transferable: (1) the endpoint is the forecast, the path is usually wrong — bracket the endpoint, don't manage the path; (2) on equity perps, anchor the forecast's timing to the home cash open (KRX 00:00Z, US 14:30Z), because that is when the deferred flow prints; (3) interior targets bank before the mean-reversion bounce that follows a flush — the 919→958 bounce is the receipt.

Evidence: trade.toml, graphpoints.csv, outcome_candles.csv, review.md.