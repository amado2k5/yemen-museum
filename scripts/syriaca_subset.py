"""Syriaca.org TEI records about one country, taken from Turkey's snapshot of srophe/syriaca-data (read-only, commit in
Turkey's manifest) instead of another clone (Iraq's res_syriaca.py, made country-generic for Syria, 26 Dec 2026).
Kept: places whose <geo> point lies in the country's box (scripts/countries/<country>.json, pleiades_bbox) or whose
record names the country; persons and works whose record points to one of those places.

  HARVEST_MANIFEST=texts-syriaca python3 -u scripts/syriaca_subset.py syria
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import load_manifest, already_have, write_file, record

T = "/Volumes/LaCie/turkey-museum-raw"
country = sys.argv[1]
box = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{country}.json")))["pleiades_bbox"]
NAMES = {"syria": re.compile(r"\bSyria\b|\bSyrie\b|\bSyrien\b|\bSuriye\b|سوريا|سورية|ܣܘܪܝܐ")}[country]
src = {}
with open(f"{T}/manifests/harvest_manifest-git.jsonl", encoding="utf8") as f:
    for line in f:
        e = json.loads(line)
        if e["source"] == "syriaca": src[e["local_path"]] = e
done = load_manifest()
GEO = re.compile(r"<geo>\s*(-?[\d.]+)[ ,]+(-?[\d.]+)\s*</geo>")
PLACE = re.compile(r"syriaca\.org/place/(\d+)")


def files(kind):
    d = f"{T}/datasets/syriaca/data/{kind}/tei"
    return sorted(os.path.join(d, n) for n in os.listdir(d) if n.endswith(".xml") and not n.startswith("._"))


keep = set(); by_box = by_name = 0
for p in files("places"):
    t = open(p, encoding="utf8", errors="replace").read()
    pid = os.path.basename(p)[:-4]; ok = False
    for lat, lon in GEO.findall(t):
        lat, lon = float(lat), float(lon)
        if box[0] <= lon <= box[2] and box[1] <= lat <= box[3]: ok = True
    if ok: keep.add(pid); by_box += 1
    elif NAMES.search(t): keep.add(pid); by_name += 1
print(len(keep), f"places ({by_box} in the box, {by_name} naming {country})", flush=True)
counts = {}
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
        rel = f"datasets/syriaca-{country}/{kind}/{pid}.xml"
        if already_have(done, rel): c += 1; continue
        write_file(rel, open(p, "rb").read())
        record("syriaca", e["source_id"], rel, e["source_url"], e["license"], {"kind": "dataset-file", "commit": e.get("commit"),
               "copied_from": f"turkey-museum-raw/{tl}", "filter": f"{country} box or names {country}" if kind == "places" else "points to a kept place"})
        c += 1
    counts[kind] = c; print(kind, c, flush=True)
write_file(f"datasets/syriaca-{country}/_filter.json", json.dumps({"rule": f"places with a <geo> point in {box} or naming {country}; persons and works pointing to them",
           "source": "srophe/syriaca-data snapshot in turkey-museum-raw/datasets/syriaca (commit in Turkey's manifest-git)", "counts": counts}, indent=1).encode())
print("done", flush=True)
