# Review — BTCUSDT SHORT LIMIT 49000 (proposal), never placed

**Outcome: EXPIRED (bare, no %)** — the order was NEVER PLACED on the venue; the proposal is withdrawn and superseded by a repriced ticket. No fill, no PnL.

## What was observed
- Mark read-only (2026-12-29 ~10:16Z): BTCUSDT positionAmt 0, openOrders [], and the full 200-record BTC order history contains NO 49000 order (the nearest actual short was a different 0.010 @ 49900 trade, already closed). The 2212Z offer was a proposal only — last night's run had no account access; the 09:44Z run kept it as Eric's new-trade candidate pending his go; it was never sent.
- The retest the ticket waited for OCCURRED overnight without us: 28 Dec 23:00Z → 29 Dec 04:00Z rally to **49282.8** (01:00Z wick), above the 49000 entry. Had a resting offer existed it would have filled ~23:00Z (23:00Z bar O48689.4 H49167 crossed 49000). The retest FAILED: highest 1h close 49171.3 (04:00Z) < 49245.4 falsifier; price rolled to 48270 (08:00Z) then a NEW session low **48214.8** (10:00Z), mark 48231.9 at 11:05Z.
- TP 47700 never printed (lowest low 48214.8). Falsifier (1h close > 49245.4 that holds) never fired. expire_at 30 Dec 12:00Z not reached.

## Why it ended (superseded, not refuted)
The thesis is CONFIRMED (covering bounce rejected the broken 49000-49245 shelf, daily lower highs 50666.6 → 50409.2 → 49906.2 → 49282.8, fresh sell-side taker flow). But the ticket as written is now stale:
1. Entry 49000 is +1.6% over the 48231 mark — outside the ≤1% near-market band that fills 95% (the record's biggest leak is deep offers that miss; >1% fills ~33%).
2. SL 49600 is UNPLACEABLE under BTC's ±2% PERCENT_PRICE band at the current mark (cap 49196 at mark 48231; 49600 needs mark ≥ 48627).
Superseded by **PENDING_2026-12-29T1055Z_BTCUSDT**: entry 48800 (the fresh 08/09Z lower-high shelf 48828.9/48806.1), SL 49350 (above the 49282.8 wick + 49245.4 falsifier), TP 47700 unchanged, placement condition mark ∈ [48382, 48673] so all three legs are band-compliant at placement.

## Correction carried
The 09:44Z append labelled BTC "band +/-5%". That is WRONG: the venue's full exchangeInfo (re-fetched live 11:06Z, matches the 08:02Z exinfo.json) gives BTCUSDT PERCENT_PRICE 0.98-1.02 = **±2%**, tick 0.1, step 0.001, triggerProtect 0.02. (The single-symbol ?symbol= endpoint returns generic defaults — tick 0.0001/step 0.01/±2% for every symbol — and is NOT authoritative; the full exchangeInfo is.) At the 09:44Z mark 48643.7 the ±2% cap was 49616, so SL 49600 was barely placeable THEN; at today's lower mark it is not. The reprice respects the real band.