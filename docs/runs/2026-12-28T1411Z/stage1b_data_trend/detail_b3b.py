#!/usr/bin/env python3
"""Stage 1b ROUND B3b — detail dump for the names the four axes flagged (local, no venue calls)."""
import json, math
OUT = "docs/runs/2026-12-28T1411Z/stage1b_data_trend"
rows = {r["sym"]: r for r in json.load(open(f"{OUT}/scan_b3.json"))}
FOCUS = ["SKYAIUSDT", "BTWUSDT", "MAGMAUSDT", "BANUSDT", "BANKUSDT", "HOMEUSDT", "BELUSDT",
         "TRUSTUSDT", "AIOTUSDT", "DOGEUSDT", "BNBUSDT", "HYPEUSDT", "XMRUSDT", "LTCUSDT",
         "TAOUSDT", "STRKUSDT", "LITUSDT", "RIVERUSDT", "ASTERUSDT", "ZECUSDT", "BTCUSDT"]
hdr = (f"{'sym':<13}{'qv(M)':>7}{'chg%':>7}{'pos24':>6}{'ATR1h%':>7}{'ATR4h%':>7}{'ATR1d%':>7}"
       f"{'stretch':>8}{'pos20':>6}{'lastbar/ATR4h':>14}{'fund%':>8}{'rBTC48':>7}{'rZEC48':>7}"
       f"{'beta72':>7}{'live15':>7}{'live30':>7}{'minExt':>7}{'HHHL':>6}{'LHLL':>6}")
print(hdr)
print("-" * len(hdr))
for s in FOCUS:
    r = rows.get(s)
    if not r:
        print(f"{s:<13} (not in union / insufficient bars)")
        continue
    c = r["casc"]
    print(f"{s:<13}{r['qv']/1e6:>7.2f}{r['chg']:>7.2f}{r['pos']:>6.2f}{r['a1p']:>7.2f}{r['a4p']:>7.2f}"
          f"{r['adp']:>7.2f}{r['stretch']:>8.2f}{r['pos20']:>6.2f}{r['lastbar_atr']:>14.2f}"
          f"{r['fund']:>8.4f}{r['rB48']:>7.2f}{r['rZ48']:>7.2f}{r['beB']:>7.2f}"
          f"{c['live15']:>7.2f}{c['live30']:>7.2f}{str(c['mins_since_extreme']):>7}"
          f"{str(r['hh_hl'])[0]:>6}{str(r['lh_ll'])[0]:>6}")

print("\n--- 4h pivot ladders + band for the flagged names (the levels a rest/stop would lean on) ---")
print(f"{'sym':<13}{'mark':>12}{'prevPH':>10}{'lastPH(t)':>20}{'prevPL':>10}{'lastPL(t)':>20}"
      f"{'hi20':>11}{'lo20':>11}{'mean20':>11}{'ppUp':>7}{'bandUp':>12}{'bandDn':>12}{'tick':>10}")
for s in FOCUS:
    r = rows.get(s)
    if not r:
        continue
    print(f"{s:<13}{r['mark']:>12.6g}{r['prevPH'] or 0:>10.6g}{(r['lastPH'] or 0):>10.6g}({r['lastPH_t']})"
          f"{r['prevPL'] or 0:>10.6g}{(r['lastPL'] or 0):>10.6g}({r['lastPL_t']})"
          f"{r['hi20']:>11.6g}{r['lo20']:>11.6g}{r['mean20']:>11.6g}{str(r['ppUp']):>7}"
          f"{r['band_up']:>12.6g}{r['band_dn']:>12.6g}{str(r['tick']):>10}")

print("\n--- SKYAI / BTW / MAGMA last ten 1h bars and last eight 4h bars (is there a FRESH REST?) ---")
for s in ["SKYAIUSDT", "BTWUSDT", "MAGMAUSDT"]:
    import datetime
    def iso(ms, f="%m-%dT%H:%MZ"):
        return datetime.datetime.fromtimestamp(ms / 1000, datetime.timezone.utc).strftime(f)
    k1 = json.load(open(f"{OUT}/k_{s}_1h.json"))
    k4 = json.load(open(f"{OUT}/k_{s}_4h.json"))
    k5 = json.load(open(f"{OUT}/k_{s}_5m.json"))
    print(f"\n{s} 1h (last 12):")
    for r in k1[-12:]:
        print(f"   {iso(int(r[0]))} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {float(r[7])/1e3:.0f}k")
    print(f"{s} 4h (last 8):")
    for r in k4[-8:]:
        print(f"   {iso(int(r[0]))} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {float(r[7])/1e3:.0f}k")
    print(f"{s} 5m (last 14):")
    for r in k5[-14:]:
        print(f"   {iso(int(r[0]),'%H:%M')} O{float(r[1]):.6g} H{float(r[2]):.6g} L{float(r[3]):.6g} "
              f"C{float(r[4]):.6g} qvol {float(r[7])/1e3:.1f}k")
