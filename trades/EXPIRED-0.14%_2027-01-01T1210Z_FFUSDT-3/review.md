EXPIRED-0.14% — the position was closed at market at 16:20Z on 2027-01-02; the bracket was never touched in either direction.

Window walked: 2027-01-01T12:10Z (placement) to 2027-01-02T16:20Z (exit).

What was observed. Rung 3 (LIMIT GTX 0.02260, 2,052 FF, 3x, the deep rung of the ladder) filled at 16:25Z Jan 1 — the 16:00Z hour traded down through 0.02260 on the same session that filled rung 2 at 0.02330. From the fill to the exit the lowest print was 0.02137 (Jan 2 01:00Z) and the highest 0.02331 (Jan 1 17:00Z): the plan TP 0.03040 — later aligned to 0.02840 by the 14:38Z revision — and the plan SL 0.01950 were never in touch.

One position, not two. FFUSDT forces `closePosition: true` on reduceOnly exits (user-reported 2026-12-31, venue-confirmed 2027-01-02T15:20Z). Every exit leg on this pair closes the WHOLE FF position, so from the rung-3 fill onward the ladder was a single 3,379-unit position at a blended 0.0228749 with one bracket: TP 0.02840 (719356741) / SL 0.01950 (719356742), OTOCO 40118233. This is why rung 3's 0.03040 target was moved to 0.02840 on Jan 1 — it was unreachable while rung 2 rested, and it stayed unreachable once rung 2 filled.

The exit. The 15:00Z 1h bar of Jan 2 closed 0.021290, under the 0.02137 low the higher-low base had been built on. Eight consecutive 5m bars (15:40Z-16:15Z) then printed zero volume. The 16:20Z 5m bar printed 3,379 units — the whole position, both rungs — between 0.02119 and 0.02118; that is the market close, at the quoted bid 0.02119 x8,213. Fill recorded at 0.02119.

Realized. Entry 0.02260, exit 0.02119: price −6.24%, equity 0.75 × 3 × (−0.062389) = −0.140% → −0.14%, ≈ −2.89 USDT. Against the plan's declared risk of 0.309% that is −0.45 R.

Why it ended. The premise broke, not the stop: the double bottom the ladder was posted to buy into gave way at 01:00Z (0.02137) and the replacement base gave way at 15:00Z (0.021290), in a book that had stopped printing. With triggerProtect 0.10 freezing the bracket — legal SL floor 0.01914, legal TP floor 0.02339 from a 0.021261 mark, and the resting SL 0.01950 already inside the protect band — no management remained except the exit.
