"""Download what the burst estimate needs and log it in data/download_log.json.

All-sky monitor light curves (one per source, FITS) and the list of pointed RXTE observations from
HEASARC; the source of arXiv:astro-ph/0608259 with its tables and the figure of burst rates.
At most 5 requests at a time. Usage: python -I code/fetch_bursts.py   (1 to 3 minutes; existing files are kept)
"""
import datetime, hashlib, io, json, subprocess, tarfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, LOG = ROOT / "data" / "raw", ROOT / "data" / "download_log.json"
SRC = json.loads((ROOT / "data" / "burst_sources.json").read_text())
ASM = "https://heasarc.gsfc.nasa.gov/FTP/xte/data/archive/ASMProducts/definitive_1dwell/lightcurves/xa_{}_d1.lc"
TAP = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync"


def get(job):
    key, url, name, what, query = job
    out = RAW / name
    if out.exists():
        return key, None
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".part")
    cmd = ["curl", "-sSL", "--connect-timeout", "15", "-m", "150", "--retry", "1", "-A", "research-fetch/1.0", "-w", "%{http_code}", "-o", str(tmp)]
    if query:
        cmd += ["-G"] + [x for k, v in (("REQUEST", "doQuery"), ("LANG", "ADQL"), ("FORMAT", "votable"), ("QUERY", query)) for x in ("--data-urlencode", f"{k}={v}")]
    p = subprocess.run(cmd + [url], capture_output=True, text=True)
    data = tmp.read_bytes() if tmp.exists() else b""
    e = {"url": url, "what": what, "http": p.stdout[-3:], "bytes": len(data), "date": datetime.datetime.now().isoformat(timespec="seconds")}
    if query:
        e["query"] = query
    if p.returncode or e["http"] != "200" or not data:
        e["error"] = p.stderr.strip()[:300] or "HTTP " + e["http"]
        tmp.unlink(missing_ok=True)
    else:
        tmp.replace(out)
        e.update(file=str(out.relative_to(ROOT)), sha256=hashlib.sha256(data).hexdigest())
    return key, e


jobs = [("asm_" + s["asm"], ASM.format(s["asm"]), f"xte/{s['asm']}.lc", "RXTE all-sky monitor, single dwells") + ("",) for s in SRC["sources"]]
jobs += [("xtemaster_" + s["asm"], TAP, f"xte/{s['asm']}.vot", "RXTE pointed observations within 0.3 degrees",
          "SELECT target_name, obsid, time, exposure, ra, dec FROM xtemaster WHERE CONTAINS(POINT('ICRS', ra, dec), "
          f"CIRCLE('ICRS', {s['ra']}, {s['dec']}, 0.3)) = 1") for s in SRC["sources"] if s["asm"] != "crab"]
jobs.append(("g08_source", "https://arxiv.org/e-print/astro-ph/0608259", "g08/g08.tar", "source of the RXTE burst catalogue (tables, figure 16)", ""))
jobs.append(("r06_source", "https://arxiv.org/e-print/astro-ph/0509758", "r06/r06.tar", "source of Remillard et al. 2006 (figures 7 and 9: calculated burst rates)", ""))
jobs.append(("ap14_source", "https://arxiv.org/e-print/1404.2134", "ap14/ap14.tar", "source of Armas Padilla et al. 2014 (figure 3: quiescent luminosities)", ""))
log = json.loads(LOG.read_text())
with ThreadPoolExecutor(5) as ex:
    for key, e in ex.map(get, jobs):
        if e:
            log[key] = e
            print(key, e["http"], e["bytes"], e.get("error", ""), flush=True)
LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False))
for d, names in (("g08", ("tab3.tex", "tab4.tex", "tab6.tex", "f16.eps")), ("r06", ("f7.eps", "f9.eps")), ("ap14", ("Porb_Lq2.eps",))):
    tar = RAW / d / f"{d}.tar"
    if tar.exists():
        with tarfile.open(fileobj=io.BytesIO(tar.read_bytes())) as t:
            for n in names:
                (RAW / d / n).write_bytes(t.extractfile(n).read())
