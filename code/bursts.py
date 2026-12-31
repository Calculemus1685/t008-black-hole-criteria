"""How many X-ray bursts should the candidates have shown if they had a surface like a neutron star?

1. Published numbers (Tournear et al. 2003, Remillard et al. 2006) recomputed from their own counts.
2. Own estimate. Each RXTE pointing gets the all-sky-monitor rate of its day; rate -> flux with the Crab
   -> L / L_Edd with distance and mass (L_Edd = 1.3e38 erg/s per solar mass, as in both papers).
   Expected bursts = sum of exposure x burst rate at that L / L_Edd, with two measured rates:
   A  Fig. 16 of astro-ph/0608259 (neutron stars chosen because they burst), read from the vector figure;
   B  neutron stars chosen by fast oscillations, not by bursts (Tournear): 19 bursts in 1122 ks, one mean
      rate for log(L/L_Edd) from -2.5 to 0, the range of their Fig. 3.
   Exposure is scaled to the time in which a published search found no burst.
3. Test of the method on 13 neutron stars whose bursts were counted.
Writes results/bursts.json and results/burst_objects.csv. Usage: python -I code/bursts.py   (about 20 s)
"""
import csv, json, re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.io.votable import parse_single_table
from astropy.time import Time
from scipy.stats import norm, poisson

ROOT = Path(__file__).resolve().parent.parent
RAW, R = ROOT / "data" / "raw", ROOT / "results"
SRC = json.loads((ROOT / "data" / "burst_sources.json").read_text())["sources"]
CRAB_FLUX = 2.8e-8          # erg/cm2/s, 2-10 keV, Tournear et al. 2003 section 3.1
BOL = 2.0                   # total over 2-10 keV; varied by a factor 2 both ways
KPC = 3.0857e21


def daily(asm):
    """Weighted daily means of the sum band: MJD, rate, error."""
    with fits.open(RAW / "xte" / f"{asm}.lc", memmap=False) as h:
        t = next(x for x in h[1:] if "RATE" in x.columns.names); d = t.data
        mjd = d["TIME"] + t.header["MJDREFI"] + t.header.get("MJDREFF", 0)
        band = np.char.strip(d["BAND"].astype(str)) if "BAND" in t.columns.names else None
        rate, err = d["RATE"].astype(float), d["ERROR"].astype(float)
    ok = np.isfinite(rate) & np.isfinite(err) & (err > 0)
    if band is not None:
        names, n = np.unique(band, return_counts=True)
        if len(names) > 1:
            raise SystemExit(f"{asm}: bands {names}")
    day = np.floor(mjd[ok]).astype(int); w = err[ok]**-2
    u, k = np.unique(day, return_inverse=True)
    sw = np.bincount(k, w)
    return u, np.bincount(k, w * rate[ok]) / sw, sw**-0.5


def rate_curve():
    """Burst rate per hour against persistent flux / Eddington flux, H-rich sample, upper panel of Fig. 16."""
    t = (RAW / "g08/f16.eps").read_text(encoding="latin1")
    st, cur, paths, x, y = [], [], [], 0, 0
    for k in re.findall(r"\[[^\]]*\]|\S+", t[t.index("%%EndPageSetup"):]):
        if re.fullmatch(r"-?\d+(\.\d+)?", k):
            st.append(float(k)); continue
        if k == "M": x, y = st[-2:]; cur = [(x, y)]
        elif k == "R": x += st[-2]; y += st[-1]; cur.append((x, y))
        elif k == "P": x, y = st[-2:]; cur.append((x, y))
        elif k == "D":
            if len(cur) > 1: paths.append(cur)
            cur = [(x, y)]
        st = []
    p = next(q for q in paths if len(q) == 20 and q[0] == (2331.0, 13607.0))
    X = lambda v: 0.01 * 10**((v - 5701) / 5596)          # ticks 0.01 at 5701, 0.1 at 11297
    Y = lambda v: 0.1 * 10**((v - 14653) / 3636)          # ticks 0.1 at 14653, 1 at 18289
    return [(X(a[0]), X(b[0]), Y(a[1])) for a, b in zip(p, p[1:]) if a[1] == b[1] and b[0] > a[0]]


def one(job):
    s, crab = job
    u, r, e = daily(s["asm"])
    tab = parse_single_table(RAW / "xte" / f"{s['asm']}.vot").to_table()
    t, ex = np.array(tab["time"], float), np.array(tab["exposure"], float)
    ok = np.isfinite(t) & np.isfinite(ex) & (ex > 0) & (t < Time(s["until"]).mjd)
    t, ex = t[ok], ex[ok]
    i = np.clip(np.searchsorted(u, np.floor(t)), 1, len(u) - 1)
    i = np.where(np.abs(u[i - 1] - np.floor(t)) < np.abs(u[i] - np.floor(t)), i - 1, i)
    near = np.abs(u[i] - np.floor(t)) <= 1
    seen = near & (r[i] > 3 * e[i])
    lum = 4 * np.pi * (s["d_kpc"] * KPC)**2 * np.maximum(r[i], 0) / crab * CRAB_FLUX * BOL
    x = np.where(seen, lum / (1.3e38 * s["M"]), 0.0)
    return s["object"], x, ex / 1e3, float(ex[~near].sum() / ex.sum()), float(ex[seen].sum() / ex.sum())


if __name__ == "__main__":
    curve = rate_curve()
    u, r, e = daily("crab"); crab = float(np.median(r))
    todo = [s for s in SRC if s["kind"] != "calibration"]
    with ProcessPoolExecutor(8) as ex:
        obs = {o[0]: o[1:] for o in ex.map(one, [(s, crab) for s in todo])}
    RB = 19 / 1122e3 * 3600                                # per hour

    def expect(name, fac=1.0):
        s = next(q for q in todo if q["object"] == name); x, ks = obs[name][0] * fac, obs[name][1]
        tot = s.get("no_burst_ks") or s["exposure_ks"]
        k = tot / ks.sum()
        k = min(k, 1.0) if s["kind"] == "candidate" else k
        a = sum(rt * ks[(x >= lo) & (x < hi)].sum() for lo, hi, rt in curve) * k / 3.6
        inb = (x >= 10**-2.5) & (x <= 1.0)
        return a, RB * ks[inb].sum() * k / 3.6, ks[inb].sum() * k, ks.sum(), k

    # 1. published
    pub = {"tournear_rate_ns": 19 / 1122e3, "tournear_limit_bh": -np.log(0.05) / 6081e3, "tournear_rate_ns_range": 19 / 464e3,
           "tournear_limit_bh_range": -np.log(0.05) / 1512e3, "tournear_expected_all": 19 / 1122 * 6081, "tournear_expected_range": 19 / 464 * 1512,
           "remillard_rate_ns": 135 / 3.7e6, "remillard_expected_from_chance_2e-7": -np.log(2e-7), "remillard_expected_from_chance_3e-13": -np.log(3e-13)}
    pub["tournear_chance_all_with_count_error"] = float((1 + 6081 / 1122)**-19.5)   # 19 bursts themselves uncertain (Gamma prior 1/2)
    rows = []
    for s in todo:
        a, b, ks_in, ks_x, k = expect(s["object"])
        row = {"object": s["object"], "kind": s["kind"], "searched_ks": s.get("no_burst_ks") or s["exposure_ks"], "listed_ks": round(ks_x, 1), "scale": round(k, 3),
               "ks_at_-2.5_to_0": round(ks_in, 1), "share_without_monitor_data": round(obs[s["object"]][2], 3),
               "seen": 0 if s["kind"] == "candidate" else s["bursts"], "expected_A": round(a, 2), "expected_B": round(b, 2)}
        for f in (0.5, 2.0):
            aa, bb = expect(s["object"], f)[:2]
            row[f"expected_A_L_x{f}"], row[f"expected_B_L_x{f}"] = round(aa, 2), round(bb, 2)
        if s["kind"] == "candidate":
            row["meets_B1_A"], row["meets_B1_B"] = a >= 3, b >= 3
        rows.append(row)
    keys = list(dict.fromkeys(k for x in rows for k in x))
    with open(R / "burst_objects.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, keys, restval=""); w.writeheader(); w.writerows(rows)
    bh, ns = [x for x in rows if x["kind"] == "candidate"], [x for x in rows if x["kind"] != "candidate"]
    lr = np.array([np.log10(max(x["seen"], 0.5) / x["expected_A"]) for x in ns if x["expected_A"] > 0])
    out = {"published": pub, "crab_counts": crab, "rate_curve_per_hour": curve, "rate_B_per_hour": RB,
           "candidates": {"n": len(bh), "expected_A": sum(x["expected_A"] for x in bh), "expected_B": sum(x["expected_B"] for x in bh), "seen": 0,
                          "meet_A": sum(x["meets_B1_A"] for x in bh), "meet_B": sum(x["meets_B1_B"] for x in bh),
                          **{f"meet_{c}_L_x{f}": sum(x[f"expected_{c}_L_x{f}"] >= 3 for x in bh) for c in "AB" for f in (0.5, 2.0)}},
           "test_neutron_stars": {"n": len(ns), "seen": sum(x["seen"] for x in ns), "expected_A": sum(x["expected_A"] for x in ns),
                                  "expected_B": sum(x["expected_B"] for x in ns), "log10_seen_over_A_mean": float(lr.mean()), "log10_seen_over_A_sd": float(lr.std(ddof=1))}}
    (R / "bursts.json").write_text(json.dumps(out, indent=1, default=lambda v: v.item()))
    print("crab", crab, "curve", [tuple(round(v, 4) for v in c) for c in curve])
    print({k: float(f"{v:.3g}") for k, v in pub.items()})
    for x in rows: print(*[f"{k}={v}" for k, v in x.items() if k not in ("kind",)])
    print(json.dumps({k: out[k] for k in ("candidates", "test_neutron_stars")}, indent=0, default=lambda v: v.item()))
