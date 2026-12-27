"""Zenodo records (no key): download every file of each listed record whose licence is open.

  python3 scripts/zenodo.py turkey       # records in scripts/countries/<country>-zenodo.txt ("<record id> <folder name>")

datasets/zenodo/<folder>/<file> plus _record.json (the record's metadata: title, creators, DOI, licence).
Licences accepted: CC0, CC BY, CC BY-SA (any version). Anything else is reported and skipped.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, fetch, load_manifest, already_have, write_file, record
import time, urllib.request


def stream(url, rel, tries=5):
    """Write a large file to disk in 8 MB pieces, never holding it in memory."""
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    for t in range(tries):
        try:
            L.wait()
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=600) as r, open(path + ".part", "wb") as out:
                while True:
                    b = r.read(8 << 20)
                    if not b: break
                    out.write(b)
            os.replace(path + ".part", path); return
        except Exception as e:
            print("retry", rel, str(e)[:80], flush=True); time.sleep(30 * (t + 1))
    raise RuntimeError("gave up " + url)

L = RateLimiter(0.1)   # zenodo.org robots.txt: Crawl-delay 10
OK = re.compile(r"^(cc0-1\.0|cc-by-[0-9.]+|cc-by-sa-[0-9.]+)$")
MAX = 2 * 1024 ** 3
# robots.txt disallows /api (except /api/records/*/files), so the record is read from its JSON export
# (/records/<id>/export/json, allowed) and only the file content links are taken from /api/records/*/files.
done = load_manifest()
lst = os.path.join(os.path.dirname(__file__), "countries", f"{sys.argv[1]}-zenodo.txt")
for line in open(lst):
    if not line.strip() or line.startswith("#"): continue
    rid, name = line.split()[:2]
    try:
        body, final, _ = fetch(f"https://zenodo.org/records/{rid}/export/json", L)
        try: rec = json.loads(body)
        except ValueError:   # a concept id redirects to its latest version's page
            ver = re.search(r"/records/(\d+)", final).group(1)
            print(f"{rid} is a concept id; latest version {ver}", flush=True); rid = ver
            rec = json.loads(fetch(f"https://zenodo.org/records/{rid}/export/json", L)[0])
    except Exception as e:
        print("ERROR record", rid, str(e)[:100], "(a concept id? list the version id)", flush=True); continue
    m = rec["metadata"]; lic = ((m.get("rights") or [{}])[0].get("id") or "")
    if not OK.match(lic):
        print("SKIP licence", rid, name, lic, flush=True); continue
    entries = list((rec.get("files") or {}).get("entries", {}).values())
    total = sum(f.get("size") or 0 for f in entries)
    base = f"datasets/zenodo/{name}"
    doi = (rec.get("pids") or {}).get("doi", {}).get("identifier")
    meta = {"record": rid, "doi": doi, "title": m.get("title"),
            "creators": [(c.get("person_or_org") or {}).get("name") for c in m.get("creators", [])],
            "publication_date": m.get("publication_date"), "license": lic, "url": f"https://zenodo.org/records/{rid}",
            "total_bytes": total, "files": [{"key": f["key"], "size": f.get("size"), "checksum": f.get("checksum")} for f in entries]}
    if total > MAX:
        meta["skipped"] = f"{total} bytes, over the 2 GB limit"
        write_file(base + "/_record.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
        print(f"SKIP size {rid} {name}: {total / 1e9:.2f} GB", flush=True); continue
    write_file(base + "/_record.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
    if not already_have(done, base + "/_record.json"):
        record("zenodo", f"{rid}/_record", base + "/_record.json", meta["url"], f"{lic} (Zenodo record {rid}, DOI {doi})", {"kind": "metadata"})
    n = 0
    for f in entries:
        key = f["key"]; rel = f"{base}/{key.replace('/', '_')}"
        if already_have(done, rel): continue
        url = f["links"]["content"]
        try:
            if (f.get("size") or 0) > 100 * 1024 * 1024:
                stream(url, rel)
            else:
                data, _, _ = fetch(url, L, timeout=3600); write_file(rel, data)
        except Exception as e:
            print("ERROR file", rid, key, str(e)[:100], flush=True); continue
        record("zenodo", f"{rid}/{key}", rel, url, f"{lic} (Zenodo record {rid}, DOI {doi})",
               {"kind": "dataset-file", "title": m.get("title", "")[:200]})
        n += 1
    print(f"{name}: {n} files saved, {total / 1e6:.1f} MB ({lic})", flush=True)
