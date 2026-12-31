"""Build the table of the main sample and check every entered number against its source.

Reads   data/orbit_values.csv (values as printed, with source and pdf page), data/evidence.csv,
        data/candidates.csv, data/criteria.json, data/mass_limit.json, data/objects.csv,
        data/check_sample.json, data/raw/catnoir/BH_Catalog.json, literature/pdf/*/paper.pdf
Writes  results/main_sample.csv       one row per object; periods in days
        results/value_check.csv       each value: found on the cited page or not
        results/check_sample.csv      CatNoir against the original paper, sample drawn in phase 1
A number counts as found if the value and its errors all stand on the cited page. Three papers
are scans without text and were read by eye; they are marked "eye".
No mass function is computed here.
Usage: python -I code/build_tables.py
"""
import csv, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D, R, LIT = ROOT / "data", ROOT / "results", ROOT / "literature" / "pdf"
EYE = {"obj_h1705_remillard1996", "obj_groj0422_filippenko1995", "obj_gs2000_casares1995"}
# Signs that the text layer splits or drops; compared with the page by eye.
EYE_VALUES = {("A0620-00", "i"), ("V404 Cyg", "M"), ("GRO J1655-40", "i")}


def rd(name):
    with open(D / name, newline="") as f:
        return list(csv.DictReader(f))


def pages(key):
    t = [subprocess.run(["pdftotext", *o, str(LIT / key / "paper.pdf"), "-"], capture_output=True,
                        text=True).stdout.split("\f") for o in ([], ["-layout"])]
    return [a + "\n" + b for a, b in zip(*t)]


def parse(s):
    """'5±1', '5(1)', '5+1-2', '1..2', '>=5±1', '5 [4..6]', '5' -> kind, value, plus, minus."""
    n = r"(\d+(?:\.\d+)?)"
    if m := re.fullmatch(rf"([<>]=)?{n}(?:±{n})?", s):
        kind = {"<=": "max", ">=": "min", None: "n"}[m[1]]
        return kind, float(m[2]), m[3] and float(m[3]), m[3] and float(m[3])
    if m := re.fullmatch(rf"{n}\((\d+)\)", s):
        d = len(m[1].split(".")[1]) if "." in m[1] else 0
        return "n", float(m[1]), int(m[2]) / 10**d, int(m[2]) / 10**d
    if m := re.fullmatch(rf"{n}\+{n}-{n}", s):
        return "n", float(m[1]), float(m[2]), float(m[3])
    if m := re.fullmatch(rf"{n}\.\.{n}", s):
        return "range", None, float(m[2]), float(m[1])
    if m := re.fullmatch(rf"{n} \[{n}\.\.{n}\]", s):
        return "n", float(m[1]), round(float(m[3]) - float(m[1]), 6), round(float(m[1]) - float(m[2]), 6)
    raise ValueError(s)


def has(text, num):
    return re.search(r"(?<![\d.])" + re.escape(num) + r"(?!\d|\.\d)", text) is not None


def squash(s):
    s = s.replace("\u2013", "-").replace("\u2212", "-").replace("\ufb01", "fi").replace("\ufb02", "fl")
    return re.sub(r"[\s\-]+", "", s).lower()


vals, evid, cand = rd("orbit_values.csv"), rd("evidence.csv"), rd("candidates.csv")
crit, lim = json.loads((D / "criteria.json").read_text()), json.loads((D / "mass_limit.json").read_text())
quotes = [(c["id"], s) for c in crit["criteria"] for s in c["sources"]]
quotes += [("limit", s) for g in ("with_general_relativity", "without_general_relativity", "measured") for s in lim[g]]
keys = {v["source"] for v in vals} | {s["key"] for _, s in quotes} | {e["source"] for e in evid} | {c["source"] for c in cand}
keys = sorted(k for k in keys if (LIT / k / "paper.pdf").exists())
with ThreadPoolExecutor(6) as ex:
    TXT = dict(zip(keys, ex.map(pages, keys)))

# 1. sources exist, objects complete
main = [o["object"] for o in rd("objects.csv") if o["main"] == "True"]
rest = [o["object"] for o in rd("objects.csv") if o["main"] == "False"]
assert sorted(e["object"] for e in evid) == sorted(main) and {v["object"] for v in vals} == set(main)
assert sorted(c["object"] for c in cand) == sorted(rest)
for r in vals + evid + cand:
    assert r["source"] in TXT or r["source"] in ("catnoir_table", "blackcat_list"), r
    assert not r["pdf_page"] or int(r["pdf_page"]) <= len(TXT[r["source"]]), r

# 2. every number on its page
out = []
for v in vals:
    kind, x, up, dn = parse(v["printed"])
    if v["source"] in EYE or (v["object"], v["quantity"]) in EYE_VALUES:
        state = "eye"
    elif v["source"] == "catnoir_table":
        state = "catalogue only"
    else:
        t = TXT[v["source"]][int(v["pdf_page"]) - 1]
        num = re.findall(r"\d+(?:\.\d+)?", re.sub(r"\((\d+)\)", r" \1 ", v["printed"]))
        state = "found" if all(has(t, n) for n in num) else "NOT FOUND"
    out.append({**v, "kind": kind, "value": x, "plus_or_upper": up, "minus_or_lower": dn, "check": state})
R.mkdir(exist_ok=True)
with open(R / "value_check.csv", "w", newline="") as f:
    w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
tally = {s: sum(o["check"] == s for o in out) for s in sorted({o["check"] for o in out})}
print("values:", len(out), tally)
for o in out:
    if o["check"] == "NOT FOUND":
        print("  ", o["object"], o["quantity"], o["printed"], o["source"], o["pdf_page"])

# 3. every quotation on its page
bad = 0
for cid, s in quotes:
    if s.get("page") and squash(s["quote"]) not in squash(TXT[s["key"]][s["page"] - 1]):
        bad += 1
        pp = [i + 1 for i, t in enumerate(TXT[s["key"]]) if squash(s["quote"]) in squash(t)]
        print("  quote not on page:", cid, s["key"], s["page"], repr(s["quote"][:60]), "is on", pp[:6])
print("quotations:", len(quotes), "not found:", bad)

# 4. main table
Q = ["P", "K", "e", "f", "fa", "plx", "a0", "i", "q", "Q", "M2", "Mmin", "M"]
unit = {"P": "d", "K": "km/s", "f": "Msun", "fa": "Msun", "plx": "mas", "a0": "mas", "i": "deg", "M2": "Msun", "Mmin": "Msun", "M": "Msun"}
gal = {o["object"]: o["galaxy"] for o in rd("objects.csv")}
rows = []
for e in evid:
    r = {"object": e["object"], "galaxy": gal[e["object"]]}
    mine = {v["quantity"]: v for v in vals if v["object"] == e["object"]}
    for q in Q:
        v = mine.get(q)
        name = f"{q}_{unit[q].replace('/', '_')}" if q in unit else q
        txt = v["printed"] if v else ""
        if v and q == "P" and v["unit"] == "h":
            _, x, up, _ = parse(txt)
            txt = f"{x / 24:.6f}" + (f"±{up / 24:.6f}" if up else "")
        r[name] = txt
        r[f"{q}_source"] = f"{v['source']} p.{v['pdf_page'] or '-'}" if v else ""
    r["other_values"] = "; ".join(f"{v['quantity']} {v['printed']} {v['unit']} ({v['source']} p.{v['pdf_page']})".replace("  ", " ")
                                  for v in vals if v["object"] == e["object"] and "_alt" in v["quantity"])
    r.update({k: e[k] for k in ("velocity_from", "inclination_from", "mass_from", "dark_and_compact", "deciding_step", "limit_named", "remark")})
    r["deciding_source"] = f"{e['source']} p.{e['pdf_page']}"
    rows.append(r)
with open(R / "main_sample.csv", "w", newline="") as f:
    w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print("main sample:", len(rows), "with P:", sum(bool(r["P_d"]) for r in rows), "with K:", sum(bool(r["K_km_s"]) for r in rows),
      "with a0:", sum(bool(r["a0_mas"]) for r in rows))
for k in ("velocity_from", "inclination_from", "mass_from"):
    c = {}
    for e in evid:
        c[e[k]] = c.get(e[k], 0) + 1
    print(k, c)

# 5. check sample: CatNoir against the original paper
alias = {"V404 Cyg": "GS 2023+338", "IC 10 X-1": "IC10  X-1"}
cn = {re.sub(r"^GAIA", "Gaia", o["name"]): o for o in json.loads((D / "raw/catnoir/BH_Catalog.json").read_text())}
smp = json.loads((D / "check_sample.json").read_text())
gaia = next(v for k, v in smp.items() if k.startswith("order_gaia"))
chk = []
for n in smp["order"][:12] + gaia[:3]:
    o = cn.get(alias.get(n, n), {})
    mine = {v["quantity"]: v for v in vals if v["object"] == n}
    for q, k in (("P", "P_orb"), ("K", "K_cp"), ("e", "e"), ("i", "orb_angle"), ("M", "m_literat")):
        c, v = o.get(k) or {}, mine.get(q)
        u = c.get("uncertainty") or {}
        if v is None and c.get("value") is None and u.get("up") is None:
            continue
        ct = "" if not c else (f"{u['down']}..{u['up']}" if c.get("value") is None and u.get("up") is not None
                               else "" if c.get("value") is None else f"{c['value']}+{u.get('up')}-{u.get('down')}")
        verdict = "no value in CatNoir" if not ct else "no value read in the paper" if not v else ""
        if ct and v:
            kind, x, up, dn = parse(v["printed"])
            s = 1 / 24 if v["unit"] == "h" else 1
            if kind == "n" and c.get("value") is not None:
                d = abs(x * s - c["value"])
                tol = ((u.get("up") or 0) ** 2 + ((up or 0) * s) ** 2) ** 0.5
                verdict = "same" if d <= 0.006 * abs(x * s) else "agrees within errors" if d <= 2 * tol else "DIFFERS"
                # an agreement carried only by a large catalogue error, or an error larger by a factor 3, is worth a look
                if verdict == "agrees within errors" or (up and u.get("up") and u["up"] > 3 * up * s):
                    verdict += f" (difference {d:.3g}, errors {u.get('up')} and {(up or 0) * s:.3g})"
            else:
                verdict = "compare by eye (range or limit)"
        chk.append({"object": n, "quantity": q, "catnoir": ct if o else "object not in CatNoir", "original": v["printed"] + " " + v["unit"] if v else "",
                    "original_source": f"{v['source']} p.{v['pdf_page']}" if v else "", "verdict": verdict})
with open(R / "check_sample.csv", "w", newline="") as f:
    w = csv.DictWriter(f, chk[0].keys()); w.writeheader(); w.writerows(chk)
print("check sample:", len(chk), "comparisons")
for c in chk:
    if c["verdict"] != "same":
        print("  ", c["object"], c["quantity"], "|", c["catnoir"], "|", c["original"], "|", c["verdict"])
