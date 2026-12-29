# Review — TAOUSDT SHORT, closed at market 2026-12-29T10:16:23Z

**Outcome: EXPIRED+0.80%** — position closed at market after the primary falsifier fired; NOT a TP. Gross price move +0.80% on one unit (176.60 → 175.18286); net +5.33 USDT on 4 TAO after fees and funding.

## Fill and exit actually observed (venue's own stamps, Mark read-only 10:16Z)
- ENTRY: orderId 612572941, SELL LIMIT 4 @ 176.600, clientOrderId TAO-1411Z-ENTRY-17660. Created 2026-12-28T16:12:27Z; **filled 2026-12-28T21:21:03Z** (venue time 1798492863150), four maker fills, commission 0, cumQuote 706.4000000. (The 28 Dec stage-0 estimate from the 15m bar was "21:15Z"; the venue's own fill stamp is 21:21:03Z — same 21:00Z 1h candle, grading unchanged.)
- CLOSE: orderId 613856527, BUY MARKET reduceOnly 4, clientOrderId ecLBim9hrPhHkAlcsKBq5o. **Filled 2026-12-29T10:16:23Z** (time 1798539383272), avgPrice **175.1828600**, three fills: 2.0010 @ 175.190, 1.1420 @ 175.180, 0.8570 @ 175.170; cumQuote 700.7314400.
- TP 612938629 (TAKE_PROFIT_MARKET 167.160) and SL 612938630 (STOP_MARKET 183.500): both **EXPIRED** at 10:16:23Z with the close, executedQty 0 — neither triggered. They ended because the position they guarded closed, not by manual cancel.
- Realized PnL gross 706.4000000 − 700.7314400 = **+5.66856 USDT**; commission **0.28029256**; funding while held **−0.05400162** (00:00Z −0.00759806, 04:00Z −0.00214506, 08:00Z −0.04425850; the short PAID funding on the 00/04/08Z settlements as TAO flipped to longs-pay). **Net +5.33426582 USDT.**

## Window walked
Aster public 1h klines 2026-12-28T16:00Z → 2026-12-29T10:00Z (19 bars, fetched 10:57Z, outcome_candles.csv), plus the venue close stamp. place_at 16:03:51Z; resting 16:03→21:21Z (hourly highs 176.03/175.60/175.19/174.36/176.16, never above 176.60); fill 21:21Z; position open 21:21Z → 10:16:23Z.

## Why it ended
The ticket's primary falsifier — "a completed 1h close ABOVE 177.66 that holds" — fired decisively at 04:00Z: 03:00Z C178.29 (first close above), 04:00Z C180.48 H181.22 on 2256 TAO (~10-30x baseline, the squeeze of the 180.5-181.5 short-liquidation magnet the 28 Dec close-out named), 05:00Z C178.15 and 06:00Z C177.93 = four consecutive closes above the ceiling. The stronger 4h falsifier (>180.40) never fired (04-08Z 4h bar closed 176.05), but the primary already had. The squeeze fully retraced to ~176 by 08-09Z. The 09:44Z run recommended close ("the sleeve exits on the reason before the venue exits on the price"); Eric gave the go; Mark closed at market 10:16:23Z @ 175.18286, booking +0.80% gross while the position was still in profit. The stop 183.50 was never threatened (window high 181.22). Closing on the fired falsifier rather than holding a refuted thesis because price came back is the discipline the record prices (the ZEC-28-Dec outcome-bias failure).

## Account after
Flat. availableBalance 2110.10562758 (USDF 2050.88250563 + USDT 59.63802559 wallet), totalInitialMargin 0, totalMaintMargin 0, no open orders. The +5.33 net is in the USDT wallet (54.25 → 59.64 across the close).