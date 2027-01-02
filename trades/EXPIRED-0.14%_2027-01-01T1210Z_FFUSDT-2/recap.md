Recap — what the forecast got right, what it got wrong, and the lesson.

The forecast in `graphpoints.csv` was a decay-into-a-base then a recovery: 0.0226 at 22:00Z Jan 1, rising through 0.0238 / 0.0252 / 0.0272 to the 0.02840 target by 14:00Z Jan 2, then 0.0296 / 0.0304 / 0.0310. The price walked the opposite way almost from the first row. It never traded above 0.02352 after the fill and closed the window at 0.02119 — 25% below the forecast path at the point the forecast wanted 0.0284.

What was right. The entry mechanics were right: a post-only rung 0.17-0.9% below the market in a thin book did fill, and it filled at the exact level, not through it. The shared wide stop at 0.01950 — 11.3% below the 200-hour low — was the correct *shape*: it was never threatened by any wick, and the trade died at −0.14% rather than at a stop.

What was wrong. The exhaustion read was wrong about which side of the book was exhausted. The ladder was posted to buy a washout into a 0.02199 double bottom. A double bottom in a name with no flow is not support — it is a countdown. 24h quote volume over the two days ran between 4.4k and 17.6k USDT over 500-1,200 trades, about 9-15 USDT per trade, and the last print before the exit came 45 minutes before the exit with eight empty 5m bars in between. In a book that does not print, a "higher low" sequence of 0.02148 / 0.02152 / 0.02155 carries no information: it is four points, not a bid.

The one fact that would have killed the idea before the chart: the venue's own 24h volume and the 10% triggerProtect band. In a 10%-protect name the leg that has to be the risk (0.01950, 16.3% below the fill) cannot ever be moved, and the leg that has to be the reward (0.02840) is 21.9% away. An idea whose exit plan cannot be edited and whose book cannot carry the exit size is not a ticket — it is a bet on the venue staying open.

The lesson for the next thin-name ladder: (1) an exhaustion ladder needs a book that trades — check `count` and `avg trade` against the rung size before the geometry, not after; (2) a wide shared SL at 16% is only a safety net if the position can be exited at market when the premise breaks, and that exit needs the same tape; (3) when the venue forces one closePosition bracket across rungs, the ladder stops being a ladder the moment the second rung fills — the whole structure must then be sized as one position from the start.

Recorded numbers: equity_pct −0.136% (name −0.14%), price_pct −9.06%, planned_risk_pct 0.245%, R −0.555.
