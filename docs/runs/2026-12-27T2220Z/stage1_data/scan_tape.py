#!/usr/bin/env python3
"""Stage 1 search round 1: rank the Aster futures 24h tape fetched 2026-12-27T22:34:28Z.
Input: ticker24hr_all.json (GET https://fapi.asterdex.com/fapi/v3/ticker/24hr, all symbols).
Transformation only - no chart reading, no invented numbers.
"""
import json, sys

rows = json.load(open('docs/runs/2026-12-27T2220Z/stage1_data/ticker24hr_all.json'))
print("n symbols:", len(rows))
usdt = [r for r in rows if r['symbol'].endswith('USDT')]
print("USDT pairs:", len(usdt))

def f(r, k):
    return float(r[k])

byvol = sorted(usdt, key=lambda r: f(r, 'quoteVolume'), reverse=True)
print("\nTOP 30 BY QUOTE VOLUME (USDT):")
for r in byvol[:30]:
    print(f"{r['symbol']:14s} last {f(r,'lastPrice'):>12.5f} chg {f(r,'priceChangePercent'):>7.2f}% "
          f"hi {f(r,'highPrice'):>12.5f} lo {f(r,'lowPrice'):>12.5f} qvol {f(r,'quoteVolume'):>15,.0f}")

bymov = sorted(usdt, key=lambda r: f(r, 'priceChangePercent'), reverse=True)
print("\nTOP 15 GAINERS:")
for r in bymov[:15]:
    print(f"{r['symbol']:14s} chg {f(r,'priceChangePercent'):>7.2f}% last {f(r,'lastPrice'):>12.5f} "
          f"qvol {f(r,'quoteVolume'):>15,.0f}")
print("\nTOP 15 LOSERS:")
for r in bymov[-15:][::-1]:
    print(f"{r['symbol']:14s} chg {f(r,'priceChangePercent'):>7.2f}% last {f(r,'lastPrice'):>12.5f} "
          f"qvol {f(r,'quoteVolume'):>15,.0f}")

# range position of last price within the 24h high-low span, for the liquid names
print("\nRANGE POSITION (last vs 24h lo-hi), top-30 volume names:")
for r in byvol[:30]:
    hi, lo, last = f(r, 'highPrice'), f(r, 'lowPrice'), f(r, 'lastPrice')
    pos = (last - lo) / (hi - lo) if hi > lo else 0.5
    span = (hi - lo) / lo * 100 if lo else 0
    print(f"{r['symbol']:14s} pos {pos:5.2f}  24h span {span:6.2f}%  chg {f(r,'priceChangePercent'):>7.2f}%")
