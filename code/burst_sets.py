"""The burst criterion with the rates sorted into main rates and stress tests, and the chance of silence for each.

Main rates: two measured on neutron stars, the same two times 1.4/M, and the calculation for a heavy body at three radii (lowest curve).
Stress tests: the measured rates halved and divided by ten (named beforehand), and the calculation at 3 Schwarzschild radii with half the luminosity.
"Fixed": Poisson, the expected number taken as exact. "Mixture": each object has its own factor, log-normal, with mean and scatter of the 13 neutron stars
(every star counts once; a star without bursts enters with 0.5), and one object in 13 is silent for an unknown reason.
Reads results/variations_bursts.json, bursts.json; writes results/burst_sets.json. Usage: python -I code/burst_sets.py   (about 5 s)
"""
import json
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parent.parent / "results"
V = json.loads((R / "variations_bursts.json").read_text())["variations"]; t = json.loads((R / "bursts.json").read_text())["test_neutron_stars"]
MAIN = ["A", "B", "A, rate x 1.4/M", "B, rate x 1.4/M"] + [f"calculated for a surface at {k} R_S, luminosity x 1.0, lowest" for k in ("9/8", "2", "3")]
STRESS = ["A, rate halved", "B, rate halved", "A, rate divided by ten", "B, rate divided by ten", "calculated for a surface at 3 R_S, luminosity x 0.5, lowest"]
rng = np.random.default_rng(8); z = rng.standard_normal((400_000, 12)); quiet = rng.random(z.shape) < 1 / 13
fac = 10**(t["log10_seen_over_A_mean"] + t["log10_seen_over_A_sd"] * z)
T = {}
for g, S in (("main", MAIN), ("stress", STRESS)):
    for k in S:
        p = np.array(list(V[k]["per_object"].values())); n = list(V[k]["per_object"])
        T[k] = {"set": g, "sum": V[k]["sum"], "objects_at_least_3": [a for a, x in zip(n, p) if x >= 3], "chance_fixed": float(np.exp(-V[k]["sum"])), "chance_mixture": float(np.exp(-(p * fac * ~quiet).sum(1)).mean())}
every = lambda S: sorted(set.intersection(*(set(T[k]["objects_at_least_3"]) for k in S)))
grs = {k: V[k]["per_object"]["GRS 1915+105"] for k in MAIN + STRESS}
mu = max(max(V[k]["per_object"].values()) for k in MAIN)
out = {"rates": T, "every_main_rate": every(MAIN), "every_rate": every(MAIN + STRESS), "GRS_1915+105": grs,
       "sum_main": [min(T[k]["sum"] for k in MAIN), max(T[k]["sum"] for k in MAIN)], "sum_stress": [min(T[k]["sum"] for k in STRESS), max(T[k]["sum"] for k in STRESS)],
       "chance_mixture_main": [min(T[k]["chance_mixture"] for k in MAIN), max(T[k]["chance_mixture"] for k in MAIN)], "chance_mixture_stress": [min(T[k]["chance_mixture"] for k in STRESS), max(T[k]["chance_mixture"] for k in STRESS)],
       "single_object": {"largest_expected": mu, "chance_mixture_expected_3": float((np.where(quiet[:, 0], 1, np.exp(-3 * fac[:, 0]))).mean()), "chance_mixture_largest": float((np.where(quiet[:, 0], 1, np.exp(-mu * fac[:, 0]))).mean()), "silent_share": 1 / 13}}
(R / "burst_sets.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
