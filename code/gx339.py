"""GX 339-4: how often its mass exceeds 2.53 if inclination, mass ratio and mass of the companion are drawn together.

The published range of 37 to 78 degrees (Heida et al. 2017, section 4.3) is not independent of the mass ratio q: the lower end
follows from a companion of at most 1.1 solar masses, the upper end from the absence of eclipses, which depends on q.
masses.py draws the angle evenly over that range, independently of q (METHOD section 4). Here K, P and q are drawn from their
printed errors and the angle from 0 to 90 degrees, evenly in the angle or in its cosine (random orientation). A draw is kept if the companion
M2 = q M is not above its largest mass and, for a companion that fills its Roche lobe (Eggleton 1983), no eclipse occurs.
Writes results/gx339.json. Usage: python -I code/gx339.py   (about 2 s)
"""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
GM, DAY, N, L = 1.32712440018e20, 86400.0, 2_000_000, 2.35 + 1.645 * 0.11
rng = np.random.default_rng(339)
K, P, q = 219 + 3 * rng.standard_normal(N), 1.7587 + 0.0005 * rng.standard_normal(N), 0.18 + 0.05 * rng.standard_normal(N)
f = P * DAY * (K * 1e3)**3 / (2 * np.pi * GM)
RL = lambda q: 0.49 * q**(2 / 3) / (0.6 * q**(2 / 3) + np.log(1 + q**(1 / 3)))            # radius of the companion over the separation
ang = {"evenly in the angle": rng.uniform(0, 90, N), "random orientation": np.degrees(np.arccos(rng.uniform(0, 1, N)))}
ok = q > 0.01


def look(i, keep):
    M = f * (1 + q)**2 / np.sin(np.radians(i))**3
    k = keep(i, M) & ok
    m = M[k]
    return {"kept": float(k.mean()), "share_above_2.53": float((m > L).mean()), "share_above_3": float((m > 3).mean()), "median_mass": float(np.median(m)), "p05": float(np.percentile(m, 5)), "p95": float(np.percentile(m, 95)),
            "inclination_p05_p50_p95": [float(v) for v in np.percentile(np.broadcast_to(i, N)[k], [5, 50, 95])], "median_q": float(np.median(q[k]))}


noecl = lambda i, M: np.cos(np.radians(i)) > RL(np.maximum(q, .01))
out = {"as in masses.py: 37 to 78 degrees, evenly, independent of q": look(rng.uniform(37, 78, N), lambda i, M: np.ones(N, bool))}
for t, i in ang.items():
    for cap in (1.1, 1.4):
        out[f"together, companion at most {cap}, no eclipse, {t}"] = look(i, lambda i, M: noecl(i, M) & (q * M <= cap))
    out[f"no limit for the companion, 37 degrees or more, no eclipse, {t}"] = look(i, lambda i, M: noecl(i, M) & (i >= 37))
    out[f"no limit for the companion, no eclipse, {t}"] = look(i, noecl)
out["fixed at 78 degrees"] = look(np.full(N, 78.0), lambda i, M: np.ones(N, bool))
out["companion at most 1.1, always at the largest angle without eclipse"] = look(np.degrees(np.arccos(RL(np.maximum(q, .01)))), lambda i, M: q * M <= 1.1)
f0 = 1.7587 * DAY * 219e3**3 / (2 * np.pi * GM); M37 = f0 * 1.18**2 / np.sin(np.radians(37))**3
cen = {"f": f0, "mass_at_37_deg": M37, "companion_at_37_deg": .18 * M37, "smallest_angle_for_1.1": float(np.degrees(np.arcsin((.18 * f0 * 1.18**2 / 1.1)**(1 / 3)))), "mass_there": 1.1 / .18, "largest_angle_without_eclipse": float(np.degrees(np.arccos(RL(.18))))}
(ROOT / "results/gx339.json").write_text(json.dumps({"central_values": cen, "weightings": out}, indent=1))
print(cen)
for k, v in out.items(): print(f"{k:90s}", {a: (round(b, 3) if isinstance(b, float) else [round(x, 1) for x in b]) for a, b in v.items()})
