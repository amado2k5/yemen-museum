#!/usr/bin/env python3
"""Give the files this ground work made itself (index/, extra Wikidata parts) a manifest line with hash, size, licence and day.
Usage: MUSEUM_RAW=<folder> manifest_index.py <country>. Appends to manifests/harvest_manifest-index.jsonl; the last line for a path wins;
a file whose hash has not changed gets no new line."""
import glob, hashlib, json, os, sys, time
R = os.environ["MUSEUM_RAW"]; c = sys.argv[1]; M = f"{R}/manifests/harvest_manifest-index.jsonl"
CC0 = ("CC0 1.0 (Wikidata)", "cc0"); ODBL = ("ODbL 1.0 (OpenStreetMap contributors; joined with Wikidata, CC0)", "odbl")
last = {}
for f in glob.glob(f"{R}/manifests/harvest_manifest-*.jsonl"):
    if os.path.basename(f).startswith("._"): continue
    for l in open(f, encoding="utf-8"):
        d = json.loads(l); last[d.get("local_path")] = d.get("sha256")
out = []
for pat in ("index/wikidata/*", "index/must-not-miss/*.json", "index/gazetteer/*", "wikidata/entities-extra/*.jsonl.gz", "wikidata/ids*.txt", "wikidata/queries/*", "wikidata/queries-extra/*"):
    for p in sorted(glob.glob(f"{R}/{pat}")):
        rel = os.path.relpath(p, R)
        if os.path.basename(p).startswith("._") or not os.path.isfile(p): continue
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if last.get(rel) == h: continue
        gaz = rel.startswith("index/gazetteer/") and rel.endswith("-places.jsonl")
        lic = ODBL if gaz else CC0
        if rel.startswith("index/gazetteer/") and not gaz: lic = ("CC0 1.0 (a list of facts made by the ground work)", "cc0")
        out.append({"source": "ground-work-index", "source_id": rel, "local_path": rel, "source_url": "https://www.openstreetmap.org/copyright" if gaz else "https://www.wikidata.org/",
                    "license": lic[0], "license_class": lic[1], "sha256": h, "file_size_bytes": os.path.getsize(p),
                    "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(os.path.getmtime(p))), "kind": "entities" if rel.startswith("wikidata/ent") else "index"})
with open(M, "a", encoding="utf-8") as f: f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in out)
print(c, "new lines", len(out))
