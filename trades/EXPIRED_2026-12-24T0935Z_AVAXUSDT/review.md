# Review: EXPIRED_2026-12-24T0935Z_AVAXUSDT

Outcome: EXPIRED
Reason: TP 6.06 printed at 2026-12-24T15:00Z (high 6.116) without the 5.79 entry ever filling: the lowest low from placement was 5.868 (24 Dec 20:00Z), 1.35% above the limit. The forecast path - pullback into the v48 5.7449 / v72 5.7381 / v24 5.7875 shelf, then rally to 6.06 - is refuted in sequence: the market made the target first and has since rolled over with the whole complex (AVAX 5.896 at 15:30Z 25 Dec, -3.2% 24h; BTC 49,246 off its 10:00Z high 50,666; Sharpe brief 15:09Z breadth 23 up / 46 down vs 68/70 up on 24 Dec, liquidations 86.37M long vs 82.32M short). A fill now needs another 1.8% drop into a falling tape. Order stale, bracket already paid -> pull it. (exit_now.py, stage 0 discretion)
Window: 2026-12-24T09:46:29Z to 2026-12-25T15:00:00Z, 31 candles, step 1:00:00 (outcome_candles.csv)
Interval: 1h
Fill: the limit at 5.79 was never touched before the cancel
Placement falls inside the first candle; intrabar sequence unknown, graded with the conservative fill model.

No position was ever opened: a pulled order carries no %, so this folder is
EXPIRED and counts in no sum.

- 2026-12-24T09:46:29Z IDEA -> PENDING: limit order via finalize.py
- 2026-12-25T15:31:54Z PENDING -> EXPIRED: TP 6.06 printed at 2026-12-24T15:00Z (high 6.116) without the 5.79 entry ever filling: the lowest low from placement was 5.868 (24 Dec 20:00Z), 1.35% above the limit. The forecast path - pullback into the v48 5.7449 / v72 5.7381 / v24 5.7875 shelf, then rally to 6.06 - is refuted in sequence: the market made the target first and has since rolled over with the whole complex (AVAX 5.896 at 15:30Z 25 Dec, -3.2% 24h; BTC 49,246 off its 10:00Z high 50,666; Sharpe brief 15:09Z breadth 23 up / 46 down vs 68/70 up on 24 Dec, liquidations 86.37M long vs 82.32M short). A fill now needs another 1.8% drop into a falling tape. Order stale, bracket already paid -> pull it. (resting limit at 5.79 pulled, stage 0 discretion)
