"""More open museum collections, filtered to the country (CC0 records and images only).

  python3 scripts/museums.py egypt aic       # Art Institute of Chicago: place_of_origin = country, is_public_domain
  python3 scripts/museums.py egypt walters   # The Walters Art Museum open data (CC0): culture/period/dynasty words
  python3 scripts/museums.py turkey penn     # Penn Museum collections CSV (CC BY 4.0), cut to the country's rows; metadata only

A country with scripts/countries/<country>-match.json: every record must also pass its country test (openmuseum.country_match);
false matches go to museums/<museum>/withdrawn-not-<country>.jsonl. Per-source settings: <country>-museums.json.

museums/<museum>/metadata/<id>.json and museums/<museum>/images/<id>[-n].jpg. Resumable through the manifest.
"""
import csv, json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record

country, museum = sys.argv[1], sys.argv[2]
cfg = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{country}.json")))
done = load_manifest()
limiter = RateLimiter(3)
_mp = os.path.join(os.path.dirname(__file__), "countries", f"{country}-museums.json")
MCFG = json.load(open(_mp, encoding="utf8")) if os.path.exists(_mp) else {}
USE_MATCH = os.path.exists(os.path.join(os.path.dirname(__file__), "countries", f"{country}-match.json"))
n_wd = 0


def test(oid, label, **fields):
    """The country test; a false match gets its withdrawal line. Returns the match (or {}) when kept, None when withdrawn."""
    global n_wd
    if not USE_MATCH: return {}
    from openmuseum import country_match
    mt = country_match(country, **fields)
    if mt["keep"]:
        from openmuseum import blocked, withhold_extra   # the content screens: blocked organisations dropped (count only); Iraq's flags kept
        flat = lambda xs: " ".join(str(x) for x in xs or [] if x)
        if blocked(str(label or ""), flat(fields.get("title")), flat(fields.get("text")), flat(fields.get("culture"))):
            globals()["n_blocked"] = globals().get("n_blocked", 0) + 1; return None
        wx = withhold_extra(country, flat(fields.get("title")) or str(label or ""), flat(fields.get("text")), flat(fields.get("title")))
        return {**{k: v for k, v in mt.items() if k != "keep"}, **wx}
    n_wd += 1
    os.makedirs(os.path.join(ROOT, "museums", museum), exist_ok=True)
    with open(os.path.join(ROOT, "museums", museum, f"withdrawn-not-{country}.jsonl"), "a", encoding="utf8") as f:
        f.write(json.dumps({"id": oid, "title": label, "reason": mt["reason"], "terms": mt["terms"]}, ensure_ascii=False) + "\n")
    return None
n_meta = n_img = n_err = 0


def save_meta(src, oid, rel, url, lic, obj, match=None):
    global n_meta
    if already_have(done, rel): return
    write_file(rel, json.dumps(obj, ensure_ascii=False, indent=1).encode())
    record(src, oid, rel, url, lic, {"kind": "metadata", **({"match": match} if match else {})}); n_meta += 1


def save_img(src, oid, rel, urls, lic):
    global n_img, n_err
    if already_have(done, rel): return
    for u in urls:
        try:
            data, _, _ = fetch(u, limiter, timeout=180)
            write_file(rel, data); record(src, oid, rel, u, lic, {"kind": "image"}); n_img += 1; return
        except Exception as e:
            err = str(e)[:120]
    n_err += 1; print("ERROR image", oid, err, flush=True)


if museum == "aic":
    LIC = "CC0 1.0 (Art Institute of Chicago, is_public_domain=true)"
    places = MCFG.get("aic_places") or [cfg["wikidata"].get("place_name", country.capitalize())]
    fields = "id,title,is_public_domain,image_id,alt_image_ids,place_of_origin,date_display,department_title,artist_display,medium_display,credit_line,api_link"
    page = 1
    while True:
        q = {"query": {"bool": {"must": [{"terms": {"place_of_origin.keyword": places}}, {"term": {"is_public_domain": True}}]}},
             "limit": 100, "page": page, "fields": "*"}
        data, _, _ = fetch("https://api.artic.edu/api/v1/artworks/search", limiter, data=json.dumps(q).encode(),
                           accept="application/json", content_type="application/json")
        d = json.loads(data)
        if page == 1: print("AIC public-domain records from", places, d["pagination"]["total"], flush=True)
        for o in d["data"]:
            oid = o["id"]
            mt = test(oid, o.get("title"), place=[o.get("place_of_origin")], culture=[o.get("style_title")], title=[o.get("title")])
            if mt is None: continue
            save_meta("aic", oid, f"museums/aic/metadata/{oid}.json", o["api_link"], LIC, o, mt)
            for k, img in enumerate([o.get("image_id")] + (o.get("alt_image_ids") or [])):
                if not img or os.environ.get("AIC_IMAGES") != "1": continue   # artic.edu IIIF answers 403 to scripts
                base = f"https://www.artic.edu/iiif/2/{img}/full"
                save_img("aic", oid, f"museums/aic/images/{oid}-{k}.jpg",
                         [f"{base}/1686,/0/default.jpg", f"{base}/843,/0/default.jpg"], LIC)
        if page >= d["pagination"]["total_pages"] or page * 100 >= 10000: break
        page += 1

elif museum == "walters":
    LIC = "CC0 1.0 (The Walters Art Museum open data)"
    base = "https://raw.githubusercontent.com/WaltersArtMuseum/api-thewalters-org/main/"
    for f in ("art.csv", "media.csv"):
        rel = f"museums/walters/{f}"
        if not already_have(done, rel):
            data, _, _ = fetch(base + f, limiter, timeout=300); write_file(rel, data)
            record("walters", f, rel, base + f, LIC, {"kind": "dump"})
    words = cfg["museum_filters"]["culture_words"]
    art = list(csv.DictReader(open(os.path.join(ROOT, "museums/walters/art.csv"), encoding="utf8")))
    pick = [a for a in art if any(w in " ".join([a.get("Culture") or "", a.get("Period") or "", a.get("Dynasty") or "",
                                                  a.get("Keywords") or ""]).lower() for w in words)]
    print("Walters records", len(art), "selected", len(pick), flush=True)
    media = {}
    for m in csv.DictReader(open(os.path.join(ROOT, "museums/walters/media.csv"), encoding="utf8")):
        media.setdefault(m["ObjectID"], []).append(m)
    for a in pick:
        oid = a["ObjectID"]
        mt = test(oid, a.get("Title"), culture=[a.get("Culture"), a.get("Period"), a.get("Dynasty"), a.get("Reign"), a.get("Style")],
                  title=[a.get("Title")], text=[a.get("Keywords"), a.get("Description"), a.get("ObjectName")])
        if mt is None: continue
        save_meta("walters", oid, f"museums/walters/metadata/{oid}.json", a.get("ResourceURL") or base, LIC,
                  {"object": a, "media": media.get(oid, [])}, mt)
        for k, m in enumerate(sorted(media.get(oid, []), key=lambda m: int(m.get("Rank") or 99))):
            if m.get("MediaType") == "Image" and m.get("ImageURL") and os.environ.get("WALTERS_IMAGES") == "1":   # 403 after ~20 files
                save_img("walters", oid, f"museums/walters/images/{oid}-{k}.jpg", [m["ImageURL"]], LIC)

elif museum == "penn":
    # The whole CSV (about 150 MB, CC BY 4.0, images not included) is read from a temporary file and cut to the rows that
    # pass the country test; collections.penn.museum's image terms are not open, so no images.
    import tempfile, urllib.request
    from common import UA
    LIC = "CC BY 4.0 (Penn Museum collections data; images not included)"
    url = "https://collections.penn.museum/collections/assets/data/Penn_Museum_Collections_Data.csv"
    local = os.path.join(ROOT, "museums/penn/Penn_Museum_Collections_Data.csv")   # Iraq: already fetched by files.py (iraq-files.json)
    if not os.path.exists(local) and os.environ.get("PENN_CSV"): local = os.environ["PENN_CSV"]   # Syria: read Iraq's copy of the same CSV (read-only), never fetched again
    if os.path.exists(local):
        class _T: name = local
        tmp = _T()
    else:
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=900) as r:
            while True:
                b = r.read(8 << 20)
                if not b: break
                tmp.write(b)
        tmp.close()
    import io
    csv.field_size_limit(1 << 30)
    out = io.StringIO(); kept = 0   # a quick word sieve first (culture_words of <country>.json), then the country test
    import re as _re
    words = _re.compile("|".join(_re.escape(w.strip()) for w in cfg["museum_filters"]["culture_words"] if len(w.strip()) > 3), _re.I)
    with open(tmp.name, newline="", encoding="utf8") as f:
        rd = csv.DictReader(f); w = csv.DictWriter(out, fieldnames=rd.fieldnames + ["match_tier", "match_terms", "made_outside", "human_remains", "image_withheld"], lineterminator="\n"); w.writeheader()
        for row in rd:
            blob = " ".join(row.get(k) or "" for k in ("placeName", "siteName", "culture", "cultureArea", "period", "objectName", "title", "locus"))
            if not words.search(blob): continue
            mt = test(row.get("identifier"), row.get("objectName"), place=[row.get("placeName"), row.get("siteName"), row.get("locus")],
                      culture=[row.get("culture"), row.get("cultureArea"), row.get("period")], title=[row.get("title"), row.get("objectName")],
                      text=[row.get("description"), row.get("iconography")])
            if mt is None: continue
            w.writerow({**row, "match_tier": mt.get("tier", ""), "match_terms": "; ".join(mt.get("terms") or []),
                        "made_outside": "; ".join(mt.get(f"made_outside_{country}") or []), "human_remains": "true" if mt.get("human_remains") else "",
                        "image_withheld": mt.get("image_withheld", "")}); kept += 1
    if tmp.name != local: os.remove(tmp.name)
    rel = f"museums/penn/penn-museum-{country}.csv"
    write_file(rel, out.getvalue().encode("utf8"))
    record("penn-museum", f"collections-csv-{country}", rel, url, LIC, {"kind": "dataset-file", "filtered": f"{kept} objects"})
    n_meta = kept; print("Penn rows kept", kept, flush=True)

print(json.dumps({"museum": museum, "metadata_saved": n_meta, "images_saved": n_img, "image_errors": n_err, "withdrawn_not_country": n_wd,
                  "blocked_count_only": globals().get("n_blocked", 0)}), flush=True)
