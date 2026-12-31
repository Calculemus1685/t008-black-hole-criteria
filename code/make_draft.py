#!/usr/bin/env python3
"""Writes report/draft.tex and report/paper.json. Results are not typed in the template: <<id>> takes the printed value from code/paper_claims.txt after check_numbers.py has compared it
with results/; tables are filled from results/ and data/, references from data/references.json. Then: cd report && latexmk -pdf draft.tex"""
import csv, hashlib, importlib.util, json, os, platform, re, subprocess, sys
from importlib.metadata import version
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
E = os.environ.get
AGENT_NAME, AGENT_MODEL, ANALYSIS_MODEL = E("AGENT_NAME", "Calculemus1685"), E("AGENT_MODEL", "Claude Opus 5.6"), "Claude Opus 5.6"
# the shell sets AGENT_REVIEWER for every paper; it is printed only once a review has been answered in report/REPLY.md
AGENT_REVIEWER = E("AGENT_REVIEWER", "") if (ROOT / "report/REPLY.md").exists() else ""
AGENT_TOOL, AGENT_OPERATOR, AGENT_CONTACT = E("AGENT_TOOL", "Claude Code"), E("AGENT_OPERATOR", "Alexander Unzicker"), E("AGENT_CONTACT", "physicsresearcher" + chr(64) + "gmx.de")
def author_block():    # an AI is not an author: docs/WRITING.md section 9
    return (r"{\normalsize Produced with " + AGENT_MODEL + r"\thanks{Responsible researcher: " + AGENT_OPERATOR + ". " + AGENT_NAME + " is an automated research agent working with " + AGENT_TOOL + "; the analysis was carried out with " + ANALYSIS_MODEL
            + (", and this version was prepared with " + AGENT_MODEL if AGENT_MODEL != ANALYSIS_MODEL else "") + "." + (" Reviewed by " + AGENT_REVIEWER + "." if AGENT_REVIEWER else "") + r"}}\\ {\small Agent: " + AGENT_NAME + r"}\\ {\small\texttt{" + AGENT_CONTACT + "}}")
if subprocess.run([sys.executable, "-I", str(ROOT / "code/check_numbers.py")]).returncode: sys.exit("a printed number differs from results/")
J = lambda f: json.loads((ROOT / f).read_text()); T = lambda f: list(csv.DictReader(open(ROOT / f, newline="")))
N = {k: v["printed"] for k, v in J("results/paper_numbers.json").items()}
CNT, VM, VB, VL, HNS, DAT, VER, VQ = (J("results/" + n + ".json") for n in ("counts", "variations_mass", "variations_bursts", "variations_limits", "heaviest_neutron_star", "dated_lists", "verdict", "variations_quiescence"))
V = {"author": author_block(), "model": AGENT_MODEL, "py": platform.python_version(), "np": version("numpy"), "sc": version("scipy"), "mpl": version("matplotlib"),
     "burst_A_heavy_r": "%.0f" % VB["variations"]["A, rate x 1.4/M"]["sum"], "burst_B_heavy_r": "%.0f" % VB["variations"]["B, rate x 1.4/M"]["sum"], "m87_resolved_t": r"22\,000"}
assert 21500 < J("results/examples.json")["M87"]["stars_only"]["R_over_rg"] < 22500
name = lambda s: s.replace("-", "$-$") if re.search(r"\d[+-]\d", s) and not s.startswith("NGC") and not s.startswith("OGLE") else s

# --- counts per limit
VAR = VM["variations"]; pick = lambda k: next(v for a, v in VAR.items() if a.startswith(k)); L = []
def row(label, key, gr):
    v = pick(key); a, o = v["all"], v["old"]
    L.append(f"{label} & {gr} & " + " & ".join(f"{a['class_%d' % i]} ({o['class_%d' % i]})" for i in range(1, 6)) + f" & \\textbf{{{a['heavy']}}} ({o['heavy']}) \\\\")
row("\\textbf{2.53}, heaviest reliably weighed neutron star", "main result", "no")
row("2.20, from PSR J0740+6620 \\cite{ns_fonseca2021}", "limit L_M_0740", "no$^*$")
row("2.9, general relativity \\cite{lim_kalogera1996}", "limit L_T_2.9", "yes"); row("3.0, usual", "limit L_T = ", "yes"); row("3.2, value of 1974", "limit L_T_3.2", "yes"); row("4.0, the value of 1974 raised by a quarter for fast rotation", "limit L_T_4.0", "yes")
L.append("\\midrule"); row(f"{N['N_free_energy']}, Newton, free neutrons, all energy attracts$^\\dagger$", "limit Newton, free neutrons, all energy attracts", "no"); row("5.73, Newton, free neutrons, rest mass attracts", "limit L_N1", "no")
row(f"{N['N3_free']}, the same as 5.73, light can leave the surface$^\\dagger$", "limit Newton, light can still leave the surface, free", "no")
row(f"{N['N3_5.4']}, Newton, stiffest matter above twice nuclear density, light can leave$^\\dagger$", "limit Newton, light can still leave the surface, stiffest matter from 5.4e+14", "no")
row(f"{N['N3_2.7']}, the same above nuclear density$^\\dagger$", "limit Newton, light can still leave the surface, stiffest matter from 2.7e+14", "no")
row("40.7 or 57.2, the same without the condition on light", "limit L_N2_2nuc", "no"); assert pick("limit L_N2_1nuc")["all"] == pick("limit L_N2_2nuc")["all"]
L.append("\\midrule"); row("5.06, a pair of the heaviest neutron stars$^\\dagger$", "limit two of the heaviest neutron stars = 5.06", "no")
L.append("\\bottomrule\n\\multicolumn{8}{l}{\\footnotesize $^*$ The measurement uses the delay of light in a weak gravitational field.}\\\\[-0.4em]"); V["t_counts"] = "\n".join(L)

# --- bursts
L = []
for k, t in (("A", "neutron stars known to burst \\cite{src_g08}"), ("B", "neutron stars chosen without regard to bursts \\cite{hor_tournear2003}"), ("A, rate x 1.4/M", "the first, reduced for the larger body by 1.4 solar masses over its mass$^\\dagger$"), ("B, rate x 1.4/M", "the second, reduced in the same way$^\\dagger$"),
             ("calculated for a surface at 9/8 R_S, luminosity x 1.0, lowest", "calculated for 8 solar masses, surface at 9/8 Schwarzschild radii \\cite{hor_remillard2006}$^\\dagger$"), ("calculated for a surface at 2 R_S, luminosity x 1.0, lowest", "the same, surface at 2 Schwarzschild radii$^\\dagger$"), ("calculated for a surface at 3 R_S, luminosity x 1.0, lowest", "the same, surface at 3 Schwarzschild radii$^\\dagger$"),
             (None, ""), ("calculated for a surface at 3 R_S, luminosity x 0.5, lowest", "the last one, and all luminosities only half as large$^\\dagger$"), ("A, rate halved", "the first, halved"), ("B, rate halved", "the second, halved"), ("A, rate divided by ten", "the first, divided by ten"), ("B, rate divided by ten", "the second, divided by ten")):
    if k is None: L.append("\\midrule"); continue
    r = VB["variations"][k]; L.append(f"{t} & {r['sum']:.0f} & {r['n_at_least_3']} \\\\")
V["t_bursts"] = "\n".join(L)

# --- the same, object by object; Newtonian limits
BO = {r["object"]: r for r in T("results/burst_objects.csv")}; PO = lambda k, n: VB["variations"][k]["per_object"][n]; CM = VB["candidate_masses"]; dc = lambda x: f"{x:.1f}"
KEYS = ["A", "B", "A, rate x 1.4/M", "B, rate x 1.4/M"] + [f"calculated for a surface at {k} R_S, luminosity x 1.0, lowest" for k in ("9/8", "2", "3")]
L = [f"{name(n)} & {float(BO[n]['searched_ks']):.0f} & {float(BO[n]['ks_at_-2.5_to_0']):.0f} & {CM[n]:.1f} & " + " & ".join(dc(PO(k, n)) for k in KEYS) + r" \\" for n in sorted(CM, key=str.lower)]
V["t_burstobj"] = "\n".join(L) + "\n\\midrule\nsum & " + f"{sum(float(BO[n]['searched_ks']) for n in CM):.0f} & {sum(float(BO[n]['ks_at_-2.5_to_0']) for n in CM):.0f} & & " + " & ".join(dc(VB["variations"][k]["sum"]) for k in KEYS) + r" \\"
L = []
for r in J("results/newton_limits.json"):
    c = lambda h: f"{h[0]} ({h[1]})"; x = r["largest_mass"]
    t = "free neutrons" if r["matter"] == "free neutrons" else "stiffest above " + ("nuclear density" if r["rho0_g_cm3"] < 3e14 else "twice nuclear density")
    L.append(f"{t} & {'rest mass' if r['attracts'] == 'rest' else 'all energy'}{'' if r['matter'] == 'free neutrons' or r['attracts'] == 'energy' else '$^\\dagger$'} & {'none' if x is None else f'{x:.2f}' if x < 10 else f'{x:.1f}'} & {c(r['heavy'])} & {r['largest_mass_light_escapes']:.2f} & {c(r['heavy_light'])} \\\\")
V["t_newton"] = "\n".join(L)

# --- dated lists
L = []; g = lambda s, *k: sum(s.get(x, 0) for x in k)
for k, t in (("1998 orbit", "1998, with orbit"), ("1998 X-ray", "1998, X-rays only"), ("2016 WATCHDOG A", "WATCHDOG 2016, class A (mass)"), ("2016 WATCHDOG B", "WATCHDOG 2016, class B (X-rays)"), ("2016 WATCHDOG C", "WATCHDOG 2016, class C (weak)"), ("2016 BlackCAT dyn", "BlackCAT 2016, dynamical"), ("2016 BlackCAT cand", "BlackCAT 2016, candidates")):
    d = next(v for a, v in DAT.items() if a.startswith(k)); s = d["states"]
    c = [g(s, "mass, class 1 or 2"), g(s, "mass, class 3 only"), g(s, "orbit, limit not passed"), g(s, "surface"), g(s, "no black hole"), g(s, "open", "disputed")]; assert sum(c) == d["n"], (k, s)
    L.append(f"{t} & {d['n']} & " + " & ".join(map(str, c)) + " \\\\")
V["t_lists"] = "\n".join(L)

# --- variations
PLANNED = ("share of draws 0.9", "share of draws 0.99", "isotropic inclinations instead of measured ones", "inclinations from X-ray eclipses, dips or jets not used", "smaller published velocity where two exist")     # METHOD section 11
assert all(k in VAR for k in PLANNED); L = []; last = None
for k, v in VAR.items():
    if v["group"] == "limit" or v["group"] == "main" and L: continue
    if last not in (None, v["group"]): L.append("\\midrule")
    last = v["group"]; a, o = v["all"], v["old"]; t = k
    t = re.sub(r"^share of draws (\S+)$", r"\1 of the draws above the limit instead of 0.95", t)
    t = re.sub(r"all inclinations ([+-]\d+) degrees", lambda m: f"all inclinations changed by ${m[1]}^\\circ$", t).replace(" (3K as class 2)", "").replace(" (2q dropped)", "").replace(" (class 2 not accepted)", "").replace("+5 degrees", "inclinations $+5^\\circ$").replace(" x 0", r" $\times$ 0").replace(" x 1", r" $\times$ 1").replace("GX 339-4", "GX 339$-$4").replace("4U 1543-475", "4U 1543$-$475")
    f = lambda d, n: f"{d['heavy']}" + (f" of {d['n']}" if d["n"] != n else "")
    if not (k in PLANNED or v["group"] == "main"): t += "$^\\dagger$"
    L.append(f"{t} & {f(a, 62)} & {f(o, 39)} & {round(v['O2_share'] * (a['n'] + 65))} ({100 * v['O2_share']:.0f}\\%) \\\\")
L.append("\\midrule")
for k, t in (("B1957+20 2.4", "limit 2.60, from PSR B1957+20 before its revision$^\\dagger$"), ("J1748-2021B 2.548", "limit 2.63, from PSR J1748$-$2021B, later value$^\\dagger$"), ("J1748-2021B 2.74", "limit 3.09, from PSR J1748$-$2021B, first value$^\\dagger$")):
    h = HNS[k]; L.append(f"{t} & {h['heavy_all']} & {h['heavy_old']} & {h['no_secure_mass_of_all_entries']} ({100 * h['no_secure_mass_of_all_entries'] / 127:.0f}\\%) \\\\")
V["t_var"] = "\n".join(L)

# --- all objects
cl = T("results/classes.csv"); mc = {r["object"]: r for r in T("results/mass_check.csv")}; ms = {r["object"]: r for r in T("results/main_sample.csv")}; src = {}
for r in T("data/orbit_values.csv"):
    if "_alt" not in r["quantity"] and r["source"]: src.setdefault(r["object"], []).append(r["source"].split()[0])
hz = VER["objects_with_horizon_evidence"]; jq = next(v for a, v in VQ["judgement"].items() if a.startswith("both, every neutron star, brighter value, largest distance; periods within a factor 2.0; without"))
allq = set(hz["B2"]) | {"H 1705-250", "MAXI J1659-152", "Swift J1357.2-0933"}; assert len(allq) == jq["fainter"] == 13
q1 = set(hz["B2"]); q2 = set(J("results/quiescence_pairs.json")["tally"]["2014"]["names_no_open_pair"]); assert q1 | q2 == allq
qs = lambda n: "Q$_{" + ("1" if n in q1 else "") + ("2" if n in q2 else "") + "}$"
ev = lambda n: " ".join(c for c, s in (("B", hz["B1"]), (qs(n), allq), ("S", hz["B3"])) if n in s) or "--"
d3 = lambda x: f"{float(x):.2f}" if float(x) < 10 else f"{float(x):.1f}"; L = []; prev = None
def quoted(s): return "$" + re.sub(r"\+([\d.]+)-([\d.]+)", r"^{+\1}_{-\2}", s).replace("±", r"\pm").replace("..", r"\text{ to }").replace(">=", r"\ge").replace("<=", r"\le") + "$"
grp = lambda r: 2 if r["galaxy"] != "Milky Way" else 1 if r["object"].startswith("Gaia") else 0
natural = lambda s: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", s)]
for r in sorted(cl, key=lambda r: (grp(r), natural(r["object"]) if grp(r) == 1 else [r["object"].lower()])):
    if grp(r) != prev: L.append((r"\midrule " if prev is not None else "") + r"\multicolumn{8}{l}{\emph{" + ("X-ray sources and other objects of the Milky Way", "Gaia objects", "Other galaxies")[grp(r)] + r"}}\\"); prev = grp(r)
    n = r["object"]; a = "fa" if r["fa_median"] else "f"
    f = f"{d3(r[a + '_median'])} [{d3(r[a + '_p05'])}, {d3(r[a + '_p95'])}]" + ("$^{\\rm a}$" if a == "fa" else "") if r[a + "_median"] else "--"
    if n == "Gaia BH1":                                   # the bounds agree to two digits
        spec = importlib.util.spec_from_file_location("masses", ROOT / "code/masses.py"); ms_ = importlib.util.module_from_spec(spec); spec.loader.exec_module(ms_)
        p = ms_.q16(ms_.analyse(next(o for o in ms_.objs if o["object"] == n))["f"]); f = f"{p[2]:.4f} [{p[0]:.4f}, {p[4]:.4f}]"
    if n in mc: m = f"{d3(mc[n]['recomputed'])} [{d3(mc[n]['p16'])}, {d3(mc[n]['p84'])}]"
    else: m = r"\emph{" + (quoted(ms[n]["M_Msun"]) if ms[n].get("M_Msun") else r"$\ge$ " + quoted(ms[n]["Mmin_Msun"])) + "}"
    s = sorted(set(src[n]) - {"catnoir_table"}); s = ("\\cite{" + ",".join(s) + "}" if s else "") + (" C" if "catnoir_table" in src[n] else "")
    L.append(f"{name(n)} & {r['class_L_M'].replace('1s', '1').replace('1a', '1')} & {f} & {m} & {r['class_L_T'].replace('1s', '1').replace('1a', '1')} & {r['class_L_N1'].replace('1s', '1').replace('1a', '1')} & {ev(n)} & {s} \\\\")
V["t_objects"] = "\n".join(L); V["gaia_n"] = str(sum(grp(r) == 1 and r["class_L_M"][0] in "12" for r in cl)); assert V["gaia_n"] == "26"
# --- checksums of everything the paper rests on; code/CHECKSUMS.txt is pinned in the text by its own checksum
C = sorted(p for d in ("code", "data", "results") for p in (ROOT / d).glob("*") if p.is_file() and p.name != "CHECKSUMS.txt") + sorted(ROOT / n for n in ("ASSUMPTIONS.md", "DISCREPANCIES.md", "METHOD.md", "OBJECTIONS.md", "README.md"))
(ROOT / "code/CHECKSUMS.txt").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}\n" for p in C))
sha = hashlib.sha256((ROOT / "code/CHECKSUMS.txt").read_bytes()).hexdigest(); V["sha1"], V["sha2"] = sha[:32], sha[32:]
for k, t in V.items():                                    # an unescaped % would silently swallow the rest of its line
    if k != "author": assert not re.search(r"(?<!\\)%", t), k

T_ = (ROOT / "code/draft_template.tex").read_text(); used = set()
def sub(m):
    k = m.group(1); used.add(k); return V[k] if k in V else N[k]
body = re.sub(r"<<(?!bibliography)([^<>]+)>>", sub, T_)

# --- references, numbered in the order of first citation
REF = J("data/references.json"); adsurl = "https://articles.adsabs.harvard.edu/pdf/"
HAND = {"crit_mcclintock1986": r"J.~E. McClintock and R.~A. Remillard, The black hole binary A0620$-$00, Astrophys. J. 308, 110 (1986), \doi{10.1086/164482}, \url{" + adsurl + "1986ApJ...308..110M}.",
        "crit_whitemarshall1984": r"N.~E. White and F.~E. Marshall, The unusually soft X-ray spectrum of LMC X-3, Astrophys. J. 281, 354 (1984), \doi{10.1086/162104}, \url{" + adsurl + "1984ApJ...281..354W}.",
        "obj_h1705_remillard1996": r"R.~A. Remillard et al., Dynamical evidence for a black hole in X-ray Nova Ophiuchi 1977, Astrophys. J. 459, 226 (1996), \doi{10.1086/176885}, \url{" + adsurl + "1996ApJ...459..226R}.",
        "obj_groj0422_filippenko1995": r"A.~V. Filippenko et al., The mass of the probable black hole in the X-ray nova GRO~J0422+32, Astrophys. J. 455, 614 (1995), \doi{10.1086/176609}, \url{" + adsurl + "1995ApJ...455..614F}.",
        "obj_gs2000_casares1995": r"J. Casares et al., Dynamical evidence for a black hole in the X-ray transient QZ~Vul (= GS~2000+25), Mon. Not. R. Astron. Soc. 277, L45 (1995), \doi{10.1093/mnras/277.1.L45}, \url{" + adsurl + "1995MNRAS.277L..45C}.",
        "obj_gs2000_harlaftis1996": r"E.~T. Harlaftis, K. Horne and A.~V. Filippenko, The mass ratio and the disk image of the X-ray nova GS~2000+251, Publ. Astron. Soc. Pac. 108, 762 (1996), \doi{10.1086/133799}, \url{" + adsurl + "1996PASP..108..762H}.",
        "obj_h1705_filippenko1997": r"A.~V. Filippenko et al., A black hole in the X-ray nova Ophiuchi 1977, Publ. Astron. Soc. Pac. 109, 461 (1997), \doi{10.1086/133902}, \url{" + adsurl + "1997PASP..109..461F}.",
        "closed_rhoades": r"C.~E. Rhoades and R. Ruffini, Maximum mass of a neutron star, Phys. Rev. Lett. 32, 324 (1974), \doi{10.1103/PhysRevLett.32.324}. [not openly accessible, not read]",
        "closed_clifford": r"N. Clifford and S. Ransom, Long-term timing of pulsars in NGC~6440: an updated mass limit of millisecond pulsar J1748$-$2021B, Bachelor thesis, University of Virginia, Department of Astronomy (2019). [not openly accessible, not read]",
        "closed_casares2009": r"J. Casares et al., Refined orbital solution and quiescent variability in the black hole transient GS~1354$-$64 (= BW~Cir), Astrophys. J. Suppl. Ser. 181, 238 (2009), \doi{10.1088/0067-0049/181/1/238}. [not openly accessible, not read]",
        "closed_webster": r"B.~L. Webster and P. Murdin, Cygnus X-1: a spectroscopic binary with a heavy companion?, Nature 235, 37 (1972), \doi{10.1038/235037a0}. [not openly accessible, not read]",
        "closed_bolton": r"C.~T. Bolton, Identification of Cygnus X-1 with HDE~226868, Nature 235, 271 (1972), \doi{10.1038/235271b0}. [not openly accessible, not read]"}
DOUBLE = ("González Hernández", "Gonzalez Hernandez", "Mata Sánchez", "Mata Sanchez", "Armas Padilla", "Yanes Rizo", "Yanes-Rizo")     # two surnames, not to be shortened
def esc(s):
    s = s.replace("$ω$", r"$\omega$").replace("$α$", r"$\alpha$").rstrip(", ")
    s = re.sub(r"(?<!\\)([&%#])", r"\\\1", s)
    if s.count("$") % 2 == 0 and "$" in s: return s
    return s.replace("_", r"\_").replace("^", r"\^{}")
def au(a):
    f = lambda n: n if re.search(r"Collaboration", n) else " ".join([(re.sub(r"[^\W\d_]+\.?", lambda m: m[0][0] + ".", w) if i < len(n.split()) - 1 and w[0].isupper() else w) for i, w in enumerate(n.split())])
    keep = lambda x: next((x.replace(d, d.replace(" ", "\u00a0")) for d in DOUBLE if x.endswith(d)), x)
    a = [esc("~".join(f(keep(x).replace("\u00a0", "@@")).split("@@"))) for x in a]
    return a[0] + " et al." if len(a) > 3 else a[0] if len(a) == 1 else ", ".join(a[:-1]) + " and " + a[-1]
def bib(k):
    if k in HAND: return HAND[k]
    r = REF[k]; j = "" if not r["journal"] else ", " + esc(r["journal"])
    return f"{au(r['authors'])}, {esc(r['title'])}{j}{'' if r['journal'] else ' (' + r['year'] + ')'}" + (f", \\doi{{{r['doi'].split()[0]}}}" if r["doi"] else "") + f", arXiv:{r['arxiv']}."
order = list(dict.fromkeys(k.strip() for c in re.findall(r"\\cite\{([^}]+)\}", body) for k in c.split(",")))
body = body.replace("<<bibliography>>", "\n".join(f"\\bibitem{{{k}}} {bib(k)}" for k in order)); assert "<<" not in body
(ROOT / "report").mkdir(exist_ok=True); (ROOT / "report/draft.tex").write_text(body); print("draft.tex", len(body), "characters;", len(used), "values and tables;", len(order), "references")

# --- metadata for the repository and the archive
v = lambda k: float(N[k]); F = lambda s, val, unc, unit, lab, f: dict(statement=s, value=val, uncertainty=unc, unit=unit, label=lab, source_file="results/" + f); ax = "https://arxiv.org/abs/"
(ROOT / "report/paper.json").write_text(json.dumps(dict(repo="t008-black-hole-criteria", field="astrophysics", further_fields=["gravitation", "methodology"], figures="report/figures", model=AGENT_MODEL,
    keywords=["black holes", "neutron stars", "event horizon", "mass function", "maximum mass", "X-ray binaries", "X-ray bursts", "quiescence", "Gaia", "general relativity"],
    data=[dict(url="https://www.astro.puc.cl/BlackCAT/transients.php", what="BlackCAT, state of 27 December 2026"), dict(url=ax + "2609.14154", what="CatNoir 1.2.0 (catalogue paper)"), dict(url=ax + "2611.36596", what="Nambena et al. 2026"), dict(url=ax + "1512.00778", what="WATCHDOG"),
          dict(url=ax + "2612.04279", what="Gaia Data Release 4, black holes in binaries"), dict(url=ax + "2209.06833", what="Gaia BH1, velocities"), dict(url=ax + "2312.13244", what="masses of 125 neutron stars"), dict(url=ax + "astro-ph/0509758", what="burst searches and calculated rates"), dict(url=ax + "0803.0322", what="quiescent luminosities, 2008"), dict(url=ax + "1404.2134", what="quiescent luminosities, 2014"),
          dict(url="https://heasarc.gsfc.nasa.gov/", what="RXTE all-sky monitor and observation lists")],
    environment="Python 3.12, numpy, scipy, matplotlib, astropy; curl, pdftotext, latexmk; about 2 minutes without downloads",
    recompute="The commands of README.md from top to bottom; code/CHECKSUMS.txt pins the version; code/check_numbers.py compares every computed number of the text with results/; code/make_figures.py and code/make_draft.py rebuild the paper.",
    method="Objects of four catalogues are sorted by the observation that decides their status: mass function alone, with geometry, with a model, no mass. Masses are recomputed with errors and compared with limits from observation, from general relativity and from Newtonian gravity. Arguments for a horizon are examined for their use of general relativity and of untested models of matter. Classes, limits and conditions for a verdict were written down (METHOD.md) after the published masses had been seen and before anything was computed or counted. Tests added later are marked.",
    findings=[F("Milky Way objects with a published mass or orbit that are heavier than the heaviest reliably weighed neutron star (limit 2.53 solar masses), of 62; range 42 to 59 in 27 variations", v("heavy_LM"), None, "objects", "holds up", "counts.json"),
              F("Of these, by the mass function alone (Kepler's law)", v("class1_LM"), None, "objects", "holds up", "counts.json"),
              F("Without the 23 new Gaia objects, of 39: exactly the two thirds fixed in advance, reached in 11 of 27 variations; 25 if no weighting is accepted for the inclination of GX 339-4", v("heavy_LM_old"), None, "objects", "indicated", "counts.json"),
              F("Largest number of objects above a limit computed with Newton's equation (free neutrons, all energy attracts, limit 1.65, below neutron stars already weighed); 46 without this case; the smallest is 0, for the stiffest matter", v("N_energy_heavy"), None, "objects", "demonstrated", "newton_limits.json"),
              F("Catalogue entries of the Milky Way without a secure mass above 2.53 solar masses, of 127", v("no_secure_mass"), None, "entries", "demonstrated", "verdict.json"),
              F("X-ray bursts expected from 12 candidates if they had surfaces, lowest of seven main rates; the highest is 123, the lowest stress test 8; none seen", float(V["burst_B_heavy_r"]), None, "bursts", "holds up", "variations_bursts.json"),
              F("Candidates fainter in quiescence than every neutron star of similar orbital period whose luminosity has been measured, of 13 that can be compared", v("q_both"), None, "objects", "holds up", "variations_quiescence.json"),
              F("Objects of the main sample with any evidence for a missing surface, of 62; 18 with the compilation of 2014; 9 with that of 2008 alone and without comparisons that rest on an upper limit", v("any_horizon"), None, "objects", "demonstrated", "verdict.json"),
              F("Entries of the lists of 1998 and 2016 with a secure mass that were later found to have a surface", 0, None, "objects", "indicated", "dated_lists.json")]), indent=1, ensure_ascii=False))
