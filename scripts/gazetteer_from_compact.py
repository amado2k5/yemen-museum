"""Usage: gazetteer_from_compact.py <country>. Writes wikidata/queries/<country>-settlements.json, the input of gazetteer.py, from the compact file on the drive.

Wikidata's query service answered the question "every settlement of Indonesia" with errors (26 December 2026). The items are
already here, so only the list of types that are settlements (subclasses of Q486972) is asked, a hundred types at a time.
"""
import collections, gzip, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gazetteer import _sparql, ROOT
C = sys.argv[1]; CFG = json.load(open(os.path.join(ROOT, f"scripts/countries/{C}.json")))["gazetteer"]; LOC = CFG.get("local_lang")
OUT = os.path.join(ROOT, f"wikidata/queries/{C}-settlements.json"); items = []; types = collections.Counter()
ids = lambda v: [x if isinstance(x, str) else x.get("id") for x in (v or [])]
with gzip.open(os.path.join(ROOT, "index/wikidata/compact.jsonl.gz"), "rt", encoding="utf8") as f:
    for l in f:
        e = json.loads(l)
        if CFG["wikidata_country"] not in ids(e.get("country")): continue
        t = ids(e.get("instance_of"))
        if t: items.append((e, t)); types.update(t)
todo = sorted(types); ok = set(); print("items of", C, len(items), "types", len(todo), flush=True)
for k in range(0, len(todo), 100):
    rows = _sparql("SELECT DISTINCT ?t WHERE { VALUES ?t { %s } ?t wdt:P279* wd:Q486972 }" % " ".join("wd:" + x for x in todo[k:k + 100]))
    ok |= {r["t"]["value"].rsplit("/", 1)[1] for r in rows}; time.sleep(1)
out = []
for e, t in items:
    if not ok & set(t): continue
    lab = e["label"]; r = {"wikidata": e["id"], "types": sorted(set(t) & ok), "parents": sorted({x for x in ids(e.get("located_in")) if x}),
                           "geonames": [e["ids"]["geonames"]] if isinstance(e.get("ids"), dict) and isinstance(e["ids"].get("geonames"), str) else []}
    for k, v in (("en", lab.get("en") or (lab.get(LOC) if LOC == "id" else None)), ("ar", lab.get("ar")), ({"id": "label_id"}.get(LOC, LOC), lab.get(LOC))):
        if k and v: r[k] = v
    c = e.get("coord")
    if c: r["coord"] = [c["lat"], c["lon"]]
    out.append(r)
json.dump({"source": "index/wikidata/compact.jsonl.gz; types: subclasses of Q486972", "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "licence": "CC0", "items": out}, open(OUT, "w"), ensure_ascii=False)
print("settlement types", len(ok), "settlements", len(out), "with a position", sum("coord" in r for r in out), flush=True)
