"""Do the 23 new Gaia objects stay above 2.53 if the errors of parallax and orbit size are correlated or the parallax is shifted?

masses.py draws P, a0, parallax and star mass independently. The correlation matrices are not in the paper's Table 1, so all
correlations of a0 and parallax from -1 to +1 are tried, with a shift of all parallaxes and with all errors doubled. Second check: the companion
masses printed by the authors, whose errors include the published correlations and 7 microarcsec for the parallax bias.
Writes results/gaia_errors.json. Usage: python -I code/gaia_errors.py   (about 10 s)
"""
import importlib.util, json, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("masses", ROOT / "code/masses.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L, N = m.LIMITS["L_M"], m.N
NEW = [f"Gaia BH{i}" for i in range(4, 27)]
V = {n: {v["quantity"]: v["printed"] for v in m.vals if v["object"] == n} for n in NEW}
two = lambda x, up, dn, z: x + np.where(z > 0, z * up, z * dn)


def classes(rho=0.0, shift=0.0, scale=1.0):
    """class 1, 2 or 4 of each object; shift of the parallax in mas; also the shares of draws above the limit."""
    out = {}
    for j, n in enumerate(NEW):
        rng = np.random.default_rng(1000 + j); z = rng.standard_normal((4, N)); z[1] = rho * z[0] + np.sqrt(1 - rho**2) * z[1]
        p = {q: m.parse(V[n][q])[1:] for q in ("plx", "a0", "P", "M2")}
        d = {q: two(x, (u or 0) * scale, (l or 0) * scale, z[k]) for k, (q, (x, u, l)) in enumerate(p.items())}
        plx = np.maximum(d["plx"] + shift, 1e-3)
        f = np.maximum(d["a0"] / plx, 0)**3 / (d["P"] / m.YR)**2
        M = m.solve_mass(f, np.maximum(d["M2"], 0)); a, b = float((f > L).mean()), float((M > L).mean())
        out[n] = ("1" if a >= .95 else "2" if b >= .95 else "4", a, b)
    return out


res = {}
for name, k in [("as in masses.py", {})] + [(f"correlation {r:+.1f}", dict(rho=r)) for r in (-1., -.5, .5, 1.)] + [(f"parallaxes {s:+.3f} mas", dict(shift=s)) for s in (-.02, -.007, .007, .02, .04)] + [("errors doubled", dict(scale=2.)), ("correlation -1.0, parallaxes +0.020 mas", dict(rho=-1., shift=.02))]:
    c = classes(**k)
    res[name] = {"class_1": sum(v[0] == "1" for v in c.values()), "heavy": sum(v[0] in "12" for v in c.values()), "class_2": [n for n, v in c.items() if v[0] == "2"], "not_heavy": [n for n, v in c.items() if v[0] == "4"],
                 "BH13": c["Gaia BH13"][1:], "BH4": c["Gaia BH4"][1:]}
    print(name, res[name])
sig = {}
for n in NEW:
    _, x, u, l = m.parse(V[n]["M"]); sig[n] = (x - L) / l
low = min(sig, key=sig.get)
out = {"variations": res, "printed_masses_sigma_above_limit": sig, "smallest": [low, sig[low]], "n_above_1.645_sigma": sum(v > 1.645 for v in sig.values())}
(ROOT / "results/gaia_errors.json").write_text(json.dumps(out, indent=1)); print(low, sig[low], out["n_above_1.645_sigma"], {k: round(v, 1) for k, v in sig.items()})
