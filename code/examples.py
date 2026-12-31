"""Worked examples: Sgr A*, M87, GW150914. Mass, size in GM/c^2, mean density, lifetime of a cluster of dark stars, which criterion works.
Only Kepler, Newton and geometry, except where the output says "uses GR".
Cluster lifetime: Maoz 1998 (gal_maoz1998) eqs. 4, 6, 7, pdf p. 5, for neutron stars of 1.4 solar masses and an assumed radius of 10 km,
half the mass inside the measured radius. Speeds near c are outside its validity; the result is then an order of magnitude.
Reads data/examples.json; writes results/examples.json.  Usage: python -I code/examples.py   (under 1 s)"""
import json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data/examples.json").read_text())
G, C, MSUN = 6.6743e-11, 299792458.0, 1.32712440018e20 / 6.6743e-11
PC, AU, UAS, YR = 3.0856775814914e16, 1.495978707e11, np.pi / 180 / 3600e6, 3.15576e7
rg = lambda M: G * M * MSUN / C**2
v = lambda o, k: D[o][k]["value"]; s = lambda o, k: D[o][k]["error"]

def cluster(M, R, m=1.4, r=1e4):
    """Lifetime in years of M/m objects of mass m and radius r with half the mass inside R."""
    Mh, rho = M / 2, (M / 2) / (4 / 3 * np.pi * (R / PC)**3)                      # M_sun, M_sun/pc^3
    evap = 4.3e4 * (Mh / m) / np.log(0.8 * Mh / m) * (rho / 1e8)**-0.5
    mh, rh, ms = Mh * MSUN, rho * MSUN / PC**3, m * MSUN
    coll = 1 / (23.8 * G**.5 * mh**(1 / 3) * rh**(7 / 6) * (r**2 / ms) * (1 + ms / (2**.5 * rh**(1 / 3) * mh**(2 / 3) * r))) / YR
    return {"density_Msun_pc3": rho, "evaporation_yr": evap, "collision_yr": coll, "lifetime_yr": min(evap, coll)}

def size(M, R):
    return {"R_m": R, "R_au": R / AU, "R_over_rg": R / rg(M), "mean_density_g_cm3": M * MSUN / (4 / 3 * np.pi * R**3) / 1e3,
            "newton_escape_speed_over_c": (2 * rg(M) / R)**.5}
out = {}
# Galactic centre
o = "Sgr A*"; M, d = v(o, "mass"), v(o, "distance"); th = rg(M) / (d * PC) / UAS
q = {"theta_g_uas": th}
for st in ("S2", "S29"):
    a = v(o, st + "_a") * d * AU                                                   # arcsec times pc gives au
    q[st] = {**size(M, a * (1 - v(o, st + "_e"))), "period_yr": (a / AU)**1.5 / M**.5}
    q[st]["cluster"] = cluster(M, q[st]["R_m"])
R = v(o, "ring_diameter") / 2 * UAS * d * PC
q["ring"] = {**size(M, R), "diameter_over_theta_g": v(o, "ring_diameter") / th, "diameter_error": s(o, "ring_diameter") / th, "cluster": cluster(M, R)}
q["outer_radius_max_over_theta_g"] = v(o, "outer_diameter_max") / 2 / th
out[o] = q
# M87
o = "M87"; d = v(o, "distance_of_mass") * 1e6; q = {}
for k in ("stars", "gas"):
    M = v(o, "mass_" + k); th = rg(M) / (d * PC) / UAS; R = v(o, "ring_diameter") / 2 * UAS * d * PC
    x = v(o, "ring_diameter") / th; er = x * np.hypot(s(o, "ring_diameter") / v(o, "ring_diameter"), s(o, "mass_" + k) / M)
    q[k] = {"theta_g_uas": th, **size(M, R), "diameter_over_theta_g": x, "diameter_error": er, "cluster_in_ring": cluster(M, R)}
Rs = v(o, "star_resolution") * 1e6 * UAS * d * PC
q["stars_only"] = {**size(v(o, "mass_stars"), Rs), "cluster": cluster(v(o, "mass_stars"), Rs)}
q["theta_g_from_ring_over_stars"] = v(o, "theta_g_from_ring") / q["stars"]["theta_g_uas"]
q["schwarzschild_shadow_diameter"] = 2 * 27**.5
out[o] = q
# gravitational-wave event
o = "GW150914"; mc, f = v(o, "chirp_mass"), v(o, "f_gw_max"); w = np.pi * f; q = {}
for r in (1, 4, 13):
    m1 = mc * (1 + r)**.2 * r**.4; m2 = m1 / r                                      # masses with ratio r and this chirp mass
    a = (G * (m1 + m2) * MSUN / w**2)**(1 / 3)
    q[f"mass_ratio_{r}"] = {"m1": m1, "m2": m2, "separation_km": a / 1e3, "separation_over_sum_of_schwarzschild_radii": a / (2 * rg(m1 + m2)),
                            "orbital_speed_over_c": a * w / C, "mean_density_if_touching_g_cm3": (m1 + m2) * MSUN / (4 / 3 * np.pi * 2 * (a / 2)**3) / 1e3}
m1 = m2 = v(o, "chirp_mass") * 2**.2
q["neutron_star_pair_total_mass_at_L_M"] = 2 * 2.53
q["touching_frequency_hz_two_1e4km_stars"] = (G * (m1 + m2) * MSUN / 2e7**3)**.5 / np.pi
q["chirp_mass_65pct"] = {"separation_over_sum_of_schwarzschild_radii": (G * 2 * 2**.2 * .65 * mc * MSUN / w**2)**(1 / 3) / (2 * rg(2 * 2**.2 * .65 * mc))}
Mf = v(o, "m1") + v(o, "m2")
q["ringdown"] = {"cycles_in_one_damping_time": v(o, "ringdown_f") * v(o, "ringdown_tau") / 1e3, "wavelength_over_2pi_over_rg_of_68": C / (2 * np.pi * v(o, "ringdown_f")) / rg(68)}
out[o] = q
(ROOT / "results/examples.json").write_text(json.dumps(out, indent=1, default=float))
def show(x, p=""):
    for k, y in x.items():
        if isinstance(y, dict): print(p + k); show(y, p + "   ")
        else: print(f"{p}{k}: {y:.4g}")
show(out)
