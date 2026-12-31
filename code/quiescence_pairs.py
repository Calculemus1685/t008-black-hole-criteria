"""Faintness in quiescence pair by pair: which comparison with a neutron star is decided, and which rests on an upper limit?

A pair (candidate, neutron star with a period within a factor 2) is decided if the neutron star was measured and the candidate, or its upper limit, is
fainter. It is open if the neutron star has only an upper limit. Then the neutron star near 7.1 h, which is an upper limit in the compilation of 2008 and measured
in that of 2014, from its own paper (Cackett et al. 2008, Table 1, MXB 1659-29). Last: independent errors of all luminosities (distances).
Reads results/quiescence.json, variations_quiescence.json, verdict.json, classes.csv; writes results/quiescence_pairs.json. Usage: python -I code/quiescence_pairs.py   (about 2 s)
"""
import csv, json
from pathlib import Path
import numpy as np
from scipy.integrate import quad

R = Path(__file__).resolve().parent.parent / "results"
J = lambda n: json.loads((R / (n + ".json")).read_text())
Q8, V, VER = J("quiescence"), J("variations_quiescence"), J("verdict")
cls = {r["object"]: r["class_L_M"] for r in csv.DictReader(open(R / "classes.csv", newline=""))}
FAR = {"Swift J1357.2-0933": 2 * np.log10(6.3 / 1.5), "MAXI J1659-152": 2 * np.log10(8.5 / 6)}      # largest distance named in the 2014 paper
N8, B8 = Q8["neutron_stars"], Q8["candidates"]; N14, B14 = V["neutron_stars_2014"], V["candidates_2014"]


def pairs(B, N, w=2.0, far=False):
    out = {}
    for b in B:
        y = b["log10_L"] + (FAR.get(b["object"], 0) if far else 0); near = [n for n in N if 1 / w <= n["P_h"] / b["P_h"] <= w]
        if not near: continue
        out[b["object"]] = {"measured": sum(not n["upper_limit"] for n in near), "fainter": sum(not n["upper_limit"] and y < n["log10_L"] for n in near), "open": [n["P_h"] for n in near if n["upper_limit"]], "candidate_is_limit": b["upper_limit"]}
    return out


def tally(p):
    a = [n for n, r in p.items() if r["measured"] and r["fainter"] == r["measured"]]; s = [n for n in a if not p[n]["open"]]; h = lambda x: sum(cls[n][0] in "12" for n in x)
    return {"compared": len(p), "fainter_than_every_measured": len(a), "heavy": h(a), "of_these_no_open_pair": len(s), "no_open_pair_heavy": h(s), "names_no_open_pair": s, "pairs": sum(r["measured"] + len(r["open"]) for r in p.values()), "pairs_decided": sum(r["fainter"] for r in p.values()), "pairs_open": sum(len(r["open"]) for r in p.values()), "open_periods": sorted({x for r in p.values() for x in r["open"]})}


p8, p14 = pairs(B8, N8), pairs(B14, N14)
p14far = pairs(B14, N14, far=True)
only8 = [b for b in B8 if b["object"] not in {x["object"] for x in B14}]
rest = pairs(only8, N14)                                                                             # XTE J1650-500 and XTE J1550-564 against the neutron stars of 2014
T = {"2008": tally(p8), "2014": tally(p14), "2014, largest distances": tally(p14far), "only in 2008, against neutron stars of 2014": tally(rest)}
b1, b3 = set(VER["objects_with_horizon_evidence"]["B1"]), set(VER["objects_with_horizon_evidence"]["B3"])
strict = b1 | b3 | set(T["2008"]["names_no_open_pair"]); strict_both = strict | set(T["2014"]["names_no_open_pair"])
# the period of Swift J1357.2-0933 is 2.8 +- 0.3 h
sw = {P: pairs([dict(next(b for b in B14 if b["object"].startswith("Swift J1357")), P_h=P)], N14, far=True) for P in (2.5, 2.8, 3.1)}
# MXB 1659-29: lowest printed bolometric flux 1.5e-14 erg/cm2/s (nsa, 10 kpc); share in 0.5 to 10 keV from the fitted black body of 0.140 keV with 1.3e-14
D = 3.0857e22; pl = lambda a, b: quad(lambda x: x**3 / np.expm1(x), a, b)[0] / (np.pi**4 / 15); lg = lambda F, d=1.: float(np.log10(4 * np.pi * (d * D)**2 * F))
top = max(b["log10_L"] for b in B8 if N8[4]["P_h"] in p8.get(b["object"], {"open": []})["open"])
share = pl(.5 / .140, 10 / .140)
mxb = {"log10_L_bol_lowest_10kpc": lg(1.5e-14), "share_0.5_to_10_keV": share, "log10_L_0.5_10_lowest_10kpc": lg(1.3e-14 * share), "log10_L_0.5_10_highest_10kpc": lg(29e-14 * pl(.5 / .300, 10 / .300)), "brightest_candidate_compared": top, "distance_kpc_at_which_equal": float(10 * 10**((top - lg(1.3e-14 * share)) / 2))}
# independent errors of every luminosity, 13 candidates against every measured neutron star
U = {b["object"]: dict(b) for b in B8}; U.update({b["object"]: dict(b) for b in B14})
for n, b in U.items(): b["log10_L"] = max(q["log10_L"] for q in B8 + B14 if q["object"] == n) + FAR.get(n, 0)
NS = [n for n in N14 if not n["upper_limit"]]; U = {n: b for n, b in U.items() if any(.5 <= s["P_h"] / b["P_h"] <= 2 for s in NS)}
rng = np.random.default_rng(14); err = {}
for s in (.1, .2, .3):
    en = rng.normal(0, s, (100_000, len(NS))); k = np.zeros(100_000)
    for b in U.values():
        i = [j for j, n in enumerate(NS) if .5 <= n["P_h"] / b["P_h"] <= 2]; k += b["log10_L"] + rng.normal(0, s, 100_000) < (np.array([NS[j]["log10_L"] for j in i]) + en[:, i]).min(1)
    err[str(s)] = {"mean_fainter": float(k.mean()), "p05": float(np.percentile(k, 5)), "of": len(U)}
out = {"tally": T, "pairs_2008": p8, "pairs_2014": p14, "any_evidence_2008_no_open_pair": {"objects": len(strict), "names": sorted(strict)}, "any_evidence_both_no_open_pair": len(strict_both), "S1_recalculated": {"needed": 10, "2008_no_open_pair": T["2008"]["of_these_no_open_pair"], "2014_no_open_pair": T["2014"]["of_these_no_open_pair"]}, "swift_j1357_period": {str(k): v for k, v in sw.items()}, "mxb_1659": mxb, "independent_errors_dex": err}
(R / "quiescence_pairs.json").write_text(json.dumps(out, indent=1, default=lambda v: v.item()))
for k, v in T.items(): print(k, v)
print(len(strict), sw, mxb, err, sep="\n")
