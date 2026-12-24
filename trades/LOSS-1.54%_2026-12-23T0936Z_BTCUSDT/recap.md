# Recap — LOSS-1.54%_2026-12-23T0936Z_BTCUSDT
**TL;DR** LOSS · the coil-floor break filled in 3.4h and gave 1.68%, then BTC reclaimed the 47,451 shelf and the 47,620 stop printed in the same impulse that took BNBUSDT.

`BTCUSDT 1h · SHORT STOP_MARKET 46900.0 · TP 45600.0 (+2.77%) / SL 47620.0 (−1.54%) · RR 1.81 · placed 23 Dec 09:37Z → settled 24 Dec 09:32Z · P(fill) high · P(TP|fill) low`

## Plan / predicted
47,158 → coil 47,040–47,220 to 14:00Z → break 46,820 by 15:00Z → 46,320 by 18:00Z → 45,600 by 24 Dec 03:00Z; invalidated by an hourly close above 47,650.

## Why (chart input)
An +11.5% vertical 26h spike that raised coin OI only 0.76% = covering, not demand; price back under the twice-tested 47,420.9/47,451.5 ceiling it had just broken; 1h range contracted to 36% of the prior 12h in a six-bar coil 46,905–47,471.

## What happened
Filled 46,900.0 on the 23 Dec 13:00Z candle (low 46,754.5), 3.4h after placement. MFE **+1.68%** (46,110.6 at 15:00Z). TP 45,600 missed by 510.6 pts — the target needed 2.77% more after the leg had delivered 1.68%. Price then recovered: 46,620.4 → 46,820.1 → 47,032.0, and SL 47,620 printed on the 24 Dec 05:00Z candle (high 47,880.0, close 47,720.1); MAE −2.09% there. Venue: bought 0.008 BTC at 47,636.3, realised −5.92 USDT = −1.58% of the 375.20 entry notional vs the model's −1.54%; 0.03% slippage.

## Right / wrong
Right: the coil floor 46,905.4 broke and the tape went the forecast direction — the 15:00Z low 46,110.6 was inside the 46,320 step of the path. Wrong: the read of the 16–22 Dec rising-low/rising-high structure as exhaustion. It was the floor of the next leg: the same 05:00Z bar that killed this ticket printed a 47,880 high and a 48,277 high three hours later.

## Right trade
Hypothetical, same candles: LONG LIMIT 46,110.6, TP 47,620 = +3.27% — the honest side of the coil was the side that held the rising lows.

## Lesson
1. Two correlated post-squeeze shorts (BNB 448.0 filled 14:00Z, BTC 46,900 filled 13:00Z) died in the same 24 Dec 05:00Z bar: one impulse resolved both tickets, so the pair was one bet, not two.
2. Flat coin OI through a spike says the covering happened, not that it is finished — the 24 Dec 05:00Z expansion to 47,880 came after OI had been flat for 24h and reversed a short that had 1.68% of MFE.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
