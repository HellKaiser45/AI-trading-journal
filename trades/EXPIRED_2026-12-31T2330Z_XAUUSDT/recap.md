# Recap — PENDING_2026-12-31T2330Z_XAUUSDT

No fill, no tested forecast, no R. The thesis survived; the ticket did not. SL 3512 at 1.487% and TP 3645 at 1.66% from mark both sat inside triggerProtect 2% — the bracket could not arm at fill or at acceptance. The re-price (3525/3450/3665, new folder PENDING_2026-12-31T2340Z_XAUUSDT) keeps the thesis and fixes the geometry: buy the retest of the 200h low instead of a mid-bounce dip, stop 6.15 ATR1h out, target just under the 200h high.

Two lessons. (1) triggerProtect is a per-symbol floor on stop distance, and it binds the TP leg too at acceptance — a 1.5% stop on a 2%-protect symbol is illegal no matter how good the level is. The original SL 3512 was placed "below the 200h low" for structural reasons without checking the venue floor; structure and legality must both pass. (2) The re-price improved the trade, not just its legality: entry 3525 is 9 above the actual low (a retest buy) where 3565 was a mid-bounce guess, and RR rose 1.51→1.87. The audit's constraint produced a better ticket — the kind of outcome worth remembering when a filter feels like an obstacle.

The forecast path in graphpoints.csv was never walked; it stays as written (I2). The new folder carries its own forecast.
