"""Itiner-e (digital atlas of ancient roads): the route segments inside one country's bounding box.

  python3 scripts/itinere.py morocco

Streams the nightly NDJSON export (https://itiner-e.org/route-segments/download, one route segment per line) and keeps
every segment with at least one vertex inside the box. Files: datasets/itiner-e/route-segments-<country>.ndjson,
the same as a GeoJSON FeatureCollection, and _filter.json. Licence CC BY 4.0. Keep the certainty fields: the
research paper calls most Moroccan routes conjectural.
"""
import json, os, sys, tempfile, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, write_file, record

L = RateLimiter(1.0)
URL = "https://itiner-e.org/route-segments/download"
LIC = ("CC BY 4.0 (Itiner-e: the digital atlas of ancient roads, (c) 2024 Brughmans, Pazout, de Soto and Bjerregaard "
       "Vahlstrup, https://itiner-e.org/about)")
BOXES = {"morocco": (-17.2, 20.7, -0.9, 36.0),   # west, south, east, north
         "turkey": (25.6, 35.8, 44.9, 42.2),
         "iraq": (38.7, 29.0, 48.7, 37.4),
         "syria": (35.5, 32.2, 42.5, 37.4)}   # Syria ground work, 26 Dec 2026
# Optional: a country outline (geoBoundaries ADM1, simplified) to mark each kept segment in_country true/false; the box
# alone also catches the Greek islands, Bulgaria, Syria, the Caucasus and Iran, kept as context for border-crossing roads.
OUTLINE = {"iraq": ("places/admin-divisions/geoBoundaries-IRQ-ADM1-all.zip", "geoBoundaries-IRQ-ADM1_simplified.geojson"),
           "turkey": ("places/admin-divisions/geoBoundaries-TUR-ADM1-all.zip", "geoBoundaries-TUR-ADM1_simplified.geojson"),
           "syria": ("places/admin-divisions/geoBoundaries-SYR-ADM1-all.zip", "geoBoundaries-SYR-ADM1_simplified.geojson")}


def rings_of(country):
    if country not in OUTLINE: return None
    import zipfile
    zp, member = OUTLINE[country]
    gj = json.loads(zipfile.ZipFile(os.path.join(ROOT, zp)).read(member))
    rings = []
    for f in gj["features"]:
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            r = poly[0]; xs = [p[0] for p in r]; ys = [p[1] for p in r]
            rings.append((min(xs), min(ys), max(xs), max(ys), r))
    return rings


def inside(pt, rings):
    x, y = pt[0], pt[1]
    for x0, y0, x1, y1, r in rings:
        if not (x0 <= x <= x1 and y0 <= y <= y1): continue
        c = False; j = len(r) - 1
        for i in range(len(r)):
            if (r[i][1] > y) != (r[j][1] > y) and x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]: c = not c
            j = i
        if c: return True
    return False


def coords(g):
    if not g: return
    c = g.get("coordinates")
    def walk(x):
        if isinstance(x, (list, tuple)) and x and isinstance(x[0], (int, float)): yield x
        elif isinstance(x, (list, tuple)):
            for y in x: yield from walk(y)
    if g.get("type") == "GeometryCollection":
        for gg in g.get("geometries", []): yield from coords(gg)
    else: yield from walk(c)


def main():
    country = sys.argv[1]; w, s, e, n = BOXES[country]
    L.wait(); t = tempfile.NamedTemporaryFile(delete=False, suffix=".ndjson")
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=1800) as r:
        name = r.headers.get("Content-Disposition", "")
        while True:
            b = r.read(8 << 20)
            if not b: break
            t.write(b)
    t.close()
    kept, total = [], 0; rings = rings_of(country)
    for line in open(t.name, encoding="utf8"):
        if not line.strip(): continue
        total += 1
        seg = json.loads(line)
        if any(w <= p[0] <= e and s <= p[1] <= n for p in coords(seg.get("geometry"))):
            if rings is not None: seg["in_country"] = any(inside(p, rings) for p in coords(seg.get("geometry")))
            kept.append(seg)
    os.remove(t.name)
    base = "datasets/itiner-e"
    rel = f"{base}/route-segments-{country}.ndjson"
    write_file(rel, "".join(json.dumps(k, ensure_ascii=False) + "\n" for k in kept).encode())
    record("itiner-e", f"route-segments-{country}", rel, URL, LIC, {"kind": "dataset-file", "filtered": f"{len(kept)} of {total} segments"})
    fc = {"type": "FeatureCollection", "features": [{"type": "Feature", "geometry": k.get("geometry"),
                                                       "properties": {a: b for a, b in k.items() if a != "geometry"}} for k in kept]}
    rel = f"{base}/route-segments-{country}.geojson"
    write_file(rel, json.dumps(fc, ensure_ascii=False).encode())
    record("itiner-e", f"route-segments-{country}-geojson", rel, URL, LIC, {"kind": "dataset-file", "filtered": f"{len(kept)} segments"})
    write_file(f"{base}/_filter.json", json.dumps({"source": URL, "export": name, "bbox_wsen": [w, s, e, n], "segments_total": total,
                                                   "segments_kept": len(kept), "licence": LIC,
                                                   "segments_in_country": sum(1 for k in kept if k.get("in_country")) if rings is not None else None,
                                                   "outline": OUTLINE.get(country),
                                                   "static_release": "https://doi.org/10.5281/zenodo.17122148"}, indent=1).encode())
    record("itiner-e", "_filter", f"{base}/_filter.json", URL, LIC, {"kind": "metadata"})
    print(f"{len(kept)} of {total} segments kept", flush=True)


if __name__ == "__main__":
    main()
