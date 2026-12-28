# Run 2026-12-28T2212Z — PM desk (Arthur, CIO)

Mandate (Eric, CEO): find the best crypto trade opportunity now; scan volume/momentum, shortlist 3–5
liquid names, define concrete tickets, be honest about weak setups. **No account access this run —
zero venue writes.** Execution is Mark's.

## What the run did, in pipeline order

- **Stage 0 — book review.** ZEC `PENDING_2026-12-28T0941Z`: SL 812.00 touched (Aster 1h 20:00Z
  H 819.04; 15m 20:15Z bar) → **LOSS-3.21%**, folder renamed, `outcome_candles.csv` refreshed,
  `review.md` + `recap.md` written. TAO `PENDING_2026-12-28T1411Z`: SELL LIMIT 176.60 **filled**
  inside the 15m 21:15Z bar (H 177.23) → `fill_price = 176.60` added, **kept PENDING**,
  `outcome_candles.csv` created. The prior run's unresolved counterfactual (a wick over 176.60 in
  16:06–16:12Z) is **closed**: Aster 1m 16:00–16:15Z printed zero volume, flat 176.03.
  Carried obligation flagged for the execution desk: verify spawn-on-fill legs on that fill.
- **Stage 0b — registry.** `registry/traders_top10.json` (updated 2026-12-25T20:16:36Z, 4,064 rows,
  33 addresses) and `registry/audit.log` read. Reference only; nothing in it decided anything.
- **Stage 1 — scan.** No user image. Venue liquidity screen first (Aster 24h quote volume per
  symbol), then 24h/4h/12h change, ATR, volume ratio and range position on 1h, then 14-day 4h
  context (EMA20/50, RSI14, ATR). The liquidity screen is what killed the two best charts (LTC,
  LINK: $0.51M and $0.81M of daily turnover).
- **Stage 2 — research.** Class 1 geometry + Binance OI / top-trader ratio / taker ratio + Aster
  funding and premium; Class 3 wires (Cuba strikes, Coinbase hack, $200M liquidations, ZEC's
  Anthropic post-quantum driver); Class 2 FOMC minutes (partial verification, logged); Class 4 and
  Class 5 **not obtained — logged as gaps**.
- **Stage 3 — learning pass.** 29W / 44L / 10 EXPIRED±% / 28 never filled; net +47.24 gross
  pct-units; win rate 39.5%, avg win +5.30%, avg loss −2.61%. Four lessons applied to this ticket
  (near-market bid; stop above the falsifier; target at the shelf, not past it; falsifier and stop
  close together). Read the 25 Dec BTC/HYPE recaps, the 27 Dec TAO recap and today's ZEC recap.
- **Stage 4 — decision.** BTCUSDT SHORT LIMIT 49,000.0 / TP 47,700.0 / SL 49,600.0, R:R 2.17,
  `place_at 2026-12-28T22:15:56Z`, `expire_at 2026-12-30T12:00:00Z`. Forecast: 16 rows, bounce first
  then the fade, TP 29 Dec 12:00Z.
- **Stage 5 — prediction chart + reply.** `chart.svg`, `chart_prediction.svg`, `graphpoints.csv`
  written from the fetched klines; folder renamed `IDEA` → `PENDING_2026-12-28T2212Z_BTCUSDT` as the
  last write. Nothing left in IDEA.

## Files

- `btc_1h_aster.csv` — raw 76-bar Aster 1h mirror (the series the charts are drawn from).
- `draw_chart.py` — the script that drew both SVGs and wrote `graphpoints.csv`.
- `../../../trades/PENDING_2026-12-28T2212Z_BTCUSDT/` — the ticket folder (6 files).
- `../../../trades/LOSS-3.21%_2026-12-28T0941Z_ZECUSDT/` — closed this run (9 files).
- `artifacts/pm_trade_candidates.md` (outer artifacts root) — the shortlist Eric asked for.

## Self-check (typed verification against the fetched payloads)

Six completion claims were checked against the raw kline / OI / ticker / depth payloads
(`jev_verify`, jev-1.14.0): **5 auto-verified** (ZEC stop-out and −3.21%; BTC OI-down/price-up;
R:R 2.17; the venue turnover table; BTC 24h stats and 1% depth). **1 flagged for review:** the TAO
fill (supports 0.58 / contradicts 0.34). The candle evidence is unambiguous — the 15m 21:15Z bar
printed 177.23 through a 176.60 sell limit — but a *fill* is a venue fact, and this desk had no
account read. It stays flagged: **Mark must confirm the TAO fill and both protective legs on the
venue's own answer.** The record grades it on the venue's public candles and says so.

## Honest limits of this run

No venue account read: the ZEC stop-out and the TAO fill are graded on the venue's own public
candles, not on an order/position read-back. Mark must confirm both on the venue's answer. No
liquidation map, no prediction-market odds, no ETF/stablecoin flow. The FOMC minutes timestamp is
the 3-week rule plus this journal's prior note, not a line read off the Fed page today.
