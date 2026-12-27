"""Syriaca.org TEI records about Iraq, taken from Turkey's snapshot of srophe/syriaca-data (read-only, commit in
Turkey's manifest) instead of a second clone. Kept: places whose <geo> point lies in Iraq's box (scripts/countries/
iraq.json) or whose record names Iraq; persons and works whose record points to one of those places.

  HARVEST_MANIFEST=res-syriaca python3 scripts/res_syriaca.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import load_manifest, already_have, write_file, record

T = "/Volumes/LaCie/turkey-museum-raw"
box = json.load(open(os.path.join(os.path.dirname(__file__), "countries", "iraq.json"))).get("pleiades_bbox", [38.7, 29.0, 48.7, 37.4])
src = {}
with open(f"{T}/manifests/harvest_manifest-git.jsonl", encoding="utf8") as f:
    for line in f:
        e = json.loads(line)
        if e["source"] == "syriaca": src[e["local_path"]] = e
done = load_manifest()
GEO = re.compile(r"<geo>\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*</geo>")
IRAQ = re.compile(r"\bIraq\b|\bIrak\b|العراق")
PLACE = re.compile(r"syriaca\.org/place/(\d+)")


def files(kind):
    d = f"{T}/datasets/syriaca/data/{kind}/tei"
    return sorted(os.path.join(d, n) for n in os.listdir(d) if n.endswith(".xml") and not n.startswith("._"))


keep = set(); n = 0
for p in files("places"):
    t = open(p, encoding="utf8", errors="replace").read()
    pid = os.path.basename(p)[:-4]; ok = False
    for lat, lon in GEO.findall(t):
        lat, lon = float(lat), float(lon)
        if box[0] <= lon <= box[2] and box[1] <= lat <= box[3]: ok = True
    if ok or IRAQ.search(t): keep.add(pid)
print(len(keep), "places in Iraq's box or naming Iraq", flush=True)
for kind in ("places", "persons", "works"):
    c = 0
    for p in files(kind):
        pid = os.path.basename(p)[:-4]
        if kind == "places":
            if pid not in keep: continue
        else:
            t = open(p, encoding="utf8", errors="replace").read()
            if not (set(PLACE.findall(t)) & keep): continue
        tl = f"datasets/syriaca/data/{kind}/tei/{pid}.xml"; e = src.get(tl)
        if not e: continue
        rel = f"datasets/syriaca-iraq/{kind}/{pid}.xml"
        if already_have(done, rel): c += 1; continue
        write_file(rel, open(p, "rb").read())
        record("syriaca", e["source_id"], rel, e["source_url"], e["license"], {"kind": "dataset-file", "commit": e.get("commit"), "copied_from": f"turkey-museum-raw/{tl}", "filter": "iraq box or names Iraq" if kind == "places" else "points to a kept place"})
        c += 1
    print(kind, c, flush=True)
print("done", flush=True)
