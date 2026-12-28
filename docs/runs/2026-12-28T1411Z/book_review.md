# Book review — run 2026-12-28T1411Z (execution desk, stage 0)

Written 2026-12-28T14:14Z. Journal HEAD at run start: `23378c4` (fresh clone). Venue reads on
account `main` (alias AuoCfWoCmYAuSg), Aster fapi.asterdex.com `/fapi/v3/`, READ-ONLY.
Raw payloads + per-call UTC ledger: `artifacts/stage0_book_scratch/run_2026-12-28T1411Z/`
(`fetch_log.json`, `klines_1h_ZECUSDT.json`, `klines_1m_ZECUSDT.json`, `order_3047520692.json`,
`strategy_open_order_40104027.json`, `open_orders_all_and_ZECUSDT.json`,
`my_trades_ZECUSDT.json`, `positions_summary.json`, `balance_USDT.json`, `btc_snapshot.json`,
`analyze.py`, `analysis.json`). **ZERO venue writes this run** — no placement, amendment,
cancel, setting change or transfer; the protective-leg emergency was NOT triggered (both legs
spawned correctly, see §2).

## 1. VERDICT — PENDING_2026-12-28T0941Z_ZECUSDT — FILLED, still PENDING (position open)

The resting SHORT LIMIT filled. The ticket is no longer a resting order — it is a live
position with BOTH protective legs resting on the venue:

- **Entry order 3047520692 — FILLED.** SELL LIMIT 1.000 @ 786.80, avgPrice **786.8000**,
  executedQty 1, cumQuote 786.8000000, status FILLED, `updateTime` 1798464131550 =
  **2026-12-28T13:22:11.550Z** (unchanged since placement for the resting phase, now the fill
  moment). clientOrderId ZEC-0941Z-ENTRY-78680; chain hash 0x1eb1a5ad…b74f011; stpMode
  EXPIRE_MAKER.
- **Fill on the trade tape** (`userTrades` ZECUSDT since 10:41Z, one record): id **13635333**,
  SELL 1 @ 786.8000, quoteQty 786.80, **maker**, commission 0 USDT, realizedPnl 0,
  time 1798464131550 = 13:22:11.550Z. First 1m bar touching the offer: **13:22Z** (high
  786.90); the fill printed 11.55s into that minute.
- **Position now open**: `get_positions` ALL symbols = 654 records, **1 non-zero**:
  ZECUSDT `positionAmt -1.000`, entryPrice 786.8, markPrice 789.33714792,
  unRealizedProfit −2.53714792, liquidationPrice 1548.21023333, leverage 5, marginType cross,
  positionSide BOTH, notional −789.33714792 (updateTime 1798464131606 = 13:22:11.606Z).
  Everything else flat.
- **Bracket untouched since the fill**: no 1m bar since the fill has touched TP 742.94 or SL
  812 (max high after fill 797.40 @ 13:37Z, min low after fill 782.40 @ 13:28Z). The fill
  candle (13:00Z 1h: O782.41 H797.40 L780.00 C789.36) touched neither leg — no SL touch, no TP.

### The levels — keeping it alive vs. refuting it

- **Primary falsifier — a completed 1h close ABOVE 798.40 that holds**: **NOT printed.**
  Completed 1h closes since placement: 10:00Z 777.59, 11:00Z 776.62, 12:00Z 782.10,
  13:00Z **789.36**; max completed 1h close = 789.36, max completed 1h high = **797.40**
  (13:00Z bar) — still 1.00 BELOW 798.40. The breakdown is NOT reclaimed; thesis alive.
- **Miss condition — 766.44 breaks again and RUNS before a fill**: **NOT fired** (and moot now
  the entry filled). 1m min low since place_at = **774.50** (11:52Z), 8.06 above 766.44;
  766.44 support intact through the whole window.
- **Bracket**: TP 742.94 not touched (needs a 766.44 break and continuation — not yet);
  SL 812 not touched (the post-fill spike to 797.40 stayed 14.60 below the stop).
- **expire_at 2026-12-29T22:00:00Z** not reached (~32h away) — and now irrelevant: the ticket
  is a filled position, not a resting offer. Not closed for age.
- **Shared market-wide falsifier — BTC reclaim of 49900 that holds / close > 50666.6**:
  NOT fired. BTC completed 1h closes 48196.7 / 48312.6 / 48180.0 / 48124.2 / 48300.3 /
  **48600.2** (13:00Z, the latest completed); forming 14:00Z 48618.6; max high in the last
  20 hourly bars 48920.0 (13:00Z). All closes below 49900.

## 2. CARRIED OBLIGATION (risk_review §4) — SATISFIED, no manual leg needed

The API spawn-on-fill mechanism WORKED on this, its first live test. The SAME read that shows
the fill also shows BOTH legs **NEW with real orderIds ≠ 0**:

| leg | orderId | type | stopPrice | status | workingType / priceProtect | closePosition |
| --- | --- | --- | --- | --- | --- | --- |
| TP (sub2) | **3047795408** | TAKE_PROFIT_MARKET | 742.9400 | **NEW** | MARK_PRICE / true | true |
| SL (sub3) | **3047795409** | STOP_MARKET | 812 | **NEW** | MARK_PRICE / true | true |

Evidence (venue's own answers, 14:12:51Z):
- `strategyOpenOrder` OTOCO 40104027 (clientStrategyId ZEC-20261228T0941Z, strategyStatus
  WORKING, updateTime 1798464131550 = 13:22:11.550Z): sub1 status FILLED (avgPrice 786.8000);
  sub2 status NEW orderId **3047795408** (clientOrderId EJFtoxP42WErMfZQHhgxN7) stopPrice
  742.9400, TAKE_PROFIT_MARKET; sub3 status NEW orderId **3047795409** (clientOrderId
  z5MIbeOevmn9zvfXC1e3YN) stopPrice 812, STOP_MARKET. Both legs: firstDrivenId 1 /
  firstDrivenOn FILLED / firstTrigger PLACE_ORDER; secondDrivenId mutual-cancel OCO intact
  (TP→3, SL→2); reduceOnly true, closePosition true, quantity 0; workingType MARK_PRICE,
  priceProtect true; triggerTime 1798464131550 = 13:22:11.550Z.
- `openOrders` ALL symbols AND ZECUSDT = **exactly the two legs** (3047795409 SL, 3047795408
  TP), both NEW. No entry order remains (it filled).

**Conclusion:** both legs spawned NEW with real orderIds in the same read → the carried
obligation is met and the authorized protective emergency (manual protect / close at market)
is NOT invoked. **No venue write of any kind was made this run.** trade.toml gained
`fill_price = 786.80` (the real fill); no level was amended.

## 3. Candles — outcome_candles.csv (venue 1h OHLC, walk from the 10:00Z bar)

`trades/PENDING_2026-12-28T0941Z_ZECUSDT/outcome_candles.csv` written this run (Aster fapi
klines, 14:13:00Z). Columns time,open,high,low,close,note; the forming bar is marked:

| time (UTC) | open | high | low | close | note |
| --- | --- | --- | --- | --- | --- |
| 2026-12-28T10:00:00Z | 780.86 | 781.56 | 775.91 | 777.59 | completed |
| 2026-12-28T11:00:00Z | 777.87 | 784.50 | 774.50 | 776.62 | completed |
| 2026-12-28T12:00:00Z | 776.26 | 783.90 | 775.32 | 782.10 | completed |
| 2026-12-28T13:00:00Z | 782.41 | 797.40 | 780.00 | 789.36 | completed; FILL 13:22:11Z @786.80 |
| 2026-12-28T14:00:00Z | 788.40 | 789.84 | 787.26 | 789.36 | FORMING at fetch 14:13Z |

1m detail since place_at (211 bars, 10:41Z–14:11Z): max high **797.40** (13:37Z, after the
fill), min low **774.50** (11:52Z, before the fill); pre-fill max high 786.90 (the fill
minute). No 1m bar touched 812 or 742.94.

## 4. Forecast vs tape (anecdote; the full grade is the recap's job)

The forecast's entry leg realized — the LIMIT at 786.80 DID fill — about 1h20m later than the
forecast's 12:00Z mark (fill 13:22Z). Path diverged after: instead of rejecting straight down,
price ran up to 797.40 (13:37Z) and is holding ~789 (14:13Z). Realized completed closes
10:00–13:00Z: 777.59 / 776.62 / 782.10 / 789.36 vs forecast 780.7 / 784.6 / 786.8 / 783.9 —
the first three overshot lower, the 13:00Z came in higher. The endpoint (TP 742.94) is still
open: no falsifier (1h close > 798.40) has printed; the bracket, not the path, banks the money.

## 5. Venue state + balance reconciliation

- **Positions**: ZECUSDT SHORT −1.000 @ 786.8 (mark 789.337), everything else FLAT (653 zero
  records).
- **Open orders (whole account)**: exactly 2 — TP 3047795408 (742.94) and SL 3047795409 (812).
- **Balance** (`get_balance`, USDT): crossWalletBalance **−38.65258857**, crossUnPnl
  **−2.53714792**, availableBalance **624.07595725**. The −2.537 crossUnPnl matches the open
  ZEC position's unRealizedProfit (mark 789.337 − entry 786.8 = 2.537 × 1 unit short). The
  USDT wallet is negative because the position's margin is drawn from the multi-asset
  collateral pool; the account carries 700 USDC + 38.95 USD1 + 84.31 USDF etc. as collateral
  (available 624.08). Consistent with the stage-4 margin math (notional 786.80, 5x → ~157.36
  IM on the position).
- **Clock / marks**: ZEC premiumIndex time 1798467171000 = 2026-12-28T14:12:51.000Z, mark
  789.33714792 / index 789.31952527; ZEC ticker closeTime 1798467154300 =
  14:12:34.300Z, last 789.49 (24h −2.33%, high 835.57, low 766.44). Entry 786.80 is −0.32%
  vs mark — the position is a small loser on mark (−2.54 USDT), both legs far away.
- **Funding**: lastFundingRate 0.00010000 (+0.0100%/8h, the neutral pin), next 16:00Z.
- **Reconciliation**: venue (position −1 @ 786.8 + TP/SL NEW) = ticket folder (trade.toml now
  carries fill_price 786.80; outcome_candles.csv written) = git commit (this run).

## 6. Candidate-search market snapshot (2026-12-28T14:12–14:13Z)

- **ZEC**: mark **789.33714792** / index 789.31952527; last **789.49**; 24h −2.33% (high
  835.57 / low 766.44); last completed 1h close 789.36 (13:00Z), forming 14:00Z 789.36.
- **BTC**: mark **48607.30** / index 48622.14; last **48607.3**; 24h −2.35% (high 50409.2 /
  low 47659.2). Last completed 1h closes (Aster): 08:00Z 48196.7, 09:00Z 48312.6, 10:00Z
  48180.0, 11:00Z 48124.2, 12:00Z 48300.3, **13:00Z 48600.2**; forming 14:00Z 48618.6.
  Max high in the last 20 hourly bars 48920.0 (13:00Z).
- **Shared macro falsifier — BTC reclaim of 49900 that holds / close > 50666.6**: **NOT
  fired** — every recent hourly close is below 49k (latest 48600.2), ~1300 below 49900.

## 7. Non-goals honoured

ZERO venue writes (read-only); ZECUSDT only; no appointment/amendment/cancel/setting/transfer;
no other folder touched; no new ticket; levels untouched (only the required `fill_price`
added). The protective-leg emergency was not triggered because both legs spawned correctly.
