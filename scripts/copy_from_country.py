"""Copy files another country's harvest already holds (read-only there) into this folder, with the licence and source
that the other root's own manifest records for them, plus copied_from (Syria ground work, 26 Dec 2026).

  HARVEST_MANIFEST=texts-oracc-copied python3 -u scripts/copy_from_country.py /Volumes/LaCie/iraq-museum-raw \
      texts/oracc/atae-guzana.zip texts/oracc/dcclt-ebla.zip ...

A file is copied only when the other root's manifest records it and its size on disk still matches.
"""
import glob, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, load_manifest, already_have, record

other, rels = sys.argv[1], sys.argv[2:]
want = set(rels); found = {}
for mf in glob.glob(os.path.join(other, "manifests", "harvest_manifest*.jsonl")):
    if ".classified" in mf: continue
    for line in open(mf, encoding="utf8", errors="replace"):
        try: e = json.loads(line)
        except ValueError: continue
        if e.get("local_path") in want: found[e["local_path"]] = e
done = load_manifest()
for rel in rels:
    e = found.get(rel); src = os.path.join(other, rel)
    if not e or not os.path.exists(src) or os.path.getsize(src) != e.get("file_size_bytes"):
        print("NOT COPIED (not in the other manifest or size differs):", rel, flush=True); continue
    if already_have(done, rel): print("have", rel, flush=True); continue
    dst = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst + ".part"); os.replace(dst + ".part", dst)
    extra = {k: v for k, v in e.items() if k not in ("source", "source_id", "local_path", "source_url", "license",
                                                    "license_class", "sha256", "file_size_bytes", "timestamp_utc")}
    extra["copied_from"] = src
    record(e["source"], e["source_id"], rel, e["source_url"], e["license"], extra)
    print("copied", rel, flush=True)
