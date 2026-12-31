"""Mass functions, lower limits on the mass, classes of evidence and counts for the main sample.

Reads  data/orbit_values.csv, data/objects.csv, data/evidence.csv, results/mass_limits.json
Writes results/mass_functions.csv   f recomputed, against the printed value
       results/classes.csv          class of each object for each limit, with probabilities
       results/counts.json          counts, headline first
Method: 200 000 draws per object; printed errors as (two-sided) normal, ranges as uniform, missing errors
10 percent. A printed limit is used at its unfavourable end: i <= x as i = x, q <= x as q = 0, a lower limit
of M as that value. "Exceeds L" means at least 95% of the draws.
Usage: python -I code/masses.py   (about 5 s)
"""
import csv, json, sys, zlib
from pathlib import Path
import numpy as np
from scipy.constants import G

ROOT = Path(__file__).resolve().parent.parent
D, R = ROOT / "data", ROOT / "results"
N, GM, DAY, AU = 200_000, 1.32712440018e20, 86400.0, 1.495978707e11
YR = 2 * np.pi * np.sqrt(AU**3 / GM) / DAY      # period of a test body at 1 au, days
KEEP = 0.95


def rd(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))


# parse() of build_tables.py, without running that script
src = (ROOT / "code/build_tables.py").read_text()
ns = {"re": __import__("re")}
exec(src[src.index("def parse(s):"):src.index("def has(")], ns)
parse = ns["parse"]


def draws(printed, rng, unit=""):
    kind, x, up, dn = parse(printed)
    s = 1 / 24 if unit == "h" else 1.0
    if kind == "range":
        return kind, rng.uniform(dn, up, N) * s
    if kind == "n" and up is None:
        up = dn = 0.1 * x
    if up is None:
        up = dn = 0.0
    z = rng.standard_normal(N)
    return kind, (x + np.where(z > 0, z * up, z * dn)) * s


def solve_mass(f, m2, s3=1.0):
    """M from f = M^3 s3 / (M + M2)^2, by iteration on a cubic with one positive root."""
    g = np.maximum(f, 1e-9) / s3
    M = g + m2
    for _ in range(60):
        F = M**3 - g * (M + m2)**2
        new = np.maximum(M - F / (3 * M**2 - 2 * g * (M + m2)), 1e-9)
        done = np.max(np.abs(new - M) / new) < 1e-12
        M = new
        if done:
            break
    return M


def q16(a):
    return [float(v) for v in np.percentile(a, [5, 16, 50, 84, 95])]


vals = rd(D / "orbit_values.csv")
evid = {e["object"]: e for e in rd(D / "evidence.csv")}
objs = [o for o in rd(D / "objects.csv") if o["main"] == "True"]
rest_mw = sum(o["main"] == "False" and o["galaxy"] == "Milky Way" for o in rd(D / "objects.csv"))
lim = json.loads((R / "mass_limits.json").read_text())
LN1 = lim["chandrasekhar_free_neutrons_newton"]
LN2 = {round(s["rho0_g_cm3"] / 1e14, 1): s["M_max"] for s in lim["stars"] if s["gravity"] == "Newton" and s["matter"] == "matched"}
LIMITS = {"L_M": 2.35 + 1.645 * 0.11, "L_M_0740": 2.08 + 1.645 * 0.07, "L_T": 3.0, "L_T_2.2": 2.2, "L_T_2.9": 2.9, "L_T_3.2": 3.2,
          "L_T_4.0": 4.0, "L_N1": LN1, "L_N2_1nuc": LN2[2.7], "L_N2_2nuc": LN2[5.4]}
NEWGAIA = {f"Gaia BH{i}" for i in range(4, 27)}
GEOM = {"light curve", "astrometry", "X-ray eclipse", "absence of eclipses", "grazing eclipse of the disc", "X-ray light curve"}
LINE = {"line width", "wind line"}


def analyse(o, sub=None, level=KEEP):
    """sub: {quantity: quantity_alt} replaces main values (used by later variations)."""
    n = o["object"]; ev = evid[n]
    v = {x["quantity"]: x for x in vals if x["object"] == n}
    for a, b in (sub or {}).items():
        v[a] = v[b]
    rng = np.random.default_rng(zlib.crc32(n.encode()))
    q_ = lambda k: draws(v[k]["printed"], rng, v[k]["unit"]) if k in v else (None, None)
    P, K, e = q_("P")[1], q_("K")[1], q_("e")[1]
    e = np.clip(e, 0, 0.999) if e is not None else 0.0
    f = fa = None
    if P is not None and K is not None and not v["K"]["source"].startswith("catnoir"):
        f = P * DAY * np.maximum(K, 0)**3 * 1e9 * (1 - e**2)**1.5 / (2 * np.pi * GM)
    if "a0" in v:
        fa = np.maximum(q_("a0")[1] / q_("plx")[1], 0)**3 / (P / YR)**2
    elif "fa" in v:
        fa = q_("fa")[1]
    out = {"object": n, "galaxy": o["galaxy"], "f": f, "fa": fa}
    # mass ratio q = M2 / M, or the mass of the star
    q = None
    if "Q" in v:
        q = 1 / q_("Q")[1]
    elif "q" in v:
        kind, d = q_("q"); q = np.maximum(d, 0) if kind != "max" else np.zeros(N)
    m2 = None
    if "M2" in v:
        kind, d = q_("M2"); m2 = np.maximum(d, 0) if kind != "max" else np.zeros(N)

    def mass(func, s3):
        if q is not None and func is f:
            return func * (1 + q)**2 / s3
        return solve_mass(func, m2, s3) if m2 is not None else (func / s3 if func is f else None)

    M90 = mass(f, 1.0) if f is not None and (q is not None or m2 is not None) else None
    Mast = solve_mass(fa, m2) if fa is not None and m2 is not None else None
    Mi, bound = None, ""
    if f is not None and "i" in v:
        kind, inc = q_("i")
        if kind == "min":
            inc, bound = np.full(N, 90.0), "i has no upper bound"
        elif kind == "max":
            bound = "i at its upper bound"
        s3 = np.abs(np.sin(np.radians(inc)))**3
        Mi = mass(f, s3)
    line = ev["velocity_from"] in LINE
    geom = ev["inclination_from"] in GEOM and n != "HD 130298"
    Mx = q_("M")[1] if ev["mass_from"] in ("X-ray spectrum", "lensing") else None
    if line and "Mmin" not in v and f is None and "M" in v:
        Mx = q_("M")[1]
    ways = []                       # class, draws, in the order of METHOD section 5
    if not line:
        if f is not None: ways.append(("1s", f))
        if fa is not None: ways.append(("1a", fa))
        if M90 is not None: ways.append(("2q", M90))
        if Mast is not None: ways.append(("2q", Mast))
        if Mi is not None and geom: ways.append(("2i", Mi))
        if Mi is not None and not geom: ways.append(("3j" if ev["inclination_from"] == "jet" else "3d", Mi))
    else:
        for w in (f, M90, Mi):
            if w is not None: ways.append(("3K", w))
    if Mx is not None:
        ways.append(("3L" if ev["mass_from"] == "lensing" else "3x", Mx))
    out["ways"], out["bound"] = ways, bound
    out["class"], out["prob"] = {}, {}
    for L, x in LIMITS.items():
        out["prob"][L] = [(c, float((d > x).mean())) for c, d in ways]
        hit = next((c for c, p in out["prob"][L] if p >= level), None)
        out["class"][L] = hit or ("4" if (f is not None or fa is not None) else "5")
    return out


GROUP = lambda c: c[0]


def count(res, L, level=None):
    c = {}
    for r in res:
        k = r["class"][L]; c[k] = c.get(k, 0) + 1
    big = {g: sum(v for k, v in c.items() if k[0] == g) for g in "12345"}
    return {"n": len(res), "by_class": big, "detail": dict(sorted(c.items())), "class_1_or_2": big["1"] + big["2"],
            "share_1_or_2": (big["1"] + big["2"]) / len(res)}


def main():
    res = [analyse(o) for o in objs]
    by = {r["object"]: r for r in res}
    # 1. recomputed against printed f
    rows, bad = [], []
    for r in res:
        for k in ("f", "fa"):
            v = next((x for x in vals if x["object"] == r["object"] and x["quantity"] == k), None)
            d = r[k]
            if d is None:
                continue
            p = q16(d)
            row = {"object": r["object"], "quantity": k, "recomputed": round(p[2], 4), "minus": round(p[2] - p[1], 4), "plus": round(p[3] - p[2], 4),
                   "p05": round(p[0], 4), "printed": v["printed"] if v else "", "difference": "", "agrees": ""}
            if v and not (k == "fa" and r["object"] == "Gaia BH2"):
                _, x, up, dn = parse(v["printed"])
                diff = p[2] - x
                err = np.hypot((p[3] - p[1]) / 2, up or 0)
                ok = abs(diff) <= 2 * err or abs(diff) <= 0.03 * x
                row.update(difference=round(diff, 4), agrees="yes" if ok else "NO")
            elif v:
                row.update(agrees="printed value used")
            rows.append(row)
    with open(R / "mass_functions.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
    chk = [x for x in rows if x["agrees"] in ("yes", "NO")]
    print("mass functions:", len(rows), "compared:", len(chk), "agree:", sum(x["agrees"] == "yes" for x in chk))
    for x in chk:
        if x["agrees"] == "NO" or abs(x["difference"]) > 0.03 * x["recomputed"]:
            print("  ", x)
    # 2. classes
    rows = []
    for r in res:
        row = {"object": r["object"], "galaxy": r["galaxy"], "new_gaia": r["object"] in NEWGAIA, **{f"class_{L}": c for L, c in r["class"].items()}}
        for c, d in r["ways"]:
            p = q16(d); k = {"1s": "f", "1a": "fa"}.get(c, "M_" + c)
            row[k + "_p05"], row[k + "_median"], row[k + "_p95"] = round(p[0], 3), round(p[2], 3), round(p[4], 3)
        for L in ("L_M", "L_T", "L_N1"):
            row["prob_" + L] = " ".join(f"{c}:{p:.3f}" for c, p in r["prob"][L])
        row["note"] = r["bound"]
        rows.append(row)
    keys = list(dict.fromkeys(k for x in rows for k in x))
    with open(R / "classes.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, keys, restval=""); w.writeheader(); w.writerows(rows)
    mw = [r for r in res if r["galaxy"] == "Milky Way"]
    sets = {"milky_way": mw, "milky_way_without_new_gaia": [r for r in mw if r["object"] not in NEWGAIA],
            "new_gaia": [r for r in mw if r["object"] in NEWGAIA], "other_galaxies": [r for r in res if r["galaxy"] != "Milky Way"]}
    C = {"limits": LIMITS, "level": KEEP, "candidates_without_mass_milky_way": rest_mw,
         "counts": {s: {L: count(x, L) for L in LIMITS} for s, x in sets.items()}}
    # O2: classes 3 to 5 with L_M, or above L_T but not above L_M (cannot happen, L_T > L_M; kept as defined)
    for s in ("milky_way", "milky_way_without_new_gaia"):
        b = C["counts"][s]["L_M"]; weak = b["by_class"]["3"] + b["by_class"]["4"] + b["by_class"]["5"]
        C["O2_" + s] = {"classes_3_to_5_main": weak, "main": b["n"], "all_entries": b["n"] + rest_mw, "classes_3_to_5_all": weak + rest_mw,
                        "share_all": (weak + rest_mw) / (b["n"] + rest_mw), "share_main": weak / b["n"]}
        C["S2_" + s] = {"class_1_or_2": b["class_1_or_2"], "of": b["n"], "share": b["share_1_or_2"], "met": b["share_1_or_2"] >= 2 / 3}
    (R / "counts.json").write_text(json.dumps(C, indent=1))
    for s, x in C["counts"].items():
        print(s)
        for L in LIMITS:
            print(f"   {L:10s} {LIMITS[L]:6.2f}", x[L]["by_class"], x[L]["detail"])
    print({k: v for k, v in C.items() if k[:2] in ("O2", "S2")})
    for r in res:
        if r["class"]["L_M"][0] in "2345":
            print(f"{r['object']:20s} {r['galaxy'][:5]} L_M {r['class']['L_M']} L_T {r['class']['L_T']} N1 {r['class']['L_N1']}  ",
                  " ".join(f"{c}:{q16(d)[2]:.2f}/{p:.3f}" for (c, d), (_, p) in zip(r["ways"], r["prob"]["L_M"])))


if __name__ == "__main__":
    main()
