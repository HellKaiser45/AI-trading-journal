# Charter — sleeve-trend (written BEFORE the search, run 2026-12-28T1411Z)

Written 2026-12-28T14:19Z (shell clock). This page is the document the scorekeeper judges the sleeve
against. Per `skills/strategy-charter/SKILL.md` it declares: universe, timeframe, setup (as a rule),
invalidation, what it will not trade, holding horizon. A trade outside this charter is not a trade —
it is a silent change of strategy, and it does not get proposed.

## universe

Liquid **Aster USDT-margined perpetuals** only (`fapi.asterdex.com/fapi/v3`, status TRADING), with all
four of:

- 24h quote volume ≥ **20M USDT** on Aster (enough that the sleeve can leave at its own price);
- a venue tick size that makes the stop finer than **10% of the intended stop distance** (a spread that
  eats the stop is a refusal, not a rounding problem);
- `minNotional` 5 USDT respected by the ticket size, and PERCENT_PRICE band wide enough that a
  **sweep-proof** stop sits in-band at placement AND at spawn (the SOL 28 Dec structural kill — a
  ±3% band that caps the stop below the demonstrated sweep range makes the ticket unplaceable as
  designed);
- no scheduled or known unscheduled catalyst that lands inside the holding horizon and is NOT the
  thesis (holiday-week thin liquidity is a standing fact; FOMC minutes Wed 30 Dec 19:00Z is outside a
  ≤36h ticket placed today).

RWA / equity / commodity perps (ANT, NVDA, XAU, CL, QQQ, SKHYNIX, MU, SNDK …) are **out** for this
sleeve this run: Monday cash sessions reopen and gap, and the sleeve's stop cannot survive a cash-open
gap it did not price (setup-2's precondition failure, and the ANT short 0/2 snap-back record).

## timeframe

- **Read on:** 1d for the trend's existence, **4h for the trend's direction and its structure**, 1h for
  the entry (the rest and the level it rests on).
- **Graded on:** the 1h candle (`interval = 1h`), because the bracket is walked hourly.
- **Dies on:** the 4h close. A 1h wick against the sleeve is noise; a **4h close through the defended
  level** is the reason being gone.

## setup — stated as a rule, not a mood

All five must be true at the moment of proposal. Missing any one = no ticket from this sleeve.

1. **The move has already started.** On 4h, price has printed the direction: a **higher high with a
   higher low** (long) or a **lower low with a lower high** (short) within the last ~20 4h bars, and
   the 1d close sequence agrees with the direction (not a one-bar spike against a flat daily).
2. **The move is still going.** The impulse leg is not exhausted: the last 4h bar is NOT a ≥2.5×ATR(4h)
   vertical candle in the trade's direction, and price is not stretched more than **~1.5×ATR(1d)**
   beyond its own 20-bar 4h mean. I do not chase a candle I would be buying at its print.
3. **I enter on a rest.** A pullback that **did not break the trend**: a retrace into a level that has
   been defended at least twice (a shelf, a broken floor/ceiling now acting the other way, a VWAP/ATR
   ledge), and the retrace is shallow — it holds **above the prior higher low / below the prior lower
   high**. Entry is priced **near-market** (≤1% from spot): the record's ≤1% band fills 95% (n=21),
   the >1.5% band fills 36–40% (n=10–11) and every deep offer this sleeve's family missed while the
   move ran (ZEC 28 Oct / 14 Dec / 27 Dec, SOL 2 Nov, TAO ×3).
4. **Defended by a stop the market must break to prove me wrong.** The stop sits **OUTSIDE the
   demonstrated sweep range** — above the last lower high / below the last higher low, and beyond the
   VWAP shelf and the wick envelope — not above the last polite rejection. The record's two natural
   experiments say the stop's *location*, not the R:R, decides survival: ZEC 6 Dec WIN+8.90% (R:R 1.13,
   stop +7.9% outside the envelope, absorbed −5.2% MAE) vs ZEC 23 Nov LOSS-3.40% (R:R 1.11, stop below
   the upper VWAP shelf, swept to 902.40 while the thesis paid +11.34%); SOL 25 Dec WIN+3.26% (R:R 1.60,
   stop above the range ceiling) vs SOL 18 Dec LOSS-2.88% (R:R 1.59, stop 0.2% above a swing high the
   market traded through). **I accept a modest R:R to buy survival. A fat R:R from a tight stop is not
   an edge, it is a sweep with a better-looking number.**
5. **I leave when the reason is gone, not when the pain gets loud.** A pre-committed close-based
   falsifier (the level that must hold, stated as a completed-candle close) plus the bracket as the
   backstop. The falsifier must sit **inside** the stop, so the sleeve exits on the reason before the
   venue exits on the price.

## invalidation

Per ticket, two named levels, both written before entry:

- **The falsifier** — a completed **4h close** (or, where the geometry is intraday, a completed **1h
  close** that holds) **through the level that must hold**: for a short, above the broken floor / last
  lower high; for a long, below the broken ceiling / last higher low. A wick is not the falsifier. The
  falsifier is a PRICE event, never a time event (the 16 Dec ZEC lesson).
- **The market-wide falsifier** — carried from the book: **BTC reclaim of 49900 that holds / a close
  > 50666.6**. Any high-beta ticket in this sleeve inherits it, and it must be priced: the sleeve's
  stop must not be the only thing standing between the ticket and the macro falsifier (on 28 Dec the
  ZEC stop died at BTC ~49136–49221, ~700 below 49900 — a routine bounce, not the macro event).
- If neither is reached inside the horizon, the ticket expires by its own `expire_at` and the sleeve
  says so plainly — **an unfilled offer that missed is a priced absence, not a failure to hide.**

## what I will NOT trade

1. **A flat market.** No 4h impulse leg, a coil with no defended break, range position ~mid. Chopping a
   range is not this book (ETH: n=9, **0W/7L/2EXPIRED**, net −12.74%, losers on BOTH sides — the
   journal's strongest symbol veto and it applies to the geometry, not the ticker).
2. **A vertical candle I would be chasing.** Entering on the impulse print, or a continuation STOP under
   a flush low that already printed hours ago. The stop bucket's 46.2% win-among-fills (n=26) is earned
   on **PRE-break** triggers (ZEC 24 Nov WIN+4.54%, stop below a floor still being pressed), not on
   chasing a printed flush (23 Dec BTC+BNB stops gave their whole MFE in one hour and died in one bar —
   "the fill was a sweep, not a trend").
3. **A falling knife / an averaging-down.** No ladder against the sleeve's own loss (setup 1's break
   condition is an account-sized loss, not a trade-sized one), no adding to a position that is wrong.
4. **A symbol whose spread eats the stop**, or whose PERCENT_PRICE band cannot hold a sweep-proof stop
   in-band (SOL's structural kill, 28 Dec).
5. **The same bet again, silently.** The book already carries a ZEC short = the fund's risk-off macro
   budget. A second high-beta alt short is **the SAME bet** (r(ZEC,SOL) 0.795 24h / 0.815 48h; the
   23 Dec BTC+BNB pair died in ONE bar, −3.88% combined). This sleeve may still propose it — but only
   with the correlation named, the one-bar-kill precedent named, the squeeze trigger named
   (de-escalation wires: Iran talks + Hormuz conditional reopening + Cuba "ready to talk"), and a
   priced answer to *why a second ticket on one bet is worth it*. If it cannot price that, it proposes
   the other direction of the tape or nothing.
6. **A long with no structure into a risk-off tape.** Relative strength alone is not a higher low
   (HYPE 28 Dec: ladder 68.561→68.168→67.194 broke; the fund's 68.7 long stopped at 68.3 overnight;
   TAO n=1 — a high-beta alt long died with BTC's roll, not on its own geometry).
7. **No fresh catalyst on a spent one.** ANT's four wins were all Nasdaq-100-inclusion LONGs executed
   18–19 Dec — the catalyst is spent; a ticket that needs a dated buyer that no longer exists is a mood.
8. **No two live legs, no two venues.** One entry, one TP, one SL, one venue — anything needing two
   legs is two tickets, and this sleeve is bringing at most the ideas it can defend alone.

## holding horizon

**≤36h from placement**, resolved before the next major scheduled catalyst (FOMC minutes Wed 30 Dec
19:00Z). Justification from the record, not from preference: this sleeve's retest winners paid in
1h40m–30h (ZEC 19 Nov / 26 Nov / 6 Dec) and ~28h (SOL 25 Dec); the endpoint is the forecast and the
path is usually wrong (SOL 25 Dec spent 22 of 28h inside a band and still paid to the tick). A ticket
that has not resolved by `expire_at` is pulled if unfilled, and is reviewed against its falsifier if
filled — **never closed because time passed, never kept because it is only a little wrong.**

## the thesis file (schema this sleeve writes per candidate)

```json
{ "sleeve": "sleeve-trend", "instrument": "…", "side": "long|short",
  "setup": "…", "entry": 0, "stop": 0, "target": 0,
  "why": "one paragraph", "wrong_if": "the level or event that proves me wrong",
  "expires": "ISO-8601" }
```

Entry / stop / target in the stage-1 thesis are **illustrative** — side, type, price and `place_at`
are stage 4's, and this sleeve writes no `trade.toml`.

---

## Dated amendment note — 2026-12-28T15:26Z (stage 1b, run 2026-12-28T1411Z)

**Amendment ACCEPTED IN THE OPEN by the director for stage 1b of this run, and recorded here so the
charter and the record agree.** The universe's liquidity gate is, for this round, the **R4-style
1000-level true cumulative quote depth ≥ $0.5M within 1% on the exit side**, INSTEAD of the 20M USDT
24h-quote-volume floor written above. Convention: a SHORT's exit side is the ASK book (the side a
stop-market exit lifts), a LONG's is the BID book; the gate is applied on the lifted side and the
other side is reported. The 20M floor is reported in the stage-1b doc but not used as a gate. The
reason, as round 1 named it: on holiday-week Aster the volume floor excluded the book's own live
position (ZEC 11.8M) and every alt with tradeable structure, so it was measuring the wrong thing —
whether the sleeve can LEAVE at its own price is a depth question, not a turnover question.

What the amendment changed, priced 15:01–15:03Z (`stage1b_data_trend/depth_b4.json`): it admitted
eight names the floor excluded (HYPE, DOGE, ZEC, BNB, TAO, NEAR, ENA, UNI) and killed every
idiosyncratic mover the second round's exhaustion/cascade axes flagged (SKYAI $10.6k, BTW $8.5k,
MAGMA $24.1k, BAN/BANK/HOME/BEL/TRUST/AIOT/RIVER $5.5–49.6k within 1% = 1–10% of the gate). It
changed nothing for the standing band kills (SOL/ETH/ASTER) or for round 1's BTC survivor.

**One finding about the amendment itself, named for the director rather than smoothed:** the gate as
accepted is a SNAPSHOT test. On TAOUSDT — the one independent candidate the second round produced —
three depth snapshots 40s apart show the same ~1,100 TAO (~$194k) level walking with the mark on both
sides, i.e. ~80% of the 1% ask depth is a two-sided quoting display (strategies.md setup 6's filter:
size that reappears one level away as price approaches is a display, not an absorber). The cumulative
gate number is stable across the snapshots ($628k/$688k → $619k/$686k), so the gate passes as
declared; a *persistent-size* reading would be ~$190k. At this book's ticket size (~$490–790
notional) the residual is ~240× the ticket, so no ticket is affected; as a rule for larger sizes the
amendment overstates exit depth on MM-quoted books. The sleeve applied the gate exactly as accepted
and reports the display; if the director wants the gate re-specified as persistent depth (size that
stays while trades print into it), that is a further amendment to accept or refuse in the open.

Everything else in this charter stands as written at 14:19Z: the five setup rules, the close-based
falsifier inside the stop, the band test at placement AND at spawn, the ≤36h horizon, and the seven
refusals. No other term was changed, and no change was made silently.
