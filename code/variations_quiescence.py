"""Variations of criterion B2 (candidates fainter in quiescence than every neutron star of similar period).

A second compilation, Armas Padilla et al. 2014 (arXiv:1404.2134) Fig. 3, read from the vector file, beside the
one of 2008 used in quiescence.py; other period windows; upper limits of neutron stars counted; the neutron star
of unknown period included; the size of the gap.
Writes results/variations_quiescence.json. Usage: python -I code/variations_quiescence.py   (under 1 s)
"""
import csv, json, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
Q8 = json.loads((ROOT / "results/quiescence.json").read_text())
cls = {r["object"]: r["class_L_M"] for r in csv.DictReader(open(ROOT / "results/classes.csv", newline=""))}
PER = {}                                                       # periods in hours of the main sample
for r in csv.DictReader(open(ROOT / "data/orbit_values.csv", newline="")):
    if r["quantity"] == "P":
        PER[r["object"]] = float(re.match(r"[\d.]+", r["printed"])[0]) * (1 if r["unit"] == "h" else 24)

X = lambda x: 10**((x - 13720.2) / (32757.2 - 13720.2))        # ticks 1 h at 13720.2, 10 h at 32757.2
Y = lambda y: 30 + (y - 12096.2) / (38250 - 12096.2) * 5       # ticks 30 at 12096.2, 35 at 38250
t = (ROOT / "data/raw/ap14/Porb_Lq2.eps").read_text(encoding="latin1")
lines = t.splitlines()
ns, bh = [], []
arrows = [(float(a), float(c)) for a, c in re.findall(r"^([\d.]+) ([\d.]+) 0 1569\.\d+ S$", t, re.M)]     # shafts of downward arrows, lower end
# A star is drawn as a polygon that starts at its own absolute point; a circle as an arc that starts at its lowest point.
for i, l in enumerate(lines):
    if l == "255 0 r3":                                        # red: neutron star
        p = []
        for k in range(i + 1, i + 12):
            v = lines[k].split()
            if v[-1] == "f": p += [float(a) for a in v[:-1]]; break
            p += [float(a) for a in v if re.fullmatch(r"-?[\d.]+", a)]
        q = np.array(p).reshape(-1, 2); q = np.cumsum(q, 0)
        ns.append((q[:, 0].min() / 2 + q[:, 0].max() / 2, q[:, 1].max() - 630.0))
seen = set()
for i, l in enumerate(lines):
    m = re.fullmatch(r"([\d.]+) ([\d.]+) m", l)
    if m and i + 1 < len(lines) and lines[i + 1].endswith(" c") and (m[1], m[2]) not in seen:
        n = float(lines[i + 1].split()[0])
        if 100 < n < 130 and float(m[2]) > 6000: seen.add((m[1], m[2])); bh.append((float(m[1]), float(m[2]) + 416.7))
# Which candidate a point is: by period (the figure has no names). Points that fit no object, or two, are left out.
NAMES = {2.4: "MAXI J1659-152", 2.8: "Swift J1357.2-0933", 4.17: "XTE J1118+480", 5.06: "GRO J0422+32", 6.8: "GRS 1009-45", 7.76: "A0620-00", 8.27: "GS 2000+251", 8.92: "XTE J1859+226",
         9.92: "GS 1124-684", 12.5: "H 1705-250", 26.95: "4U 1543-475", 60.0: "GS 1354-64", 62.6: "GRO J1655-40", 69.61: "V4641 Sgr", 153.72: "V404 Cyg"}
FAR = {"Swift J1357.2-0933": 2 * np.log10(6.3 / 1.5), "MAXI J1659-152": 2 * np.log10(8.5 / 6)}    # largest distance named in the paper, pdf p. 3 and 4


def judge(B, N, w, limits=False):
    out = {}
    for r in B:
        near = [n["log10_L"] for n in N if 1 / w <= n["P_h"] / r["P_h"] <= w and (limits or not n["upper_limit"])]
        out[r["object"]] = None if not near else round(min(near) - r["log10_L"], 2)
    return out


if __name__ == "__main__":
    lim = lambda x, y: any(abs(a - x) < 30 and abs(c + 1569 - y) < 60 for a, c in arrows)
    N14 = sorted(({"P_h": round(X(x), 2), "log10_L": round(Y(y), 2), "upper_limit": lim(x, y)} for x, y in ns), key=lambda r: r["P_h"])
    B14, left = [], []
    for x, y in bh:
        P = round(X(x), 2); n = NAMES.get(P); r = {"object": n, "P_figure_h": P, "P_h": round(PER[n], 2) if n else None, "log10_L": round(Y(y), 2), "upper_limit": lim(x, y)}
        (B14 if n else left).append(r)
    N08, B08 = Q8["neutron_stars"], [{k: r[k] for k in ("object", "P_h", "log10_L", "upper_limit")} for r in Q8["candidates"]]
    ALLN = N08 + N14
    best = {r["object"]: r for r in B08}; best.update({r["object"]: r for r in B14})
    U = [dict(r, log10_L=max([q["log10_L"] for q in B08 + B14 if q["object"] == n]) + FAR.get(n, 0)) for n, r in best.items()]      # brighter of the two values, largest distance
    J = {}
    for tag, B, N in (("2008", B08, N08), ("2014", B14, N14), ("both, every neutron star, brighter value, largest distance", U, ALLN)):
        for w in (1.5, 2.0, 3.0):
            for l in (False, True):
                g = judge(B, N, w, l); ok = [n for n, v in g.items() if v is not None and v > 0]
                J[f"{tag}; periods within a factor {w}; {'with' if l else 'without'} upper limits of neutron stars"] = {
                    "compared": sum(v is not None for v in g.values()), "fainter": len(ok), "fainter_class_1_2": sum(cls[n][0] in "12" for n in ok), "fainter_class_1_2_3": sum(cls[n][0] in "123" for n in ok),
                    "not_fainter": [n for n, v in g.items() if v is not None and v <= 0], "smallest_gap_dex": min((v for v in g.values() if v is not None and v > 0), default=None), "gap_dex": g}
    faint = {"faintest_measured_neutron_star_dex": min(n["log10_L"] for n in ALLN if not n["upper_limit"]), "faintest_neutron_star_limit_dex": min(n["log10_L"] for n in ALLN if n["upper_limit"])}
    # no period used at all
    faint["fainter_than_every_measured_neutron_star"] = [r["object"] for r in U if r["log10_L"] < faint["faintest_measured_neutron_star_dex"]]
    faint["fainter_than_every_neutron_star_with_limits"] = [r["object"] for r in U if r["log10_L"] < faint["faintest_neutron_star_limit_dex"]]
    # chance if both kinds had the same distribution: rank test on measured values with periods 2 to 20 h
    a = [r["log10_L"] for r in U if 2 <= r["P_h"] <= 20]; c = [n["log10_L"] for n in N14 if 2 <= n["P_h"] <= 20]
    from scipy.stats import mannwhitneyu
    faint["rank_test_2_to_20_h"] = {"candidates": len(a), "neutron_stars": len(c), "p_one_sided": float(mannwhitneyu(a, c, alternative="less", method="exact").pvalue), "median_gap_dex": float(np.median(c) - np.median(a))}
    faint["ten_times_brighter_still_fainter"] = sum(v is not None and v > 1 for v in judge(U, ALLN, 2.0).values())
    out = {"source": "qui_armas2014 (arXiv:1404.2134) Fig. 3, Porb_Lq2.eps", "neutron_stars_2014": N14, "candidates_2014": sorted(B14, key=lambda r: r["P_h"]), "points_left_out": left, "judgement": J, "without_periods": faint}
    (ROOT / "results/variations_quiescence.json").write_text(json.dumps(out, indent=1, default=float))
    print(N14); print(left)
    for k, v in J.items(): print(k, {a: b for a, b in v.items() if a != "gap_dex"})
    print(J["both, every neutron star, brighter value, largest distance; periods within a factor 2.0; without upper limits of neutron stars"]["gap_dex"]); print(faint)
