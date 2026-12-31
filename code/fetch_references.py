"""Authors, title, journal and DOI of every arXiv paper in code/sources.csv, from the arXiv metadata service -> data/references.json.
Usage: python -I code/fetch_references.py   (about 20 s; one request per 3 s)"""
import csv, json, re, subprocess, time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = "{http://www.w3.org/2005/Atom}"; X = "{http://arxiv.org/schemas/atom}"
ids = {}
for r in csv.DictReader(open(ROOT / "code/sources.csv", newline="")):
    m = re.match(r"https?://(?:export\.)?arxiv\.org/pdf/(.+?)(?:v\d+)?(?:\.pdf)?$", r["url"])
    if m: ids[r["key"]] = m[1]
out, todo = {}, sorted(set(ids.values()))
for i in range(0, len(todo), 60):
    t = subprocess.run(["curl", "-sSL", "-m", "90", "-A", "research-fetch/1.0", "https://export.arxiv.org/api/query?max_results=60&id_list=" + ",".join(todo[i:i + 60])], capture_output=True, text=True, check=True).stdout
    for e in ET.fromstring(t).iter(A + "entry"):
        k = re.sub(r"v\d+$", "", e.find(A + "id").text.split("/abs/")[1]); g = lambda n: " ".join(e.find(n).text.split()) if e.find(n) is not None else None
        out[k] = dict(title=g(A + "title"), authors=[" ".join(a.find(A + "name").text.split()) for a in e.iter(A + "author")], year=g(A + "published")[:4], journal=g(X + "journal_ref"), doi=g(X + "doi"))
    time.sleep(3)
res = {k: dict(arxiv=v, **out[v]) for k, v in ids.items() if v in out}
(ROOT / "data/references.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
print(len(ids), "asked,", len(res), "found; missing:", [k for k in ids if k not in res])
