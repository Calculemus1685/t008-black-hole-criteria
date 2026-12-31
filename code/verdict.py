"""Decision against the conditions S1, S2, O1, O2 of METHOD section 10, with the cases that decide them.
Reads results/*.json, data/*; writes results/verdict.json.  Usage: python -I code/verdict.py   (about 3 s; run after all other scripts)"""
import importlib.util, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
J = lambda n: json.loads((R / n).read_text())
spec = importlib.util.spec_from_file_location("masses", ROOT / "code/masses.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cnt, bur, qui = J("counts.json"), J("bursts.json"), J("quiescence.json")
obj = {o["object"]: o for o in m.objs}
def pl(name, change, L="L_M"):
    """Class of an object after replacing a printed value by another, given as (quantity, printed)."""
    q, new = change
    old = [x for x in m.vals if x["object"] == name and x["quantity"] == q]
    base = dict(old[0]) if old else {"object": name, "quantity": q, "unit": "deg", "source": "", "pdf_page": "", "note": ""}
    m.vals.append({**base, "quantity": "_x", "printed": new})
    r = m.analyse(obj[name], sub={q: "_x"}); m.vals.pop()
    return {"class": r["class"][L], "prob": r["prob"][L]}
edge = {"GX 339-4 at its largest inclination (78 deg)": pl("GX 339-4", ("i", "78±0")),
        "GRO J0422+32 at 45 +- 2 deg": None}
m.evid["GRO J0422+32"]["inclination_from"] = "light curve"      # origin of the 45 degrees (2003)
edge["GRO J0422+32 at 45 +- 2 deg"] = pl("GRO J0422+32", ("i", "45±2"))
V = {"edge_cases": edge}
def s2(k, n): return {"class_1_or_2": k, "of": n, "share": k / n, "met": 3 * k >= 2 * n}
a, b = cnt["S2_milky_way"], cnt["S2_milky_way_without_new_gaia"]
V["S2"] = {"all": s2(a["class_1_or_2"], a["of"]), "without_new_gaia": s2(b["class_1_or_2"], b["of"]),
           "without_new_gaia_if_GX_339-4_fails": s2(b["class_1_or_2"] - 1, b["of"]), "without_new_gaia_if_GRO_J0422+32_passes": s2(b["class_1_or_2"] + 1, b["of"])}
V["S2"]["by_the_letter"] = "met" if V["S2"]["all"]["met"] and V["S2"]["without_new_gaia"]["met"] else "undecided" if V["S2"]["all"]["met"] != V["S2"]["without_new_gaia"]["met"] else "not met"
crit = {"B1 no bursts": [False, False, min(bur["candidates"]["meet_A"], bur["candidates"]["meet_B"])],
        "B2 faint in quiescence": [False, False, qui["n_meets"]], "B3 spectrum": [False, False, 5],
        "B4 image and infrared": [True, False, 0], "B5 ringdown": [True, False, 0]}
V["criteria"] = {k: {"a_step_uses_general_relativity": g, "matter_model_tested_independently": t, "objects_of_main_sample_milky_way": n} for k, (g, t, n) in crit.items()}
V["S1"] = {"met_by": [k for k, (g, t, n) in crit.items() if not g and n >= 10], "B2_only_objects_heavier_than_L_M": qui["n_meets_heavier_than_L_M"],
           "B2_period_window_x1.5": qui["n_meets_x1.5"], "B2_period_window_x3": qui["n_meets_x3"], "B1_range_over_variants": [min(v for k, v in bur["candidates"].items() if k.startswith("meet_")), max(v for k, v in bur["candidates"].items() if k.startswith("meet_"))]}
V["S1"]["by_the_letter"] = "met" if V["S1"]["met_by"] else "not met"
V["O1"] = {"by_the_letter": "met" if all(g or not t for g, t, n in crit.values()) else "not met"}
V["O2"] = {"all_entries": cnt["O2_milky_way"], "all_entries_without_new_gaia": cnt["O2_milky_way_without_new_gaia"], "by_the_letter": "met" if cnt["O2_milky_way"]["share_all"] > .5 else "not met"}
import csv
b1 = [r["object"] for r in csv.DictReader(open(R / "burst_objects.csv", newline="")) if r.get("kind", "candidate") == "candidate" and min(float(r["expected_A"]), float(r["expected_B"])) >= 3]
b2 = [r["object"] for r in qui["candidates"] if r["meets_x2.0"]]
b3 = ["Cyg X-1", "GX 339-4", "XTE J1550-564", "XTE J1859+226", "GRO J1655-40"]
cl = {r["object"]: r["class_L_M"] for r in csv.DictReader(open(R / "classes.csv", newline=""))}
allb = sorted(set(b1) | set(b2) | set(b3))
V["objects_with_horizon_evidence"] = {"B1": b1, "B2": b2, "B3": b3, "any": len(allb), "any_and_class_1_or_2": sum(cl[o][0] in "12" for o in allb), "two_or_more": [o for o in allb if (o in b1) + (o in b2) + (o in b3) >= 2],
                                      "of_main_sample_milky_way": 62, "class_1_or_2_with_none": sum(r["class"]["L_M"][0] in "12" and r["object"] not in allb for r in [m.analyse(o) for o in m.objs if o["galaxy"] == "Milky Way"])}
V["statement_A"] = "holds for 49 of 62 objects with the limit L_M; none is left if general relativity is not used for the limit on neutron-star masses and matter is as stiff as allowed (L_N2)"
V["statement_B"] = "supported without the theory, but model-dependent (METHOD section 10); mixed"
(R / "verdict.json").write_text(json.dumps(V, indent=1)); print(json.dumps(V, indent=1))
