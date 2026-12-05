# Recap — REJECTED_2026-12-04T0628Z_ANTUSDT
**TL;DR** REJECTED · The rejection was wrong: candidate A would have filled 52 minutes later and paid +5.50% in 7h10m with a −0.69% excursion. One guardrail was over-applied.

`ANTUSDT 1h · LONG LIMIT 116.30 · TP 122.70 (+5.50%) / SL 111.00 (−4.56%) · RR 1.21 · never placed · evaluated 2026-12-04T06:28Z, window to 2026-12-06T06:28Z`

## Plan / predicted
The folder documented four measured structures and rejected all four (A long near-market 116.30, B long breakout 117.20, C fade short 118.70, D breakdown short 111.40), on the argument that ANT's ATR14(1h) of 2.20% forced a 10-13 point stop = 24-31% of range, capping every RR below 2:1. Decision was NO TRADE at spot 116.58.

## Why (chart input)
ANT had run +48.6% from 84.4 to a 125.26 spike, then gave back −8.4% in five hours and stalled under the 117.76 breakdown shelf, with Pos 0.78, an expanding downward LTF and coin-denominated OI up 15.3% to 25,706 ANT. The candle geometry was read correctly: this was a parabolic, exhausted advance.

## What happened
Measured from 5m candles after the rejection stamp, on the trading model the journal actually uses (touch-fill, TP/SL on touch):

- A (LONG LIMIT 116.30, TP 122.70, SL 111.00): filled 12-04T07:20Z (low 116.27), TP printed 12-04T14:30Z. **WIN +5.50% in 7h10m, MAE −0.69% (low 115.50), MFE 122.84.** The stop was never approached.
- B (LONG STOP_MARKET 117.20, TP 124.50, SL 111.00): triggered at 06:40Z, MFE 124.03 — 0.47 short of TP — so it would still be OPEN, not a loss.
- C (SHORT LIMIT 118.70, TP 111.50, SL 123.00): filled 10:05Z, SL 123.00 hit 14:35Z. **LOSS −3.62%.**
- D (SHORT STOP_MARKET 111.40): trigger never reached (window low 111.58). EXPIRED at $0.

## Right / wrong
Right: rejecting B, C and D, and right that the chart was parabolic and exhausted. Right that a 2:1 RR was unavailable on the short side.

Wrong: applying the ≥2:1 requirement as a veto on candidate A. Its RR was 1.21 and it paid the full target in seven hours with a −0.69% excursion. The rejection cited Lever 4's "stop ≥20% of range" as disqualifying — but a 4.56% stop on a 2.2%-ATR(1h) instrument is 2.07× ATR, which is a legitimately sized envelope for a 48h hold, and the subsequent path proves it: the stop was 3.9 percentage points clear of the worst excursion. The range-percentage clause was designed for instruments whose range is a genuine multi-session envelope, not for a post-parabolic chart whose 48.8% span is almost entirely the blow-off that already happened.

## Right trade
Candidate A as written: +5.50% at −4.56% risk, filled 52 minutes after the rejection, target banked 7h10m later. Labelled counterfactual off these candles, not a trade result.

## Lesson
1. "Stop ≥20% of chart range" must be expressed in ATR, not in range percent, on post-parabolic charts. Here 4.56% = 2.07× ATR(1h) held with 3.9 points to spare, while 20% of a 48.8% span (9.8%) would have been a stop four times wider than the trade's entire adverse excursion.
2. A sub-2:1 RR is not by itself a veto when the structural stop is 2× ATR and the target sits at a shelf already respected: A's 1.21 beat every rejection alternative, including the shorts that were correctly killed. Score RR against the realised excursion distribution, not against a fixed threshold.
Evidence: `research_log.txt` `decision_tree.dot` `graphpoints.csv` (5m candles replayed from Aster klines)