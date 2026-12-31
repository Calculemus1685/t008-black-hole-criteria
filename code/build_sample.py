"""Merge the names of the catalogues into one object list and draw the check sample.

Writes data/objects.csv (one row per object, with the lists that contain it and what each
list calls it) and data/check_sample.json (order in which objects are compared with their
original papers, drawn with a fixed seed). No mass is computed or compared here.
Needs data/raw/, data/blackcat.csv and literature/pdf/{cat_watchdog,cat_nambena2026}.
Usage: python -I build_sample.py
"""
import csv, json, random, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIT = ROOT / "literature" / "pdf"
SEED = 8

# One line per object that carries different names in the lists; the first name is used.
ALIASES = """
A0620-00 = 3A 0620-003 = 1A 0620-00 = A 0620-00
V404 Cyg = GS 2023+338 = GS 2023+338G
4U 1543-475 = 4U 1543-47
GS 1124-684 = GRS 1124-684 = GRS 1124-683
GS 2000+251 = GS 2000+25
H 1705-250 = N Oph 77
GRS 1009-45 = NVel 93
GX 339-4 = 1H 1659-487 = 4U 1658-48
3A 1524-617 = KY TrA = 1A 1524-62
GRS 1716-249 = NOph 93
V4641 Sgr = SAX J1819.3-2525
Cyg X-1 = Cyg X-1(a) = 4U 1956+350
LMC X-1 = 4U 0540-697
LMC X-3 = 4U 0538-641
Cyg X-3 = 4U 2030+40
NGC 300 X-1 = NGC 300 X1
IC 10 X-1 = IC10 X-1 = IC 10 X1
OGLE-2011-BLG-0462 = MOA-11-191/OGLE-11-462
4U 1755-338 = H 1755-338
GS 1734-275 = KS 1732-273
XTE J1726-476 = XTE J1727-476
"""
CANON = {}
for line in ALIASES.strip().splitlines():
    names = [n.strip() for n in line.split(" = ")]
    CANON.update({n.lower(): names[0] for n in names})


def norm(n):
    n = " ".join(n.replace("−", "-").replace("\u2013", "-").split())
    n = re.sub(r"^GAIA BH ?", "Gaia BH", n, flags=re.I)
    return CANON.get(n.lower(), n)


def pdftext(key, *opt):
    return subprocess.run(["pdftotext", *opt, str(LIT / key / "paper.pdf"), "-"],
                          capture_output=True, text=True).stdout


obj = {}


def add(name, lst, value):
    row = obj.setdefault(norm(name), {})
    assert lst not in row, f"{name} twice in {lst}"
    row[lst] = value


for o in json.loads((ROOT / "data/raw/catnoir/BH_Catalog.json").read_text()):
    add(o["name"], "catnoir", "confirmed" if o["Confirmed"] else "candidate")

# BlackCAT prints the alternative names behind the main one: keep the designation only.
PAT = re.compile(r"^((?:MAXI|Swift|XTE|SAX|IGR|AT|EXO|SLX|GRS|GRO|GS|GX|1H|3A|4U|H|Cen|EP\d+a?)"
                 r"(?: ?[A-Z]?-?\d[\w.+-]*| J[\d.+-]+)?)")
for r in csv.DictReader((ROOT / "data/blackcat.csv").open()):
    n = "GS 2023+338" if r["id"] == "15" else PAT.match(r["name"]).group(1)
    n = "Cen X-2" if r["id"] == "1" else n
    has = "dynamical" if r["confirmed"] == "True" else "orbit" if r["K2_km_s"] else "candidate"
    add(n, "blackcat", has)

t = pdftext("cat_nambena2026", "-layout")
t = t[t.index("Table A.1: Orbital"):t.index("Table A.3: Orbital")]
for m in re.finditer(r"^ *(\S.*?) {2,}(?:S?N\([\d.]+, )", t, re.M):
    add(m.group(1), "nambena", "confirmed")
add("OGLE-2011-BLG-0462", "nambena", "confirmed")

for m in re.finditer(r"^2\.2\.\d+\. (.*?) \((?:.*; )?([ABC])\)", pdftext("cat_watchdog"), re.M):
    add(m.group(1), "watchdog", m.group(2))

EXTRAGAL = {"LMC X-1", "LMC X-3", "M33 X-7", "NGC 300 X-1", "IC 10 X-1", "VFTS 243"}
cols = ["object", "galaxy", "main", "catnoir", "nambena", "blackcat", "watchdog"]
rows = []
for n, r in sorted(obj.items()):
    main = "catnoir" in r or "nambena" in r or r.get("blackcat") in ("dynamical", "orbit") \
        or r.get("watchdog") == "A"
    rows.append({"object": n, "galaxy": "other" if n in EXTRAGAL else "Milky Way",
                 "main": main, **r})
with (ROOT / "data/objects.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, cols, restval="")
    w.writeheader()
    w.writerows(rows)
main = [r["object"] for r in rows if r["main"]]
dr4 = {f"Gaia BH{i}" for i in range(4, 27)}
order = [n for n in main if n not in dr4]
random.Random(SEED).shuffle(order)
dorder = sorted(dr4 & set(main), key=lambda s: int(s[7:]))
random.Random(SEED).shuffle(dorder)
(ROOT / "data/check_sample.json").write_text(json.dumps(
    {"seed": SEED, "rule": "Go down the list; an object whose original paper is not open is "
     "noted and replaced by the next. 12 from 'order', 3 from 'order_gaia_dr4'.",
     "order": order, "order_gaia_dr4": dorder}, indent=1))
print(len(rows), "objects;", len(main), "main;", "in Milky Way", sum(r["main"] and r["galaxy"] != "other" for r in rows))
for l in cols[3:]:
    v = [r.get(l) for r in rows if r.get(l)]
    print(l, len(v), {k: v.count(k) for k in sorted(set(v))})
print("first 16:", order[:16], "\nGaia DR4:", dorder[:4])
