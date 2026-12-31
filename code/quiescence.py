"""Criterion B2: candidates fainter in quiescence than every neutron star of similar period.
Reads data/quiescence.json, results/classes.csv; writes results/quiescence.json.
Usage: python -I code/quiescence.py   (under 1 s)"""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
d = json.loads((ROOT / "data/quiescence.json").read_text())
cls = {r["object"]: r["class_L_M"] for r in csv.DictReader(open(ROOT / "results/classes.csv", newline=""))}
b = (np.log10(155.30803) - np.log10(4.0784088)) / (2022 - 766)
pts = [dict(p, P_h=10**(np.log10(4.0784088) + b * (p["x"] - 766)), logL=30 + (p["y"] - 437.5) * 4 / (1838 - 437.5)) for p in d["nm08"]["points"]]
ns = [p for p in pts if p["kind"] == "ns"]
out = []
for p in pts:
    if p["kind"] != "bh" or p["object"] == "unidentified":
        continue
    row = {"object": p["object"], "P_h": round(p["P_h"], 2), "log10_L": round(p["logL"], 2), "upper_limit": p["limit"], "class_L_M": cls[p["object"]]}
    for w in (1.5, 2.0, 3.0):
        near = [n for n in ns if 1 / w <= n["P_h"] / p["P_h"] <= w and not n["limit"]]
        row[f"n_neutron_stars_x{w}"] = len(near)
        row[f"meets_x{w}"] = bool(near) and all(p["logL"] < n["logL"] for n in near)
    near = [n["logL"] for n in ns if .5 <= n["P_h"] / p["P_h"] <= 2 and not n["limit"]]
    row["margin_dex"] = round(min(near) - p["logL"], 2) if near else None
    out.append(row)
heavy = [r for r in out if r["class_L_M"][0] in "123"]
S = {"neutron_stars": [{"P_h": round(n["P_h"], 2), "log10_L": round(n["logL"], 2), "upper_limit": n["limit"]} for n in ns], "candidates": out,
     "n_meets": sum(r["meets_x2.0"] for r in out), "n_meets_heavier_than_L_M": sum(r["meets_x2.0"] for r in heavy),
     "n_meets_x1.5": sum(r["meets_x1.5"] for r in out), "n_meets_x3": sum(r["meets_x3.0"] for r in out),
     "n_meets_x1.5_heavier": sum(r["meets_x1.5"] for r in heavy), "n_meets_x3_heavier": sum(r["meets_x3.0"] for r in heavy),
     "n_compared": sum(r["n_neutron_stars_x2.0"] > 0 for r in out), "exceptions": [r["object"] for r in out if r["n_neutron_stars_x2.0"] and not r["meets_x2.0"]]}
(ROOT / "results/quiescence.json").write_text(json.dumps(S, indent=1))
for r in S["neutron_stars"] + out: print(r)
print({k: v for k, v in S.items() if k.startswith("n_") or k == "exceptions"})
