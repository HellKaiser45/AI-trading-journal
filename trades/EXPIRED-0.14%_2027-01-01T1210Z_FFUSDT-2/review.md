EXPIRED-0.14% — the position was closed at market at 16:20Z on 2027-01-02; the bracket was never touched in either direction.

Window walked: 2027-01-01T12:10Z (placement) to 2027-01-02T16:20Z (exit).

What was observed. Rung 2 (LIMIT GTX 0.02330, 1,327 FF, 3x) rested from 12:10Z Jan 1 and filled at 14:45Z Jan 1 — the 14:00Z bar traded down to 0.02301 through the rung. From the fill to the exit the lowest print was 0.02137 (Jan 2 01:00Z) and the highest 0.02352 (Jan 1 14:00Z): the plan TP 0.02840 and the plan SL 0.01950 were never in touch, and neither was the 0.03040 target the rung carried at placement. The single whole-position bracket on the venue was TP 0.02840 (719356741) / SL 0.01950 (719356742), OTOCO 40118233, both legs MARK_PRICE closePosition — because FFUSDT forces closePosition on reduceOnly exits, this rung and rung 3 have been ONE position of 3,379 units since the second fill.

The exit. The 15:00Z 1h bar of Jan 2 closed 0.021290 — under the 0.02137 low that the higher-low base (0.02148 / 0.02152 / 0.02155) had been built on — and the 15:35Z 5m bar was the last print of the hour. Eight consecutive 5m bars (15:40Z-16:15Z) then printed zero volume. The 16:20Z 5m bar printed 3,379 units — exactly the position — between 0.02119 and 0.02118. That is the market close, executed at the bid the 16:18Z/16:21Z book quoted (0.02119 x8,213). Fill recorded at 0.02119; the bar's low was 0.02118, so the true fill lies in [0.02118, 0.02119] and the realized number is insensitive to which end.

Realized. Entry 0.02330, exit 0.02119: price −9.06%, equity 0.5 × 3 × (−0.090558) = −0.136% → −0.14%, ≈ −2.80 USDT on the 2,060 USDT equity the ticket was sized on. Against the plan's declared risk of 0.245% that is −0.56 R (−0.57 on the recorded 2-decimal numbers, which is what `[result]` carries).

Why it ended. The premise was gone, not the bracket: the ladder was posted to catch a washout into the 0.02199 double bottom and hold it. The double bottom broke at 01:00Z (low 0.02137), the base that replaced it broke at 15:00Z (close 0.021290), and the order book stopped printing. A position that cannot be managed — no tightening is legal, because triggerProtect 0.10 puts the legal SL floor at 0.01914 and the legal TP floor at 0.02339 from a 0.021261 mark, and the resting SL 0.01950 already sits inside the protect band — is not a position to keep in a book that is not trading.

What survives on the venue. The whole-position bracket closes with the position. Cancel any leg of OTOCO 40118233 that is still open.
