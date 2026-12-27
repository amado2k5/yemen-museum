"""Phase 2: Cleveland Museum of Art, department "Egyptian and Ancient Near Eastern Art", CC0 records only (cc0=1).

  python3 scripts/cleveland.py --images 50    # all CC0 metadata, plus the web image of the first 50 records
  python3 scripts/cleveland.py --images all   # every CC0 web image (ask first)

Metadata: cleveland-open-access/metadata/{id}.json (one record each, as the API returns it).
Images: cleveland-open-access/images/{id}.jpg, the "web" rendition (about 900 px), never the print or full TIFF.
Each record's own share_license_status must read CC0, or it is skipped. Resumable through the manifest.
The department also holds Near Eastern objects; the summary counts how many name Egypt in their culture.
"""
import argparse, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record

API = "https://openaccess-api.clevelandart.org/api/artworks/"
DEPT = "Egyptian and Ancient Near Eastern Art"
LICENSE = "CC0 1.0 (Cleveland Museum of Art Open Access)"
limiter = RateLimiter(5)


FILTER = {"department": DEPT}


def query(skip, limit=100):
    q = urllib.parse.urlencode({**FILTER, "cc0": 1, "skip": skip, "limit": limit})
    data, _, _ = fetch(f"{API}?{q}", limiter)
    return json.loads(data)


def main():
    global FILTER
    ap = argparse.ArgumentParser(); ap.add_argument("--images", default="50"); ap.add_argument("--country", default="egypt")
    a = ap.parse_args()
    max_images = None if a.images == "all" else int(a.images)
    mf = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{a.country}.json"))).get("museum_filters", {})
    filters = [{"department": mf["cleveland_department"]}] if mf.get("cleveland_department") else \
              [{"q": q} for q in mf.get("cleveland_search", [])]
    done = load_manifest()
    records, seen = [], set()
    for FILTER in filters:
        total = query(0, 1)["info"]["total"]; skip = 0
        print(f"{FILTER}, cc0=1: {total} records")
        while skip < total:
            page = query(skip); skip += 100
            if not page["data"]: break
            for r in page["data"]:
                if r["id"] not in seen: seen.add(r["id"]); records.append(r)
    counts = {"records": len(records), "cc0": 0, "not_cc0": 0, "egypt_culture": 0, "with_web_image": 0,
              "meta_saved": 0, "images_saved": 0, "images_kept": 0, "errors": 0, "not_country": 0}
    use_match = not mf.get("cleveland_department") and os.path.exists(os.path.join(os.path.dirname(__file__), "countries", f"{a.country}-match.json"))
    if use_match:   # searches hit every field (provenance, exhibitions): each record must pass the country test on its own fields
        from openmuseum import country_match
        os.makedirs(os.path.join(ROOT, "cleveland-open-access"), exist_ok=True)
        wd = open(os.path.join(ROOT, f"cleveland-open-access/withdrawn-not-{a.country}.jsonl"), "w", encoding="utf8")
        from openmuseum import polite as _polite   # images through robots.txt and any Crawl-delay of the image host
    errors, img_n = [], 0
    for r in records:
        rid = r["id"]
        if (r.get("share_license_status") or "").upper() != "CC0":
            counts["not_cc0"] += 1; continue
        counts["cc0"] += 1
        mx = {}
        if use_match:
            mt = country_match(a.country, place=[r.get("find_spot")], culture=r.get("culture") or [], title=[r.get("title")],
                               text=[r.get("description"), r.get("type"), r.get("technique")])
            if not mt["keep"]:
                counts["not_country"] += 1
                wd.write(json.dumps({"id": rid, "title": r.get("title"), "culture": r.get("culture"), "reason": mt["reason"],
                                     "terms": mt["terms"], "url": r.get("url")}, ensure_ascii=False) + "\n"); continue
            mx = {"match": {k: v for k, v in mt.items() if k != "keep"}}
            from openmuseum import blocked, withhold_extra
            if blocked(r.get("title"), r.get("description"), " ".join(r.get("culture") or [])):
                counts["blocked"] = counts.get("blocked", 0) + 1; continue
            mx.update(withhold_extra(a.country, r.get("title") or "", r.get("description") or "", f"{r.get('type')} {r.get('technique')}"))
        if any(a.country[:5] in (c or "").lower() for c in (r.get("culture") or [])): counts["egypt_culture"] += 1
        meta_rel = f"cleveland-open-access/metadata/{rid}.json"
        if not already_have(done, meta_rel):
            write_file(meta_rel, json.dumps(r, ensure_ascii=False, indent=1).encode())
            record("cleveland", rid, meta_rel, f"{API}{rid}", LICENSE,
                   {"kind": "metadata", "accession_number": r.get("accession_number"), **mx})
            counts["meta_saved"] += 1
        elif use_match and any((done.get(meta_rel) or {}).get(k) != mx.get(k) for k in ("human_remains", "image_withheld")):
            # Iraq, 26 Dec 2026: the flags were sharpened after the first pass; the manifest's last line carries the new ones
            record("cleveland", rid, meta_rel, f"{API}{rid}", LICENSE,
                   {"kind": "metadata", "accession_number": r.get("accession_number"), **mx, "reflagged": True})
            counts["reflagged"] = counts.get("reflagged", 0) + 1
        web = ((r.get("images") or {}).get("web") or {}).get("url")
        if not web: continue
        if mx.get("image_withheld"): counts["image_withheld"] = counts.get("image_withheld", 0) + 1; continue
        counts["with_web_image"] += 1
        if max_images is not None and img_n >= max_images: continue
        img_n += 1
        img_rel = f"cleveland-open-access/images/{rid}.jpg"
        if already_have(done, img_rel):
            counts["images_kept"] += 1; continue
        try:
            img, _, _ = (_polite(web, timeout=120) if use_match else fetch(web, limiter, timeout=120))
            write_file(img_rel, img)
            record("cleveland", rid, img_rel, web, LICENSE,
                   {"kind": "image", "image_variant": "web", "accession_number": r.get("accession_number"), **mx})
            counts["images_saved"] += 1
        except Exception as e:
            counts["errors"] += 1; errors.append(f"{rid}: {str(e)[:160]}")
    print(json.dumps(counts, indent=1))
    for e in errors[:20]: print("ERROR", e)


if __name__ == "__main__":
    main()
