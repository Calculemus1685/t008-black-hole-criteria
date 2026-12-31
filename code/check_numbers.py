"""Every number meant for the paper, evaluated from results/ and compared with the value as printed.

Reads code/paper_claims.txt (id | printed value | expression); tolerance half a unit of the last printed digit.
A printed value like 9.2e4 is compared in its own last digit. Writes results/paper_numbers.json. Exit code 1 if one differs.
Usage: python -I code/check_numbers.py   (under 1 s; last script to run)
"""
import csv, json, sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
J = lambda n: json.loads((ROOT / "results" / (n + ".json")).read_text())
T = lambda n: list(csv.DictReader(open(ROOT / "results" / (n + ".csv"), newline="")))
CNT, VER, BUR, QUI, SIZ, EXA, LIM, DAT = (J(n) for n in ("counts", "verdict", "bursts", "quiescence", "sizes", "examples", "mass_limits", "dated_lists"))
HNS, FIG = J("heaviest_neutron_star"), J("figure_values")
VM, VB, VQ, VL, VV = (J("variations_" + n) for n in ("mass", "bursts", "quiescence", "limits", "verdict"))
QP, GX, GE, NL, BS = (J(n) for n in ("quiescence_pairs", "gx339", "gaia_errors", "newton_limits", "burst_sets"))
nl = lambda rho, d: next(s for s in NL if s["rho0_g_cm3"] == rho and s["attracts"] == d)
gx = lambda k: next(x for a, x in GX["weightings"].items() if a.startswith(k))["share_above_2.53"]
joint = [x["share_above_2.53"] for a, x in GX["weightings"].items() if a.startswith("together")]
CL, MF, MC, BO, SZ, VC = (T(n) for n in ("classes", "mass_functions", "mass_check", "burst_objects", "sizes", "value_check"))
SETS = {"all": "milky_way", "old": "milky_way_without_new_gaia", "gaia": "new_gaia", "ext": "other_galaxies"}
n = lambda s, L, c: CNT["counts"][SETS[s]][L]["by_class"][str(c)]                      # class c for limit L
h = lambda s, L: CNT["counts"][SETS[s]][L]["class_1_or_2"]                              # class 1 or 2
det = lambda s, c: CNT["counts"][SETS[s]]["L_M"]["detail"].get(c, 0)
o = lambda name, col: float(next(r for r in CL if r["object"] == name)[col])
pr = lambda name, c, L="L_M": float(dict(p.split(":") for p in next(r for r in CL if r["object"] == name)["prob_" + L].split())[c])
f = lambda name, k="f", col="recomputed": float(next(r for r in MF if r["object"] == name and r["quantity"] == k)[col])
mc = lambda name: float(next(r for r in MC if r["object"] == name)["recomputed"])
st = lambda **k: next(s for s in LIM["stars"] if all(s[a] == b for a, b in k.items()))
GR = lambda r: st(matter="matched", gravity="general relativity", rho0_g_cm3=r)["M_max"]
NE = lambda r: st(matter="matched", gravity="Newton", rho0_g_cm3=r)["M_max"]
VN = lambda r: next(s for s in VL["stars"] if s["rho0_g_cm3"] == r and s["density_used"] != "energy" or s["rho0_g_cm3"] == r and r is not None)
b = lambda name, col: float(next(r for r in BO if r["object"] == name)[col])
v = lambda key, s="all", k="heavy": next(x for a, x in VM["variations"].items() if a.startswith(key))[s][k]   # count under a variation
sb = lambda key: next(x for a, x in VB["variations"].items() if a == key)
th = lambda r, what="lowest", fac="1.0": sb(f"calculated for a surface at {r} R_S, luminosity x {fac}, {what}")
sm = lambda key: next(x for a, x in VB["summary"].items() if a.startswith(key))
q = lambda name, k="margin_dex": next(r for r in QUI["candidates"] if r["object"] == name)[k]
jq = lambda key: next(x for a, x in VQ["judgement"].items() if a.startswith(key))
dl = lambda key: next(x for a, x in DAT.items() if a.startswith(key))
osc = lambda name: SIZ["oscillation"][name]
out, bad = {}, 0
for i, line in enumerate((ROOT / "code/paper_claims.txt").read_text().splitlines(), 1):
    if not line.strip() or line[0] == "#": continue
    k, s, e = (t.strip() for t in line.split(" | ", 2))
    if k in out: sys.exit(f"line {i}: {k} twice")
    try: val = float(eval(e))
    except Exception as x: val = None; print(f"line {i} {k}: {type(x).__name__} {x}")
    tol = 0.5 * 10.0 ** Decimal(s).as_tuple().exponent * 1.0001
    ok = val is not None and abs(val - float(s)) <= tol
    bad += not ok; out[k] = {"printed": s, "value": val, "source": e, "ok": ok}
    if not ok: print(f"DIFFERS {k:40s} printed {s}, results give {val}")
(ROOT / "results/paper_numbers.json").write_text(json.dumps(out, indent=1))
print(len(out), "numbers checked,", bad, "differ")
sys.exit(bad > 0)
