# Trader cohort — rule bank and registry (reference file)

This is the one declared exception to "there are no trading rules in this journal".
It is a **reference**: it holds observed patterns with their sample size, and it
**never decides**. Side, level, order type, size, timing and target stay JEV's, the
candidate set stays `{LONG ticket, SHORT ticket}`, and nothing in this file can veto
a ticket. It is read at stage 0b (registry), stage 2 (Class-1 evidence), stage 3
(learning pass) and stage 4 (handed to JEV as labelled evidence).

## What the cohort is

`registry/cohort_100pct.csv` — 33 addresses, 4,064 closed round trips, equal-size
return y = 5,102.37 (mean 1.2555 %, median 0.8588 %), 0 losing rows. It is the
34-address study file with the only address that booked a loss removed
(0xf31d7104 — HYPE short, −16.71 %, held 10.3 days).

**Reference CSV (read-only, in this skill folder):**
`agent/trading-manual/reference/trades_100pct_nolosspct.csv` — the 33-address /
4,064-row clean cohort the rule ids were fitted on (columns: address, coin, side,
entry_time_utc, exit_time_utc, duration_mins, pct_gain, wallets_in_cluster,
n_rows_collapsed). Same rows as `registry/cohort_100pct.csv`; this is the copy
that travels with the skill.

**The cohort was selected on win rate.** Win rate is degenerate here: 0x9824ea5b is
−$355.4K all-time on $141.66M of volume and still shows "100 %". Any use of a rule
below inherits that bias — quote it into the conclave.

## The rule bank

Each row: id · category · trigger · size · invalidation · evidence · failure mode.
`y` = sum of per-trade % on equal size (no compounding).

| id | category | trigger | exit / size | invalidation | evidence (n) | failure mode |
|---|---|---|---|---|---|---|
| **R-A1** wick catch | active income | short an alt that has just run (vertical print) | target = ~7.5–8 %, hold ≤ 1 day, small clip | the run is a breakout with volume, not a wick | 0x8da025a0: 68 all-short trades, mean 7.99 %, median 7.81 %, best 29.87 % (ZETA), mean hold 10.6 h | 3 losses = 1 win; fat tail, needs size discipline |
| **R-M1** clip loop | micro-clip | liquid high-beta perp, target small vs daily range | target = round(entry × 1.005, tick); rest post-only sell; no stop | the day's range collapses under the target | 0x7ca83c86: 954 ZEC trades, 209/958 fills at exactly 0.5000 %, 833/954 under 1 h, median order life 101 s | a stuck position is held; one write-off erases ~11 wall of gains |
| **R-M2** maker/maker | cost | spread ≥ 2 bp | maker both legs: 0.026 % round trip vs 0.09 % taker | spread below 2 bp | native taker→taker measured 0.0973 % vs maker 0.0091 % | fee eats the target at the smallest sizes |
| **R-M3** hold until filled | micro-clip | order resting below target | do not chase; re-quote, do not market out | thesis broke (news) | median order lifetime 101 s, longest 12,000 s | idle capital, opportunity cost |
| **R-L1** ladder | swing / ladder | basket of coins, one rung per coin | r 1.3–2.4 % per coin, both sides, hold hours | rung set above 1/10 of daily range | 0x42b0578f: 291 trades, 50 % of gains in the 1.3001–1.3005 % band | ladder rungs too wide = never filled |
| **R-L2** range fraction | risk | any target | r ≤ 1/10 of the asset's 1-day range | range < 3 × r | ZEC median day 10.9 % → 0.5 %; HYPE 7.9 % → 0.84 %; JP225/COPPER ~1 % → 0.23 % | target above the range never prints |
| **R-S1** squeeze entry | event | print of a short squeeze / event candle | enter on the print, exit hours later | the print reverses on the next candle | 0x3d2b551c: ZEC 22 Dec 21:05 → 21:47 +7.28 % (12:00 PT squeeze) | event entries are late by construction |
| **R-T1** session clock | timing | stock perps | 24/7 trading, oracle follows the equity session | holiday close | 0x0f470237: entries land on :00:17 and :55:xx | assuming "market closed" is wrong; the oracle is closed, not the market |
| **R-X1** no stop | risk | any rule above | no sl_px placed; size so a stuck position is survivable | never | sl_px present on 4.3 % of the study rows | the tail is duration: 560,582-minute hold; the one loss was 10.3 days |

Not evidenced in this cohort (kept for a future book feed, **not** rules):
wall-hugging / iceberg reading (no order-book snapshots) · cross-venue funding
arbitrage (every row is one venue; needs two margins).

## Registry protocol (stage 0b)

`registry/traders_top10.json` holds the top ten by

```
score = closed_trades * win_rate * cumulated_pct
```

Eligibility: ≥ 20 closed trades, no negative row. Refresh:

```
python3 scripts/registry.py --refresh registry/cohort_100pct.csv
python3 scripts/registry.py --list          # top 10 table
python3 scripts/registry.py --check 0x7ca8  # one address
```

- any address with a negative row since the last refresh → **graveyard**, dated in
  `registry/audit.log` (append-only);
- refresh is cached: one pass per session, rank changes reported, not the full dump;
- candidates come from outside (browser, hyperdash.com profiles, venue API) — the
  script only scores and ranks;
- the ten are a **watchlist to check against** — never a signal, never a gate.
