"""How the count changes if pulsar masses are used whose orbit has no measured inclination, or that were revised.

METHOD section 6 takes the heaviest object shown to be a neutron star whose mass is known to 10%. Two printed values are larger than
the 2.35 used (data/neutron_star_masses.csv): J1748-2021B (2.74, orbit assumed to point in a random direction; later 2.548) and
B1957+20 (2.40, revised to 1.81 after eclipses in gamma rays). Limit = value + 1.645 x upper error, as for L_M.
Writes results/heaviest_neutron_star.json. Usage: python -I code/heaviest_neutron_star.py   (about 6 s)
"""
import importlib.util, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("masses", ROOT / "code/masses.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
CASES = {"used: J0952-0607, 2.35 +- 0.11 (arXiv:2512.05099)": (2.35, .11),
         "B1957+20, 2.40 +- 0.12 (arXiv:1009.5427), revised to 1.81 +- 0.07 (arXiv:2301.10995)": (2.40, .12),
         "J1748-2021B, 2.548 +0.047-0.078, random orientation (thesis of 2019, not read; quoted in arXiv:1912.07467 p. 2)": (2.548, .047),
         "J1748-2021B, 2.74 +- 0.21, random orientation (arXiv:0711.0925)": (2.74, .21)}
MW = [m.analyse(o) for o in m.objs if o["galaxy"] == "Milky Way"]


def cls(r, L):
    return next((c[0] for c, d in r["ways"] if (d > L).mean() >= m.KEEP), "4" if r["f"] is not None or r["fa"] is not None else "5")


out = {}
for name, (x, err) in CASES.items():
    L = x + 1.645 * err; c = {r["object"]: cls(r, L) for r in MW}; old = {k: v for k, v in c.items() if k not in m.NEWGAIA}
    n = lambda d, w: sum(v in w for v in d.values())
    out[name.split(",")[0].replace("used: ", "") + f" {x}"] = {"what": name, "limit": round(L, 3), "heavy_all": n(c, "12"), "of": len(c), "class_1_all": n(c, "1"), "heavy_old": n(old, "12"), "of_old": len(old), "no_secure_mass_of_all_entries": len(c) - n(c, "12") + m.rest_mw}
(ROOT / "results/heaviest_neutron_star.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
