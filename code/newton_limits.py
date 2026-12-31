"""Newtonian mass limits for all combinations of matter, attracting density and end of the sequence, and the counts above them.

mass_limits.py uses the energy density as the source of gravity for matter that is as stiff as possible, but the rest-mass density for free
neutrons (the usual 5.7). Here both kinds of matter get both densities. Rest-mass density of the stiffest matter: from dE = (E + P) dn/n, with
P = P0 + E - E0, follows n = n0 sqrt((E + P)/(E0 + P0)). A sequence is a row of stars with rising central pressure.
"Largest mass": the maximum along the row. "Light": largest mass with 2GM/(R c^2) <= 1.
Writes results/newton_limits.json; reads mass_limits.py, masses.py. Usage: python -I code/newton_limits.py   (about 20 s, 6 processes)
"""
import importlib.util, json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.constants import G, c
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    s = importlib.util.spec_from_file_location(name, ROOT / f"code/{name}.py"); x = importlib.util.module_from_spec(s); s.loader.exec_module(x); return x


L = load("mass_limits")


def law(rho0, dens):
    if rho0 is None: return L.matter("free", None, dens)
    if dens == "energy": return L.matter("matched", rho0, "energy")
    en, cut, P0 = L.matter("matched", rho0, "energy")
    lo = PchipInterpolator(np.log(L.P_f), np.log(L.rest)); n0 = float(np.exp(lo(np.log(P0))))
    def rest(P):
        if P <= P0: return float(np.exp(lo(np.log(P))))
        e = rho0 + (P - P0) / c**2
        return n0 * ((e + P / c**2) / (rho0 + P0 / c**2))**.5
    return rest, cut, P0


def run(job):
    rho0, dens = job; rho, cut, P0 = law(rho0, dens)
    ref = rho0 * c**2 if rho0 else L.P_f[1200]
    Pc = np.logspace(-2.5, 4, 140) * ref if rho0 else np.logspace(np.log10(L.P_f[1200]), np.log10(L.P_f[-2]), 140)
    MR = np.array([L.star(p, rho, False, cut * ref) for p in Pc]); M = MR[:, 0]; u = 2 * G * M * L.MSUN / (MR[:, 1] * 1e3 * c**2)
    k = int(M.argmax()); grows = bool(k == len(M) - 1 and M[-1] > 1.02 * M[-15])      # still rising at the highest pressure: no maximum
    i = int(np.argmax(u > 1)) if u.max() > 1 else None
    Ml = float(M.max()) if i is None else max(float(M[:i].max()), float(np.interp(1, u[i - 1:i + 1], M[i - 1:i + 1])))
    return {"matter": "stiffest" if rho0 else "free neutrons", "rho0_g_cm3": rho0 and rho0 / 1e3, "attracts": dens, "rises_without_end": grows, "largest_mass": None if grows else float(M[k]),
            "mass_at_highest_pressure": float(M[-1]), "2GM_over_Rc2_there": float(u[k]), "largest_mass_light_escapes": Ml}


if __name__ == "__main__":
    jobs = [(None, "rest"), (None, "energy"), (L.NUC, "energy"), (L.NUC, "rest"), (2 * L.NUC, "energy"), (2 * L.NUC, "rest")]
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(run, jobs))
    m = load("masses"); mw = [m.analyse(o) for o in m.objs if o["galaxy"] == "Milky Way"]
    def heavy(x):
        k = [any(c[0] in "12" and (d > x).mean() >= .95 for c, d in r["ways"]) for r in mw]
        return [sum(k), sum(a and r["object"] not in m.NEWGAIA for a, r in zip(k, mw))]
    for r in res:
        r["heavy"] = [0, 0] if r["largest_mass"] is None else heavy(r["largest_mass"]); r["heavy_light"] = heavy(r["largest_mass_light_escapes"]); print(r)
    (ROOT / "results/newton_limits.json").write_text(json.dumps(res, indent=1))
