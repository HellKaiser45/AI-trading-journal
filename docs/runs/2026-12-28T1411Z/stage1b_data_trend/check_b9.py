#!/usr/bin/env python3
"""Stage 1b — lightweight structural sanity check of the IDEA folder's decision_tree.dot
(graphviz `dot` is not installed on this machine): balanced braces and quotes, every edge endpoint
declared as a node, and the folder's file set matches the IDEA contract (4 template files + the two
numbered variants, NO trade.toml, NO chart_prediction.svg)."""
import re, os, json

p = "trades/IDEA_2026-12-28T1411Z_TAOUSDT/decision_tree.dot"
s = open(p).read()
print("braces balanced:", s.count("{") == s.count("}"), f"({s.count('{')} open / {s.count('}')} close)")
print("quotes even:", s.count('"') % 2 == 0, f"({s.count(chr(34))} quotes)")
nodes = set(re.findall(r'^\s*(\w+)\s*\[', s, re.M))
edges = re.findall(r'^\s*([\w]+(?:\s*->\s*[\w]+)+)\s*;', s, re.M)
ends = set()
for e in edges:
    parts = [x.strip() for x in e.split("->")]
    ends.update(parts)
undeclared = ends - nodes
print("declared nodes:", len(nodes), "| edge endpoints:", len(ends), "| undeclared:", undeclared or "none")
print("starts with digraph:", s.lstrip().startswith("digraph"))

folder = "trades/IDEA_2026-12-28T1411Z_TAOUSDT"
have = sorted(os.listdir(folder))
want = ["chart.svg", "chart2.svg", "decision_tree.dot", "graphpoints.csv", "graphpoints2.csv",
        "research_log.txt"]
print("folder files:", have)
print("matches IDEA contract (+2 numbered variants):", have == sorted(want),
      "| no trade.toml:", "trade.toml" not in have, "| no chart_prediction.svg:",
      "chart_prediction.svg" not in have)

for f in ("graphpoints.csv", "graphpoints2.csv"):
    rows = [l for l in open(f"{folder}/{f}") if not l.startswith("#")]
    print(f, "rows:", len(rows) - 1, "first:", rows[1].strip(), "last:", rows[-1].strip())

log = open("docs/runs/2026-12-28T1411Z/stage1b_data_trend/fetch_log_b.txt").read().splitlines()
print("fetch_log_b.txt lines:", len(log), "| first:", log[0][:60], "| last:", log[-1][:60])
fails = [l for l in log if "FAIL" in l]
print("FAILs in ledger:", len(fails))
for l in fails[:8]:
    print("   ", l[:150])
posts = [l for l in log if not l.strip().startswith(("2026-", ""))]
print("non-GET lines:", [l for l in log if " GET " not in l][:5] or "none")
