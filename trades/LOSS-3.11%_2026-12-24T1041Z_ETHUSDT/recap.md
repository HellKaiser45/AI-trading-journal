# Recap — LOSS-3.11%_2026-12-24T1041Z_ETHUSDT
**TL;DR** LOSS · the 1589.28 triple-top break was a holiday-thin wick: the fill candle's high was the whole MFE and its close came back 0.8% under the trigger, then one 34.5-point candle took 1547 — 16h later ETH printed 1624.75.

`ETHUSDT 1h · LONG STOP_MARKET 1592.5 · TP 1690.0 (+6.12%) / SL 1547.0 (−2.86%) · RR 2.14 · placed 24 Dec 10:32Z → settled 25 Dec 15:31Z (fill 24 Dec 15:00Z, SL 24 Dec 18:00Z) · P(fill) medium · P(TP|fill) low`

## Plan / predicted
1569.5 → 1572 → 1578 → 1585 → trigger 1592.5 at 14:00Z → 1601 → 1612 → 1621 → 1630 … → 1690.0 by 25 Dec 14:00Z; invalidated by an hourly close below 1547.0. The thesis: a LONG breakout over the 1589.28 / 1583.35 / 1584.34 ceiling of a converging triangle, with coin OI +3.58% 24h and 24h liquidations 1.46:1 short-heavy.

## Why (chart input)
The 4h panel was a converging triangle — a flat ceiling tested three times (19 Dec 1589.28, 20 Dec 1583.35, 22 Dec 1584.34) against rising lows (1242 → 1302 → 1446.17) — and spot 1569.5 sat above all six VWAPs after a 24 Dec base of 1527.75-1555.57 and an 08:00Z leg on $43.15M, the largest bar of the window. SL 1547 was placed under the 1553.02 shelf and the v12 VWAP 1550.9; TP 1690 under the 2 Dec 1697.8 cluster.

## What happened
Triggered in the 24 Dec 15:00Z candle (O 1574.58 H 1603.41 L 1567.00 C 1577.30), filled at 1592.5, venue 1594.75 after +14.1 bps taker slippage. That candle's high 1603.41 was the highest print of the ticket's life — MFE **+0.69%** vs the level (+0.54% vs the cost fill) — and the same candle closed at 1577.30, 0.8% back BELOW the trigger. The 16:00Z candle only reached 1591.34. The 18:00Z candle opened 1572.11 and fell to 1537.61, taking SL 1547 three hours after the fill, through both the 1553.02 shelf and the v12 VWAP 1550.9 in one hour; MAE **−3.45%** there. Gross −2.86% → booked **−3.11%** (exit fill 1546.49). The flush bottomed 1525.86 (24 Dec 20:00Z), then ETH made 1624.75 on 25 Dec 10:00Z — 2.0% above the entry level — and closed 1567.44 at 15:00Z. TP 1690 was never reached: max 1624.75, 4.0% short.

## Right / wrong
Right: the direction and the level. The 1589.28 ceiling did break (1603.41) and the up-leg did come — 1624.75 on 25 Dec is above both the entry and the break — and the read of rising coin OI as squeeze fuel, not exhaustion, was the correct one.
Wrong: the sequence, and the side of the wick the entry sat on. The forecast path contained no 1531 print; the market's actual order was break → full retrace to 1525.86 → rally. The ticket bought the wick, not the base, and the 1547 stop sat inside a range that a single hourly candle (1572.48 → 1537.61 = 34.5 pts = 2.7 x ATR14(1h) 12.84) covered on holiday liquidity.

## Why it went wrong
Two mechanisms, both written into the ticket's own falsification gate before it was placed:
1. **Holiday-thin wick.** The gate said in as many words that a breakout wick into 1589-1592 could print with almost no book behind it and just as easily fail, because 24 Dec had a 19:00Z early close and 25 Dec is a US holiday. The 15:00Z candle is exactly that: a spike to 1603.41 that closed at 1577.30, 0.8% under the trigger, inside the same hour. A stop entry filled there is a fill at the top of a sweep — the identical shape as BNBUSDT 448.0 thirty hours earlier (MFE +0.59%, the entire favourable excursion in hour one). The 16:00Z bar's 1591.34 never even matched the level again.
2. **The 24 Dec 18:00Z flush.** That candle opened 1572.11 and closed 1545.01 with a 1537.61 low, in the same hour BTC rolled 49,577.2 → 48,458.8 after its 16:00Z high 49,947.0 — the whole complex turned. The 1553.02 shelf (4% of the trailing 240h volume) and the v12 VWAP 1550.9 broke inside that one candle, and the 1547 stop sat between them and 1537.61, so it was taken by the wick, not by a close through structure.
The stop was not too tight in ATR terms (2.86% = 3.5 x ATR14 1h); it was too tight for the range the holiday flush printed. The counter-case the research log named — the $47.4M-profit whale short ETH and ANT — was on the right side of the 18:00Z leg, and the 1603.41 spike was the squeeze that paid them.

## Right trade
Hypothetical, same candles: LONG LIMIT 1531.49 (24 Dec 19:00Z low; the 1527.65 v24 / 1527.75 04:00Z low band sits just under it), SL below 1483.04 (23 Dec low), TP 1624.0 = **+5.9% to +6.3%**. Keeping the ticket's own thesis but entering after the flush — 1592.5 breakout re-placed on the 25 Dec 07:00Z reclaim — would have paid 1595 → 1624.75 = +1.9% with no stop inside the flush range.

## Lesson
1. A STOP_MARKET into a thrice-tested ceiling filled on a wick whose close (1577.30) was 0.8% back under the trigger, and its whole MFE was that candle's high: this is now two tickets in 30 hours (with BNBUSDT 448.0) where the fill candle closed back through the trigger and the trade died — check whether "fill candle closes beyond the trigger" separates the STOP_MARKET bucket's winners from its losers.
2. ATR14(1h) 0.82% did not describe the 24 Dec 18:00Z candle (34.5 pts = 2.7 ATR). Falsifiable on the next holiday-session ticket: because the observed range of the last 6 hourly bars was 2-3 x ATR, a stop placed at 2 x ATR rather than 3.5 x ATR from the level is still outside the noise and 1547 would have to have been 1495 to survive this flush.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
