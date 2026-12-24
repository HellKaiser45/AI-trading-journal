# Slippage & model-vs-venue report

Source of truth: `aster-bot_get_my_trades` / `aster-bot_get_income` (Aster USDT-perp, account `main`),
14 closed tickets 16–23 Dec 2026, joined to the journal by symbol + fill time.
Model side: `trade.toml` entry/TP/SL and the resolved folder name (candle replay).

Notional per ticket: 397.2–400.2 USDT (14/14 are ~400 USDT clips). Maker fills (LIMIT entries) pay 0 fee;
taker fills (STOP_MARKET entries + all exits) pay ~0.04%.

## 1. Win/loss, model vs venue

| | model (candles) | venue (Aster, net of fees) |
|---|---|---|
| resolved tickets | 14 | 14 |
| wins / losses | 3 / 11 | 3 / 11 |
| win rate | 21.4% | 21.4% |
| avg win | +7.04% | +7.01% |
| avg loss | −2.47% | −2.66% |
| sum | −6.08% | −8.23% |
| USDT | ≈ −24.1 | −32.29 realized net (−29.53 gross − 2.76 fees) |

**No outcome flips.** Every WIN is still a win after slippage and fees; every LOSS is still a loss.
The percentage win/loss does not need adjusting — the *magnitudes* do: losses are 0.2–0.5 pt deeper
than booked, wins ~0.03–0.05 pt shallower.

## 2. Slippage per ticket (bps vs the ticket level)

| ticket | side | entry vs ticket | exit vs TP/SL | model % | venue % | net after fee |
|---|---|---|---|---|---|---|
| SOLUSDT LIMIT 12-18 | SHORT | 0.0 | stop +4.8 (worse) | −2.88 | −2.93 | −2.97 |
| ZECUSDT STOP 12-18 | SHORT | **+21.6 worse** | stop +12.1 worse | −4.76 | −5.12 | −5.20 |
| ANTUSDT LIMIT 12-18 | LONG | 0.0 | TP −2.7 better | +7.14 | +7.17 | +7.16 |
| ETHUSDT LIMIT 12-19 | LONG | 0.0 | stop +6.9 worse | −2.45 | −2.52 | −2.55 |
| SOLUSDT LIMIT 12-19 | LONG | 0.0 | stop −13.9 better | −2.63 | −2.77 | −2.81 |
| ENAUSDT STOP 12-19 | LONG | +7.0 worse | TP −8.3 better | +7.71 | +7.73 | +7.64 |
| BNBUSDT LIMIT 12-20 | LONG | 0.0 | stop +0.2 | −1.57 | −1.56 | −1.60 |
| HYPEUSDT LIMIT 12-20 | SHORT | 0.0 | TP +0.8 | +6.27 | +6.27 | +6.23 |
| ANTUSDT LIMIT 12-21 | SHORT | 0.0 | stop −0.7 better | −2.82 | −2.81 | −2.83 |
| ETHUSDT STOP 12-21 | SHORT | **+39.2 worse** | stop −0.7 better | −2.05 | −2.44 | −2.52 |
| ASTERUSDT LIMIT 12-22 | SHORT | 0.0 | stop +22.4 worse | −2.00 | −2.23 | −2.27 |
| NVDAUSDT STOP 12-22 | SHORT | +8.1 worse | stop +4.4 worse | −2.16 | −2.29 | −2.31 |
| BNBUSDT STOP 12-23 | SHORT | +8.3 worse | stop +3.3 worse | −2.34 | −2.46 | −2.54 |
| BTCUSDT STOP 12-23 | SHORT | −0.7 better | stop +3.4 worse | −1.54 | −1.58 | −1.66 |

## 3. Where the money actually leaks

- **Entry slippage, LIMIT: exactly 0.0 bps on 8/8.** A resting limit is filled at its own price — the journal's
  entry assumption is exact for this order type.
- **Entry slippage, STOP_MARKET: 14.1 bps average adverse** (7.0 → 39.2), 5 of 6 worse. A stop-market
  pays the spread and the first tick of the breakout.
- **Exit slippage, stops: +3.3 bps average adverse** (range −13.9 … +22.4) — a stop-market exit is filled
  on the first print beyond the level in a moving book.
- **Exit slippage, take-profits: −3.4 bps average favourable** (0.8, −2.7, −8.3) — the TP is touched,
  not crossed.
- **Fees: 2.758 USDT total, 0.0495% of notional per round trip.** Maker entries are free; every
  taker leg costs 0.04%.

## 4. Cost ranking of the drag

| source | cost on the 14 tickets | per ticket |
|---|---|---|
| slippage (gross venue − model) | −1.46% = **−5.8 USDT** | −0.41 USDT |
| fees | **−2.76 USDT** | −0.20 USDT |
| **total drag** | **−8.6 USDT** | −0.61 USDT |

Slippage is 2.1× the fee bill, and 65% of it comes from two STOP_MARKET entries
(ETH 12-21 +39.2 bps = −0.39 pt, ZEC 12-18 +21.6 bps = −0.36 pt) plus one stop exit (ASTER +22.4 bps).

## 5. What to do with it

1. The journal's win/loss record needs **no re-grading** — slippage never flipped a ticket.
2. It needs a **cost line**: a `STOP_MARKET` ticket earns ~14 bps less on entry than its booked price,
   so its effective R:R is worse than the ticket shows. A 2.0 R:R stop entry runs ~1.9 in practice.
3. Breakeven moves: on a ~2.5% stop, 14 bps entry + 3 bps exit + 5 bps fee ≈ 0.22% round trip —
   about 9% of the risk budget. Not fatal, but it is the reason a −2.45% model loss books at −2.55%.
