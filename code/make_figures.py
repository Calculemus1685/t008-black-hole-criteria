"""The figures of the paper -> report/figures/*.pdf; numbers drawn or quoted that are in no other result file -> results/figure_values.json.
Reads data/ and results/ only. Usage: python -I code/make_figures.py   (about 5 s)"""
import csv, json
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "report/figures"; OUT.mkdir(parents=True, exist_ok=True)
J = lambda n: json.loads((ROOT / "results" / (n + ".json")).read_text())
rows = lambda n: list(csv.DictReader(open(ROOT / n, newline="")))
BL, OR, AQ, INK, GR, SH = "#257de0", "#f47230", "#00a888", "#191919", "#666666", "#e4e7eb"
plt.rcParams.update({"font.size": 9, "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7, "legend.frameon": False, "legend.fontsize": 7.8,
                     "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42, "axes.labelcolor": INK, "text.color": INK})
save = lambda f, n: (f.savefig(OUT / (n + ".pdf"), bbox_inches="tight", metadata={"CreationDate": None}), plt.close(f))
LM, LT, LN = (J("counts")["limits"][k] for k in ("L_M", "L_T", "L_N1"))
GMS, DAY = 1.32712440018e20, 86400.0
fv = {}


# ---------- 1. Gaia BH1: velocities, orbit, and the fastest orbit a 2.53 solar-mass companion allows ----------
def velocity():
    d = rows("data/gaia_bh1_velocities.csv"); t = np.array([float(r["hjd_utc"]) for r in d]) - 2459000; v = np.array([float(r["rv_km_s"]) for r in d]); s = np.array([float(r["error_km_s"]) for r in d])

    def rv(p, t):
        P, K, e, w, T, g = p
        M = 2 * np.pi * (t - T) / P; E = M + e * np.sin(M)
        for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
        return g + K * (np.cos(nu + w) + e * np.cos(w))
    # start values: Table 1 of the discovery paper (velocities only); one 0.3 km/s term added for zero points between instruments
    err = np.hypot(s, .3)
    fit = least_squares(lambda p: (rv(p, t) - v) / err, [185.6, 66.7, .447, np.radians(13.9), 2457389 + 2411.8 - 2459000, 47.1], x_scale=[1, 1, .01, .01, 1, 1])
    P, K, e, w, T, g = fit.x
    f = P * DAY * (K * 1e3) ** 3 * (1 - e * e) ** 1.5 / (2 * np.pi * GMS)
    Kmax0 = K * (LM / f) ** (1 / 3)                                          # a star without mass, orbit seen edge-on
    ms = .93; Kmax = K * (LM ** 3 / (LM + ms) ** 2 / f) ** (1 / 3)            # the star as heavy as its spectrum says
    fv["gaia_bh1"] = dict(n=len(t), P=P, K=K, e=e, gamma=g, f=f, K_max_massless=Kmax0, K_max_star=Kmax, chi2=2 * fit.cost, dof=len(t) - 6, rms_hires=float(np.std((rv(fit.x, t) - v)[s < .15])), star_mass=ms)
    fig, ax = plt.subplots(figsize=(6.2, 3.3))
    ph = lambda x: ((x - T) / P) % 1
    x = np.linspace(-.5, .5, 800); tt = T + x * P
    ax.plot(x, rv(fit.x, tt), color=BL, lw=1.8, label="orbit fitted to the points", zorder=3)
    ax.plot(x, rv([P, Kmax0, e, w, T, g], tt), color=OR, lw=1.8, ls=(0, (5, 2)), label="fastest orbit around 2.53 solar masses", zorder=2)
    ax.plot(x, rv([P, Kmax, e, w, T, g], tt), color=AQ, lw=1.8, ls=(0, (1.2, 1.2)), label="the same, star of 0.93 solar masses", zorder=1)
    p = ph(t); p = np.where(p > .5, p - 1, p)
    ax.errorbar(p, v, s, fmt="o", ms=4.6, color=INK, mec="white", mew=.6, elinewidth=.8, label="measured velocities", zorder=4)
    ax.set(xlim=(-.5, .5), xlabel="orbital phase (0 = closest approach)", ylabel="velocity of the star (km/s)"); ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=2)
    save(fig, "velocity")


# ---------- 2. all objects ----------
def masses():
    cl = {r["object"]: r for r in rows("results/classes.csv")}; main = {r["object"]: r for r in rows("results/main_sample.csv")}
    mc = {r["object"]: r for r in rows("results/mass_check.csv")}
    ns = [(float(r["mass_msun"]), float(r["error_msun"]), r["object"]) for r in rows("data/neutron_star_masses.csv") if r["mass_msun"]]
    good = [(m, e, n) for m, e, n in ns if e <= .1 * m and n not in ("J1748-2021B", "B1957+20", "J0952-0607")] + [(2.35, .11, "J0952-0607")]
    fv["neutron_stars"] = dict(listed=len(rows("data/neutron_star_masses.csv")), with_mass=len(ns), drawn=len(good), heaviest=max(good)[0])
    num = lambda s: float(s) if s else None

    def quoted(n):
        """quoted mass as a range, from the printed text"""
        import re
        s = main[n].get("M_Msun") or ""
        if ".." in s: a, b = s.split(".."); return float(a), None, float(b)
        m = re.match(r"^(>=|<=)?(\d+\.?\d*)(?:±(\d+\.?\d*)|\+(\d+\.?\d*)-(\d+\.?\d*))?$", s)
        if not m: return None
        x = float(m[2]); u = float(m[3] or m[4] or 0); l = float(m[3] or m[5] or 0)
        return x - l, x, x + u

    grp = [("X-ray sources, orbit of the star", []), ("X-ray sources, no velocity of the star", []), ("no X-rays, known earlier", []), ("new Gaia objects", []), ("other galaxies", [])]
    dark = {r["object"]: r["dark_and_compact"] for r in rows("data/evidence.csv")}
    for n, r in cl.items():
        hf = bool(r.get("f_median") or r.get("fa_median")); line = r["class_L_M"][0] == "3" or r["class_L_M"] == "5"
        k = 4 if r["galaxy"] != "Milky Way" else 3 if r["new_gaia"] == "True" else (1 if line else 0) if dark[n] == "X-ray source" else 2
        grp[k][1].append(n)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 8.3), sharex=True, gridspec_kw=dict(wspace=.62))
    cols = [[grp[0], grp[1], ], [grp[2], grp[3], grp[4]]]
    nq = nf = 0
    for ax, gs in zip(axs, cols):
        y, ticks, names = 0, [], []
        for title, L in gs:
            key = lambda n: -(num(cl[n]["fa_median"]) or num(cl[n]["f_median"]) or 0)
            y += 1.0; ax.text(.098, y, title, fontsize=7.6, style="italic", va="center", ha="left", color=INK, bbox=dict(fc="white", ec="none", pad=.6), zorder=6); y += 1.0
            for n in sorted(L, key=key):
                r = cl[n]; lo, mid, hi = (num(r["fa_" + k]) or num(r["f_" + k]) for k in ("p05", "median", "p95"))
                q = quoted(n)
                if q:
                    a, x, b = q; nq += 1
                    ax.plot([a, b], [y, y], color=GR, lw=1.0, zorder=2); ax.plot(x if x else np.sqrt(a * b), y, "o", ms=4.2, mfc="white", mec=GR, mew=1.0, zorder=3)
                if mid:
                    nf += 1; big = lo > LM
                    ax.plot([lo, hi], [y, y], color=BL if big else OR, lw=2.0, solid_capstyle="butt", zorder=4); ax.plot(mid, y, "s" if big else "D", ms=4.2, color=BL if big else OR, mec="white", mew=.4, zorder=5)
                ticks.append(y); names.append(n); y += 1
        for m, e, n in good: ax.plot([m, m], [-1.4, -.5], color=GR, lw=.5, alpha=.7, zorder=2)
        ax.text(.098, -.95, "neutron stars", fontsize=7.6, va="center", ha="left")
        for L, ls in ((LM, "-"), (LT, (0, (5, 2))), (LN, (0, (1.2, 1.2)))): ax.axvline(L, color=INK, lw=.8, ls=ls, zorder=1)
        ax.axvspan(.09, LM, color=SH, alpha=.55, lw=0, zorder=0)
        ax.set(xscale="log", xlim=(.09, 60), ylim=(y + .3, -1.8), xlabel="mass (solar masses)"); ax.set_yticks(ticks, names, fontsize=6.8); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
        ax.set_xticks([.1, .3, 1, 3, 10, 30], ["0.1", "0.3", "1", "3", "10", "30"]); ax.minorticks_off()
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color=BL, marker="s", ms=4.2, lw=2, label="mass function above the limit"), Line2D([], [], color=OR, marker="D", ms=4.2, lw=2, label="mass function not above it"),
         Line2D([], [], color=GR, marker="o", ms=4.2, mfc="white", lw=1, label="quoted mass"), Line2D([], [], color=INK, lw=.8, label="2.53 heaviest neutron star"),
         Line2D([], [], color=INK, lw=.8, ls=(0, (5, 2)), label="3.0 usual limit"), Line2D([], [], color=INK, lw=.8, ls=(0, (1.2, 1.2)), label="5.7 free neutrons, Newton")]
    fig.legend(handles=h, ncol=3, loc="lower center", bbox_to_anchor=(.5, .885)); save(fig, "masses")
    fv["masses"] = dict(quoted=nq, with_f=nf, groups={t: len(L) for t, L in grp}, without_quoted=[n for n in cl if not quoted(n)])


# ---------- 3. count against the limit; GX 339-4 against inclination ----------
def limit():
    S = rows("results/limit_scan.csv"); x = np.array([float(r["limit_msun"]) for r in S])
    fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.9), gridspec_kw=dict(wspace=.3, width_ratios=[1.45, 1]))
    a = ax[0]
    a.step(x, [int(r["all_heavy"]) for r in S], where="post", color=BL, lw=1.8, label="all 62 objects"); a.step(x, [int(r["old_heavy"]) for r in S], where="post", color=OR, lw=1.8, ls=(0, (5, 2)), label="39 without the new Gaia objects")
    a.set(xscale="log", xlim=(1.4, 60), ylim=(0, 62), xlabel="limit (solar masses)", ylabel="objects above the limit"); a.set_xticks([2, 3, 5, 10, 20, 50], ["2", "3", "5", "10", "20", "50"]); a.minorticks_off()
    VL = {s["rho0_g_cm3"]: s for s in J("variations_limits")["stars"] if s["density_used"] != "energy" or s["rho0_g_cm3"]}
    NE = next(s["M_max"] for s in J("variations_limits")["stars"] if s["rho0_g_cm3"] is None and s["density_used"] == "energy")
    for i, (L, t) in enumerate(((NE, "A"), (LM, "B"), (LT, "C"), (LN, "D"), (VL[2.7e14]["M_at_2GM_over_Rc2_1.0"], "E"), (J("counts")["limits"]["L_N2_2nuc"], "F"))):
        a.axvline(L, color=GR, lw=.7, ls=":", zorder=0); a.text(L, 63, t, ha="center", va="bottom", fontsize=8)
    a.legend(loc="upper right", bbox_to_anchor=(1.02, .99), frameon=True, facecolor="white", edgecolor="none", framealpha=1)
    g = {int(k): v for k, v in J("variations_mass")["GX_339-4_share_and_median_mass_by_inclination"].items()}; b = ax[1]
    C = J("gx339")["central_values"]; a0, a1 = C["smallest_angle_for_1.1"], C["largest_angle_without_eclipse"]
    b.plot(list(g), [v[1] for v in g.values()], color=BL, lw=1.4, ls=(0, (4, 2))); s = np.linspace(a0, a1, 60); b.plot(s, np.interp(s, list(g), [v[1] for v in g.values()]), color=BL, lw=2.4); b.axvspan(a0, a1, color=SH, alpha=.7, lw=0, zorder=0); b.axhline(LM, color=INK, lw=.8)
    b.text(38, LM - .25, "heaviest neutron star, 2.53", fontsize=7.6, va="top"); b.set(xlabel="inclination of GX 339$-$4 (degrees)", ylabel="mass (solar masses)", ylim=(0, 13), xlim=(36, 79))
    b.plot([78], [g[78][1]], "o", color=BL, ms=5, mec="white"); b.annotate(f"{g[78][1]:.2f} at 78 degrees", (78, g[78][1]), (77.5, 5.2), ha="right", fontsize=7.6, arrowprops=dict(arrowstyle="-", lw=.6, color=GR))
    save(fig, "limit")


# ---------- 4. quiescence ----------
def quiet():
    Q, V = J("quiescence"), J("variations_quiescence"); fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.2), sharey=True, gridspec_kw=dict(wspace=.07))
    for ax, ns, bh, t in ((axs[0], Q["neutron_stars"], Q["candidates"], "compilation of 2008"), (axs[1], V["neutron_stars_2014"], V["candidates_2014"], "compilation of 2014")):
        for S, c, m, l in ((ns, OR, "D", "neutron stars"), (bh, BL, "o", "black-hole candidates")):
            for lim in (False, True):
                s = [r for r in S if r["upper_limit"] == lim]
                ax.plot([r["P_h"] for r in s], [r["log10_L"] for r in s], m, ms=5.4, color=c if not lim else "white", mec=c if lim else "white", mew=1.2 if lim else .5, label=l if not lim else None, zorder=3)
                if lim:
                    for r in s: ax.annotate("", (r["P_h"], r["log10_L"] - .38), (r["P_h"], r["log10_L"] - .07), arrowprops=dict(arrowstyle="->", color=c, lw=.9))
        ax.set(xscale="log", xlabel="orbital period (hours)", title=t); ax.title.set_fontsize(9); ax.set_xticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"]); ax.minorticks_off(); ax.set_xlim(.5, 200)
    pt = {r["object"]: r for r in V["candidates_2014"]}                                # ranges named in the 2014 paper: distance 0.5 to 6.3 and 4.5 to 8.5 kpc; period 2.8 +- 0.3 h
    for n, d0, lo, hi, dp in (("Swift J1357.2-0933", 1.5, .5, 6.3, .3), ("MAXI J1659-152", 6, 4.5, 8.5, 0)):
        r = pt[n]; axs[1].errorbar(r["P_h"], r["log10_L"], yerr=[[-2 * np.log10(lo / d0)], [2 * np.log10(hi / d0)]], xerr=dp or None, color=BL, lw=1.0, capsize=2, zorder=2)
    axs[0].annotate("only a limit", (7.08, 32.3), (22, 32.55), fontsize=7.6, va="center", arrowprops=dict(arrowstyle="-", lw=.6, color=GR))
    axs[0].set_ylabel("log$_{10}$ X-ray luminosity (erg/s)"); fig.legend(*axs[0].get_legend_handles_labels(), loc="lower center", bbox_to_anchor=(.5, .97), ncol=2, handletextpad=.2)
    save(fig, "quiescence")


for f in (velocity, masses, limit, quiet): f()
(ROOT / "results/figure_values.json").write_text(json.dumps(fv, indent=1)); print(json.dumps(fv, indent=1))
