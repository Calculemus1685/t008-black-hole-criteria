"""Smallest measured size of each object of classes 1 to 3, in solar radii and in GM/c^2.
Orbit: closest approach a(1-e) of the visible star; for X-ray sources also the Roche lobe of the dark object (Eggleton's formula),
inside which the X-rays arise. Newton and Kepler only. Four objects: radius of a Kepler orbit with the fastest X-ray oscillation
(rev_remillard2006 pdf p. 25), an upper bound on the size only if that oscillation is an orbit.
Reads data/orbit_values.csv, data/evidence.csv, results/classes.csv; writes results/sizes.csv, results/sizes.json.  Usage: python -I code/sizes.py  (1 s)"""
import csv, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
rd = lambda p: list(csv.DictReader(open(ROOT / p, newline="")))
src = (ROOT / "code/build_tables.py").read_text(); ns = {"re": __import__("re")}
exec(src[src.index("def parse(s):"):src.index("def has(")], ns); parse = ns["parse"]
GM, RG, RSUN, DAY = 1.32712440018e20, 1476.625, 6.957e8, 86400.0      # GM_sun, GM_sun/c^2 in m, solar radius, day
V = {}
for x in rd("data/orbit_values.csv"):
    V.setdefault(x["object"], {})[x["quantity"]] = x
def val(o, q):
    if q not in V[o]: return None
    k, x, up, dn = parse(V[o][q]["printed"])
    v = (up + dn) / 2 if k == "range" else x
    return v / 24 if V[o][q]["unit"] == "h" else v
ev = {e["object"]: e for e in rd("data/evidence.csv")}
HF = {"GRO J1655-40": 450, "XTE J1550-564": 276, "GRS 1915+105": 168, "H 1743-322": 241}
rows = []
for c in rd("results/classes.csv"):
    o = c["object"]
    if c["class_L_M"][0] not in "123" or o not in V: continue
    M = next((float(c[k]) for k in ("M_2i_median", "M_3j_median", "M_3d_median", "M_3K_median", "M_2q_median", "M_3x_median", "M_3L_median", "fa_median", "f_median") if c.get(k)), None)
    P, e = val(o, "P"), val(o, "e") or 0.0
    M2, q = val(o, "M2"), val(o, "q")
    if val(o, "Q"): q = 1 / val(o, "Q")
    M2 = M2 if M2 is not None else (q * M if q is not None else None)
    r = {"object": o, "class_L_M": c["class_L_M"], "M": round(M, 2), "dark_evidence": ev[o]["dark_and_compact"], "closest_approach_Rsun": "", "closest_approach_rg": "",
         "roche_lobe_Rsun": "", "roche_lobe_rg": "", "oscillation_Hz": "", "oscillation_radius_rg": "", "oscillation_radius_km": ""}
    if P and M2 is not None:
        a = (GM * (M + M2) * (P * DAY)**2 / (4 * np.pi**2))**(1 / 3); s = a * (1 - e)
        r["closest_approach_Rsun"], r["closest_approach_rg"] = f"{s / RSUN:.3g}", f"{s / (RG * M):.3g}"
        if "X-ray" in ev[o]["dark_and_compact"] and M2 > 0:
            x = (M / M2)**(1 / 3); L = s * 0.49 * x**2 / (0.6 * x**2 + np.log(1 + x))
            r["roche_lobe_Rsun"], r["roche_lobe_rg"] = f"{L / RSUN:.3g}", f"{L / (RG * M):.3g}"
    if o in HF:
        R = (GM * M / (2 * np.pi * HF[o])**2)**(1 / 3)
        r["oscillation_Hz"], r["oscillation_radius_rg"], r["oscillation_radius_km"] = HF[o], f"{R / (RG * M):.3g}", f"{R / 1e3:.3g}"
    rows.append(r)
with open(ROOT / "results/sizes.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
num = lambda k, sel: sorted(float(r[k]) for r in rows if r[k] != "" and sel(r))
S = {"n_classes_1_to_3": len(rows), "without_evidence_of_darkness": [r["object"] for r in rows if not r["dark_evidence"].strip()],
     "by_kind_of_evidence": {k: sum(r["dark_evidence"] == k for r in rows) for k in sorted({r["dark_evidence"] for r in rows})},
     "no_size": [r["object"] for r in rows if r["closest_approach_rg"] == "" and r["oscillation_radius_rg"] == ""]}
for k, sel in (("xray", lambda r: "X-ray" in r["dark_evidence"]), ("no_light", lambda r: "X-ray" not in r["dark_evidence"])):
    for c in ("closest_approach_Rsun", "closest_approach_rg", "roche_lobe_Rsun", "roche_lobe_rg"):
        v = num(c, sel)
        if v: S[f"{k}_{c}"] = {"n": len(v), "min": v[0], "median": float(np.median(v)), "max": v[-1]}
S["oscillation"] = {r["object"]: [r["M"], r["oscillation_Hz"], r["oscillation_radius_rg"], r["oscillation_radius_km"]] for r in rows if r["oscillation_Hz"] != ""}
(ROOT / "results/sizes.json").write_text(json.dumps(S, indent=1)); print(json.dumps(S, indent=1))
for r in rows:
    if r["object"] in ("A0620-00", "GRS 1915+105", "Gaia BH1", "Cyg X-1", "XTE J1118+480", "Gaia BH3"): print(r)
