#!/usr/bin/env python3
# Run 2026-12-29T1055Z — generate graphpoints.csv + chart.svg + chart_prediction.svg for the two new tickets.
# History closes are the fetched Aster 1h klines (the chart read by own vision); forecast rows appended.
import json, os, datetime
OUT = os.path.dirname(os.path.abspath(__file__))
TRADES = os.path.join(OUT, "..", "AI-trading-journal", "trades")

def load(sym):
    return json.load(open(os.path.join(OUT, f"k_{sym}_1h.json")))

def fmt(ms):
    return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def hist_rows(sym, n=48):
    k = load(sym)[-n:]
    return [(fmt(b[0]), float(b[4])) for b in k], k

# forecast paths (close path only), hourly-ish from the now line
ANT_FC = [
 ("2026-12-29T11:00:00Z",155.40),("2026-12-29T12:00:00Z",155.00),("2026-12-29T13:00:00Z",155.30),
 ("2026-12-29T14:00:00Z",155.80),("2026-12-29T16:00:00Z",156.30),("2026-12-29T18:00:00Z",156.90),
 ("2026-12-29T20:00:00Z",157.40),("2026-12-29T22:00:00Z",157.90),("2026-12-30T00:00:00Z",158.20),
 ("2026-12-30T02:00:00Z",158.50),("2026-12-30T04:00:00Z",158.80),("2026-12-30T06:00:00Z",159.00),
 ("2026-12-30T08:00:00Z",159.20),("2026-12-30T10:00:00Z",159.40),("2026-12-30T12:00:00Z",159.50),
 ("2026-12-30T14:00:00Z",159.30),
]
BTC_FC = [
 ("2026-12-29T11:00:00Z",48250.0),("2026-12-29T12:00:00Z",48400.0),("2026-12-29T13:00:00Z",48600.0),
 ("2026-12-29T14:00:00Z",48750.0),("2026-12-29T15:00:00Z",48800.0),("2026-12-29T16:00:00Z",48700.0),
 ("2026-12-29T17:00:00Z",48550.0),("2026-12-29T18:00:00Z",48400.0),("2026-12-29T20:00:00Z",48200.0),
 ("2026-12-29T22:00:00Z",48050.0),("2026-12-30T00:00:00Z",47950.0),("2026-12-30T02:00:00Z",47900.0),
 ("2026-12-30T04:00:00Z",47900.0),("2026-12-30T06:00:00Z",47950.0),("2026-12-30T08:00:00Z",47920.0),
]

CFG = {
 "ANTUSDT": dict(folder="IDEA_2026-12-29T1055Z_ANTUSDT", fc=ANT_FC, entry=155.00, tp=159.50, sl=151.80,
                 sup=(152.19,154.37), res=(158.85,160.23), inval=152.19, now="2026-12-29T11:00:00Z",
                 title="ANTUSDT 1h — Anthropic Nasdaq perp (Aster fapi)"),
 "BTCUSDT": dict(folder="IDEA_2026-12-29T1055Z_BTCUSDT", fc=BTC_FC, entry=48800.0, tp=47900.0, sl=49350.0,
                 sup=(47659.2,47894.6), res=(48800.0,49282.8), inval=49245.4, now="2026-12-29T11:00:00Z",
                 title="BTCUSDT 1h (Aster fapi)"),
}

def write_graphpoints(sym, cfg):
    hist, k = hist_rows(sym)
    lines = ["# graphpoints.csv: UTC points of the chart, one row per point",
             "# Rows up to the folder time are the fetched Aster 1h closes (chart read by own vision); rows after it are the forecast.",
             "timestamp,close_price"]
    for t,c in hist: lines.append(f"{t},{c:.6g}")
    for t,c in cfg["fc"]: lines.append(f"{t},{c:.6g}")
    open(os.path.join(TRADES,cfg["folder"],"graphpoints.csv"),"w").write("\n".join(lines)+"\n")
    return hist, k

def svg_chart(sym, cfg, hist, k, prediction=False):
    # candle geometry from the fetched klines (history); forecast polyline appended
    W,H=1200,560; padL,padR,padT,padB=70,20,40,50
    bars=k[-48:]
    times=[b[0] for b in bars]
    o=[float(b[1]) for b in bars]; h=[float(b[2]) for b in bars]; l=[float(b[3]) for b in bars]; c=[float(b[4]) for b in bars]
    fc=cfg["fc"]
    allprices=h+l+[cfg["entry"],cfg["tp"],cfg["sl"],cfg["inval"]]+[p for _,p in fc]
    pmin=min(allprices)*0.998; pmax=max(allprices)*1.002
    t0=times[0]; t1=datetime.datetime.strptime(fc[-1][0],"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()*1000
    def X(ms): return padL+(ms-t0)/(t1-t0)*(W-padL-padR)
    def Y(p): return padT+(pmax-p)/(pmax-pmin)*(H-padT-padB)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="DejaVu Sans, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="white"/>',
       f'<text x="{padL}" y="20" font-size="15" font-weight="bold">{cfg["title"]}{" — PREDICTION" if prediction else ""}</text>']
    # grid + price axis
    import math
    step=(pmax-pmin)/6
    for i in range(7):
        p=pmin+step*i; y=Y(p)
        s.append(f'<line x1="{padL}" y1="{y:.1f}" x2="{W-padR}" y2="{y:.1f}" stroke="#eeeeee"/>')
        s.append(f'<text x="{padL-8}" y="{y+4:.1f}" font-size="11" text-anchor="end">{p:.6g}</text>')
    if prediction:
        # support / resistance bands
        s.append(f'<rect x="{padL}" y="{Y(cfg["sup"][1]):.1f}" width="{W-padL-padR}" height="{Y(cfg["sup"][0])-Y(cfg["sup"][1]):.1f}" fill="#c8e6c9" opacity="0.5"/>')
        s.append(f'<rect x="{padL}" y="{Y(cfg["res"][1]):.1f}" width="{W-padL-padR}" height="{Y(cfg["res"][0])-Y(cfg["res"][1]):.1f}" fill="#ffcdd2" opacity="0.5"/>')
    # candles (history blue)
    bw=(X(times[1])-X(times[0]))*0.6 if len(times)>1 else 6
    for i in range(len(bars)):
        x=X(times[i]); col="#1f77b4"
        s.append(f'<line x1="{x:.1f}" y1="{Y(h[i]):.1f}" x2="{x:.1f}" y2="{Y(l[i]):.1f}" stroke="{col}" stroke-width="1"/>')
        top=Y(max(o[i],c[i])); bot=Y(min(o[i],c[i]))
        s.append(f'<rect x="{x-bw/2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{max(bot-top,0.5):.1f}" fill="{col}"/>')
    # time axis labels (every ~8 bars)
    for i in range(0,len(bars),8):
        x=X(times[i]); lab=datetime.datetime.fromtimestamp(times[i]/1000,datetime.timezone.utc).strftime("%m-%d %H:%M")
        s.append(f'<text x="{x:.1f}" y="{H-padB+18}" font-size="10" text-anchor="middle">{lab}</text>')
    if prediction:
        nowms=datetime.datetime.strptime(cfg["now"],"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()*1000
        nx=X(nowms)
        s.append(f'<line x1="{nx:.1f}" y1="{padT}" x2="{nx:.1f}" y2="{H-padB}" stroke="#666666" stroke-width="1.5" stroke-dasharray="2,2"/>')
        s.append(f'<text x="{nx+3:.1f}" y="{padT+12}" font-size="10" fill="#666666">now {cfg["now"][11:16]}Z</text>')
        # forecast polyline orange from now
        pts=[(nowms,c[-1])]+[(datetime.datetime.strptime(t,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()*1000,p) for t,p in fc]
        poly=" ".join(f"{X(ms):.1f},{Y(p):.1f}" for ms,p in pts)
        s.append(f'<polyline points="{poly}" fill="none" stroke="#ff7f0e" stroke-width="2.5"/>')
        for ms,p in pts[1:]:
            s.append(f'<circle cx="{X(ms):.1f}" cy="{Y(p):.1f}" r="2.5" fill="#e377c2"/>')
        # entry / TP / SL horizontal lines
        for lvl,col,lab in [(cfg["entry"],"#ffd700","ENTRY"),(cfg["tp"],"#2ca02c","TP"),(cfg["sl"],"#d62728","SL")]:
            y=Y(lvl)
            s.append(f'<line x1="{padL}" y1="{y:.1f}" x2="{W-padR}" y2="{y:.1f}" stroke="{col}" stroke-width="2"/>')
            s.append(f'<text x="{W-padR-4:.1f}" y="{y-4:.1f}" font-size="11" text-anchor="end" fill="{col}" font-weight="bold">{lab} {lvl:.6g}</text>')
        # invalidation dashed grey
        yi=Y(cfg["inval"])
        s.append(f'<line x1="{padL}" y1="{yi:.1f}" x2="{W-padR}" y2="{yi:.1f}" stroke="#9e9e9e" stroke-width="1.5" stroke-dasharray="6,4"/>')
        s.append(f'<text x="{padL+4:.1f}" y="{yi-4:.1f}" font-size="10" fill="#9e9e9e">invalidation {cfg["inval"]:.6g}</text>')
    s.append('</svg>')
    fn="chart_prediction.svg" if prediction else "chart.svg"
    open(os.path.join(TRADES,cfg["folder"],fn),"w").write("\n".join(s))

for sym,cfg in CFG.items():
    hist,k=write_graphpoints(sym,cfg)
    svg_chart(sym,cfg,hist,k,prediction=False)
    svg_chart(sym,cfg,hist,k,prediction=True)
    print(sym,"graphpoints",len(hist),"history +",len(cfg["fc"]),"forecast; chart.svg + chart_prediction.svg written; last hist",hist[-1])
print("DONE")
