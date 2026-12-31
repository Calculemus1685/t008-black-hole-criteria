"""Download the openly readable sources and log URL, date, bytes and SHA-256.

Reads code/sources.csv (columns: key, url, file, what). Files go to literature/pdf/<key>/,
which is not published. A failed download is logged with its error, never skipped silently.
Different hosts in parallel; one request at a time per host, 1 s apart.
Usage: python fetch_literature.py [key ...]      default: all sources not on disk yet
"""
import csv, datetime, hashlib, json, subprocess, sys, threading, time
from collections import defaultdict
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "data" / "download_log.json"


HOST = defaultdict(threading.Lock)


def fetch(row):
    with HOST[urlparse(row["url"]).hostname]:
        time.sleep(1)
        return fetch_one(row)


def fetch_one(row):
    out = ROOT / "literature" / "pdf" / row["key"] / row["file"]
    tmp = out.with_name(out.name + ".part")
    out.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.run(["curl", "-sSL", "-m", "120", "-A", "research-fetch/1.0",
                        "-w", "%{http_code}", "-o", str(tmp), row["url"]],
                       capture_output=True, text=True)
    code = p.stdout[-3:]
    entry = {"url": row["url"], "what": row["what"], "http": code,
             "date": datetime.datetime.now().isoformat(timespec="seconds")}
    data = tmp.read_bytes() if tmp.exists() else b""
    entry["bytes"] = len(data)
    bad = p.returncode != 0 or code != "200" or not data
    if not bad and out.suffix == ".pdf" and data[:4] != b"%PDF":
        bad, entry["error"] = True, "not a PDF: " + repr(data[:60])
    if bad:
        entry.setdefault("error", p.stderr.strip()[:300] or "HTTP " + code)
        tmp.unlink(missing_ok=True)
    else:
        tmp.replace(out)
        entry["file"] = str(out.relative_to(ROOT))
        entry["sha256"] = hashlib.sha256(data).hexdigest()
        if out.suffix == ".pdf":
            subprocess.run(["pdftotext", "-layout", str(out), str(out.with_suffix(".txt"))])
    return row["key"], entry


if __name__ == "__main__":
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    want = set(sys.argv[1:])
    rows = [r for r in csv.DictReader((ROOT / "code" / "sources.csv").open())
            if (r["key"] in want if want
                else not (ROOT / "literature" / "pdf" / r["key"] / r["file"]).exists())]
    with ThreadPoolExecutor(32) as ex:
        for job in as_completed([ex.submit(fetch, r) for r in rows]):
            key, entry = job.result()
            log[key] = entry
            LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False))
            print(key, entry["http"], entry["bytes"], entry.get("error", ""), flush=True)
