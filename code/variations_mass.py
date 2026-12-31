"""Variations of the count of heavy objects: limits, level, inclinations, velocities, errors, rule for assignment, choice of objects.

Every variation changes one thing in the calculation of masses.py and counts again, for the 62 Milky Way objects
and for the 39 without the new Gaia objects. Also: the count as a function of the limit, the limit at which each
object drops out, isotropic inclinations, several unfavourable choices at once.
Writes results/variations_mass.json and results/limit_scan.csv; reads results/variations_limits.json.  Usage: python -I code/variations_mass.py   (about 25 s, 9 processes)
"""
import contextlib, csv, importlib.util, json, multiprocessing
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"
spec = importlib.util.spec_from_file_location("masses", ROOT / "code/masses.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
MW = [o for o in m.objs if o["galaxy"] == "Milky Way"]
OLD = [o["object"] for o in MW if o["object"] not in m.NEWGAIA]
REST = m.rest_mw
L0 = m.LIMITS["L_M"]
BASE = {o["object"]: m.analyse(o) for o in MW}


def g(x): return repr(round(float(x), 9)) if abs(x) >= 1e-3 or x == 0 else f"{x:.9f}"


def printed(kind, x, up, dn):
    """The inverse of masses.parse."""
    if kind == "range": return f"{g(dn)}..{g(up)}"
    pre = {"max": "<=", "min": ">=", "n": ""}[kind]
    if up is None: return pre + g(x)
    return pre + (f"{g(x)}±{g(up)}" if up == dn else f"{g(x)}+{g(up)}-{g(dn)}")


@contextlib.contextmanager
def changed(fn):
    """fn(row, kind, x, up, dn) -> new tuple or None (unchanged)."""
    keep = [(v, v["printed"]) for v in m.vals]
    for v, s in keep:
        new = fn(v, *m.parse(s))
        if new: v["printed"] = printed(*new)
    try: yield
    finally:
        for v, s in keep: v["printed"] = s


@contextlib.contextmanager
def origin(names, value):
    keep = {n: m.evid[n]["inclination_from"] for n in names}
    for n in names: m.evid[n]["inclination_from"] = value
    try: yield
    finally:
        for n, v in keep.items(): m.evid[n]["inclination_from"] = v


def share(c, L=L0): return float((c > L).mean())


def classify(r, L=None, level=.95, drop=(), as2=(), order=None):
    """Class with some kinds of evidence dropped or counted as class 2."""
    L = L0 if L is None else L
    for c, d in r["ways"]:
        if c not in drop and share(d, L) >= level:
            return "2" if c in as2 else c[0]
    return "4" if r["f"] is not None or r["fa"] is not None else "5"


def tally(cl, names=None):
    """cl: object -> class. Counts, and S2 and O2 of METHOD section 10."""
    out = {}
    for key, sel in (("all", [o["object"] for o in MW]), ("old", OLD)):
        c = Counter(cl[n] for n in sel if n in cl and (names is None or n in names)); n = sum(c.values()); k = c["1"] + c["2"]
        out[key] = {"n": n, "class_1": c["1"], "class_2": c["2"], "class_3": c["3"], "class_4": c["4"], "class_5": c["5"], "heavy": k, "share": k / n}
    a, b = (3 * out[k]["heavy"] >= 2 * out[k]["n"] for k in ("all", "old"))
    out["S2"] = "met" if a and b else "undecided" if a != b else "not met"
    w = out["all"]["n"] - out["all"]["heavy"] + REST
    out["O2_share"], out["O2"] = w / (out["all"]["n"] + REST), "met" if 2 * w > out["all"]["n"] + REST else "not met"
    return out


V, moved = {}, {}
base_cl = {n: classify(r) for n, r in BASE.items()}


def put(name, group, cl, names=None):
    V[name] = dict(group=group, **tally(cl, names))
    moved[name] = {n: f"{base_cl[n]}->{c}" for n, c in cl.items() if (c in "12") != (base_cl[n] in "12") and (names is None or n in names)}


def one(job):
    i, sub = job
    return classify(m.analyse(MW[i], sub=sub))


def rerun(sub=None):
    """All objects again, with the values as they stand now (the child processes inherit them). sub: object -> replacement."""
    with multiprocessing.get_context("fork").Pool(9) as pool:
        c = pool.map(one, [(i, (sub or {}).get(o["object"])) for i, o in enumerate(MW)], chunksize=4)
    return {o["object"]: x for o, x in zip(MW, c)}


put("main result", "main", base_cl)
for L, x in m.LIMITS.items():
    if L != "L_M": put(f"limit {L} = {x:.2f}", "limit", {n: classify(r, x) for n, r in BASE.items()})
NL = json.loads((R / "variations_limits.json").read_text())
for r in NL["stars"]:
    if r["density_used"] == "rest" or r["rho0_g_cm3"] in (2.7e14, 5.4e14):
        x = r["M_at_2GM_over_Rc2_1.0"]
        put(f"limit Newton, light can still leave the surface, {'free neutrons' if r['rho0_g_cm3'] is None else 'stiffest matter from %.1e g/cm3' % r['rho0_g_cm3']} = {x:.2f}", "limit", {n: classify(b, x) for n, b in BASE.items()})
x = next(r["M_max"] for r in NL["stars"] if r["rho0_g_cm3"] is None and r["density_used"] == "energy")
put(f"limit Newton, free neutrons, all energy attracts = {x:.2f}", "limit", {n: classify(b, x) for n, b in BASE.items()})
put(f"limit two of the heaviest neutron stars = {2 * L0:.2f}", "limit", {n: classify(r, 2 * L0) for n, r in BASE.items()})
DET = {n for n in BASE if m.evid[n]["dark_and_compact"] != "X-ray source"}
put(f"limit two of the heaviest neutron stars = {2 * L0:.2f}, only for objects without X-rays", "limit", {n: classify(r, 2 * L0 if n in DET else L0) for n, r in BASE.items()})
for p in (.90, .99, .50): put(f"share of draws {p}", "level", {n: classify(r, level=p) for n, r in BASE.items()})

# inclinations
def inc(v, k, x, up, dn): return v["quantity"] == "i"
SKY = {"astrometry"}
def shift(deg):
    def fn(v, k, x, up, dn):
        if v["quantity"] != "i" or m.evid[v["object"]]["inclination_from"] in SKY: return None
        t = lambda a: min(a + deg, 90.0)
        return ("range", None, t(up), t(dn)) if k == "range" else (k, t(x), up, dn)
    return fn
for d in (-10, -5, 5, 10):
    with changed(shift(d)): put(f"all inclinations {d:+d} degrees", "inclination", rerun())
with changed(lambda v, k, x, up, dn: (k, x, 2 * up, 2 * dn) if v["quantity"] == "i" and k != "range" and up else None):
    put("errors of inclinations doubled", "inclination", rerun())
def ends(v, k, x, up, dn):
    return ("n", up, 0.0, 0.0) if v["quantity"] == "i" and k == "range" else None
with changed(ends): put("ranges of inclination at the end that gives the smallest mass", "inclination", rerun())
put("no measured inclination used", "inclination", {n: classify(r, drop=("2i", "3j", "3d")) for n, r in BASE.items()})
XI = [n for n in BASE if m.evid[n]["inclination_from"] in ("absence of eclipses", "grazing eclipse of the disc", "dips and no eclipse", "X-ray dips", "jet")]
put("inclinations from X-ray eclipses, dips or jets not used", "inclination", {n: classify(r, drop=("2i", "3j") if n in XI else ()) for n, r in BASE.items()})
rng = np.random.default_rng(8)
iso, isop = {}, {}
for n, r in BASE.items():
    v = {x["quantity"]: x for x in m.vals if x["object"] == n}
    line = m.evid[n]["velocity_from"] in m.LINE
    cl = classify(r, drop=("2i", "3j", "3d"))
    if cl not in "12" and r["f"] is not None and not line:
        s3 = (1 - rng.uniform(0, 1, m.N)**2)**1.5
        q = m.parse(v["q"]["printed"]) if "q" in v else None
        M2 = m.parse(v["M2"]["printed"]) if "M2" in v else None
        if q and q[0] == "n": M = r["f"] * (1 + q[1])**2 / s3
        elif M2 and M2[0] == "n": M = m.solve_mass(r["f"], M2[1], s3)
        else: M = r["f"] / s3
        isop[n] = share(M); cl = "2" if isop[n] >= .95 else cl
    iso[n] = cl
put("isotropic inclinations instead of measured ones", "inclination", iso)
put("4U 1543-475 at 24 to 36 degrees", "inclination", {**base_cl, "4U 1543-475": classify(m.analyse(next(o for o in MW if o["object"] == "4U 1543-475"), sub={"i": "i_alt"}))})
with origin(["GRO J0422+32"], "light curve"):
    put("GRO J0422+32 at 45 degrees", "inclination", {**base_cl, "GRO J0422+32": classify(m.analyse(next(o for o in MW if o["object"] == "GRO J0422+32"), sub={"i": "i_alt"}))})
GX = next(o for o in MW if o["object"] == "GX 339-4")
gx = {}
for deg in range(37, 79):
    with changed(lambda v, k, x, up, dn: ("n", float(deg), 0.0, 0.0) if v["object"] == "GX 339-4" and v["quantity"] == "i" else None):
        r = m.analyse(GX); gx[deg] = [share(r["ways"][-1][1]), float(np.median(r["ways"][-1][1]))]
put("GX 339-4 at 78 degrees", "inclination", {**base_cl, "GX 339-4": "2" if gx[78][0] >= .95 else "4"})

# velocities
alt = {n: [q for q in ("K_alt", "K_alt2") if any(v["object"] == n and v["quantity"] == q for v in m.vals)] for n in BASE}
K = lambda n, q: m.parse(next(v for v in m.vals if v["object"] == n and v["quantity"] == q)["printed"])[1]
low = {n: min(qs, key=lambda q: K(n, q)) for n, qs in alt.items() if qs and n != "Swift J1753.5-0127" and any(v["object"] == n and v["quantity"] == "K" and m.parse(v["printed"])[1] for v in m.vals)}
low = {n: q for n, q in low.items() if K(n, q) < K(n, "K")}
LOW = {n: {"K": q} for n, q in low.items()}
put("smaller published velocity where two exist", "velocity", rerun(LOW))
for n in low: V["smaller published velocity where two exist"].setdefault("objects", []).append(n)
for f in (.90, .95, 1.05):
    with changed(lambda v, k, x, up, dn: (("range", None, up * f, dn * f) if k == "range" else (k, x * f, up and up * f, dn and dn * f)) if v["quantity"] == "K" else None):
        put(f"all velocities x {f}", "velocity", rerun())
with changed(lambda v, k, x, up, dn: (k, x, up * 2, dn * 2) if v["quantity"] == "K" and k != "range" and up else None): put("errors of velocities doubled", "velocity", rerun())
with changed(lambda v, k, x, up, dn: (k, x, up * 2, dn * 2) if v["quantity"] in ("P", "K", "e", "i", "q", "Q", "M2", "a0", "plx", "fa") and k != "range" and up else None): put("all errors doubled", "velocity", rerun())
with changed(lambda v, k, x, up, dn: (k, x * .8, up and up * .8, dn and dn * .8) if v["quantity"] == "M2" and k != "range" else None): put("masses of the visible stars 20 percent smaller", "velocity", rerun())

# rule for assignment
put("velocities from line widths accepted (3K as class 2)", "rule", {n: classify(r, as2=("3K",)) for n, r in BASE.items()})
put("all of class 3 accepted", "rule", {n: classify(r, as2=("3K", "3x", "3L", "3d", "3j")) for n, r in BASE.items()})
put("mass from the star's velocity only, without the mass of the star (2q dropped)", "rule", {n: classify(r, drop=("2q",)) for n, r in BASE.items()})
put("mass function alone (class 2 not accepted)", "rule", {n: ("1" if c == "1" else "4") for n, c in base_cl.items()})

# choice of objects
O = {o["object"]: o for o in MW}
put("objects with a velocity from line widths removed", "choice", base_cl, {n for n in BASE if m.evid[n]["velocity_from"] not in m.LINE})
put("objects without any orbit removed", "choice", base_cl, {n for n in BASE if BASE[n]["f"] is not None or BASE[n]["fa"] is not None or m.evid[n]["velocity_from"] in m.LINE})
put("only objects BlackCAT calls dynamically confirmed", "choice", base_cl, {n for n in BASE if O[n]["blackcat"] == "dynamical"})
put("only objects of CatNoir", "choice", base_cl, {n for n in BASE if O[n]["catnoir"]})
put("only objects of Nambena et al.", "choice", base_cl, {n for n in BASE if O[n]["nambena"]})
put("only X-ray sources", "choice", base_cl, {n for n in BASE if m.evid[n]["dark_and_compact"] == "X-ray source"})

# several unfavourable choices at once
with changed(lambda v, k, x, up, dn: ends(v, k, x, up, dn) or ((k, min(x + 5, 90.), up, dn) if v["quantity"] == "i" and m.evid[v["object"]]["inclination_from"] not in SKY else (k, x * .95, up and up * .95, dn and dn * .95) if v["quantity"] == "K" and k != "range" else None)):
    w1 = rerun(LOW); L0 = 3.0; w2 = rerun(LOW); L0 = m.LIMITS["L_M"]
put("unfavourable together: smaller velocities, 5 percent off all, +5 degrees, range ends", "together", w1)
put("the same with limit 3.0", "together", w2)

# scan of the limit
SO = {n: [(c, np.sort(d)) for c, d in r["ways"]] for n, r in BASE.items()}
def quick(n, L):
    for c, d in SO[n]:
        if 1 - np.searchsorted(d, L, side="right") / len(d) >= .95: return c[0]
    return "4" if BASE[n]["f"] is not None or BASE[n]["fa"] is not None else "5"
rows = []
for L in np.round(np.concatenate([np.arange(1.4, 6.01, .05), np.arange(6.5, 60.1, .5)]), 2):
    t = tally({n: quick(n, L) for n in BASE})
    rows.append({"limit_msun": L, **{f"{s}_{k}": t[s][k] for s in ("all", "old") for k in ("class_1", "class_2", "class_3", "class_4", "class_5", "heavy")}, "O2_share": round(t["O2_share"], 4)})
with open(R / "limit_scan.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
last = {n: max([float(np.percentile(d, 5)) for c, d in r["ways"] if c[0] in "12"] or [0]) for n, r in BASE.items()}   # largest limit the object passes in class 1 or 2
lo = sorted((last[n] for n in OLD), reverse=True); al = sorted(last.values(), reverse=True)
S = {"largest_limit_with_two_thirds_of_39": lo[25], "largest_limit_with_two_thirds_of_62": al[41], "largest_limit_with_half_of_39": lo[19], "largest_limit_with_half_of_62": al[30],
     "largest_limit_passed_by_any": al[0], "limit_passed": dict(sorted(((n, round(x, 3)) for n, x in last.items()), key=lambda t: -t[1]))}
G = Counter(v["group"] for v in V.values())
sel = {k: v for k, v in V.items() if v["group"] not in ("main", "limit")}
SUM = {"n_variations": len(V) - 1, "n_without_limits": len(sel),
       "S2": Counter(v["S2"] for v in sel.values()), "O2": Counter(v["O2"] for v in sel.values()),
       "heavy_all_range": [min(v["all"]["heavy"] for v in sel.values() if v["all"]["n"] == 62), max(v["all"]["heavy"] for v in sel.values() if v["all"]["n"] == 62)],
       "heavy_old_range": [min(v["old"]["heavy"] for v in sel.values() if v["old"]["n"] == 39), max(v["old"]["heavy"] for v in sel.values() if v["old"]["n"] == 39)],
       "groups": G}
C = [o for o in m.rd(m.D / "objects.csv") if o["galaxy"] == "Milky Way"]
heavy = {n for n, c in base_cl.items() if c in "12"}
def o2(keep):
    s = [o for o in C if keep(o)]; w = sum(o["object"] not in heavy for o in s); return {"entries": len(s), "without_secure_mass": w, "share": w / len(s)}
O2 = {"all": o2(lambda o: True), "without WATCHDOG class C": o2(lambda o: not (o["watchdog"] == "C" and o["main"] == "False")), "BlackCAT only": o2(lambda o: o["blackcat"]), "WATCHDOG only": o2(lambda o: o["watchdog"]),
      "without new Gaia": o2(lambda o: o["object"] not in m.NEWGAIA), "with 3K accepted": {"entries": 127, "without_secure_mass": round(V["velocities from line widths accepted (3K as class 2)"]["O2_share"] * 127), "share": V["velocities from line widths accepted (3K as class 2)"]["O2_share"]}}
top = {n for n, r in BASE.items() if classify(r, as2=("3K", "3x", "3L", "3d", "3j")) in "12"}
s_ = [o for o in C if not (o["watchdog"] == "C" and o["main"] == "False")]
O2["without WATCHDOG class C and all of class 3 accepted"] = {"entries": len(s_), "without_secure_mass": sum(o["object"] not in top for o in s_), "share": sum(o["object"] not in top for o in s_) / len(s_)}
(R / "variations_mass.json").write_text(json.dumps({"summary": SUM, "variations": V, "objects_that_change_side": moved, "limit": S, "GX_339-4_share_and_median_mass_by_inclination": gx, "isotropic_share_above_limit": isop, "O2_other_lists": O2}, indent=1))
for k, v in V.items():
    print(f"{k[:84]:84s} all {v['all']['heavy']:2d}/{v['all']['n']} old {v['old']['heavy']:2d}/{v['old']['n']}={v['old']['share']:.2f} c1 {v['all']['class_1']}/{v['old']['class_1']} S2 {v['S2']:9s} O2 {v['O2_share']:.2f}", moved[k] if len(moved[k]) < 9 else len(moved[k]))
print(json.dumps({"summary": SUM, "O2": O2, "limit": {k: v for k, v in S.items() if k != "limit_passed"}, "iso": isop, "gx": {k: gx[k] for k in (37, 50, 60, 65, 70, 74, 78)}}, indent=0)); print(S["limit_passed"])
