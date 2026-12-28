# Stage 3 — Learning pass, run 2026-12-28T1411Z (director)

Written 2026-12-28T15:40Z. Reads: the TAO and BTC terminal recaps/reviews, the live ZEC folder,
docs/runs/2026-12-28T0913Z/learning_pass.md, strategies.md, the registry cohort (reference only).
This is evidence with a sample size attached, never a rule and never a gate. Stage 4 decides.

## 1. The two candidate symbols, what the record actually says

**TAOUSDT — n=4, 0W/1L/3 bare EXPIRED, ALL FOUR LONGS.**
- EXPIRED_2026-12-26T1600Z / 2025Z / 2026-12-27T1000Z: deep bids that missed while the move ran
  (the "bids too deep" miss pattern, direction RIGHT, entry too deep).
- LOSS-1.55%_2026-12-27T2150Z (LONG LIMIT 181.20, TP 190.00, SL 178.40): the bid FILLED 23:11Z
  (the "bid above the retest low" fix worked — first TAO fill), then the breakout FAILED and BTC
  rolled overnight; stopped 04:20Z at 178.40, tape ran to 174.00. Quadrant: wrong with a GOOD
  process. The lesson is DIRECTION/BETA, not the cushion: a high-beta alt LONG into a tape the
  fund's own macro leg was fading died with BTC's roll, not on its own geometry. The counterfactual
  wider stop 174.70 lost MORE (−3.59%) because direction dominated.
- Transfer to a TAO SHORT: the direction lesson INVERTS in our favour — a short aligns with the
  risk-off macro leg's direction rather than fighting it. But the short is UNTRIED on this record
  (n=4 is an anecdote, and the sign is about longs): no support, no veto. The "bids too deep" fix
  (near-market offer) is validated and applies. The stop-location lesson applies with full force:
  the 178.40 level that swept the long sits INSIDE the proposed short's stop zone — the stop MUST
  clear the 182.90 demonstrated envelope (the candidate's 183.50 does). Do NOT generalize the
  TAO-long counterfactual into "tight stops are fine."

**BTCUSDT — n=6, 2W/4L, −1.53% gross (anecdote, not a bucket to size by).**
- LOSS-1.54%_2026-12-23T0936Z (SHORT STOP_MARKET 46900, TP 45600, SL 47620): filled, +1.68% MFE,
  then BTC reclaimed and the stop printed in the SAME 24 Dec 05:00Z bar that killed BNB. THE
  LESSON: two correlated post-squeeze shorts died in one impulse = ONE bet, not two; flat coin-OI
  through a spike says covering happened, not that it is finished. This is the fund's most
  expensive recurring defect family and it points DIRECTLY at adding a second correlated macro
  short to the live ZEC leg.
- WIN+3.21%_2026-12-25T2050Z (SHORT LIMIT 49900, TP 48300, SL 50720): a sourced, falsifiable fade
  of a covering-rally into a named supply shelf, stop ABOVE the falsification print, target on
  fetched structure, held through two 49900 reclaims and a 50409.2 higher high because the
  falsifier never fired. Quadrant: right for the right reason. The bracket — not the path — banked
  the money; TP timing was ~28h over-confident (the endpoint is the forecast, the path usually wrong).
- Transfer to the BTC SHORT candidate: it is the SAME family as the live ZEC short (r 0.747,
  β(ZEC~BTC) 1.40, stops one event). The 23 Dec lesson warns against the addition; the 25 Dec win
  shows the shape works WHEN it is the sized macro expression, not a second clone.

## 2. The cross-symbol lessons that bind this run (from the 0913Z pass, re-confirmed)

- STOP LOCATION decides survival, not R:R: ZEC 6 Dec WIN+8.90% (R:R 1.13, wide stop above the wick
  envelope) absorbed +5.2% MAE and banked; ZEC 23 Nov LOSS-3.40% (R:R 1.11, stop under the VWAP
  shelf) was swept then paid without us. SOL 25 Dec WIN+3.26% (1.60) vs 18 Dec LOSS-2.88% (1.59,
  stop 0.2% above a traded-through swing high). A sweep-proof stop above the demonstrated range is
  the price of survival; a tight stop inside the reclaim range is the defect.
- ENTRY DEPTH decides FILL: near-market LIMIT ≤1% from spot fills 95.2% (n=21 placement-mark),
  35.0% win-among-fills for shorts; >1.5% deep offers 36–40% fill and missed while the market fell
  (ZEC 28 Oct / 14 Dec / 27 Dec, 0/3). STOP_MARKET pays taker (0.04% + observed slip 0.046–0.158%)
  and its better win-among-fills (46.2%, n=26) is earned on PRE-break triggers, not chasing a
  printed flush (late-trigger decay n=3).
- The ENDPOINT is the forecast; the path is a second, usually-wrong forecast. The bracket banks the
  money. Interior TP banks (every ZEC short win); a target needing more after the leg delivered is
  the 23 Dec BTC miss.
- CONCENTRATION: size the macro exposure ONCE (23 Dec BTC+BNB one-bar kill −3.88% combined, n=1
  pair). ZEC+SOL r~0.8; ZEC+BTC r 0.747. A second correlated short is one bet, not diversification.
- The VENUE BAND is a structural kill this cycle: SOL/ETH/ASTER/BNB/HYPE/NEAR sweep-proof stops sit
  outside their PERCENT_PRICE caps. NEW this run (research): the BTC candidate's TP1 47659.2 falls
  outside the ±2% DOWN-band at placement except in a 0.511% index window [48382.35, 48631.84] — the
  rally that fills the LIMIT entry evicts the target; TP2 46894.4 is not placeable above index
  47851.43. Stage 1 checked only the UP band. TAO's ±5% band holds the 183.50 stop (+4.25%, headroom
  0.7%; needs mark ≥174.76 at placement).

## 3. The process lesson that governs this run (the phantom 1052Z, scorekeeper worst-class)

A placement is real only when THREE witnesses agree: the venue's own answer (orderId + status read
back same run), the ticket folder (trade.toml + same-run receipt mirror), and the git commit. The
journal is pushed BEFORE the director replies. Conversation claims are not the record. This run
honours it: stage 0 verified the ZEC fill on the venue's own answer (both legs spawned NEW, the
untested API mechanism worked); any new placement carries the same three witnesses or it is not a
placement. A forced second trade to fill the operator's quota of two is a bad process — the
scorekeeper grades forced trades as worse than honest absence.

## 4. What this means for the decision (evidence, not a gate)

- TAO SHORT is the one genuine INDEPENDENT edge (r 0.25 BTC / 0.22 ZEC, own structure, band-passable,
  depth-passable at ~$800 notional). Its main risk is the live ~1,000 TAO/day burn (a continuous
  structural bid the short fades) — named, stage 2 re-reads it. The record gives it no support and
  no veto (untried short); the stop-location and near-market lessons both apply in its favour.
- BTC SHORT is the same macro bet as the live ZEC leg AND carries a down-band TP placement veto. As
  an ADDITION the 23 Dec lesson and the trend sleeve's own pricing both argue against it; it earns
  attention only as a substitution/size-transfer, which is the risk manager's and director's call.
- The honest supply of independent edges this cycle is ONE. Whether a second (same-bet, band-vented)
  ticket is worth its concentration cost is a risk-priced decision, not a quota to fill.

LINKS
- trades/LOSS-1.55%_2026-12-27T2150Z_TAOUSDT/{recap.md,review.md}
- trades/LOSS-1.54%_2026-12-23T0936Z_BTCUSDT/recap.md ; trades/WIN+3.21%_2026-12-25T2050Z_BTCUSDT/recap.md
- trades/EXPIRED_2026-12-26T1600Z_TAOUSDT / 2025Z / 2026-12-27T1000Z (the deep-miss pattern)
- docs/runs/2026-12-28T0913Z/learning_pass.md ; docs/runs/2026-12-28T1103Z/scorekeeper_grade.md
- docs/runs/2026-12-28T1411Z/{stage1_candidates_trend.md,stage1b_candidates_trend.md,research_book.md}
- trades/PENDING_2026-12-28T0941Z_ZECUSDT/ (the live macro leg)
