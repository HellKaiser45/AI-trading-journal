# Recap — EXPIRED_2026-11-25T0846Z_ASTERUSDT
**TL;DR** EXPIRED · Fragile-floor SHORT STOP_MARKET @ 0.4710 never triggered (low 0.4756), saving a −4.03% stop-out as ASTER squeezed to 0.5127.

`ASTERUSDT 1h · SHORT STOP_MARKET 0.471 · TP 0.452 (+4.03%) / SL 0.49 (−4.03%) · RR 1.00 · 2026-11-25T08:46Z→2026-11-27T08:46Z · P(fill) 0.62 · P(TP|fill) 0.47`

## Plan / predicted
Trigger short below the fragile `0.4715` multi-day floor via `SHORT STOP_MARKET @ 0.4710`, targeting the interior `0.4520` (`+4.03%`) demand shelf with `SL` at `0.4900` (`-4.03%`) above the `24h` VWAP (`0.4888`).

## Why (chart input)
`ASTERUSDT` was in an 11-day HTF downtrend (`-25.05%`) and LTF decline (`-2.60%`) at `Pos = 0.048`, pressing repeatedly on the `0.4715` floor below all multi-day VWAPs (`0.4823–0.5071`).

## What happened
From `outcome_candles.csv` (576 5m candles), price dipped to a window low of `0.4756` at `2026-11-25T14:40Z` during the US Core PCE print—`0.0046` (`0.98%`) above the `0.4710` trigger—then reversed above `0.4900` on `2026-11-26T00:05Z`, reached `0.5127` at `2026-11-27T02:25Z`, and closed at `0.5096` (`0%` result, unfilled).

## Right / wrong
Right: using a breakdown `SHORT STOP_MARKET @ 0.4710` instead of a near-market `SHORT LIMIT @ 0.4800` prevented entering above an unbroken floor and avoided a `-4.03%` stop-out when `0.4756` held. Wrong: the breakdown thesis was refuted as post-PCE relief sparked a `+7.80%` bounce off `0.4756`.

## Right trade
Counterfactual from the same candles: a `LONG STOP_MARKET @ 0.4855` above the 10h `0.4849` ceiling (`SL 0.4750`, `TP 0.5090`, `+4.84%`) would have triggered on `2026-11-25T21:15Z` and hit `TP 0.5090` on `2026-11-27T01:45Z`.

## Lesson
1. Requiring a `SHORT STOP_MARKET` below a multi-touch floor (`0.4710` below `0.4715`) costs `0.00%` when the floor holds at `0.4756` and squeezes to `0.5127`, whereas a `SHORT LIMIT @ 0.4800` would have lost `-4.03%`.
2. When an asset at `Pos <= 0.05` holds its floor through a tier-1 macro print (`14:30Z` Core PCE low `0.4756`) and reclaims the `12h` VWAP (`0.4823`), upside mean-reversion dominates.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
