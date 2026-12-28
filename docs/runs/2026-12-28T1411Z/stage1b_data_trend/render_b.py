#!/usr/bin/env python3
"""Stage 1b ROUND B7 — render fetched Aster klines to SVG (then PNG via rsvg-convert) so the sleeve can
READ THEM WITH ITS OWN VISION. Usage: render_b.py SYMBOL INTERVAL [bars] [srcdir]
Plain replica of the fetched candle series: blue candles, volume below, price axis right, UTC axis
below. NO level lines are drawn by the script — levels are read off the image by the agent and then
cross-checked against the kline endpoint, per the manual. Transformation only.
srcdir: 'b' (stage1b payloads, k_SYM_iv.json) or 'a' (stage1 round-2 payloads, klines_SYM_iv.json)."""
import json, sys, datetime, math, os

sym = sys.argv[1]; iv = sys.argv[2]; nbars = int(sys.argv[3]) if len(sys.argv) > 3 else 72
src = sys.argv[4] if len(sys.argv) > 4 else "b"
BASE = "docs/runs/2026-12-28T1411Z"
OUT = f"{BASE}/stage1b_data_trend"
VIEWS = f"{OUT}/views_b"
os.makedirs(VIEWS, exist_ok=True)
p_in = (f"{OUT}/k_{sym}_{iv}.json" if src == "b" else f"{BASE}/stage1_data_trend/klines_{sym}_{iv}.json")
raw = json.load(open(p_in))[-nbars:]
ks = [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in raw]

W, H = 1500, 760
L, R, T = 24, 104, 62
price_h, vol_h, gap = 520, 84, 16
B = T + price_h + gap + vol_h
plot_w = W - L - R
n = len(ks)
cw = plot_w / n
bw = max(2.6, cw * 0.66)

lo = min(k[3] for k in ks); hi = max(k[2] for k in ks)
pad = (hi - lo) * 0.045
plo, phi = lo - pad, hi + pad
def y(p): return T + price_h * (phi - p) / (phi - plo)
def x(i): return L + cw * (i + 0.5)
vmax = max(k[5] for k in ks) or 1
def vy(v): return B - vol_h * v / vmax

span = phi - plo
step = 10 ** int(math.log10(span / 7))
for m in (1, 2, 2.5, 5, 10):
    if span / (step * m) <= 10:
        step *= m; break

fetched = datetime.datetime.fromtimestamp(ks[-1][0] / 1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="white"/>',
       f'<text x="{L}" y="24" font-size="18" font-weight="bold" fill="#111">{sym} · Aster futures fapi.asterdex.com · {iv} candles · {n} bars</text>',
       f'<text x="{L}" y="46" font-size="12.5" fill="#444">stage 1b (run 2026-12-28T1411Z) · last bar opens {fetched} and is FORMING at fetch (its close is the last print, not a final close) · rendered {datetime.datetime.now(datetime.timezone.utc).strftime("%H:%M:%SZ")}</text>']

g = step * math.ceil(plo / step)
while g < phi:
    yy = y(g)
    svg.append(f'<line x1="{L}" y1="{yy:.1f}" x2="{W-R}" y2="{yy:.1f}" stroke="#e6e6e6" stroke-width="1"/>')
    svg.append(f'<text x="{W-R+7}" y="{yy+4:.1f}" font-size="12" fill="#222">{g:.6g}</text>')
    g += step

per = 6 if iv == "1h" else (4 if iv == "4h" else 2)
for i, k in enumerate(ks):
    dt = datetime.datetime.fromtimestamp(k[0] / 1000, datetime.timezone.utc)
    lab = None
    if iv == "1h":
        if dt.hour % per == 0: lab = dt.strftime("%H:%M")
        if dt.hour == 0: lab = dt.strftime("%d %b 00Z")
    elif iv == "5m":
        if dt.minute % 30 == 0: lab = dt.strftime("%H:%M")
    elif iv == "4h":
        if i % per == 0: lab = dt.strftime("%d %H:%M")
    else:
        if i % per == 0: lab = dt.strftime("%d %b")
    if lab:
        xx = x(i)
        svg.append(f'<line x1="{xx:.1f}" y1="{T}" x2="{xx:.1f}" y2="{B}" stroke="#f0f0f0" stroke-width="1"/>')
        svg.append(f'<text x="{xx:.1f}" y="{B+18}" font-size="11" fill="#333" text-anchor="middle">{lab}</text>')

for i, (t, o, h, l, c, v) in enumerate(ks):
    up = c >= o
    fill = "#9cc3e8" if up else "#1f4e79"
    stroke = "#2c6fbb" if up else "#163a5c"
    xx = x(i)
    svg.append(f'<line x1="{xx:.1f}" y1="{y(h):.1f}" x2="{xx:.1f}" y2="{y(l):.1f}" stroke="{stroke}" stroke-width="1.2"/>')
    top, bot = y(max(o, c)), y(min(o, c))
    svg.append(f'<rect x="{xx-bw/2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{max(1.0,bot-top):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="0.8"/>')
    svg.append(f'<rect x="{xx-bw/2:.1f}" y="{vy(v):.1f}" width="{bw:.1f}" height="{max(0.4,B-vy(v)):.1f}" fill="#b9cfe4"/>')

svg.append(f'<line x1="{x(n-1)-cw/2:.1f}" y1="{T}" x2="{x(n-1)-cw/2:.1f}" y2="{B}" stroke="#c00" stroke-width="1" stroke-dasharray="4,3"/>')
svg.append(f'<text x="{x(n-1)-cw/2+5:.1f}" y="{T+14}" font-size="11" fill="#c00">forming</text>')
svg.append(f'<text x="{L}" y="{H-10}" font-size="12" fill="#555">last close {ks[-1][4]:.6g} · window high {hi:.6g} · window low {lo:.6g} · volume bars below (blue)</text>')
svg.append("</svg>")
p = f"{VIEWS}/{sym}_{iv}.svg"
open(p, "w").write("\n".join(svg))
print("wrote", p)
