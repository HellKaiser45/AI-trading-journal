#!/usr/bin/env python3
"""Stage 1 search round 1 scan — run 2026-12-28T0913Z. Rank the Aster futures 24h tape
fetched 2026-12-28T09:36:06Z. Transformation of fetched data only."""
import json

rows = json.load(open('docs/runs/2026-12-28T0913Z/stage1_data/ticker24hr_all.json'))
print("n symbols:", len(rows))
usdt = [r for r in rows if r['symbol'].endswith('USDT')]
print("USDT pairs:", len(usdt))

def f(r, k):
    return float(r[k])

byvol = sorted(usdt, key=lambda r: f(r, 'quoteVolume'), reverse=True)
print("\nTOP 35 BY QUOTE VOLUME (USDT):")
for r in byvol[:35]:
    hi, lo, last = f(r,'highPrice'), f(r,'lowPrice'), f(r,'lastPrice')
    pos = (last-lo)/(hi-lo) if hi>lo else 0.5
    print(f"{r['symbol']:14s} last {last:>12.5f} chg {f(r,'priceChangePercent'):>7.2f}% "
          f"hi {hi:>12.5f} lo {lo:>12.5f} pos {pos:4.2f} qvol {f(r,'quoteVolume'):>15,.0f}")

bymov = sorted(usdt, key=lambda r: f(r, 'priceChangePercent'), reverse=True)
print("\nTOP 15 GAINERS (qvol > 1M):")
for r in [x for x in bymov if f(x,'quoteVolume')>1e6][:15]:
    print(f"{r['symbol']:14s} chg {f(r,'priceChangePercent'):>7.2f}% last {f(r,'lastPrice'):>12.5f} "
          f"qvol {f(r,'quoteVolume'):>15,.0f}")
print("\nTOP 15 LOSERS (qvol > 1M):")
for r in [x for x in bymov[::-1] if f(x,'quoteVolume')>1e6][:15]:
    print(f"{r['symbol']:14s} chg {f(r,'priceChangePercent'):>7.2f}% last {f(r,'lastPrice'):>12.5f} "
          f"qvol {f(r,'quoteVolume'):>15,.0f}")

print("\nRANGE POSITION, top-35 volume names:")
for r in byvol[:35]:
    hi, lo, last = f(r, 'highPrice'), f(r, 'lowPrice'), f(r, 'lastPrice')
    pos = (last - lo) / (hi - lo) if hi > lo else 0.5
    span = (hi - lo) / lo * 100 if lo else 0
    print(f"{r['symbol']:14s} pos {pos:5.2f}  24h span {span:6.2f}%  chg {f(r,'priceChangePercent'):>7.2f}%")
