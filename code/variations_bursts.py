"""Variations of the burst argument (criterion B1).

bursts.py gives a 10-solar-mass body the burst rate of a neutron star at the same fraction of its Eddington
luminosity. Here the rate is also taken from the calculation of Remillard et al. 2006 for a body of 8 solar
masses with a surface at 9/8, 2 or 3 Schwarzschild radii (their Fig. 9, read from the vector file), and from
neutron stars slowed down by 1.4/M (gas per area and second at the same L/L_Edd if the radius grows with the mass).
Check of the reading: exposure per bin from the limits in the same figure (90 percent: 2.303 / limit) times
the curves must give the printed chances of their Tables 2 and 3.
Further: rates halved and divided by ten, luminosity, single objects left out, scatter between objects.
Writes results/variations_bursts.json and results/burst_models.csv. Usage: python -I code/variations_bursts.py   (about 5 s)
"""
import csv, importlib.util, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RAW, R = ROOT / "data" / "raw", ROOT / "results"
spec = importlib.util.spec_from_file_location("bursts", ROOT / "code/bursts.py"); b = importlib.util.module_from_spec(spec); sys.modules["bursts"] = b; spec.loader.exec_module(b)


def segments(name):
    """Curves and coloured strokes of a figure drawn with SM: (colour, points)."""
    t = (RAW / "r06" / name).read_text(encoding="latin1").split("%%EndComments")[1]
    out, cur, col = [], [], ""
    for m in re.finditer(r"(-?\d+) (-?\d+) ([ML])\b|([\d.]+ [\d.]+ [\d.]+) C\b", t):
        if m[4]:
            if len(cur) > 1: out.append((col, cur))
            cur, col = [], m[4]
        elif m[3] == "M":
            if len(cur) > 1: out.append((col, cur))
            cur = [(int(m[1]), int(m[2]))]
        else: cur.append((int(m[1]), int(m[2])))
    return out + ([(col, cur)] if len(cur) > 1 else [])


def f9():
    X = lambda x: -4 + (x - 745) / (2042 - 745) * 4            # ticks -4 at 745, 0 at 2042
    Y = lambda y: (y - 1171) / (2441 - 1171) * 5e-5            # 0 at 1171, 5e-5 per second at 2441
    seg = segments("f9.eps")
    # dashed curves come in pieces, so only curves drawn in one piece are used
    cur = {"9/8": [], "2": [], "3": []}
    for c, p in seg:
        xs, ys = [q[0] for q in p], [q[1] for q in p]
        if len(p) < 15 or min(xs) < 583 or max(xs) - min(xs) < 300 or max(ys) < 1700: continue
        k = "9/8" if max(p, key=lambda q: q[1])[0] < 1900 else "2" if max(ys) > 2100 else "3"
        q = sorted((X(x), Y(y)) for x, y in p)
        cur[k].append(np.array([q[0]] + [v for u, v in zip(q, q[1:]) if v[0] > u[0]]))
    lim = {}
    for name, col in (("BHB", "0 0 255"), ("BHB+BHC", "0 255 0")):
        lim[name] = {round(X((p[0][0] + p[1][0]) / 2), 1): Y(p[0][1]) for c, p in seg if c == col and len({q[1] for q in p}) == 1 and p[0][1] > 1180}
    return cur, lim


def theory(curve, x, floor=-1.5):
    """Bursts per second at L/L_Edd = x; none below 10**floor, as the authors do, nor outside the curve."""
    l = np.log10(np.maximum(x, 1e-9))
    return np.where(l >= floor, np.interp(l, curve[:, 0], np.maximum(curve[:, 1], 0), left=0, right=0), 0.0)


if __name__ == "__main__":
    cur, lim = f9()
    print({k: len(v) for k, v in cur.items()}, {k: len(v) for k, v in lim.items()})
    with open(R / "burst_models.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["radius_over_schwarzschild_radius", "curve", "log10_L_over_LEdd", "bursts_per_second"])
        for k, cs in cur.items():
            for i, c in enumerate(cs):
                for l, y in c: w.writerow([k, i, round(l, 4), f"{y:.4g}"])
    # 1. check: printed chances. Tables 2 and 3 of the paper, range over the inner temperature
    printed = json.loads((ROOT / "data/burst_sources.json").read_text())["remillard_tables"]
    chk = {}
    for g in lim:
        for k, cs in cur.items():
            mu = []
            for c in cs:
                s = 0
                for l, y in lim[g].items():
                    if l < -1.5: continue                      # bins 0.4 wide, centred on l
                    fine = np.linspace(l - .2, l + .2, 81); s += np.log(10) / y * theory(c, 10**fine).mean()
                mu.append(s)
            pr = [-np.log(v) for v in printed[g][k]]
            chk[f"{g}, R/R_S {k}"] = {"expected_from_figure": [min(mu), max(mu)], "expected_from_printed_chance": [min(pr), max(pr)]}
            print(g, k, [round(v, 1) for v in (min(mu), max(mu), min(pr), max(pr))])
    # 2. our own exposures
    u, r, e = b.daily("crab"); crab = float(np.median(r))
    todo = [s for s in b.SRC if s["kind"] != "calibration"]
    with ProcessPoolExecutor(8) as ex: obs = {o[0]: o[1:] for o in ex.map(b.one, [(s, crab) for s in todo])}
    A, RB = b.rate_curve(), 19 / 1122e3
    def rA(x): return sum(np.where((x >= lo) & (x < hi), rt / 3600, 0.0) for lo, hi, rt in A)
    def rB(x): return np.where((x >= 10**-2.5) & (x <= 1), RB, 0.0)
    cand, ns = [s for s in todo if s["kind"] == "candidate"], [s for s in todo if s["kind"] != "candidate"]

    def expect(s, rate, fac=1.0):
        x, ks = obs[s["object"]][0] * fac, obs[s["object"]][1]
        k = (s.get("no_burst_ks") or s["exposure_ks"]) / ks.sum()
        return float((rate(x) * ks).sum() * 1e3 * (min(k, 1.0) if s["kind"] == "candidate" else k))

    V = {}
    def put(name, per):
        V[name] = {"sum": sum(per.values()), "n_at_least_3": sum(v >= 3 for v in per.values()), "objects_at_least_3": [n for n, v in per.items() if v >= 3], "per_object": {n: round(v, 2) for n, v in per.items()}}
    rates = {"A": rA, "B": rB}
    for n, f in rates.items():
        put(n, {s["object"]: expect(s, f) for s in cand})
        for d, t in ((2, "halved"), (10, "divided by ten")): put(f"{n}, rate {t}", {s["object"]: expect(s, f) / d for s in cand})
        for fac in (.5, 2.): put(f"{n}, luminosity x {fac}", {s["object"]: expect(s, f, fac) for s in cand})
        put(f"{n}, rate x 1.4/M", {s["object"]: expect(s, f) * 1.4 / s["M"] for s in cand})
    for k, cs in cur.items():
        for fac in (1., .5, 2.):
            for tag, pick in (("lowest", min), ("highest", max)):
                put(f"calculated for a surface at {k} R_S, luminosity x {fac}, {tag}", {s["object"]: pick(expect(s, lambda x: theory(c, x), fac) for c in cs) for s in cand})
    # 3. how large a suppression the silence allows, single objects left out, scatter between objects
    X = {}
    for n in ("A", "B", "A, rate x 1.4/M", "B, rate x 1.4/M") + tuple(f"calculated for a surface at {k} R_S, luminosity x 1.0, lowest" for k in cur):
        per = np.array(list(V[n]["per_object"].values())); names = list(V[n]["per_object"])
        s = V[n]["sum"]; o = np.sort(per)[::-1]
        X[n] = {"sum": s, "chance_of_none": float(np.exp(-s)), "largest_allowed_fraction_95": 3.0 / s, "without_the_largest": s - o[0], "largest": names[int(per.argmax())], "without_Cyg_X-1_and_GRS_1915+105": float(s - per[names.index("Cyg X-1")] - per[names.index("GRS 1915+105")])}
        # each object draws its own factor, lognormal with the scatter and the offset found on the neutron stars
        t = json.loads((R / "bursts.json").read_text())["test_neutron_stars"]
        rng = np.random.default_rng(8); z = rng.standard_normal((400_000, len(per)))
        X[n]["chance_of_none_with_scatter"] = float(np.exp(-(per * 10**(t["log10_seen_over_A_mean"] + t["log10_seen_over_A_sd"] * z)).sum(1)).mean())
        # in addition, one object in 13 silent for an unknown reason, like 4U 0614+09
        sil = rng.random(z.shape) < 1 / 13
        X[n]["chance_of_none_with_scatter_and_silent_ones"] = float(np.exp(-(per * 10**(t["log10_seen_over_A_mean"] + t["log10_seen_over_A_sd"] * z) * ~sil).sum(1)).mean())
    # 4. the same calculation on neutron stars, without the ones chosen for bursts: how often is a neutron star silent?
    t = {s["object"]: [s["bursts"], expect(s, rA), expect(s, rB)] for s in ns}
    out = {"check_of_reading": chk, "variations": V, "summary": X, "neutron_stars_seen_A_B": t, "candidate_masses": {s["object"]: s["M"] for s in cand}}
    (R / "variations_bursts.json").write_text(json.dumps(out, indent=1))
    for k, v in V.items(): print(f"{k:75s} {v['sum']:7.1f}  >=3: {v['n_at_least_3']}")
    for k, v in X.items(): print(k, {a: (f"{c:.3g}" if isinstance(c, float) else c) for a, c in v.items()})
