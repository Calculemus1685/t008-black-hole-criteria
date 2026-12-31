"""Largest mass of a star of dense matter, with Newton's gravity and with general relativity.

Three kinds of matter: (a) free cold neutrons; (b) free neutrons up to a density rho0, above it a
pressure that rises with the speed of light, P = P0 + c^2 (rho - rho0), the assumption of Rhoades
and Ruffini; (c) as (b) without any matter below rho0 (P0 = 0).
Newton: dP/dr = -G m rho / r^2. General relativity: the equation of Tolman, Oppenheimer and Volkoff.
rho is the energy density over c^2 in both. Check of the program: the published values 0.7 (free
neutrons), 3.2 at 4.6e14 g/cm^3 and the rule 6.7 (rho0/1e14)^(-1/2) with general relativity, and
5.7 for free neutrons with Newton. In Newton's gravity rho is the rest-mass density, the usual form;
the variant with the energy density of the free gas is given too.
Writes results/mass_limits.json. Usage: python -I code/mass_limits.py   (about 1 minute)
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.constants import G, c, hbar, m_n
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator

OUT = Path(__file__).resolve().parent.parent / "results" / "mass_limits.json"
MSUN = 1.32712440018e20 / G
NUC = 2.7e17  # kg/m^3, nuclear density as used in METHOD section 6

# free neutrons, x = Fermi momentum / (m c)
x = np.logspace(-3, 3, 4000)
A = m_n**4 * c**5 / (3 * np.pi**2 * hbar**3)
s = np.sqrt(1 + x**2)
# series at small x, where the closed form loses all digits
P_f = np.where(x < 0.03, A * (x**5 / 5 - x**7 / 14), A / 8 * (x * s * (2 * x**2 - 3) + 3 * np.arcsinh(x)))
rest = A / c**2 * x**3
energy = np.where(x < 0.03, rest + 1.5 * P_f / c**2, A / c**2 * 3 / 8 * (x * s * (2 * x**2 + 1) - np.arcsinh(x)))


def star(Pc, rho, gr, Pmin):
    """Mass in solar masses and radius in km; rho(P) is a function."""
    rc = rho(Pc)
    r0 = 1e-3 * c / np.sqrt(G * rc)
    y0 = [4 / 3 * np.pi * r0**3 * rc, np.log(Pc)]

    def f(lr, y):
        r, m, P = np.exp(lr), y[0], np.exp(y[1])
        d = rho(P)
        if gr:
            g = G * (m + 4 * np.pi * r**3 * P / c**2) * (d + P / c**2) / (r * (r - 2 * G * m / c**2))
        else:
            g = G * m * d / r**2
        return [4 * np.pi * r**3 * d, -g * r / P]

    end = lambda lr, y: y[1] - np.log(Pmin)
    end.terminal = True
    sol = solve_ivp(f, (np.log(r0), np.log(r0) + 40), y0, events=end, rtol=1e-7, atol=[1e20, 1e-9], method="LSODA")
    return sol.y[0, -1] / MSUN, np.exp(sol.t[-1]) / 1e3


def matter(kind, rho0=None, dens="energy"):
    d = energy if dens == "energy" else rest
    lo = PchipInterpolator(np.log(P_f), np.log(d))
    free = lambda P: float(np.exp(lo(np.log(P))))
    if kind == "free":
        return free, 1e-14, None
    P0 = 0.0 if kind == "bare" else float(np.exp(np.interp(np.log(rho0), np.log(d), np.log(P_f))))
    if kind == "bare":
        return (lambda P: rho0 + P / c**2), 1e-9, 0.0
    return (lambda P: rho0 + (P - P0) / c**2 if P > P0 else free(P)), 1e-12, P0


def largest(job):
    kind, rho0, gr, dens = job
    rho, cut, P0 = matter(kind, rho0, dens)
    if kind == "free":
        Pcs = np.logspace(np.log10(P_f[1200]), np.log10(P_f[-2]), 140)
        ref = P_f[1200]
    else:
        ref = rho0 * c**2
        Pcs = np.logspace(-2, 4, 140) * ref
    MR = np.array([star(p, rho, gr, cut * ref) for p in Pcs])
    k = int(MR[:, 0].argmax())
    return {"matter": kind, "rho0_g_cm3": rho0 and rho0 / 1e3, "gravity": "general relativity" if gr else "Newton",
            "density_used": dens, "M_max": float(MR[k, 0]), "R_km": float(MR[k, 1]),
            "M_at_highest_pressure": float(MR[-1, 0]), "P0_over_rho0c2": P0 and P0 / (rho0 * c**2),
            "2GM_over_Rc2": float(2 * G * MR[k, 0] * MSUN / (MR[k, 1] * 1e3 * c**2))}


if __name__ == "__main__":
    # Lane-Emden n = 3 for the closed formula
    so = solve_ivp(lambda z, y: [y[1], -max(y[0], 0)**3 - 2 * y[1] / z], (1e-6, 10), [1, 0], rtol=1e-10, atol=1e-12,
                   events=lambda z, y: y[0])
    z1 = so.t_events[0][0]; w = -z1**2 * so.y_events[0][0][1]
    chandra = np.sqrt(3 * np.pi) / 2 * w * (hbar * c / G)**1.5 / m_n**2 / MSUN
    r46 = 4.6e17
    jobs = [("free", None, True, "energy"), ("free", None, False, "rest"), ("free", None, False, "energy")]
    jobs += [(k, r, g, "energy") for g in (True, False) for k in ("matched", "bare") for r in (NUC, 2 * NUC, r46, 1e17, 1e18)]
    with ProcessPoolExecutor(10) as ex:
        res = list(ex.map(largest, jobs))
    out = {"units": "masses in solar masses", "chandrasekhar_free_neutrons_newton": chandra, "omega_n3": w, "stars": res}
    OUT.write_text(json.dumps(out, indent=1))
    print("closed formula:", chandra, w)
    for r in res:
        print(r["gravity"][:6], r["matter"], r["rho0_g_cm3"], r["density_used"], "Mmax %.3f R %.1f last %.3f 2GM/Rc2 %.2f" % (
            r["M_max"], r["R_km"], r["M_at_highest_pressure"], r["2GM_over_Rc2"]), "rule %.2f" % (6.7 * (r["rho0_g_cm3"] / 1e14)**-.5) if r["rho0_g_cm3"] else "")
