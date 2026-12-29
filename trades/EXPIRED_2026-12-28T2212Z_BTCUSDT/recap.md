# Recap — BTCUSDT SHORT LIMIT 49000 (never placed)

## Forecast vs what printed
The forecast drew bounce-first: 48780 → 48950 → 49000 fill (29 Dec 01:00Z), then a fade 48860/48700/.../47700 TP by 29 Dec 12:00Z. The bounce came — to **49282.8**, ABOVE the 49000 entry — and failed exactly as the thesis said (highest close 49171.3 < 49245.4 falsifier, then rolled to new lows). The endpoint 47700 has not printed (low 48214.8). So the PATH was right (bounce into the broken shelf, rejection, roll-over) but nothing filled because the order was never sent.

## The lesson that matters
A proposal that is not placed is not a trade. The 09:44Z "KEPT" status kept a stale entry alive while the market moved through it: the retest the ticket waited for happened overnight (49282.8 > 49000) and would have filled a resting offer, but no offer rested. Keeping a PENDING folder whose order does not exist on the venue blurs the record's own definition (PENDING = order resting or position running). This run resolves it honestly: bare EXPIRED (never placed, withdrawn), and a fresh repriced ticket for the setup that is still valid.

## What was right / wrong in the re-underwrite
- Right: the thesis (covering bounce, not demand; broken-shelf retest fade) is confirmed by fresh positioning — top-trader ratio 1.93 long-crowded, 10:00Z taker buy/sell 0.666 sell-dominant, USD OI flat. The setup survives.
- Wrong (carried): the 09:44Z "±5% band" label was incorrect (venue ±2%). The entry 49000 and stop 49600 were both stale at the new mark. The reprice to entry 48800 / stop 49350 with a placement window mark ∈ [48382, 48673] is the band-correct expression.
- The record's BTC win (25 Dec, +3.21%) is this exact setup: fade a covering rally into a named supply shelf, stop above the falsification print, target the shelf the tape can reach. n=6 BTC, 2W/4L — an anecdote, but the winning shape is the one being repeated.

## Sample size
One unplaced proposal. The transferable lessons: (1) place the ticket or expire it — do not keep a phantom PENDING; (2) read the band from the FULL exchangeInfo, not the single-symbol endpoint or a prior run's label; (3) reprice the entry to the fresh shelf when the market moves through the old level, rather than chasing or keeping a deep offer.