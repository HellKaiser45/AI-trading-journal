#!/usr/bin/env python3
"""Render the contender charts to SVG + PNG for the agent's own vision. Transformation only."""
import subprocess, os
OUT = "docs/runs/2026-12-28T0913Z/stage1_data"
os.makedirs(f"{OUT}/views", exist_ok=True)
for s in ["ZECUSDT","SOLUSDT","MAGMAUSDT","ENAUSDT","HYPEUSDT"]:
    subprocess.run(["python3", f"{OUT}/render_chart.py", s, f"{OUT}/views/{s}"], check=True)
    subprocess.run(["rsvg-convert","-w","1200","-h","640",
                    f"{OUT}/views/{s}/chart.svg","-o",f"{OUT}/views/{s}.png"], check=True)
print("rendered + converted 5 contender charts")
