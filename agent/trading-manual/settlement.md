# Settlement reference (stage 0 and stage 6)

Stage 0 and stage 6 reference. Read it to interpret a stage-0 verdict and to settle a
stage-6 folder and write its recap. It states the fill model and the metrics, never a
trading rule.

## Fill model

Settlement is deterministic. `resolve_expired.py` replays one fill model over
`outcome_candles.csv`; `book_review.py` reuses the same replay.

- The candle series covers `place_at` to `now` (the run refreshes it). Every candle whose
  interval intersects `[place_at, now)` is scanned, so the candle overlapping `place_at`
  is included and used for the fill and for TP/SL detection; a placement falling inside a
  candle is not a data gap and only gets a plain note in `review.md`. At least two candles
  are needed; the first available candle must start within 2 steps of `place_at`, the last
  must end within 2 steps of `now`, and no gap may exceed 4 steps. Anything else is
  refused. A genuine gap - the first available candle starts after the candle that should
  contain `place_at` - records `Data quality: ... AMBIGUOUS` in `review.md` (and a stderr
  warning) and the outcome is excluded from the clean statistics.
- A resting order (`LIMIT`, `STOP`, `STOP_MARKET`) may fill at any time: nothing pulls it
  on a schedule, so the fill scan runs to the last candle. `MARKET` fills on placement.
- `LIMIT` fills at its limit price on the first candle that touches it (`low <= price` for
  `LONG`, `high >= price` for `SHORT`).
- `STOP` / `STOP_MARKET` trigger on the first candle that reaches the stop in the breakout
  direction (`high >= price` for `LONG`, `low <= price` for `SHORT`), and fill at the worse
  of the stop price and that candle's open: `max(stop, open)` for `LONG`, `min(stop, open)`
  for `SHORT`. A gap through the stop fills at the gap, never better than the stop.
- `MARKET` fills at the worse of the first candle's open and close: `max(open, close)` for
  `LONG`, `min(open, close)` for `SHORT`.
- From the fill candle on, the scan runs to the last candle. On each candle the `SL` is
  checked first (`low <= sl` for `LONG`, `high >= sl` for `SHORT`); a candle touching both
  `SL` and `TP` is a `LOSS`. The `TP` is checked from the candle after the fill: the fill
  candle counts only the `SL`, for every entry type.
- Neither `TP` nor `SL` printed: the folder stays `OPEN` and `resolve_expired.py` marks it
  to the last close, leaving it alone. The order never touched: `UNFILLED`, nothing to
  settle.
- A filled `PENDING` folder is renamed twice (`PENDING` to `OPEN`, then to `WIN` or `LOSS`).
- A `TP`-resolved trade whose realised % is `<= 0` is booked as `LOSS`, never a negative
  `WIN`; a `SL`-resolved trade whose realised % is `>= 0` is booked as `WIN`.
- The model is all-or-nothing: no funding, no partial fills.

## Cost model (applied on top of the fill model)

`replay(..., costed=True)` - which is what `resolve_expired.py` and `book_review.py` call - books the
**venue result**, not the ticket result. Constants live in `scripts/costs.py`; their measurement and
calibration are in `docs/cost_model.md`.

- **Entry slippage**, adverse bps off the entry level: `LIMIT` 0.0 (measured 0 on 8/8 fills),
  `STOP` / `STOP_MARKET` / `MARKET` **+14.1** (mean of 6 real fills).
- **Exit slippage**, signed: stop fill **+3.3** bps, TP touch **-3.4** bps (the level is touched,
  never crossed), a mark 0.
- **Fees per leg**: maker 1.25 bps, taker 4.0 bps. `LIMIT` entries and TP exits are maker legs;
  `STOP` / `STOP_MARKET` / `MARKET` entries and stop exits are taker legs.
- Slippage is charged **only when the simulated fill landed at the ticket's own level**: a gapped
  fill already carries its slippage and is not charged twice.
- The booked % is the cost-adjusted one; a marginal winner whose net goes `<= 0` is booked `LOSS`
  (and the reverse), with `Label: cost-adjusted realised % ...` in `review.md`. `review.md` also
  records the cost breakdown and the cost-adjusted fills, and `entry.fill_price` is the
  cost-adjusted entry fill, so R multiples anchor on the price the venue would have filled.
- `replay(info, candles)` with no `costed` argument returns the gross fill model (prices at the
  ticket levels, no costs) - that is the inspection / unit-test view.

## Discretionary exit (stage 0, `exit_now.py`)

The bracket is the default, not the only exit. After the stage-0 market read (candles in
the ticket's window, the `chart_prediction.svg` path against what price did, positioning,
news) a live folder whose premise is gone is ended by `exit_now.py FOLDER --note "<reason>"`:

- `PENDING` untouched -> `EXPIRED`; nothing was held, so the folder carries no % and counts in
  no sum. Tell the user to cancel the order on the venue.
- `OPEN` -> `EXPIRED+X.XX%` / `EXPIRED-X.XX%`: closed at market at the **last close of
  `outcome_candles.csv`**, cost-adjusted. `costs.apply(..., kind='CLOSE')`: the entry fill as
  the venue would have had it, a **taker** exit leg (4.0 bps fee + 3.3 bps measured taker exit
  slippage, charged unconditionally - a market exit has no level to sit on).
- `--note` is required: it lands in `review.md` as `Reason: ... (exit_now.py, stage 0
  discretion)`. `review.md` also carries the same fill/cost breakdown a settled folder gets
  and `entry.fill_price` is written for a closed position. `recap.md` is the agent's, written
  in the same run.
- `exit_now.py` refuses a folder whose bracket already resolved (`SETTLE` - `resolve_expired.py`
  owns that) and a `PENDING` folder whose entry has already printed (`FILLED` ->
  `set_status.py FOLDER OPEN` first).

`EXPIRED±%` is a real result and is counted by `casebook.py` (`expired_pct`); it is a different
thing from `EXPIRED`, a pulled order. Whether the exit beat the bracket is checkable: run
`resolve_expired.py FOLDER --dry-run` on the pre-exit candles, or read the recap's
`## Right trade` line. No folder expires because it is old - only because the market changed
and the reason was written down.

## Metrics

- Per-trade %: LONG `(exit - entry) / entry * 100`; SHORT `(entry - exit) / entry * 100`.
- Aggregate: arithmetic sum of all terminal %, no compounding.
- Win rate = WIN / (WIN + LOSS).
- `casebook.py --check` also verifies the required files per folder and exits 1 on real
  breakage.

Read the metrics sceptically. A headline win rate on a handful of trades means very little,
and the learning pass should say so rather than draw a conclusion. The constants are means over
3-11 real fills on one venue at ~400 USDT clips: they are a measured average, not precision, and
they do not cover funding or partial fills.

## recap.md convention

**There is no length budget.** Do not compress a recap to fit a character count: if the
trade went wrong, the recap is as long as it takes to explain what happened and why. A
clean trade that followed the forecast can be short (a few hundred words); a loss, a
premature exit or a trade whose path diverged from the prediction is expected to be long
and specific. Never drop a causal step to stay short, and never pad with restated numbers.
Line 2 is always `**TL;DR**` (one sentence): the status plus the single reusable verdict.
No tables. The fixed sections, exactly these headings in this order:

```markdown
# Recap — <folder name>
**TL;DR** <status> · <one reusable verdict>

`SYMBOL timeframe · SIDE TYPE entry · TP x (+a%) / SL y (−b%) · RR r · placed→settled · P(fill) f · P(TP|fill) c`

## Plan / predicted    the ticket, and the forecast path it assumed
## Why (chart input)   the measured structure that motivated it, one or two sentences
## What happened       measured from outcome_candles.csv: fill context, MFE, MAE, when each level printed
## Right / wrong       prediction vs outcome, part by part: which part of the reasoning the path confirmed or refuted and, when it failed, WHY it failed
## Why it went wrong   required on every LOSS / EXPIRED-%, omitted on a WIN: the causal account - the level, the candle and time, the flow, the news or the timing that broke the forecast
## Right trade         the trade the same candles would have paid, from `outcome_candles.csv`
## Lesson              max two numbered, falsifiable observations with the numbers that support or refute them
Evidence: `review.md` `trade.toml` `decision_tree.dot` `outcome_candles.csv`
```

**`## Right / wrong` and `## Why it went wrong` are the point of the recap.** Compare the
trade against its own forecast - `chart_prediction.svg` and the forecast rows of
`graphpoints.csv` - and say, with the candles' own numbers, (a) which piece of the forecast
held, (b) which piece broke, and (c) what broke it. Name the mechanism wherever the record
and the research support one: the level that was stale, the candle that blew through the
stop, the liquidation or squeeze print, the funding/OI shift, the scheduled event, the
headline, the session or liquidity, the wrong order type, the entry placed into a move
already running. If the forecast was right and only the bracket was too tight, say that;
if the entry, the order type, the size, the timing or the stop placement was the error, say
that. "It just reversed" is not a cause. The same applies after a stage-0 discretionary
exit: a recap written for an `EXPIRED±%` folder must also say what the bracket would have
paid and whether the exit was right (`resolve_expired.py FOLDER --dry-run` on the pre-exit
candles).

It is written by the agent, never by a script, and never in a PENDING/OPEN/IDEA folder.
Write it in the same run that settles the trade, immediately after `resolve_expired.py`
renames the folder. Ground every number in the folder's own files. Separate decision
quality from outcome; any "would have" statement is labelled as a hypothetical and is never
a trade result. The `## Lesson` line is the only place where the journal accumulates
knowledge: written as something the next run could check and falsify, quoted back into the
next conclave through `casebook.py` and through your reading of recent recaps. A finding
about one trade, not a standing rule.
