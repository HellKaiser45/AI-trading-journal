#!/usr/bin/env python3
"""Stage 1b ROUND B5 — bars for the names that PASS the amended depth gate and are not excluded
(SOL/ETH/ASTER band-killed by standing decision; BTC = round-1 survivor, not re-litigated).
Prints 1d / 4h / 1h / 5m so the sleeve can read the structure and check for a FRESH REST.
Local read of the B2 payloads; no venue calls."""
import json, datetime, os
OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
DEPTH = json.load(open(f"{OUT}/depth_b4.json"))


def iso(ms, f="%m-%dT%H:%MZ"):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime(f)


def load(s, iv):
    p = f"{OUT}/k_{s}_{iv}.json"
    return json.load(open(p)) if os.path.exists(p) else []


for s in ["TAOUSDT", "ENAUSDT", "UNIUSDT", "NEARUSDT", "HYPEUSDT"]:
    d = DEPTH[s]
    print("=" * 126)
    print(f"{s}  mark {d['mark']:.6g}  chg {d['chg']:.2f}%  spread {d['sprd']:.4f}%  "
          f"depth1% bid ${d['b1']:,.0f} / ask ${d['a1']:,.0f}  band up {d['bandUp']:.6g} / "
          f"down {d['bandDn']:.6g} (ppUp {d['ppUp']})  tick {d['tick']}")
    kd, k4, k1, k5 = load(s, "1d"), load(s, "4h"), load(s, "1h"), load(s, "5m")
    print(" 1d (last 8):")
    for r in kd[-8:]:
        print(f"   {iso(int(r[0]),'%m-%d')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {float(r[7])/1e6:.2f}M")
    print(" 4h (last 14):")
    for r in k4[-14:]:
        print(f"   {iso(int(r[0]))} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {float(r[7])/1e6:.2f}M")
    print(" 1h (last 24):")
    for r in k1[-24:]:
        print(f"   {iso(int(r[0]),'%m-%dT%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {float(r[7])/1e3:.0f}k")
    print(" 5m (last 12):")
    for r in k5[-12:]:
        print(f"   {iso(int(r[0]),'%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g}")
    print()
