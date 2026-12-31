"""Two inputs of the figures, read from the tables of open papers: velocities of Gaia BH1 and masses of neutron stars.

literature/pdf/gaia_bh1 (arXiv:2209.06833, Table D1, pdf p. 28)          -> data/gaia_bh1_velocities.csv
literature/pdf/ns_rocha2023 (arXiv:2312.13244, Table A1, pdf p. 18 ff.)  -> data/neutron_star_masses.csv
Needs the papers (code/fetch_literature.py); both results are kept in data/, so the figures do not need the papers.
Usage: python -I code/figure_inputs.py   (1 s)
"""
import csv, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def pages(key):
    t = subprocess.run(["pdftotext", "-layout", str(ROOT / "literature/pdf" / key / "paper.pdf"), "-"], capture_output=True, text=True, check=True).stdout
    return t.split("\f")


def write(name, head, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
    print(name, len(rows), "rows")


rv = re.findall(r"^\s*(24\d{5}\.\d{4})\s+(\S+) ± (\S+)\s+(\S+)", pages("gaia_bh1")[27], re.M)
write("gaia_bh1_velocities.csv", ["hjd_utc", "rv_km_s", "error_km_s", "instrument"], rv)

NUM = r"(\d\.\d+)"
rows = []
for no, p in enumerate(pages("ns_rocha2023"), 1):
    if "Table A1" not in p: continue
    L = [l for l in p.split("\n") if l.strip()]
    for i, l in enumerate(L):
        m = re.match(r"\s*(\S+(?: \S+)?(?: Cp)?)\s+(x-ray/[oO]ptical|NS-NS|NS-WD|NS-MS)\b(.*)", l)
        if not m: continue
        name, kind, rest = m.group(1), m.group(2).replace("Optical", "optical"), re.sub(r"\[[\d,]+\]", "", m.group(3))
        a = re.findall(NUM + r"\s*±\s*" + NUM, rest)
        x = a[-1] if a else None
        if re.match(r"\s*0\.\d+\s", rest) and "x-ray" not in kind.lower() and len(a) < 2: x = None      # only the total mass is printed
        one_line = re.search(r"±\s*\d\.\d+\s*$", rest.rstrip())
        if not one_line and x is None and not re.match(r"\s*0\.\d+\s", rest):                                              # value and error stand on the lines above and below
            up, dn = re.search(NUM + r"\s*±\s*$", L[i - 1]), re.match(r"\s*" + NUM + r"\s*$", L[i + 1])
            x = (up.group(1), dn.group(1)) if up and dn else None
        rows.append((name, kind, *(x or ("", "")), no))
print("without a mass of its own:", [r for r in rows if not r[2]])
write("neutron_star_masses.csv", ["object", "kind", "mass_msun", "error_msun", "pdf_page"], rows)
