"""Download the catalogues and log URL, date, bytes and SHA-256 in data/download_log.json.

BlackCAT: list page, reference page and one page per object (the number of objects is read
from the list page). CatNoir: the JSON table behind the web page. Gaia DR4: the
table of black-hole candidates from the ESA archive (often overloaded: rerun later). MINBAR: burst
archive from bridges.monash.edu. Raw files go to data/raw/ (not published). At most 4 requests at a time per host.
Usage: python -I fetch_catalogues.py [--force]
"""
import datetime, hashlib, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, LOG = ROOT / "data" / "raw", ROOT / "data" / "download_log.json"
BC, CN = "https://www.astro.puc.cl/BlackCAT/", "https://catnoir.iag.usp.br/"
GAIA = ("https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv"
        "&QUERY=SELECT+*+FROM+gaiadr4.bh_two_body_orbit")
FORCE = "--force" in sys.argv


def get(job):
    key, url, name, what = job
    out = RAW / name
    if out.exists() and not FORCE:
        return key, None
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".part")
    p = subprocess.run(["curl", "-sSL", "--connect-timeout", "15", "-m", "300", "--retry", "1", "-A", "research-fetch/1.0",
                        "-w", "%{http_code}", "-o", str(tmp), url], capture_output=True, text=True)
    data = tmp.read_bytes() if tmp.exists() else b""
    e = {"url": url, "what": what, "http": p.stdout[-3:], "bytes": len(data),
         "date": datetime.datetime.now().isoformat(timespec="seconds")}
    if p.returncode or e["http"] != "200" or not data:
        e["error"] = p.stderr.strip()[:300] or "HTTP " + e["http"]
        tmp.unlink(missing_ok=True)
    else:
        tmp.replace(out)
        e.update(file=str(out.relative_to(ROOT)), sha256=hashlib.sha256(data).hexdigest())
    return key, e


def run(jobs):
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    with ThreadPoolExecutor(4) as ex:
        for key, e in ex.map(get, jobs):
            if e:
                log[key] = e
                print(key, e["http"], e["bytes"], e.get("error", ""))
    LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False))


run([("blackcat_list", BC + "transients.php", "blackcat/transients.html", "BlackCAT list of transients"),
     ("blackcat_references", BC + "references.php", "blackcat/references.html", "BlackCAT references"),
     ("catnoir_table", CN + "js/BH_Catalog.json", "catnoir/BH_Catalog.json", "CatNoir table"),
     ("catnoir_version", CN + "js/site_version.json", "catnoir/site_version.json", "CatNoir version"),
     ("catnoir_index_js", CN + "js/index.js", "catnoir/index.js.txt", "CatNoir script, meaning of the columns")])
FS = "https://ndownloader.figshare.com/files/"
run([("minbar_bursts", FS + "23201936", "minbar/minbar.txt", "MINBAR bursts, release 1 (CC BY 4.0)"),
     ("minbar_observations", FS + "24131849", "minbar/minbar-obs.txt", "MINBAR observations, release 1 (CC BY 4.0)"),
     ("minbar_sources", FS + "22851017", "minbar/minbar_sources_v2.7.fits", "MINBAR sources (CC BY 4.0)")])
ids = sorted({int(i) for i in re.findall(r"info\.php\?id=(\d+)", (RAW / "blackcat/transients.html").read_text())})
print("BlackCAT objects:", len(ids))
run([(f"blackcat_{i:02d}", BC + f"info.php?id={i}", f"blackcat/info_{i:02d}.html", f"BlackCAT object {i}") for i in ids])
run([("gaia_dr4_bh", GAIA, "gaia/bh_two_body_orbit.csv", "Gaia DR4 black-hole candidates")])
