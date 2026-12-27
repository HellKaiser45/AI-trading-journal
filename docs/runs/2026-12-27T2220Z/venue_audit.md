# Venue audit — run 2026-12-27T2220Z (READ-ONLY)

Execution desk handover for the director's stage 0 book review.
Venue: Aster futures (`https://fapi.asterdex.com`), account_id `main` (only configured account, accountAlias `AuoCfWoCmYAuSg`).
Fetch window: 2026-12-27T22:19:58Z → 22:22:39Z (shell clock readings bracketing three call batches: A ≈ 22:20:00Z, B ≈ 22:21:04Z, C ≈ 22:22:39Z). All calls were GET / read-only. **Nothing was placed, amended, canceled, transferred, and no setting was changed.**

## 0. Signed-call status: SUCCESS this run

The previous cycle's "SIGNED CALLS UNAVAILABLE — signature check fails" **does not reproduce**. Every signed endpoint called this run returned authenticated account data: `/fapi/v3/balance`, `/fapi/v3/positionRisk`, `/fapi/v3/openOrders` (×4), `/fapi/v3/allOrders` (×4), `/fapi/v3/userTrades` (×4), `/fapi/v3/order` (×1). No auth/signature error was returned by the venue on any call.

One tooling nuance, quoted verbatim: the `get_balance` MCP wrapper raised a schema error while carrying the **complete venue payload inside the error text**:

> `Error calling tool 'get_balance': structured_content must be a dict or None. Got list: [{'accountAlias': 'AuoCfWoCmYAuSg', 'asset': 'BONUSUSD', ...`

The venue response itself was a valid authenticated balance list (reproduced in §2 below). This is a client-side output-schema complaint, not a venue or signature failure. The call was not retried (same wrapper shape would recur; weight 5 saved).

## 1. Fetch log (endpoint → what it returned → fetch time)

| # | Endpoint (all GET) | Params | Batch/fetch (UTC) | Result |
|---|---|---|---|---|
| 1 | /fapi/v3/ping | — | A ~22:20:00Z | `{}` — transport OK |
| 2 | /fapi/v3/balance | signed | A ~22:20:00Z | full balance list (via wrapper error text, §0) |
| 3 | /fapi/v3/positionRisk | signed, no symbol (all) | A ~22:20:00Z | all symbols; exactly 3 non-zero positions (§3) |
| 4 | /fapi/v3/openOrders | symbol=BTCUSDT | A ~22:20:00Z | 2 resting legs (§4.1) |
| 5 | /fapi/v3/openOrders | symbol=HYPEUSDT | A ~22:20:00Z | 2 resting legs (§4.2) |
| 6 | /fapi/v3/openOrders | symbol=AVAXUSDT | A ~22:20:00Z | 2 resting legs (§4.3) |
| 7 | /fapi/v3/openOrders | symbol=TAOUSDT | A ~22:20:00Z | `[]` — nothing resting |
| 8 | /fapi/v3/ticker/24hr | symbol=BTCUSDT | A ~22:20:00Z | §5; closeTime 22:19:55.550Z |
| 9 | /fapi/v3/ticker/24hr | symbol=HYPEUSDT | A ~22:20:00Z | §5; closeTime 22:19:19.650Z |
| 10 | /fapi/v3/ticker/24hr | symbol=AVAXUSDT | A ~22:20:00Z | §5; closeTime 22:16:26.700Z |
| 11 | /fapi/v3/ticker/24hr | symbol=TAOUSDT | A ~22:20:00Z | §5; closeTime 22:09:43.350Z |
| 12 | /fapi/v3/allOrders | symbol=TAOUSDT, startTime=1798323600000 (2026-12-26T22:20Z), limit=100 | B ~22:21:04Z | 3 orders, all CANCELED — the OLD 179.7 ticket only (§4.4) |
| 13 | /fapi/v3/userTrades | symbol=TAOUSDT, same 24h window | B ~22:21:04Z | `[]` — zero TAO fills in 24h |
| 14 | /fapi/v3/userTrades | symbol=BTCUSDT, startTime=1798231800000 (2026-12-25T20:50Z) | B ~22:21:04Z | 1 fill (§4.1) |
| 15 | /fapi/v3/userTrades | symbol=HYPEUSDT, same window | B ~22:21:04Z | 1 fill (§4.2) |
| 16 | /fapi/v3/userTrades | symbol=AVAXUSDT, same window | B ~22:21:04Z | 4 fills: entry 69 + market close 34 (§4.3) |
| 17 | /fapi/v3/allOrders | symbol=BTCUSDT, same window | C ~22:22:39Z | 3 orders: entry FILLED + 2 legs NEW |
| 18 | /fapi/v3/allOrders | symbol=HYPEUSDT, same window | C ~22:22:39Z | 4 orders: entry FILLED, TP NEW, old SL 67.3 CANCELED, new SL 68.3 NEW |
| 19 | /fapi/v3/allOrders | symbol=AVAXUSDT, same window | C ~22:22:39Z | 5 orders (entry absent — placed before window; read back separately, #20) |
| 20 | /fapi/v3/order | symbol=AVAXUSDT, orderId=1689143389 | C ~22:22:39Z | FILLED; **placed 2026-12-24T10:21:54.681Z** |
| 21 | /fapi/v3/klines | symbol=TAOUSDT, interval=1m, since=1798408200000 (2026-12-27T21:50Z), limit=60 | C ~22:22:39Z | 33 bars 21:50→22:22Z; low 183.25, high 184.20, last 184.02 |

## 2. Account balances — GET /fapi/v3/balance (batch A, ~22:20:00Z)

Verbatim venue numbers (asset: balance / crossWalletBalance / crossUnPnl / availableBalance / maxWithdrawAmount / updateTime):

| Asset | balance | crossUnPnl | availableBalance | maxWithdrawAmount | updateTime (ms → UTC) |
|---|---|---|---|---|---|
| USDT | **−45.34257584** | **+10.79916197** | 566.55401941 | 0.00000000 | 1798401600064 → 2026-12-27T20:00:00.064Z |
| USDC | 700.00000000 | 0.00000000 | 566.22809933 | 566.22809933 | 1787845212566 → 2026-08-27T15:40:12.566Z |
| USDF | 84.31414004 | 0.00000000 | 566.55401941 | 84.31414004 | 1798097149673 → 2026-12-24T07:25:49.673Z |
| USD1 | 38.94721250 | 0.00000000 | 561.20962644 | 38.94721250 | 1797390090254 → 2026-12-16T03:01:30.254Z |
| ASTER | 0.00002313 | 0.00000000 | 1181.28153899 | 0.00002313 | 1769717935112 |

All other returned assets (BONUSUSD, U, SNDKB, NVDAB, SOL, BNB, ETH, BUSD, CRCLB, APX, CAKE, WBETH, BTC, SPCXB, TSLAB, MSTRB, SKHYB, JLP, USDG, AFEE, MUB, ASBNB) have balance 0.00000000; several nonetheless report non-zero `availableBalance` (e.g. BONUSUSD 566.11493863, CAKE 217.27535559, JLP 153.19245901, AFEE 283.09993006) — reported exactly as the venue returned them, not interpreted.

Facts, not diagnosis: the USDT wallet balance is **negative** (−45.34257584) while `availableBalance` is positive (566.55401941) and 700 USDC sits in the account. Multi-asset mode was **not** queried (weight 30, outside the requested fetch list), so no claim is made about why. Cross-check: USDT `crossUnPnl` +10.79916197 equals the sum of the three live positions' unrealized PnL to the last digit (§3).

## 3. Positions — GET /fapi/v3/positionRisk, all symbols, one call (batch A, ~22:20:00Z)

Exactly three non-zero positions in the entire returned list; every other symbol is flat (`positionAmt` 0). One-way mode (`positionSide: BOTH` on all records).

| Symbol | positionAmt | entryPrice | markPrice | unRealizedProfit | liquidationPrice | leverage | marginType | notional | updateTime (ms → UTC) |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSDT | **−0.010** (SHORT) | 49900.0 | 49861.91454710 | **+0.38085452** | 127989.74474169 | 5 | cross | −498.61914547 | 1798234704268 → 2026-12-25T21:38:24.268Z |
| HYPEUSDT | **+7.27** (LONG) | 68.7 | 70.18800000 | **+10.81776000** | 0 (as returned) | 5 | cross | 510.26676000 | 1798258040783 → 2026-12-26T04:07:20.783Z |
| AVAXUSDT | **+35** (LONG) | 5.79 | 5.77858707 | **−0.39945255** | 0 (as returned) | 10 | cross | 202.25054745 | 1798316686979 → 2026-12-26T20:24:46.979Z |
| TAOUSDT | 0.0000 (flat) | 0.0 | 184.02000000 | 0.00000000 | 0 | 5 | cross | 0 | 0 |

`isolatedMargin`/`isolatedWallet` are 0 on all four (cross). The venue returns `liquidationPrice: "0"` for HYPE and AVAX — quoted as-is; no liq price is computed by this desk. uPnL sum: 0.38085452 + 10.81776000 − 0.39945255 = **10.79916197** = USDT crossUnPnl ✓.

## 4. The four tickets, venue truth

### 4.1 PENDING_2026-12-25T2050Z_BTCUSDT — **FILLED-AND-BRACKETED**

trade.toml: SHORT LIMIT 49900, fill_price 49900, TP 48300, SL 50720, place_at 2026-12-25T20:53:32Z.

- **Entry** (allOrders #17 + userTrades #14): orderId **35587827053**, SELL LIMIT 49900, GTC, origQty 0.010, status FILLED, avgPrice 49900.0000. Order placed (`time`) 1798232733678 → **2026-12-25T21:05:33.678Z**; filled (`updateTime`/trade time) 1798234704200 → **2026-12-25T21:38:24.200Z**. Trade id 152822254, maker=true, commission 0, quoteQty 499. Fill price matches recorded fill_price exactly.
- **TP leg resting** (openOrders #4): orderId **35589290072**, BUY **LIMIT 48300**, origQty 0.010, executedQty 0, GTC, reduceOnly=true, closePosition=false, workingType=CONTRACT_PRICE, priceProtect=false, status NEW, time 1798235637175 → 2026-12-25T21:53:57.175Z. (Maker limit TP, not TAKE_PROFIT_MARKET.)
- **SL leg resting** (openOrders #4): orderId **35589290073**, BUY **STOP_MARKET**, stopPrice **50720**, origQty 0.010, executedQty 0, GTC, reduceOnly=true, closePosition=false, workingType=CONTRACT_PRICE, priceProtect=false, status NEW, same placement time 2026-12-25T21:53:57.175Z.
- **Level check vs trade.toml: exact match** (entry 49900 / TP 48300 / SL 50720). Leg qty 0.010 = |positionAmt| ✓. No other BTC orders exist in the window.
- 24h tape (ticker #8): high 50409.2 < SL 50720; low 48931.7 > TP 48300 → bracket untouched in the last 24h.
- Gaps named (timestamps, not levels): venue entry placement 21:05:33.678Z vs place_at 20:53:32Z (**+12m02s**); fill 21:38:24.200Z → legs 21:53:57.175Z = **15m33s with no protective legs on the venue**.

### 4.2 PENDING_2026-12-25T2050Z_HYPEUSDT — **FILLED-AND-BRACKETED**

trade.toml: LONG LIMIT 68.7, fill_price 68.7, TP 70.9, SL 68.3, place_at 2026-12-25T20:53:27Z.

- **Entry** (allOrders #18 + userTrades #15): orderId **2943837290**, BUY LIMIT 68.70000, GTC, origQty 7.27, FILLED, avgPrice 68.7000000. Placed 1798232731276 → **2026-12-25T21:05:31.276Z**; filled 1798258040700 → **2026-12-26T04:07:20.700Z**. Trade id 24475868, maker=true, commission 0, quoteQty 499.4490000. Matches fill_price exactly.
- **TP leg resting** (openOrders #5): orderId **2945264682**, SELL **LIMIT 70.90000**, origQty 7.27, executedQty 0, GTC, reduceOnly=true, closePosition=false, CONTRACT_PRICE, priceProtect=false, NEW, time 1798276633073 → **2026-12-26T09:17:13.073Z**.
- **SL leg resting** (openOrders #5): orderId **2946406531**, SELL **STOP_MARKET**, stopPrice **68.30000**, origQty 7.27, executedQty 0, GTC, reduceOnly=true, closePosition=false, CONTRACT_PRICE, priceProtect=false, NEW, clientOrderId `hype_sl_6830`, time 1798316714269 → **2026-12-26T20:25:14.269Z**.
- **Trail history** (allOrders #18): original SL orderId **2945264683**, STOP_MARKET stopPrice **67.30000**, placed with the TP at 2026-12-26T09:17:13.073Z, status **CANCELED**, updateTime 1798316716400 → **2026-12-26T20:25:16.400Z**. The venue trail happened at **20:25:14Z** (new leg) / 20:25:16Z (cancel); the folder's 2026-12-27T09:55Z log note says "26 Dec 20:45Z trail" — **~20 minutes off; the venue timestamp is the truth**.
- **Level check vs trade.toml: exact match** (68.7 / 70.9 / 68.3 — the toml was already corrected to the trailed 68.3). Leg qty 7.27 = positionAmt ✓.
- 24h tape (ticker #9): high 70.65000 < TP 70.9; low 68.56100 > SL 68.3 → bracket untouched in the last 24h.
- Gaps named: entry placement 21:05:31.276Z vs place_at 20:53:27Z (**+12m04s**); fill 2026-12-26T04:07:20.700Z → first legs 09:17:13.073Z = **5h09m53s with no protective legs on the venue**.

### 4.3 PENDING_2026-12-26T0300Z_AVAXUSDT — **FILLED-AND-BRACKETED** (resized 69 → 35, already journaled)

trade.toml: LONG LIMIT 5.79, fill_price 5.79, TP 6.06, SL 5.63, place_at 2026-12-26T03:00:00Z (backfill folder; no size field exists in the format).

- **Entry** (get_order #20 + userTrades #16): orderId **1689143389**, BUY LIMIT 5.7900, GTC, origQty **69**, FILLED, avgPrice 5.7900, cumQuote 399.5100, clientOrderId `web_st_ZlZA1XhY1kWuHIm_x`. **Placed (`time`) 1798107714681 → 2026-12-24T10:21:54.681Z**; filled 1798257360150 → **2026-12-26T03:56:00.150Z**. Trade id 7279244, maker=true, commission 0. This order predates the allOrders window start (2026-12-25T20:50Z), which is why it is absent from #19; the direct order query read it back. **This pins the backfill log's "re-placement moment NOT in the record" to 2026-12-24T10:21:54.681Z** — inside the reconstruction window it named (after the parent ticket's 2026-12-24T09:46:29Z placement, before its 2026-12-25T15:31:54Z pull). Fill is in the 03:00Z candle the backfill identified ✓.
- **Original bracket (qty 69), now CANCELED** (allOrders #19): TP orderId **1691456673** TAKE_PROFIT_MARKET stopPrice 6.0600 and SL orderId **1691456674** STOP_MARKET stopPrice 5.6300, both SELL, MARK_PRICE, priceProtect=true, GTE_GTC, `web_st_` client ids, placed 1798257360231 → 2026-12-26T03:56:00.231Z (81 ms after the fill — auto-spawned, same chain hash as the entry). CANCELED at 1798316704500 → **20:25:04.500Z** (TP) and 1798316706050 → **20:25:06.050Z** (SL).
- **Half-close** (allOrders #19 + userTrades #16): orderId **1692304843**, SELL MARKET reduceOnly, clientOrderId `avax_halve_34`, origQty 34, FILLED, avgPrice **5.7355**, cumQuote 195.0070, time 1798316686976 → **2026-12-26T20:24:46.950Z**. Fills: 17 @ 5.7360 (rPnL −0.91800000), 12 @ 5.7350 (−0.66000000), 5 @ 5.7350 (−0.27500000); realizedPnl total **−1.85300000**, commission total **0.07800280** → net **−1.93100280 USDT**. Matches the backfill log's −1.931 exactly.
- **Current legs resting, qty 35** (openOrders #6): TP orderId **1692305023**, SELL **TAKE_PROFIT_MARKET**, stopPrice **6.0600**, origQty 35, executedQty 0, GTC, reduceOnly=true, closePosition=false, workingType=**MARK_PRICE**, priceProtect=**true**, NEW, clientOrderId `avax_tp_606_35`, time 1798316699874 → **2026-12-26T20:24:59.874Z**. SL orderId **1692305053**, SELL **STOP_MARKET**, stopPrice **5.6300**, origQty 35, executedQty 0, GTC, reduceOnly=true, closePosition=false, **MARK_PRICE**, priceProtect=**true**, NEW, clientOrderId `avax_sl_563_35`, time 1798316702680 → **2026-12-26T20:25:02.680Z**.
- **Level check vs trade.toml: exact match** (5.79 / 6.06 / 5.63). Leg qty 35 = positionAmt ✓. The 69→35 resize is venue history already documented in the folder's backfill log; trade.toml has no size field, so no toml discrepancy.
- 24h tape (ticker #10): high 5.8360 < TP 6.06; low 5.6940 > SL 5.63 → bracket untouched in the last 24h.

### 4.4 PENDING_2026-12-27T2150Z_TAOUSDT — **ABSENT** (ticket never placed; prior cycle's log confirmed)

trade.toml: LONG LIMIT 181.2, TP 190.0, SL 178.4, place_at 2026-12-27T21:50:00Z, no fill_price. Prior cycle logged "SIGNED CALLS UNAVAILABLE — ticket NOT placed".

- **Position**: TAOUSDT positionAmt **0.0000**, entryPrice 0.0, notional 0, updateTime 0 (positionRisk #3). No TAO position exists.
- **Open orders**: `[]` (openOrders #7). Nothing resting.
- **Fills, last 24h**: `[]` (userTrades #13, window from 2026-12-26T22:20Z). No TAO fill of any kind.
- **Order history, last 24h** (allOrders #12): exactly 3 orders, all **CANCELED**, and all belong to the **prior** ticket (EXPIRED_2026-12-27T1000Z_TAOUSDT, the 179.7/189.5/174.3 geometry, qty 2.8):
  - orderId **610295155** — BUY LIMIT **179.700**, origQty 2.8000, executedQty 0, clientOrderId `tao_long_entry_1797`, placed 1798366051320 → 2026-12-27T10:07:31.320Z, canceled (updateTime) 1798397966150 → **2026-12-27T18:59:26.150Z**.
  - orderId **610295308** — SELL STOP_MARKET stopPrice **174.300**, reduceOnly=true, qty 2.8000, `tao_long_sl_1743r`, placed 10:07:38.722Z, canceled 18:59:26.150Z.
  - orderId **610295344** — SELL TAKE_PROFIT_MARKET stopPrice **189.500**, reduceOnly=true, qty 2.8000, `tao_long_tp_1895r`, placed 10:07:41.724Z, canceled 18:59:26.150Z.
- **No order at 181.2 / 190.0 / 178.4 exists or ever existed in the window. The 181.2 bid was never placed and never filled.** The prior cycle's "ticket NOT placed" statement is confirmed by the venue.
- Tape context (facts, not grading): 24h ticker (#11) last 184.020, +0.360%, high 189.350, low 179.580, quoteVolume 1,463,024.240, closeTime 22:09:43.350Z. 1m klines since place_at 21:50Z through 22:22Z (#21): **low 183.25, high 184.20, last 184.02** — since the ticket was written, price has not come within 2.05 points (≈1.13%) of the 181.2 bid. Whether/when to place is the director's decision; this desk placed nothing.

## 5. 24h tickers — GET /fapi/v3/ticker/24hr (batch A, ~22:20:00Z)

| Symbol | lastPrice | change% | high | low | quoteVolume | closeTime (UTC) |
|---|---|---|---|---|---|---|
| BTCUSDT | 49858.9 | +1.258 | 50409.2 | 48931.7 | 325,285,680.47 | 2026-12-27T22:19:55.550Z |
| HYPEUSDT | 70.18800 | +1.248 | 70.65000 | 68.56100 | 9,696,897.96 | 2026-12-27T22:19:19.650Z |
| AVAXUSDT | 5.7790 | +0.679 | 5.8360 | 5.6940 | 46,421.26 | 2026-12-27T22:16:26.700Z |
| TAOUSDT | 184.020 | +0.360 | 189.350 | 179.580 | 1,463,024.24 | 2026-12-27T22:09:43.350Z |

Snapshot freshness differs by symbol (TAO ~13 min old, AVAX ~6 min old at fetch); lastPrice vs positionRisk markPrice are consistent (HYPE 70.188 = mark; TAO 184.020 = mark; BTC 49858.9 last vs 49861.91 mark; AVAX 5.7790 last vs 5.77858707 mark).

## 6. Discrepancy register (ticket folder vs venue)

**No level discrepancies.** Every resting leg matches its trade.toml TP/SL exactly; every fill matches the recorded fill_price exactly. The gaps that exist are timestamps, history, and reporting artifacts:

1. **D1 — placement lag (BTC, HYPE):** trade.toml place_at 20:53:32Z / 20:53:27Z vs venue entry-order `time` 21:05:33.678Z / 21:05:31.276Z (+~12 min). The ticket moment and the venue moment differ; levels unaffected.
2. **D2 — BTC unprotected window:** fill 21:38:24.200Z → bracket legs 21:53:57.175Z (15m33s with no TP/SL on the venue).
3. **D3 — HYPE unprotected window + trail-time correction:** fill 2026-12-26T04:07:20.700Z → first legs 09:17:13.073Z (5h09m53s naked). The SL trail 67.30→68.30 executed at venue time **20:25:14.269Z** (cancel of old leg 20:25:16.400Z), not the "20:45Z" written in the folder's 2026-12-27T09:55Z note. Venue is truth; old log lines are not rewritten.
4. **D4 — AVAX re-placement moment resolved:** the backfill's "moment the ticket was placed a second time is NOT in the record" is now a venue fact: **2026-12-24T10:21:54.681Z**, orderId 1689143389. The 69→35 half-close (−1.93100280 USDT net) was already journaled and is confirmed to the digit.
5. **D5 — liquidationPrice "0":** venue returns 0 for HYPE and AVAX (cross); BTC shows 127989.74474169. Reported verbatim, not interpreted.
6. **D6 — negative USDT wallet:** balance −45.34257584 with positive availableBalance 566.55401941 and 700 USDC held. Venue fact; cause not diagnosed (multi-asset mode not queried, out of requested scope).
7. **D7 — get_balance wrapper schema error:** quoted verbatim in §0; the authenticated payload was complete inside the error text. Not a venue failure.
8. **D8 — ticker staleness spread:** TAO closeTime 22:09:43Z and AVAX 22:16:26Z vs BTC 22:19:55Z / HYPE 22:19:19Z at the same fetch moment.

## 7. Cross-checks passed

- Sum of position uPnL (10.79916197) == USDT crossUnPnl (10.79916197), exact.
- Resting leg qty == |positionAmt| on all three filled symbols (0.010 / 7.27 / 35).
- All six resting legs: reduceOnly=true, closePosition=false, positionSide=BOTH, status NEW, executedQty 0.
- No stray orders on any of the four symbols beyond the six legs (and TAO's three canceled history records); no other non-zero position anywhere in the all-symbol positionRisk list.
- Every order id in this audit was read back from a venue response (openOrders, allOrders, userTrades, or get_order) — none inferred.

## 8. Verdicts for the director

| Folder | Verdict |
|---|---|
| PENDING_2026-12-25T2050Z_BTCUSDT | **FILLED-AND-BRACKETED** — SHORT 0.010 @49900, TP 48300 (LIMIT, id 35589290072) + SL 50720 (STOP_MARKET, id 35589290073) resting, uPnL +0.38085452 |
| PENDING_2026-12-25T2050Z_HYPEUSDT | **FILLED-AND-BRACKETED** — LONG 7.27 @68.7, TP 70.9 (LIMIT, id 2945264682) + SL 68.3 (STOP_MARKET, id 2946406531) resting, uPnL +10.81776000 |
| PENDING_2026-12-26T0300Z_AVAXUSDT | **FILLED-AND-BRACKETED** — LONG 35 @5.79 (was 69, halved 2026-12-26T20:24:46Z), TP 6.06 (TP_MARKET, id 1692305023) + SL 5.63 (STOP_MARKET, id 1692305053) resting, MARK_PRICE+protect, uPnL −0.39945255 |
| PENDING_2026-12-27T2150Z_TAOUSDT | **ABSENT** — no position, no open order, no fill; the 181.2 bid was never placed (prior cycle's log confirmed). Signed calls work this run; placement awaits the director. |

Signed calls: **WORK** (all signed endpoints returned authenticated data; one client-side wrapper schema error on get_balance, payload intact).
State changes this run: **NONE**. Grading: not done here (memory desk). New trade ideas: none.
