# Review — BTCUSDT SHORT LIMIT 48800 → EXPIRED (never filled, pulled)

**Outcome: EXPIRED.** The resting 48800 offer was never filled and its own TP already printed; pulled per the stage-0 rule. No fill, so no percentage.

- **Never filled:** a SHORT LIMIT at 48800 is an offer above market (mark 48231.9 at placement). It fills only if price rises to 48800. The highest high in the window was **48629.8 (14:00Z)** — 170 points below the offer. No candle touched 48800.
- **Own TP printed:** TP 47900 was reached without us — 18:00Z low **47762.4**, 19:00Z low **47715.2**. The breakdown continued straight to (and past) the target.
- **Window walked:** 11:00Z → 20:00Z (last available 1h candle at the 20:38Z stage-0 read). Mark at the read 47925.9.
- **Action:** pull the resting offer → `EXPIRED` (bare, no %). The `expire_at` 30-Dec-12:00Z had not arrived, but the "order never touched and its own TP already printed" rule triggers the pull now, not at expiry.

**Why it ended:** the forecast was "fade a bounce into the 48800–48830 supply shelf, target 47900." The bounce never came — price broke down directly. The directional read was right; the passive entry above a breaking market missed the entire move. This is exactly the discipline the research log named ("if price breaks down without bouncing… do not chase the low"). Keeping a 48800 offer resting after 47900 printed would only fill on a recovery that invalidates the breakdown thesis.

Venue: Aster DEX, BTCUSDT 1h. Source: /fapi/v1/klines (fetched 20:38Z), premiumIndex mark 47925.9 at the read.