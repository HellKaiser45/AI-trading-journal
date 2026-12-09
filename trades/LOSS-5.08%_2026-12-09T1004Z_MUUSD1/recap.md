# Recap — LOSS-5.08%_2026-12-09T1004Z_MUUSD1
**TL;DR** LOSS−5.08% · The 649 floor-break filled pre-market then reversed at the 14:30Z cash open into a $175M short-squeeze day; the envelope stop capped a −14.6% move.

`MUUSD1 1h · SHORT STOP_MARKET 649 · TP 612 (+5.70%) / SL 682 (−5.08%) · RR 1.12 · 09T10:30Z→11T10:00Z (stopped 09T14:31Z) · P(fill) 1.00 · P(TP|fill) 0.00`

## Plan / predicted
Breakdown short under the descending triple-touch floor (655.33/657.52/651.04), TP 612 interior above the 603-610 shelf, SL 682 above the 48h VWAP 678 and the 674.3 lower high (5.08% = 32% of the 15.8% span), 48h expiry spanning FOMC + CPI.

## Why (chart input)
HTF −9.6% / LTF −4.8% aligned down, all VWAPs overhead, RBC cut the target to $1000 from $1500, Nasdaq futures −1% overnight on AI-trade caution.

## What happened
Filled 10:37Z at 649 (low 648.55, MFE +0.07% — never worked). The tape reversed; the 14:31Z minute gapped 676.76 → 683.74 through SL 682: −5.08% locked 3h54m after fill, 4.5h before FOMC. Price then ran to 743.69 by 21:00Z (+14.6% above the fill); Sharpe.ai 24h liquidations $175.13M shorts vs $105.51M longs.

## Right / wrong
Right: the volatility-scaled envelope — a 2% stop would have died on the 12:39Z 669.45 spike, and the 5.08% stop capped what became a −14.6% move. Wrong: regime gate — a descending floor breaking on a short-squeeze day (BTC +5.4%, semis V-reversing at the cash open) is a bear trap, the same adverse selection that killed BNB.

## Right trade
Counterfactual, same candles: the LONG side paid — 649 → 740.33 = +14.0% by 20:45Z. The trade those candles paid was buying the defended 651 floor, not shorting its break.

## Lesson
1. Gate breakdown shorts on the squeeze regime: $175M short liquidations vs $105M long and BTC +5% means floor breaks are bear traps (MU −5.08%, BNB −3.82% the same day).
2. Equity-perp triggers filling pre-market carry cash-open gap risk: the 14:30Z open reversed the entire pre-market breakdown in one session.

Evidence: `trade.toml` `decision_tree.dot` `outcome_candles.csv`
