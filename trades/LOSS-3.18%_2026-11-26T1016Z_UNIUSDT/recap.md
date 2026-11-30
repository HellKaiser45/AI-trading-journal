# Recap — LOSS-3.18%_2026-11-26T1016Z_UNIUSDT
**TL;DR** LOSS-3.18% · The 4.565 stop sat inside the noise envelope and was swept 4h15m after fill; price reclaimed 4.715 six hours later and ran to 4.93 — right thesis, wrong stop.

`UNIUSDT 1h · LONG LIMIT 4.715 · TP 5.040 (+6.89%) / SL 4.565 (−3.18%) · RR 2.17 · 2026-11-26T10:16Z→2026-11-28T10:16Z · P(fill) 0.82 · P(TP|fill) 0.55`

## Plan / predicted
Buy the 120h/168h VWAP shelf (4.7025–4.7156) and 5d POC (4.6695) with a near-market LONG LIMIT 4.715, TP 5.040 (Nov 15–19 breakdown shelf), SL 4.565 just below the shelf. Leg of `DISPERSION-20261126-PAIR` with XAUUSD1.

## Why (chart input)
After the Nov 21 washout to 4.186 and rebound to 4.784, UNI coiled 22h inside 4.556–4.784 at its VWAP, with TVL +14.4% and v4 volume +35.85% WoW.

## What happened
Filled 4.715 at 10:45Z. MFE only +0.81% (4.723), then bled 4h15m and stopped at 4.565 at 15:00Z for −3.18%. The window low 4.538 printed five minutes later; price reclaimed 4.715 by 21:15Z and reached 4.930 on Nov 27 08:15Z; expiry 4.683.

## Right / wrong
Wrong on stop geometry, right on direction. The 3.18% stop sat inside a shelf whose own 15m wick envelope reached 4.538 — the Lever #4 failure mode. The thesis was validated: TP 5.040 came within 2.2% of printing (window high 4.930) but never filled.

## Right trade
A LONG STOP_MARKET above the coil ceiling (4.790, SL 4.520 below the 4.538 wick, TP 4.930) never fills until momentum confirms, survives the sweep, and banks ~+2.9% — the exact structure `WIN+5.01%` UNIUSDT used two days earlier.

## Lesson
1. On a 20%-range instrument the minimum stop envelope is 0.15 × range (~3.0%) and must sit outside the 15m wick envelope, not at the shelf.
2. When a shelf is being tested rather than defended, a STOP_MARKET above the coil beats a LIMIT at the shelf: it converts a −3.18% loss into either $0 or a filled continuation.
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`