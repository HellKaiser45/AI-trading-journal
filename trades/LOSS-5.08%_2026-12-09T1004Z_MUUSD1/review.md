# Review — LOSS-5.08%_2026-12-09T1004Z_MUUSD1

Outcome: LOSS-5.08% (v1 price %). Written 2026-12-31T23:15Z by the book-review pass of run 2026-12-31T2307Z; this file was missing from the terminal folder and is added now from the ticket and the candles already in the folder. Nothing earlier is rewritten.

Window walked: 2026-12-09T10:30Z (place_at) to 2026-12-09T14:31Z (SL touch). outcome_candles.csv is 1-minute Aster tape covering 10:30Z–14:31Z and ends at the stop candle.

Fill: SHORT STOP_MARKET, trigger 649. The first print at or below 649 is the 10:37Z candle open 648.82 (the 10:36Z low was 649.38, above trigger); the trigger gapped through at the open. recap.md records the fill at 649; the tape's first sub-trigger open is 648.82 — the 0.18 difference does not change the folder's −5.08% grade, which is measured from 649 to the 682 stop level.

What happened, from the candles:
- MFE +0.07% only: lowest low after the fill before the stop was 648.55 at 10:39Z. The trade never worked.
- The tape ground up all morning: 655.80 by 11:07Z, 669.45 spike at 12:39Z, 672.31 by 14:15Z — all below the 682 stop, so the envelope held through the noise.
- SL touch: 2026-12-09T14:31Z candle opened 676.76 and printed high 683.74 — a gap through sl 682 at the 14:30Z US cash open. Exit graded at the level, 682.
- Loss: (649 − 682) / 649 = −5.0847% → −5.08%, the folder number.
- The 14:30Z cash open reversed the entire pre-market breakdown in one minute-bar; recap.md documents the extension to 743.69 by 21:00Z (+14.6% above the fill) on a $175M short-liquidation squeeze day — that extension is outside this file's window and is sourced there.

Why it ended: the stop was touched on the cash-open gap. The descending-floor breakdown was a bear trap in a squeeze regime (BTC +5.4% that day, semis V-reversing); the pre-market fill carried exactly the cash-open gap risk the recap names.

Grade note: the 5.08% volatility-scaled envelope capped what became a −14.6% move; a 2% stop would have died on the 12:39Z 669.45 spike. The thesis was wrong; the bracket limited the damage. See recap.md.