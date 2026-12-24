# Recap — LOSS-2.34%_2026-12-23T0901Z_BNBUSDT
**TL;DR** LOSS · the stop entry filled the floor break and gave 0.59% in the first hour, then a 24 Dec morning bid ran the 458.5 stop 12h later.

`BNBUSDT 1h · SHORT STOP_MARKET 448.0 · TP 428.9 (+4.26%) / SL 458.5 (−2.34%) · RR 1.82 · placed 23 Dec 09:08Z → settled 24 Dec 09:32Z · P(fill) high · P(TP|fill) low`

## Plan / predicted
Fill on a break of the post-squeeze floor 448.2–449.3, then 441.0 → 435.8 → 428.9 by 24 Dec 11:00Z; invalidated by an hourly close above 457.75.

## Why (chart input)
The 22 Dec squeeze 445.47 → 472.69 built no coin OI (−1.66% 24h) = short covering; 74% of the spike was given back over eleven hourly closes and the last six hours coiled 448.8–452.8 under a twice-tested 457.6–457.8 ceiling.

## What happened
Filled 448.0 on the 23 Dec 14:00Z candle (low 445.48), 4.9h after placement. MFE **+0.59%** (445.38 at 15:00Z) — the whole favourable excursion was one hour. Then twelve hours of drift up: 452.30, 453.60, 454.70, 455.78, 456.73 (22:00Z). SL 458.5 printed on the 24 Dec 05:00Z candle (high 458.73, close 457.60), MAE −2.39%. TP 428.9 missed by 16.48 pts. Venue: bought 0.89 BNB at 458.65, exit notional 408.20 USDT, realised −9.81 USDT = −2.46% of the 398.72 entry notional vs the model's −2.34%; 0.03% slippage on the stop.

## Right / wrong
Right: the squeeze was covering — price never reclaimed 472.69 — and the coil broke down first, within one hour. Wrong: the break was a single-hour liquidity sweep. The reversal was the retrace of that sweep, and the SL at 458.5 sat 0.34 ATR (1.77 pts, ATR14 5.24) above the 23 Dec 22:00 high 456.73, inside the noise band of the retrace it was supposed to falsify.

## Right trade
Hypothetical, same candles: LONG LIMIT 445.38, TP 458.5 = +2.95% — the paid side was the sweep of our own entry level.

## Lesson
1. A stop entry whose entire MFE (+0.59%) prints in the first hour after fill did not start a trend: the fill was a sweep, and 12h of drift followed.
2. A SL 0.34 ATR above the last post-fill high is not an invalidation — the 24 Dec 05:00Z bar traded 2.0 pts above 456.73 with no change in the level structure that motivated the ticket.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
