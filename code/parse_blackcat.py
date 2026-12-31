"""Read the downloaded BlackCAT object pages into data/blackcat.csv, one row per object.

Every "label / value / references" row of the table on each page is kept as text, exactly
as printed (HTML removed). No number is interpreted here.
Usage: python -I parse_blackcat.py
"""
import csv, html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "blackcat"
WANT = {"P_orb_h": r"Orbital period", "K2_km_s": r"radial velocity amplitude",
        "f_Msun": r"Mass function", "M1_Msun": r"BH mass", "q": r"Mass ratio",
        "i_deg": r"Inclination angle", "vsini_km_s": r"Rot\. broadening",
        "distance_kpc": r"^Distance \[kpc\]"}


def text(s):
    s = re.sub(r"<!--.*?-->|<script.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<su[bp]>(.*?)</su[bp]>", r" \1 ", s, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", s)).split())


rows = []
for p in sorted(RAW.glob("info_*.html")):
    s = p.read_text(errors="replace")
    t = text(s)
    r = {"id": int(p.stem[5:]), "name": "", "confirmed": "Dynamically confirmed BH" in t}
    m = re.search(r"ID# *\d+ *(.*?) *(?:\(|RA )", t)
    r["name"] = m.group(1) if m else ""
    m = re.search(r"Year of discovery: *(\d{4})", t)
    r["year"] = m.group(1) if m else ""
    cells = [[text(c) for c in re.findall(r"<t[dh][^>]*>(.*?)(?=<t[dh]|</tr|</table)", tr, re.S)]
             for tr in re.findall(r"<tr[^>]*>(.*?)(?=<tr|</table)", s, re.S)]
    r["_cells"] = cells
    for key, pat in WANT.items():
        hits = [c for c in cells if c and re.search(pat, c[0], re.I)]
        r[key] = " || ".join(dict.fromkeys(" ".join(x for x in c[1:] if x) for c in hits)).strip()
    m = re.search(r"NOTES (.*?)(?:Dynamical parameters|Optical/NIR)", t)
    r["notes"] = m.group(1).strip() if m else ""
    rows.append(r)
cols = ["id", "name", "year", "confirmed", *WANT, "notes"]
with (ROOT / "data" / "blackcat.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "objects,", sum(r["confirmed"] for r in rows), "marked as dynamically confirmed")
