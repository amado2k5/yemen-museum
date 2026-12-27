"""Copy the Syria records out of the neighbours' finished open-museum sets instead of downloading them again.

  HARVEST_MANIFEST=met       python3 scripts/seed_from_neighbours.py syria met [--dry]
  HARVEST_MANIFEST=cleveland python3 scripts/seed_from_neighbours.py syria cleveland [--dry]
  HARVEST_MANIFEST=walters   python3 scripts/seed_from_neighbours.py syria walters

The Iraq, Turkey and Egypt folders on this drive hold the Met's and Cleveland's open-access records (CC0) that their own
harvests kept. Each saved record is read (read-only), put through this country's test and screens exactly as met.py and
cleveland.py would (openmuseum.country_match, blocked, withhold_extra), and copied with its image into this folder, with a
manifest line naming the original source URL, the licence and the folder it was copied from ("copied_from"). The later
met.py and cleveland.py runs then skip every object already copied, so nothing is fetched twice. walters: the CC0 art.csv
and media.csv dumps are copied as they are. Nothing is written in the neighbours' folders.
"""
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, load_manifest, already_have, record

country, source = sys.argv[1], sys.argv[2]
DRY = "--dry" in sys.argv
NEIGHBOURS = [d for d in ("/Volumes/LaCie/iraq-museum-raw", "/Volumes/LaCie/turkey-museum-raw", "/Volumes/LaCie/egypt-museum-raw",
                          "/Volumes/LaCie/morocco-museum-raw") if os.path.isdir(d) and os.path.abspath(d) != os.path.abspath(ROOT)]


def last_lines(folder, name):
    """local_path -> last manifest line, from a neighbour's manifests/harvest_manifest*-<name>.jsonl (read-only)."""
    out = {}
    md = os.path.join(folder, "manifests")
    for f in sorted(os.listdir(md)) if os.path.isdir(md) else []:
        if f.startswith("._") or not f.endswith(".jsonl") or ".classified" in f: continue
        if not (f == f"harvest_manifest-{name}.jsonl" or f == "harvest_manifest.jsonl" or f == "harvest_manifest-recheck.jsonl"): continue
        for line in open(os.path.join(md, f), encoding="utf8", errors="replace"):
            try: e = json.loads(line)
            except ValueError: continue
            out[e.get("local_path")] = e
    return out


def copy(src, rel):
    dst = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst + ".part"); os.replace(dst + ".part", dst)


def seed_met(done):
    import met
    met.COUNTRY = country
    from openmuseum import blocked, withhold_extra
    API, LIC = met.API, met.LICENSE
    counts = {"read": 0, "kept": 0, "copied_meta": 0, "copied_image": 0, "not_country": 0, "blocked": 0, "withheld": 0, "already": 0}
    seen = set()
    for folder in [f for f in NEIGHBOURS if "egypt" not in f and "morocco" not in f]:   # Egypt's set is the Egyptian Art department and Morocco's is Moroccan: not worth the slow reads
        d = os.path.join(folder, "met-open-access", "metadata")
        if not os.path.isdir(d): continue
        lines = last_lines(folder, "met")
        for name in sorted(os.listdir(d)):
            if name.startswith("._") or not name.endswith(".json"): continue
            oid = name[:-5]
            if oid in seen: continue
            seen.add(oid)
            try: obj = json.load(open(os.path.join(d, name), encoding="utf8"))
            except Exception: continue
            counts["read"] += 1
            if not obj.get("isPublicDomain"): continue
            mt = met.match_of(obj)
            if not mt or not mt["keep"]: counts["not_country"] += 1; continue
            tags = " ".join(t.get("term") or "" for t in obj.get("tags") or [] if isinstance(t, dict))
            if blocked(obj.get("title"), tags, obj.get("culture"), obj.get("creditLine")): counts["blocked"] += 1; continue   # count only
            mx = {"match": {k: v for k, v in mt.items() if k != "keep"}}
            mx.update(withhold_extra(country, obj.get("title") or "", tags, f"{obj.get('objectName')} {obj.get('classification')} {obj.get('medium')}"))
            counts["kept"] += 1
            if DRY:
                print("KEEP", oid, mt["tier"], mt["terms"][:3], "|", (obj.get("title") or "")[:70], "|", obj.get("country"), obj.get("culture"))
                continue
            meta_rel = f"met-open-access/metadata/{oid}.json"
            src_from = {"copied_from": os.path.join(folder, "met-open-access")}
            if not already_have(done, meta_rel):
                copy(os.path.join(d, name), meta_rel)
                record("met", oid, meta_rel, f"{API}/objects/{oid}", LIC, {"kind": "metadata", **mx, **src_from}); counts["copied_meta"] += 1
            else: counts["already"] += 1
            if mx.get("image_withheld"): counts["withheld"] += 1; continue
            img_rel = f"met-open-access/images/{oid}.jpg"
            src = os.path.join(folder, img_rel)
            e = lines.get(img_rel) or {}
            if not os.path.exists(src) or e.get("withdrawn") or already_have(done, img_rel): continue
            copy(src, img_rel)
            record("met", oid, img_rel, e.get("source_url") or obj.get("primaryImage") or "", LIC,
                   {"kind": "image", "image_variant": e.get("image_variant", "primaryImage"), **mx, **src_from}); counts["copied_image"] += 1
    print(json.dumps(counts, indent=1))


def seed_cleveland(done):
    from openmuseum import country_match, blocked, withhold_extra
    API = "https://openaccess-api.clevelandart.org/api/artworks/"
    LIC = "CC0 1.0 (Cleveland Museum of Art Open Access)"
    counts = {"read": 0, "kept": 0, "copied_meta": 0, "copied_image": 0, "not_country": 0, "blocked": 0, "withheld": 0, "not_cc0": 0}
    seen = set()
    for folder in NEIGHBOURS:
        d = os.path.join(folder, "cleveland-open-access", "metadata")
        if not os.path.isdir(d): continue
        lines = last_lines(folder, "cleveland")
        for name in sorted(os.listdir(d)):
            if name.startswith("._") or not name.endswith(".json"): continue
            rid = name[:-5]
            if rid in seen: continue
            seen.add(rid)
            try: r = json.load(open(os.path.join(d, name), encoding="utf8"))
            except Exception: continue
            counts["read"] += 1
            if (r.get("share_license_status") or "").upper() != "CC0": counts["not_cc0"] += 1; continue
            mt = country_match(country, place=[r.get("find_spot")], culture=r.get("culture") or [], title=[r.get("title")],
                               text=[r.get("description"), r.get("type"), r.get("technique")])
            if not mt["keep"]: counts["not_country"] += 1; continue
            if blocked(r.get("title"), r.get("description"), " ".join(r.get("culture") or [])): counts["blocked"] += 1; continue
            mx = {"match": {k: v for k, v in mt.items() if k != "keep"}}
            mx.update(withhold_extra(country, r.get("title") or "", r.get("description") or "", f"{r.get('type')} {r.get('technique')}"))
            counts["kept"] += 1
            if DRY:
                print("KEEP", rid, mt["tier"], mt["terms"][:3], "|", (r.get("title") or "")[:70], "|", r.get("culture"), r.get("find_spot")); continue
            meta_rel = f"cleveland-open-access/metadata/{rid}.json"
            src_from = {"copied_from": os.path.join(folder, "cleveland-open-access")}
            if not already_have(done, meta_rel):
                copy(os.path.join(d, name), meta_rel)
                record("cleveland", rid, meta_rel, f"{API}{rid}", LIC, {"kind": "metadata", "accession_number": r.get("accession_number"), **mx, **src_from})
                counts["copied_meta"] += 1
            if mx.get("image_withheld"): counts["withheld"] += 1; continue
            img_rel = f"cleveland-open-access/images/{rid}.jpg"
            src = os.path.join(folder, img_rel); e = lines.get(img_rel) or {}
            if not os.path.exists(src) or e.get("withdrawn") or already_have(done, img_rel): continue
            copy(src, img_rel)
            record("cleveland", rid, img_rel, e.get("source_url") or ((r.get("images") or {}).get("web") or {}).get("url") or "", LIC,
                   {"kind": "image", "image_variant": "web", "accession_number": r.get("accession_number"), **mx, **src_from})
            counts["copied_image"] += 1
    print(json.dumps(counts, indent=1))


def seed_walters(done):
    LIC = "CC0 1.0 (The Walters Art Museum open data)"
    base = "https://raw.githubusercontent.com/WaltersArtMuseum/api-thewalters-org/main/"
    for f in ("art.csv", "media.csv"):
        rel = f"museums/walters/{f}"
        if already_have(done, rel): print("kept", rel); continue
        for folder in NEIGHBOURS:
            src = os.path.join(folder, rel)
            if os.path.exists(src) and os.path.getsize(src) > 1000:
                copy(src, rel)
                record("walters", f, rel, base + f, LIC, {"kind": "dump", "copied_from": os.path.join(folder, "museums/walters")})
                print("copied", rel, "from", folder); break


if __name__ == "__main__":
    done = load_manifest()
    {"met": seed_met, "cleveland": seed_cleveland, "walters": seed_walters}[source](done)
