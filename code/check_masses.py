"""Second check: masses recomputed with the printed inclination against the printed masses.
Reads the inputs of masses.py; writes results/mass_check.csv.  Usage: python -I code/check_masses.py   (about 10 s)"""
import csv, importlib.util
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sp = importlib.util.spec_from_file_location("masses", ROOT / "code/masses.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
rows = []
for o in m.objs:
    r = m.analyse(o); d = dict(r["ways"]); n = o["object"]
    pr = next((x for x in m.vals if x["object"] == n and x["quantity"] == "M"), None)
    use = next(((c, w) for c, w in reversed(r["ways"]) if c in ("2i", "3d", "3j", "3K") or (c == "2q" and "1a" in d)), None)
    if not pr or not use: continue
    kind, x, up, dn = m.parse(pr["printed"]); p = m.q16(use[1])
    lo, hi = (dn, up) if kind == "range" else (x - (dn or 0), x + (up or 0))
    ok = p[3] >= lo and p[1] <= hi if kind not in ("min", "max") else (p[3] >= x if kind == "min" else p[1] <= x)
    rows.append({"object": n, "way": use[0], "recomputed": round(p[2], 2), "p16": round(p[1], 2), "p84": round(p[3], 2), "printed": pr["printed"], "source": pr["source"], "ranges_overlap": "yes" if ok else "NO"})
with open(ROOT / "results/mass_check.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows), "compared,", sum(r["ranges_overlap"] == "yes" for r in rows), "overlap")
for r in rows:
    if r["ranges_overlap"] == "NO": print(r)
