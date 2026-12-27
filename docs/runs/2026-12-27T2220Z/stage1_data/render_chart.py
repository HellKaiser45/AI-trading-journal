#!/usr/bin/env python3
"""Stage 1: build chart.svg + graphpoints.csv history rows from FETCHED Aster 1h klines.
Usage: python3 render_chart.py SYMBOL FOLDER
No user image exists this run; the chart is a replica of the fetched candle series.
The rendered SVG is then read by the agent's own vision (see_image); levels written
in research_log/decision_tree come from that read and are cross-checked vs the klines.
"""
import json, sys, datetime

sym, folder = sys.argv[1], sys.argv[2]
OUT = "docs/runs/2026-12-27T2220Z/stage1_data"
raw = json.load(open(f"{OUT}/klines_{sym}_1h.json"))
ks = [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in raw]

def iso(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---- graphpoints.csv: history rows from fetched closes ----
lines = ["# graphpoints.csv: UTC points of the chart, one row per point",
         f"# history = Aster fapi 1h klines ({sym}), fetched 2026-12-27T22:35-22:36Z, rendered {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}; last bar was FORMING at fetch (its close is the last print, not a final close). Rows after the folder time are the forecast (stage 4).",
         "timestamp,close_price"]
for k in ks:
    lines.append(f"{iso(k[0])},{k[4]:.6g}")
open(f"{folder}/graphpoints.csv", "w").write("\n".join(lines) + "\n")

# ---- chart.svg ----
W, H = 1200, 640
L, R, T = 20, 92, 56
price_h, vol_h, gap = 430, 70, 14
B = T + price_h + gap + vol_h
plot_w = W - L - R
n = len(ks)
cw = plot_w / n
bw = max(3.0, cw * 0.62)

lo = min(k[3] for k in ks); hi = max(k[2] for k in ks)
pad = (hi - lo) * 0.04
plo, phi = lo - pad, hi + pad
def y(p): return T + price_h * (phi - p) / (phi - plo)
def x(i): return L + cw * (i + 0.5)

vmax = max(k[5] for k in ks)
def vy(v): return B - vol_h * v / vmax

# nice grid step
span = phi - plo
step = 10 ** int(__import__("math").log10(span / 6))
for m in (1, 2, 2.5, 5, 10):
    if span / (step * m) <= 9:
        step *= m; break

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="white"/>',
       f'<text x="{L}" y="22" font-size="16" font-weight="bold" fill="#111">{sym} · Aster futures (fapi.asterdex.com) · 1h candles · {n} bars</text>',
       f'<text x="{L}" y="42" font-size="12" fill="#444">history fetched 2026-12-27T22:35–22:36Z via /fapi/v3/klines · last bar forming at fetch · blue series · volume below</text>']

# grid + price labels
g = step * __import__("math").ceil(plo / step)
while g < phi:
    yy = y(g)
    svg.append(f'<line x1="{L}" y1="{yy:.1f}" x2="{W-R}" y2="{yy:.1f}" stroke="#e3e3e3" stroke-width="1"/>')
    svg.append(f'<text x="{W-R+6}" y="{yy+4:.1f}" font-size="11" fill="#333">{g:.6g}</text>')
    g += step

# time labels every 6h
for i, k in enumerate(ks):
    dt = datetime.datetime.fromtimestamp(k[0]/1000, datetime.timezone.utc)
    if dt.hour % 6 == 0:
        xx = x(i)
        svg.append(f'<line x1="{xx:.1f}" y1="{T}" x2="{xx:.1f}" y2="{B}" stroke="#efefef" stroke-width="1"/>')
        lab = dt.strftime("%H:%M")
        if dt.hour == 0: lab = dt.strftime("%d %b")
        svg.append(f'<text x="{xx:.1f}" y="{B+16}" font-size="10" fill="#333" text-anchor="middle">{lab}</text>')

# candles
for i, (t, o, h, l, c, v) in enumerate(ks):
    up = c >= o
    fill = "#8fbce6" if up else "#1f4e79"
    stroke = "#2c6fbb" if up else "#163a5c"
    xx = x(i)
    svg.append(f'<line x1="{xx:.1f}" y1="{y(h):.1f}" x2="{xx:.1f}" y2="{y(l):.1f}" stroke="{stroke}" stroke-width="1.2"/>')
    top, bot = y(max(o, c)), y(min(o, c))
    hgt = max(1.0, bot - top)
    svg.append(f'<rect x="{xx-bw/2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{hgt:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="0.8"/>')
    svg.append(f'<rect x="{xx-bw/2:.1f}" y="{vy(v):.1f}" width="{bw:.1f}" height="{B-vy(v):.1f}" fill="#b9cfe4"/>')

# last print line
last = ks[-1][4]
svg.append(f'<line x1="{L}" y1="{y(last):.1f}" x2="{W-R}" y2="{y(last):.1f}" stroke="#c0392b" stroke-width="1" stroke-dasharray="5,4"/>')
svg.append(f'<rect x="{W-R+2}" y="{y(last)-9:.1f}" width="{R-6}" height="18" fill="#c0392b"/>')
svg.append(f'<text x="{W-R+6}" y="{y(last)+4:.1f}" font-size="11" fill="white">{last:.6g}</text>')
svg.append(f'<text x="{L}" y="{B+34}" font-size="11" fill="#666">last bar ({iso(ks[-1][0])}) was still forming at fetch — its close is the last print. Red dashed line = last print {last:.6g}.</text>')
svg.append('</svg>')
open(f"{folder}/chart.svg", "w").write("\n".join(svg))

# cross-check facts for the visual read
print(f"{sym}: n={n} window {iso(ks[0][0])} .. {iso(ks[-1][0])}")
print(f"  last close {last:.6g} | window high {hi:.6g} at {iso(max(ks,key=lambda k:k[2])[0])} | window low {lo:.6g} at {iso(min(ks,key=lambda k:k[3])[0])}")
print(f"  wrote {folder}/chart.svg and {folder}/graphpoints.csv ({n} history rows)")
