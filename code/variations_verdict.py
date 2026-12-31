"""How the four conditions of METHOD section 10 fare under the variations, and how many objects have any evidence for a horizon.
Reads results/variations_*.json, verdict.json, classes.csv; writes results/variations_verdict.json. Usage: python -I code/variations_verdict.py (under 1 s)"""
import csv, json
from collections import Counter
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "results"
J = lambda n: json.loads((R / (n + ".json")).read_text())
M, B, Q, V = J("variations_mass"), J("variations_bursts"), J("variations_quiescence"), J("verdict")
cls = {r["object"]: r["class_L_M"] for r in csv.DictReader(open(R / "classes.csv", newline="")) if r["galaxy"] == "Milky Way"}
b1, b2, b3 = (set(V["objects_with_horizon_evidence"][k]) for k in ("B1", "B2", "B3"))
low = {k: v for k, v in B["variations"].items() if not k.endswith("highest")}
full = {k: v for k, v in low.items() if "luminosity" not in k or "x 1.0" in k}
always = set.intersection(*(set(v["objects_at_least_3"]) for k, v in full.items() if "divided by ten" not in k))
heavy_body = set.intersection(*(set(v["objects_at_least_3"]) for k, v in full.items() if "calculated" in k))
q2 = {n for n, g in Q["judgement"]["both, every neutron star, brighter value, largest distance; periods within a factor 2.0; without upper limits of neutron stars"]["gap_dex"].items() if g is not None and g > 0}
def u(*s):
    a = set().union(*s); return {"objects": len(a), "class_1_or_2": sum(cls[n][0] in "12" for n in a), "names": sorted(a)}
E = {"main": u(b1, b2, b3), "bursts only where every rate gives 3 or more": u(always, b2, b3), "bursts by the calculation for a heavy body, all radii": u(heavy_body, b2, b3), "no bursts, faintness from both compilations": u(q2, b3),
     "everything, faintness from both compilations": u(b1, q2, b3), "faintness alone, 2008": u(b2), "bursts alone": u(b1)}
S2 = Counter((v["group"], v["S2"]) for v in M["variations"].values())
out = {"S2_by_group": {f"{g}: {k}": n for (g, k), n in sorted(S2.items())}, "S2_all_objects_two_thirds_in": sum(3 * v["all"]["heavy"] >= 2 * v["all"]["n"] for k, v in M["variations"].items() if v["group"] not in ("limit", "main") and not k.endswith("with limit 3.0") and v["all"]["n"] == 62),
       "S2_all_objects_of": sum(v["group"] not in ("limit", "main") and not k.endswith("with limit 3.0") and v["all"]["n"] == 62 for k, v in M["variations"].items()),
       "S2_old_two_thirds_in": sum(3 * v["old"]["heavy"] >= 2 * v["old"]["n"] for k, v in M["variations"].items() if v["group"] not in ("limit", "main") and not k.endswith("with limit 3.0") and v["old"]["n"] == 39),
       "B1_objects": {k: v["n_at_least_3"] for k, v in low.items()}, "B1_always": sorted(always), "B1_heavy_body": sorted(heavy_body),
       "B1_sum_range_without_divided_by_ten": [min(v["sum"] for k, v in low.items() if "ten" not in k), max(v["sum"] for k, v in low.items() if "ten" not in k)],
       "B2_objects": {k: v["fainter"] for k, v in Q["judgement"].items()}, "horizon_evidence": E,
       "heavy_without_any_horizon_evidence": sum(c[0] in "12" for c in cls.values()) - E["everything, faintness from both compilations"]["class_1_or_2"]}
(R / "variations_verdict.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
