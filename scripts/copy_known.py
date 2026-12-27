"""Copy files another country's ground work already holds instead of downloading them again (Syria, 26 Dec 2026).

  HARVEST_MANIFEST=<name> python3 scripts/copy_known.py <list>     # scripts/countries/<list>.json, files.py's format

For each row [source, source_id, url, local path, licence], the manifests of Iraq's, Turkey's, Morocco's and Egypt's
folders (read-only) are searched for the same source URL. When one holds that file, with the size and SHA-256 its
manifest records, it is copied to this folder's local path and recorded here with the row's licence and a
`copied_from` field. Rows not found are left for files.py. The other folders are only read, never written.
"""
import glob, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, load_manifest, already_have, record, sha256_file

OTHERS = ["/Volumes/LaCie/iraq-museum-raw", "/Volumes/LaCie/turkey-museum-raw", "/Volumes/LaCie/morocco-museum-raw", "/Volumes/LaCie/egypt-museum-raw"]
by_url = {}
for root in OTHERS:
    for mf in glob.glob(os.path.join(root, "manifests", "harvest_manifest*.jsonl")):
        if ".classified" in mf: continue
        with open(mf, encoding="utf8") as f:
            for line in f:
                if not line.strip(): continue
                try: e = json.loads(line)
                except ValueError: continue
                u = e.get("source_url")
                if u and u not in by_url: by_url[u] = (root, e)

done = load_manifest()
n_copy = n_left = 0
for source, sid, url, rel, lic in json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{sys.argv[1]}.json"))):
    if already_have(done, rel): continue
    hit = by_url.get(url) or by_url.get(url.replace("https://", "http://"))
    if not hit: n_left += 1; continue
    root, e = hit
    src = os.path.join(root, e["local_path"])
    if not os.path.exists(src) or os.path.getsize(src) != e.get("file_size_bytes"): n_left += 1; continue
    dst = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst + ".part"); os.replace(dst + ".part", dst)
    if e.get("sha256") and sha256_file(dst) != e["sha256"]:
        os.remove(dst); print("sha mismatch, left for download:", rel, flush=True); n_left += 1; continue
    record(source, sid, rel, url, lic, {"kind": "file", "copied_from": f"{root}/{e['local_path']}"})
    n_copy += 1
    print("copied", rel, "<-", root.rsplit("/", 1)[1], flush=True)
print(f"{n_copy} copied, {n_left} left for download", flush=True)
