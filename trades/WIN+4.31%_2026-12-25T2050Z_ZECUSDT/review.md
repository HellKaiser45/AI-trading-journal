# Review: WIN+4.31%_2026-12-25T2050Z_ZECUSDT

Outcome: WIN+4.31%
Window: 2026-12-25T20:00:00Z to 2026-12-27T20:00:00Z, 49 candles, step 1h (outcome_candles.csv)
Fill: LIMIT at 793 (candle 2026-12-25T20:00:00Z); fill_price 793 in trade.toml
Exit: venue TP fill 0.630 @ avgPrice 827.2076190 at 2026-12-27T18:59:28.250Z (order 3041391073)

Reading applied: the venue-reality reading, not the literal recorded-level reading.

On the record in this folder the ticket reads tp 844.0 / sl 771.0. Walked against the
venue's 1h candles, neither recorded level was ever touched: the highest high since
placement was 836.22 (2026-12-25T22:00Z), below 844, and the lowest low was 789.15
(2026-12-26T04:00Z), above 771. Read strictly against the recorded bracket the folder
would still be PENDING.

That reading is wrong for this ticket because it contradicts the observed venue state.
The venue reports the position FLAT: the previous cycle amended the venue TP from 844
to 826 and that amended order (id 3041391073) filled 0.630 @ avgPrice 827.2076190 at
2026-12-27T18:59:28.250Z, with the attached SL (3044040759) reading EXPIRED at the same
updateTime (1798397968250). The record gap — the ticket still showing tp 844.0 — is
because the previous cycle's record of that amendment was discarded by the repo owner;
the amendment never made it into trade.toml. I cannot grade an untouched recorded
bracket while the venue is flat on a real, observed exit.

So I grade the actual exit: the position went flat through a TP order at an amended 826
level, booked at the observed average fill 827.2076190. The gross price move on one
unit from fill 793 to exit 827.2076190 is (827.2076190 - 793) / 793 = +4.31%. It is
WIN, not EXPIRED±%, because the position did not close at market — it exited through
a resting TP order (the amended 826 level) at a better average price. The 18:00Z candle
(high 835.57) is the candle that carried the amended 826 order; 826 was not in the
recorded bracket, which is exactly the gap this review names.
