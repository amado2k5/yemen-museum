"""Gertrude Bell Archive (Newcastle University Library), photographs of one country, through the CONTENTdm API and IIIF.

  python3 scripts/gertrude_bell.py iraq

Written for Iraq on 26 December 2026 from what Turkey's source resolver did for one album (GB/3/1/15/1). The archive's
search pages are disallowed by robots.txt (/digital/search/, /digital/collection/<alias>/search/), but the CONTENTdm web
services (/digital/bl/dmwebservices/) and the IIIF image server are allowed, with Crawl-delay 1; openmuseum.polite obeys both.

  1. dmQuery over the photograph collection (p21051coll46) for the country's words (title, place name, description).
  2. Each page hit (a jp2 inside an album) is read with dmGetItemInfo. A page is kept when its own place name, description
     or title passes the country test (openmuseum.country_match), or when it belongs to an album whose title names only
     that country ("... travelling in Iraq").
  3. A page is saved only when its "License for reuse" field is CC BY-SA, CC BY, CC0 or public domain; the image at
     1600 px wide (/iiif/2/<alias>:<pointer>/full/1600,/0/default.jpg), as Turkey did.

Files: images/gertrude-bell/<album pointer>/<page pointer>.jpg and .json (the page record and the album title).
Photographs by Gertrude Bell (died 1926); rights holder Newcastle University; licence per page as published.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, load_manifest, already_have, write_file, record, NotAnImage
from openmuseum import polite, country_match, blocked, withhold_extra

COUNTRY = sys.argv[1]
HOST = "https://cdm21051.contentdm.oclc.org"
ALIAS = "p21051coll46"
API = f"{HOST}/digital/bl/dmwebservices/index.php?q="
WORDS = {"iraq": ["Iraq", "Mesopotamia", "Baghdad", "Babylon", "Samarra", "Mosul", "Basra", "Ctesiphon", "Ukhaidir", "Kerbela", "Karbala",
                  "Najaf", "Kufa", "Nineveh", "Nimrud", "Ashur", "Assur", "Kalat Shergat", "Hatra", "Erbil", "Arbil", "Kirkuk", "Tigris",
                  "Euphrates", "Hit", "Anah", "Kadhimain", "Kazimain", "Hillah", "Birs Nimrud", "Abu Dulaf", "Sulaimaniyah", "Mandali"],
         # Syria (26 Dec 2026): Bell crossed Syria in 1900, 1905, 1909, 1911 and 1914 (the spellings are those of her own captions)
         "syria": ["Syria", "Damascus", "Aleppo", "Palmyra", "Homs", "Hama", "Hauran", "Jebel Druze", "Druze", "Bosra", "Salkhad", "Kanawat",
                   "Shakka", "Ezra", "Mushennef", "Deraa", "Antioch", "Apamea", "Kalat Seman", "Kal'at Sim'an", "Serjilla", "Ruweiha", "Bara",
                   "Dana", "Kalb Lozeh", "Rakka", "Raqqa", "Rusafa", "Resafa", "Meskineh", "Abu Hureyra", "Kalat Jaber", "Deir ez Zor", "Deir",
                   "Kerak", "Latakia", "Kasr el Heir", "Euphrates", "Halebiyeh", "Zelebiyeh", "Membij", "Carchemish", "Jerablus", "Tell Ahmar"]}
ONLY = {"iraq": re.compile(r"travel+ing in Iraq\.?\s*$|in Iraq\s*$|of Iraq\s*$|Mesopotamia\s*$", re.I),
        "syria": re.compile(r"travel+ing in Syria\.?\s*$|in Syria\s*$|of Syria\s*$", re.I)}
OPEN = re.compile(r"creativecommons\.org/licenses/by(?:-sa)?/|creativecommons\.org/publicdomain|public domain|\bCC BY(?:-SA)?\b|\bCC0\b", re.I)
BAD = re.compile(r"\b(?:nc|nd)\b|non-?commercial|no ?deriv", re.I)


def get(q):
    data, _, _ = polite(API + q, timeout=120)
    return json.loads(data)


def search(word):
    out, start = [], 1
    while True:
        s = urllib.parse.quote(f"CISOSEARCHALL^{word}^all^and", safe="^")
        d = get(f"dmQuery/{ALIAS}/{s}/title!covera!date!descri/title/1024/{start}/0/0/0/0/0/0/json")
        recs = d.get("records") or []
        out += recs
        total = int((d.get("pager") or {}).get("total") or 0)
        start += 1024
        if not recs or start > total: return out, total


def main():
    done = load_manifest()
    pages, albums = {}, {}
    for w in WORDS[COUNTRY]:
        recs, total = search(w)
        n = 0
        for r in recs:
            if r.get("filetype") == "cpd": albums[r["pointer"]] = r.get("title") or ""; continue
            parent = r.get("parentobject")
            if parent in (-1, "-1", None): parent = r["pointer"]
            pages.setdefault(r["pointer"], {"parent": int(parent), "hit": w}); n += 1
        print(f"{w}: {total} hits, {n} pages", flush=True)
    print(len(pages), "pages,", len(albums), "albums named in the hits", flush=True)
    counts = {"pages": len(pages), "kept": 0, "withdrawn": 0, "not_open": 0, "saved": 0, "already": 0, "withheld": 0, "blocked": 0, "errors": 0}
    wd = open(os.path.join(ROOT, "images", "gertrude-bell", f"withdrawn-not-{COUNTRY}.jsonl"), "a", encoding="utf8") \
        if os.makedirs(os.path.join(ROOT, "images", "gertrude-bell"), exist_ok=True) is None else None
    album_title = {}
    for ptr, info in sorted(pages.items()):
        parent = info["parent"]
        base = f"images/gertrude-bell/{parent}/{ptr}"
        if already_have(done, base + ".jpg"): counts["already"] += 1; counts["kept"] += 1; continue
        try:
            it = get(f"dmGetItemInfo/{ALIAS}/{ptr}/json")
            if parent not in album_title:
                try: album_title[parent] = (get(f"dmGetItemInfo/{ALIAS}/{parent}/json").get("title") or "") if parent != ptr else ""
                except Exception: album_title[parent] = albums.get(parent, "")
        except Exception as e:
            counts["errors"] += 1; print("ERROR", ptr, str(e)[:120], flush=True); continue
        s = lambda k: it.get(k) if isinstance(it.get(k), str) else ""
        atitle = album_title.get(parent) or ""
        mt = country_match(COUNTRY, place=[s("covera")], title=[s("title")], text=[s("descri"), s("local")])
        if not mt["keep"] and ONLY[COUNTRY].search(atitle) and not s("covera"):
            mt = {"keep": True, "tier": "album", "terms": [atitle[-60:]], "reason": ""}
        if not mt["keep"]:
            counts["withdrawn"] += 1
            wd.write(json.dumps({"id": ptr, "album": parent, "title": s("title")[:200], "place": s("covera")[:200], "reason": mt["reason"],
                                 "terms": mt.get("terms")}, ensure_ascii=False) + "\n"); continue
        if blocked(s("title"), s("descri"), s("local")): counts["blocked"] += 1; continue
        # An album page that carries only the album title ("... travelling in Egypt, Syria and Iraq") may show another country:
        # kept, flagged mixed_album, for the builder to check against the page itself.
        others = re.findall(r"\b(?:Egypt|Syria|Turkey|Lebanon|Arabia|Palestine|Jordan|Persia|Iran|India|Asia Minor|Anatolia|Cyprus|Greece|Italy|France)\b",
                            f"{s('title')} {atitle}")
        others = [o for o in others if o.lower() != COUNTRY]   # Syria: its own name is not "another country"
        if others and not s("covera") and mt.get("tier") in ("depicts", "album", "title-culture"):
            mt = {**mt, "tier": "mixed-album", "mixed_album": sorted(set(others))}
        lic = s("licens")
        if not lic or BAD.search(lic) or not OPEN.search(lic):
            counts["not_open"] += 1; continue
        counts["kept"] += 1
        flags = withhold_extra(COUNTRY, s("title"), s("descri"), "photograph", "photograph")
        meta = {"pointer": ptr, "album_pointer": parent, "album_title": atitle, "record": it,
                "match": {k: v for k, v in mt.items() if k != "keep"}, "license": lic, "rights_holder": s("rights"),
                "creator": s("creato") or "Gertrude Bell", "iiif_manifest": f"{HOST}/iiif/{ALIAS}:{parent}/manifest.json",
                "item_url": f"{HOST}/digital/collection/{ALIAS}/id/{ptr}", **flags}
        if not already_have(done, base + ".json"):
            write_file(base + ".json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
            record("gertrude-bell", ptr, base + ".json", meta["item_url"], f"{lic} (Gertrude Bell Archive, Newcastle University; photograph by Gertrude Bell, d. 1926)",
                   {"kind": "metadata", "title": s("title")[:200], **flags})
        if flags.get("image_withheld"): counts["withheld"] += 1; continue
        url = f"{HOST}/iiif/2/{ALIAS}:{ptr}/full/1600,/0/default.jpg"
        try:
            data, _, _ = polite(url, timeout=180)
            write_file(base + ".jpg", data)
        except NotAnImage as e:
            counts["errors"] += 1; print("not an image", ptr, flush=True); continue
        except Exception as e:
            counts["errors"] += 1; print("ERROR image", ptr, str(e)[:120], flush=True); continue
        record("gertrude-bell", ptr, base + ".jpg", url, f"{lic} (Gertrude Bell Archive, Newcastle University; photograph by Gertrude Bell, d. 1926)",
               {"kind": "image", "title": s("title")[:200], "album": atitle[:200], "place": s("covera")[:200], "match": meta["match"]})
        counts["saved"] += 1
        if counts["saved"] % 50 == 0: print(json.dumps(counts), flush=True)
    print(json.dumps(counts), flush=True)


if __name__ == "__main__":
    main()
