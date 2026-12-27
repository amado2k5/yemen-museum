"""HDX (data.humdata.org, the UN OCHA Humanitarian Data Exchange): download the resources of listed datasets whose
licence is open. The CKAN API (/api/3/action/package_show) is read once per dataset; robots.txt has no rules (26 Dec 2026).

  HARVEST_MANIFEST=hdx python3 scripts/hdx.py iraq     # datasets in scripts/countries/<country>-hdx.txt
                                                       # ("<dataset name> <folder> [format,format,...]")

places/hdx/<folder>/<file> (or the folder given as a path) plus _dataset.json (title, source, licence, dates, resources).
Licences accepted: CC0, CC BY, CC BY-IGO, CC BY-SA, ODbL, public domain. "hdx-other" and anything else is listed and skipped
(read the dataset's own licence note and add it by hand if it is really open). ODbL is share-alike: noted on every line.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record

L = RateLimiter(0.5)
OPEN = {"cc0", "cc-by", "cc-by-igo", "cc-by-sa", "hdx-odc-odbl", "odc-odbl", "hdx-pddl", "other-pd-nr", "hdx-odc-by"}
MAX = 2 * 1024 ** 3
done = load_manifest()
country = sys.argv[1]
for line in open(os.path.join(os.path.dirname(__file__), "countries", f"{country}-hdx.txt")):
    if not line.strip() or line.startswith("#"): continue
    parts = line.split()
    name, folder = parts[0], parts[1]
    formats = {f.lower() for f in parts[2].split(",")} if len(parts) > 2 and parts[2] != "-" else None
    # Optional 4th column (Indonesia, 26 Dec 2026): a regex the resource's file name must match, e.g. "_1km" to take the
    # 1 km rasters of a WorldPop set without its 100 m ones. Lines with three columns or fewer behave as before.
    name_re = re.compile(parts[3]) if len(parts) > 3 else None
    base = folder if "/" in folder else f"places/hdx/{folder}"
    try:
        d = json.loads(fetch(f"https://data.humdata.org/api/3/action/package_show?id={name}", L)[0])["result"]
    except Exception as e:
        print("ERROR dataset", name, str(e)[:100], flush=True); continue
    lic_id = d.get("license_id") or ""
    lic = f"{d.get('license_title')} ({lic_id}); HDX dataset {name}, source: {d.get('dataset_source')}, organisation: {(d.get('organization') or {}).get('title')}"
    if lic_id in ("hdx-odc-odbl", "odc-odbl"): lic += "; ODbL share-alike: a derived database must be shared under ODbL"
    meta = {"dataset": name, "title": d.get("title"), "url": f"https://data.humdata.org/dataset/{name}", "license_id": lic_id,
            "license_title": d.get("license_title"), "license_other": d.get("license_other"), "source": d.get("dataset_source"),
            "organisation": (d.get("organization") or {}).get("title"), "dataset_date": d.get("dataset_date"),
            "methodology": d.get("methodology"), "notes": (d.get("notes") or "")[:4000],
            "resources": [{"name": r.get("name"), "format": r.get("format"), "size": r.get("size"), "url": r.get("url")} for r in d.get("resources", [])]}
    write_file(base + "/_dataset.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
    if lic_id not in OPEN:
        meta["skipped"] = f"licence {lic_id} not on the open list"
        write_file(base + "/_dataset.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
        print("SKIP licence", name, lic_id, flush=True); continue
    if not already_have(done, base + "/_dataset.json"):
        record("hdx", f"{name}/_dataset", base + "/_dataset.json", meta["url"], lic, {"kind": "metadata"})
    n = 0
    for r in d.get("resources", []):
        fmt = (r.get("format") or "").lower()
        if formats and fmt not in formats: continue
        if name_re and not name_re.search(os.path.basename(urllib.parse.urlparse(r.get("url") or "").path)): continue
        if (r.get("size") or 0) > MAX:
            print("SKIP size", name, r.get("name"), r.get("size"), flush=True); continue
        url = r["url"]
        fn = urllib.parse.unquote(os.path.basename(urllib.parse.urlparse(url).path)) or re.sub(r"\W+", "-", r.get("name") or "file")
        rel = f"{base}/{fn}"
        if already_have(done, rel): continue
        try:
            data, _, _ = fetch(url, L, timeout=900); write_file(rel, data)
        except Exception as e:
            print("ERROR file", name, fn, str(e)[:100], flush=True); continue
        record("hdx", f"{name}/{r.get('id')}", rel, url, lic, {"kind": "dataset-file", "title": (d.get("title") or "")[:200], "format": fmt})
        n += 1
    print(f"{name}: {n} files saved ({lic_id})", flush=True)
