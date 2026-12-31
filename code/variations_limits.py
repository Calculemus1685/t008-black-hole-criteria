"""A Newtonian mass limit with one more condition: the speed of escape from the surface must stay below the speed of light.

The stars at the limits of 41 to 57 solar masses in mass_limits.py have 2GM/(R c^2) of about 5. Newton's theory does
not forbid that, but nothing thrown up from such a surface with the speed of light would get away, so it would not
look like a neutron star. Here: the largest mass along the same sequences with 2GM/(R c^2) <= 1, and with <= 0.7
(a compact neutron star). Also the incompressible star, for which the mass follows from the density alone.
Reads code/mass_limits.py; writes results/variations_limits.json. Usage: python -I code/variations_limits.py   (about 10 s)
"""
import importlib.util, json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.constants import G, c

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("mass_limits", ROOT / "code/mass_limits.py"); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)


def run(job):
    rho0, dens = job
    rho, cut, P0 = L.matter("matched" if rho0 else "free", rho0, "energy" if rho0 else dens)
    ref = rho0 * c**2 if rho0 else L.P_f[1200]
    Pc = np.logspace(-2.5, 2, 90) * ref if rho0 else np.logspace(np.log10(L.P_f[1200]), np.log10(L.P_f[-2]), 90)
    MR = np.array([L.star(p, rho, False, cut * ref) for p in Pc])
    u = 2 * G * MR[:, 0] * L.MSUN / (MR[:, 1] * 1e3 * c**2)
    out = {"rho0_g_cm3": rho0 and rho0 / 1e3, "matter": "matched" if rho0 else "free neutrons", "density_used": "energy" if rho0 else dens, "M_max": float(MR[:, 0].max()), "2GM_over_Rc2_at_M_max": float(u[MR[:, 0].argmax()])}
    for x in (.7, 1.0):
        i = int(np.argmax(u > x))                              # first point beyond, then interpolate
        out[f"M_at_2GM_over_Rc2_{x}"] = float(np.interp(x, u[i - 1:i + 1], MR[i - 1:i + 1, 0])) if u.max() > x else None
        out[f"R_km_at_{x}"] = float(np.interp(x, u[i - 1:i + 1], MR[i - 1:i + 1, 1])) if u.max() > x else None
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(run, [(L.NUC, ""), (2 * L.NUC, ""), (4.6e17, ""), (None, "rest"), (None, "energy")]))
    inc = {f"{r:.1e}": {str(x): float(np.sqrt(3 / (32 * np.pi)) * (x * c**2 / G)**1.5 / np.sqrt(r * 1e3) / L.MSUN) for x in (.7, 1.0)} for r in (2.7e14, 4.6e14, 5.4e14)}
    (ROOT / "results/variations_limits.json").write_text(json.dumps({"stars": res, "incompressible": inc}, indent=1))
    for r in res: print(r)
    print(inc)
