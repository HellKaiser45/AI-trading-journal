# Review: EXPIRED_2026-12-27T1000Z_TAOUSDT

Outcome: EXPIRED (no percentage)

Window: 2026-12-27T10:00:00Z to 2026-12-27T20:00:00Z, 11 candles, step 1h (outcome_candles.csv)
Order: LONG LIMIT entry 179.7 resting, TP 189.5, SL 174.3; never filled (no fill_price in trade.toml)
Exit: none — all three orders cancelled

The resting buy limit at 179.7 was never touched. Over the ticket's life the lowest low
was 183.70 (2026-12-27T15:00Z), so price never came within 4 points of the bid; the
venue confirms the bid never filled and position flat. The venue reports all three
orders — entry 610295155, SL 610295308, TP 610295344 — CANCELED as of 2026-12-27
~19:00Z. A ticket that never filled and was pulled is EXPIRED and carries no percentage
(record-format.md grading rules). The TP 189.5 was also never printed: the highest high
in the window was 189.35 (2026-12-27T13:00Z).
