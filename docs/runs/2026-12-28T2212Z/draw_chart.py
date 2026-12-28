#!/usr/bin/env python3
"""Draw chart.svg (history) and chart_prediction.svg (history + forecast + ticket levels)
for IDEA_2026-12-28T2212Z_BTCUSDT from fetched Aster 1h klines.
No user image was supplied this run: the series is the venue's own klines, mirrored in
docs/runs/2026-12-28T2212Z/btc_1h_aster.csv. Nothing here reads an image."""
import csv, os

RUN = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(RUN, "..", "..", ".."))
FOLDER = os.path.join(ROOT, "trades", "IDEA_2026-12-28T2212Z_BTCUSDT")

rows = list(csv.DictReader(open(os.path.join(RUN, "btc_1h_aster.csv"))))
hist = [(r["time"], float(r["open"]), float(r["high"]), float(r["low"]), float(r["close"])) for r in rows]

forecast = [
    ("2026-12-28T23:00:00Z", 48780.0),
    ("2026-12-29T00:00:00Z", 48950.0),
    ("2026-12-29T01:00:00Z", 49000.0),   # entry touch
    ("2026-12-29T02:00:00Z", 48860.0),
    ("2026-12-29T03:00:00Z", 48700.0),
    ("2026-12-29T04:00:00Z", 48540.0),
    ("2026-12-29T05:00:00Z", 48420.0),
    ("2026-12-29T06:00:00Z", 48300.0),
    ("2026-12-29T07:00:00Z", 48150.0),
    ("2026-12-29T08:00:00Z", 48020.0),
    ("2026-12-29T09:00:00Z", 47900.0),
    ("2026-12-29T10:00:00Z", 47820.0),
    ("2026-12-29T11:00:00Z", 47760.0),
    ("2026-12-29T12:00:00Z", 47700.0),   # TP
    ("2026-12-29T13:00:00Z", 47790.0),
    ("2026-12-29T14:00:00Z", 47730.0),
]

ENTRY, TP, SL, INVALID = 49000.0, 47700.0, 49600.0, 49245.4
W, H = 1200, 640
X0, X1, Y0, Y1 = 60, 1140, 62, 560
PMIN, PMAX = 47400.0, 50600.0
N = len(hist) + len(forecast)
step = (X1 - X0) / N


def x(i):
    return X0 + step * (i + 0.5)


def y(p):
    return Y1 - (p - PMIN) / (PMAX - PMIN) * (Y1 - Y0)


def grid():
    s = []
    p = 47500
    while p <= 50500:
        s.append(f'<line x1="{X0}" y1="{y(p):.1f}" x2="{X1}" y2="{y(p):.1f}" stroke="#e3e3e3" stroke-width="1"/>')
        s.append(f'<text x="{X1+6}" y="{y(p)+4:.1f}" font-size="11" fill="#333">{p}</text>')
        p += 500
    return s


def candles():
    s = []
    for i, (t, o, h, l, c) in enumerate(hist):
        cx = x(i)
        up = c >= o
        col = "#1565c0" if up else "#0d47a1"
        s.append(f'<line x1="{cx:.1f}" y1="{y(h):.1f}" x2="{cx:.1f}" y2="{y(l):.1f}" stroke="{col}" stroke-width="1"/>')
        top, bot = y(max(o, c)), y(min(o, c))
        hgt = max(bot - top, 1.0)
        fill = "#64b5f6" if up else "#1565c0"
        s.append(f'<rect x="{cx-step*0.32:.1f}" y="{top:.1f}" width="{step*0.64:.1f}" height="{hgt:.1f}" fill="{fill}" stroke="{col}" stroke-width="0.6"/>')
    return s


def timeaxis():
    s = []
    for i, (t, *_rest) in enumerate(hist):
        if t[11:13] in ("00", "08", "16") and t[14:16] == "00":
            s.append(f'<text x="{x(i):.1f}" y="{Y1+18}" font-size="10" fill="#555" text-anchor="middle">{t[5:10]} {t[11:16]}</text>')
    for j, (t, p) in enumerate(forecast):
        if t[11:13] in ("00", "08") and t[14:16] == "00":
            i = len(hist) + j
            s.append(f'<text x="{x(i):.1f}" y="{Y1+18}" font-size="10" fill="#b26a00" text-anchor="middle">{t[5:10]} {t[11:16]}</text>')
    return s


def band(lo, hi, fill, stroke):
    return (f'<rect x="{X0}" y="{y(hi):.1f}" width="{X1-X0}" height="{y(lo)-y(hi):.1f}" '
            f'fill="{fill}" fill-opacity="0.22" stroke="{stroke}" stroke-width="0.5"/>')


def hline(p, colour, label, dash=None, width=1.6):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{X0}" y1="{y(p):.1f}" x2="{X1}" y2="{y(p):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>'
            f'<text x="{X0+6}" y="{y(p)-5:.1f}" font-size="11" font-weight="bold" fill="{colour}">{label}</text>')


def head(title, sub):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif">',
            f'<rect width="{W}" height="{H}" fill="white"/>',
            f'<text x="20" y="22" font-size="16" font-weight="bold" fill="#111">{title}</text>',
            f'<text x="20" y="42" font-size="12" fill="#444">{sub}</text>']


# ---- chart.svg : history only ----
s = head("BTCUSDT · Aster futures · 1h · history at 2026-12-28T22:12Z",
         "source: fapi.asterdex.com /fapi/v1/klines symbol=BTCUSDT interval=1h limit=76 (fetched 22:12Z) · no user image this run · last 48659.6 forming, book 48663.3/48663.4")
s += grid() + candles() + timeaxis()
s.append(f'<text x="20" y="{H-16}" font-size="11" fill="#555">24h: -2.07% · high 49906.2 · low 47659.2 · quote volume $530.6M · 1% depth bid $3.96M / ask $4.87M</text>')
s.append("</svg>")
open(os.path.join(FOLDER, "chart.svg"), "w").write("\n".join(s))

# ---- chart_prediction.svg ----
s = head("BTCUSDT · Aster futures · 1h · SHORT LIMIT 49000.0 / TP 47700.0 / SL 49600.0",
         "history blue (fetched Aster 1h klines) · forecast orange/magenta from the now line · place_at 2026-12-28T22:13Z · R:R 2.17 gross")
s += grid()
s.append(band(47659.2, 47900.0, "#a5d6a7", "#2e7d32"))   # support: flush low / 08:00Z low
s.append(band(48090.0, 48180.0, "#a5d6a7", "#2e7d32"))   # support: intraday base
s.append(band(48900.0, 49245.4, "#ef9a9a", "#c62828"))   # resistance: broken floor / last pre-break close
s.append(band(49906.2, 50409.2, "#ef9a9a", "#c62828"))   # resistance: 24h high / 27 Dec high
s += candles()
nowx = X0 + step * len(hist)
s.append(f'<line x1="{nowx:.1f}" y1="{Y0}" x2="{nowx:.1f}" y2="{Y1}" stroke="#6a1b9a" stroke-width="1.4" stroke-dasharray="4 3"/>')
s.append(f'<text x="{nowx+4:.1f}" y="{Y0+12}" font-size="11" fill="#6a1b9a">now 22:12Z</text>')
pts = [(nowx, y(hist[-1][4]))] + [(x(len(hist) + j), y(p)) for j, (t, p) in enumerate(forecast)]
s.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" fill="none" stroke="#ef6c00" stroke-width="2"/>')
for j, (t, p) in enumerate(forecast):
    s.append(f'<circle cx="{x(len(hist)+j):.1f}" cy="{y(p):.1f}" r="2.2" fill="#d81b60"/>')
s.append(hline(INVALID, "#757575", "invalidation 49245.4 (1h close above, holding)", dash="6 4", width=1.2))
s.append(hline(ENTRY, "#f9a825", "ENTRY 49000.0 SHORT LIMIT"))
s.append(hline(TP, "#2e7d32", "TP 47700.0"))
s.append(hline(SL, "#c62828", "SL 49600.0"))
s += timeaxis()
s.append(f'<text x="20" y="{H-16}" font-size="11" fill="#555">risk 600 (1.22%) · reward 1300 (2.65%) · R:R 2.17 · falsifier 1h close &gt; 49245.4 holding · expire_at 2026-12-30T12:00Z (FOMC minutes 30 Dec 19:00Z)</text>')
s.append("</svg>")
open(os.path.join(FOLDER, "chart_prediction.svg"), "w").write("\n".join(s))

# ---- graphpoints.csv ----
gp = ["# graphpoints.csv: UTC points of the chart, one row per point",
      "# Rows up to the folder time are the fetched Aster 1h closes (no user image this run); rows after it are the forecast.",
      "timestamp,close_price"]
gp += [f"{t},{c}" for t, o, h, l, c in hist]
gp += [f"{t},{p}" for t, p in forecast]
open(os.path.join(FOLDER, "graphpoints.csv"), "w").write("\n".join(gp) + "\n")
print("written", FOLDER, "hist", len(hist), "forecast", len(forecast))
