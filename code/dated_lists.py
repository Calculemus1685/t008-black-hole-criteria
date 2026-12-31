"""What became of the candidate lists of 1998 and 2016.
Reads data/dated_lists.json, data/objects.csv, results/classes.csv; writes results/dated_lists.json, results/dated_lists.csv.
Usage: python -I code/dated_lists.py   (under 1 s)"""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
rd = lambda p: list(csv.DictReader(open(ROOT / p, newline="")))
d = json.loads((ROOT / "data/dated_lists.json").read_text())
obj = rd("data/objects.csv"); cls = {r["object"]: r["class_L_M"] for r in rd("results/classes.csv")}
lists = {k: v["objects"] for k, v in d["lists"].items()}
for w in "ABC":
    lists[f"2016 WATCHDOG {w}"] = [o["object"] for o in obj if o["watchdog"] == w]
bc = [o for o in obj if o["blackcat"] and o["object"] not in d["after_2015_in_blackcat"]]
dyn = [o["object"] for o in bc if o["blackcat"] == "dynamical" and o["object"] not in d["confirmed_after_2016_in_blackcat"]]
lists["2016 BlackCAT dynamical"] = dyn
lists["2016 BlackCAT candidates"] = [o["object"] for o in bc if o["object"] not in dyn]
assert len(dyn) == 17 and len(bc) == 59, (len(dyn), len(bc))
rec = {r["object"]: r["outcome"] for r in d["reclassified"]}; dis = {r["object"] for r in d["disputed"]}
known = {o["object"] for o in obj}
def state(o):
    if o in rec: return rec[o]
    if o in dis: return "disputed"
    assert o in known, o
    c = cls.get(o, "-")
    return {"1": "mass, class 1 or 2", "2": "mass, class 1 or 2", "3": "mass, class 3 only", "4": "orbit, limit not passed", "5": "open", "-": "open"}[c[0]]
S, rows = {}, []
for k, L in lists.items():
    n = {}
    for o in L:
        s = state(o); n[s] = n.get(s, 0) + 1; rows.append({"list": k, "object": o, "state_2026": s, "class_L_M": cls.get(o, "")})
    settled = n.get("mass, class 1 or 2", 0) + n.get("surface", 0) + n.get("no black hole", 0)
    wrong = n.get("surface", 0) + n.get("no black hole", 0)
    S[k] = {"n": len(L), "states": n, "decided": settled, "wrong": wrong, "wrong_of_decided": f"{wrong}/{settled}", "not_decided": len(L) - settled}
    print(k, S[k])
S["gaia_dr4"] = d["gaia_dr4"]
S["class_1_or_2_later_with_surface"] = [r["object"] for r in rows if r["state_2026"] == "surface" and cls.get(r["object"], "9")[0] in "12"]
(ROOT / "results/dated_lists.json").write_text(json.dumps(S, indent=1))
with open(ROOT / "results/dated_lists.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
