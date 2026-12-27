"""The Met, public-domain objects only (isPublicDomain == true, CC0): a department (Egypt: Egyptian Art, 10) or, for a
country without one (Morocco), the union of the search queries in museum_filters.met_search.

  python3 scripts/met.py --country morocco

  python3 scripts/met.py --limit 50     # pilot: the first 50 public-domain objects, in object-id order
  python3 scripts/met.py                # the whole department (ask first)

Saves met-open-access/metadata/{objectID}.json and met-open-access/images/{objectID}.jpg. The image is primaryImage,
or primaryImageSmall when the original is over 15 MB; which one was used goes into the manifest ("image_variant").
Objects that are not public domain are skipped and listed in met-open-access/not-public-domain.txt (no file saved).
Resumable: anything already in the manifest with the same size on disk is skipped.
"""
import argparse, json, os, re, sys, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, safe_url, load_manifest, already_have, write_file, record

API = "https://collectionapi.metmuseum.org/public/collection/v1"
LICENSE = "CC0 1.0 (The Met Open Access, isPublicDomain=true)"
MAX_ORIGINAL = 15 * 1024 * 1024
limiter = RateLimiter(15)
COUNTRY = None   # set in main(); when scripts/countries/<country>-match.json exists, every object must pass its country test


def match_of(obj):
    """The country test on the Met's own fields (place fields first; openmuseum.country_match), or None when not used."""
    if not COUNTRY or not os.path.exists(os.path.join(os.path.dirname(__file__), "countries", f"{COUNTRY}-match.json")): return None
    from openmuseum import country_match
    g = lambda *ks: [obj.get(k) for k in ks if obj.get(k)]
    return country_match(COUNTRY, place=g("country", "region", "subregion", "city", "state", "county", "locale", "locus", "excavation", "river"),
                         culture=g("culture", "period", "dynasty", "reign"), title=g("title"),
                         text=[t.get("term") for t in obj.get("tags") or [] if isinstance(t, dict)] + g("objectName", "medium"),
                         context=g("artistNationality") + [d for d in g("department") if re.search(r"European|American|Modern|Costume", d)])


def head_size(url):
    import urllib.request
    limiter.wait()
    try:
        req = urllib.request.Request(safe_url(url), method="HEAD", headers={"User-Agent": "islam.museum research (https://islam.museum)"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return int(r.headers.get("Content-Length") or 0)
    except Exception:
        return 0


def one(oid, done):
    meta_rel = f"met-open-access/metadata/{oid}.json"
    if already_have(done, meta_rel) and already_have(done, f"met-open-access/images/{oid}.jpg"):
        return "ok", oid, {"meta": "kept", "image": "kept"}   # finished earlier: no request at all
    data, url, _ = fetch(f"{API}/objects/{oid}", limiter)
    obj = json.loads(data)
    if not obj.get("isPublicDomain"):
        return "not_pd", oid, None
    mt = match_of(obj)
    if mt is not None and not mt["keep"]:
        return "not_country", oid, {"id": oid, "title": obj.get("title"), "reason": mt["reason"], "terms": mt["terms"],
                                    "culture": obj.get("culture"), "country": obj.get("country"), "url": obj.get("objectURL")}
    mx = {"match": {k: v for k, v in mt.items() if k != "keep"}} if mt else {}
    if mt is not None:   # the content screens (Iraq: depictions of prophets or Companions keep their record, without the image)
        from openmuseum import blocked, withhold_extra
        tags = " ".join(t.get("term") or "" for t in obj.get("tags") or [] if isinstance(t, dict))
        if blocked(obj.get("title"), tags, obj.get("culture"), obj.get("creditLine")): return "blocked", oid, None
        mx.update(withhold_extra(COUNTRY, obj.get("title") or "", tags, f"{obj.get('objectName')} {obj.get('classification')} {obj.get('medium')}"))
    out = {"meta": "kept"}
    if not already_have(done, meta_rel):
        write_file(meta_rel, json.dumps(obj, ensure_ascii=False, indent=1).encode())
        record("met", oid, meta_rel, f"{API}/objects/{oid}", LICENSE, {"kind": "metadata", **mx})
        out["meta"] = "saved"
    big, small = obj.get("primaryImage") or "", obj.get("primaryImageSmall") or ""
    if mx.get("image_withheld"):
        out["image"] = f"withheld ({mx['image_withheld']})"; return "ok", oid, out
    if not (big or small):
        out["image"] = "none"; return "ok", oid, out
    img_rel = f"met-open-access/images/{oid}.jpg"
    if already_have(done, img_rel):
        out["image"] = "kept"; return "ok", oid, out
    variant, src = "primaryImage", big
    if not big or head_size(big) > MAX_ORIGINAL:
        variant, src = "primaryImageSmall", small or big
    try:
        img, _, _ = fetch(src, limiter, timeout=180)
    except urllib.error.HTTPError as e:
        if variant == "primaryImage" and small:
            variant, src = "primaryImageSmall", small
            img, _, _ = fetch(src, limiter, timeout=180)
        else:
            out["image"] = f"error {e.code}"; return "ok", oid, out
    if variant == "primaryImage" and len(img) > MAX_ORIGINAL and small:
        variant, src = "primaryImageSmall", small
        img, _, _ = fetch(src, limiter, timeout=180)
    write_file(img_rel, img)
    record("met", oid, img_rel, src, LICENSE, {"kind": "image", "image_variant": variant, **mx})
    out["image"] = variant
    return "ok", oid, out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--country", default="egypt")
    ap.add_argument("--threads", type=int, default=4); a = ap.parse_args()
    global COUNTRY; COUNTRY = a.country
    mf = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{a.country}.json"))).get("museum_filters", {})
    if mf.get("met_department"):
        dep = mf["met_department"]
        ids_rel = f"met-open-access/department-{dep}-objectIDs.json"
        ids_path = os.path.join(ROOT, ids_rel)
        if not os.path.exists(ids_path):
            data, _, _ = fetch(f"{API}/objects?departmentIds={dep}", limiter)
            write_file(ids_rel, data)
        ids = json.load(open(ids_path))["objectIDs"]
    else:   # no department of its own: the union of the country's search queries (q, geoLocation, ...)
        import urllib.parse
        ids_rel = "met-open-access/search-objectIDs.json"
        ids_path = os.path.join(ROOT, ids_rel)
        if not os.path.exists(ids_path):
            per = {}
            for q in mf.get("met_search", []):
                got, off = [], 0   # v1/search was retired on 2026-10-01; v1.1/search pages with offset and limit
                while True:
                    data, _, _ = fetch(f"{API.replace('/v1', '/v1.1')}/search?" + urllib.parse.urlencode({**q, "offset": off, "limit": 100}), limiter)
                    d = json.loads(data); page = d.get("objectIDs") or []
                    got += page; off += len(page)
                    if not page or off >= (d.get("total") or 0): break
                per[urllib.parse.urlencode(q)] = got
            union = sorted({i for v in per.values() for i in v})
            write_file(ids_rel, json.dumps({"objectIDs": union, "queries": {k: len(v) for k, v in per.items()}}).encode())
        ids = json.load(open(ids_path))["objectIDs"]
        from openmuseum import museum_cfg   # Iraq: the whole Ancient West Asian Art department (3) as well, every object through the test
        for dep in museum_cfg(a.country).get("met_departments_union") or []:
            drel = f"met-open-access/department-{dep}-objectIDs.json"
            if not os.path.exists(os.path.join(ROOT, drel)):
                data, _, _ = fetch(f"{API}/objects?departmentIds={dep}", limiter)
                write_file(drel, data)
            extra = json.load(open(os.path.join(ROOT, drel)))["objectIDs"]
            print(f"{drel} lists {len(extra)} objects")
            ids = sorted(set(ids) | set(extra))
        for frel in museum_cfg(a.country).get("met_ids_files") or []:   # Indonesia: object ids found offline in a CC0 MetObjects.csv copy
            fp = os.path.join(ROOT, frel)
            if not os.path.exists(fp): print("missing", frel); continue
            extra = json.load(open(fp))["objectIDs"]
            print(f"{frel} lists {len(extra)} objects")
            ids = sorted(set(ids) | set(int(i) for i in extra))
    print(f"{ids_rel} lists {len(ids)} objects (with any department union)")
    done = load_manifest()
    notpd_path = os.path.join(ROOT, "met-open-access/not-public-domain.txt")
    notpd = set(open(notpd_path).read().split()) if os.path.exists(notpd_path) else set()
    wd_path = os.path.join(ROOT, f"met-open-access/withdrawn-not-{a.country}.jsonl")   # false matches: one line each, no file saved
    if os.path.exists(wd_path): notpd |= {str(json.loads(l)["id"]) for l in open(wd_path) if l.strip()}
    counts = {"public_domain": 0, "not_pd": 0, "not_country": 0, "blocked": 0, "errors": 0, "image": {}}
    errors = []
    todo = iter(i for i in ids if str(i) not in notpd)
    with ThreadPoolExecutor(a.threads) as pool:
        running = set()
        def submit():
            nxt = next(todo, None)
            if nxt is not None: running.add(pool.submit(one, nxt, done))
            return nxt is not None
        for _ in range(a.threads): submit()
        while running:
            f = next(as_completed(running)); running.discard(f)
            try:
                kind, oid, out = f.result()
                if kind == "blocked":
                    counts["blocked"] += 1   # count only, never the title (hard block)
                    with open(notpd_path, "a") as fh: fh.write(f"{oid}\n")
                elif kind == "not_country":
                    counts["not_country"] += 1
                    with open(wd_path, "a", encoding="utf8") as fh: fh.write(json.dumps(out, ensure_ascii=False) + "\n")
                elif kind == "not_pd":
                    counts["not_pd"] += 1
                    with open(notpd_path, "a") as fh: fh.write(f"{oid}\n")
                else:
                    counts["public_domain"] += 1
                    counts["image"][out["image"]] = counts["image"].get(out["image"], 0) + 1
            except Exception as e:
                counts["errors"] += 1; errors.append(str(e)[:200])
            if a.limit and counts["public_domain"] + len(running) >= a.limit:
                continue
            submit()
    print(json.dumps(counts, indent=1))
    for e in errors[:20]: print("ERROR", e)


if __name__ == "__main__":
    main()
