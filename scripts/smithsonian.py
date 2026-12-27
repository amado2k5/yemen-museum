"""Smithsonian Open Access (AWS open-data bucket, no key): records that mention the country, from chosen units.

  python3 scripts/smithsonian.py egypt               # metadata: museums/smithsonian/<unit>/records.jsonl
  python3 scripts/smithsonian.py egypt --images      # then CC0 images of those records (max 3000 px)

Only records whose metadata_usage.access is CC0 are kept. Units: fsg/nmaa (National Museum of Asian Art: Freer and
Sackler), nmnhanthro (anthropology), chndm (Cooper Hewitt), nmah (American History), sil (Libraries), eepa (Eliot
Elisofon photographic archives), naa (National Anthropological Archives), sia (Smithsonian Archives).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record

B = "https://smithsonian-open-access.s3-us-west-2.amazonaws.com/metadata/edan"
_mp = os.path.join(os.path.dirname(__file__), "countries", f"{sys.argv[1]}-museums.json")
_units = (json.load(open(_mp, encoding="utf8")).get("smithsonian_units") if os.path.exists(_mp) else None)
UNITS = os.environ["SI_UNITS"].split(",") if os.environ.get("SI_UNITS") else _units or ((["nmafa"] if sys.argv[1] == "morocco" else []) + ["fsg", "nmaa", "nmnhanthro", "chndm", "nmah", "sil", "eepa", "naa", "sia"])
USE_MATCH = os.path.exists(os.path.join(os.path.dirname(__file__), "countries", f"{sys.argv[1]}-match.json"))
WITHDRAWN = []
BLOCKED_N = [0]
LIC = "CC0 1.0 (Smithsonian Open Access, metadata_usage.access=CC0)"
L = RateLimiter(5)
country = sys.argv[1]
cfg = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{country}.json")))
WORDS = re.compile(r"\b(" + "|".join(cfg.get("museum_filters", {}).get("text_words") or ["egypt\\w*", "cairo", "alexandria", "coptic", "fatimid", "mamluk", "ayyubid",
                                       "tulunid", "ptolemaic", "pharaoh\\w*", "nubia\\w*", "giza", "luxor", "thebes",
                                       "aswan", "fayum", "memphis, egypt", "misr"]) + r")\b", re.I)
done = load_manifest()


def cc0(rec):
    return ((rec.get("content") or {}).get("descriptiveNonRepeating") or {}).get("metadata_usage", {}).get("access") == "CC0"


def interesting(rec):
    c = rec.get("content") or {}
    text = json.dumps([c.get("indexedStructured"), (c.get("descriptiveNonRepeating") or {}).get("title"),
                       c.get("freetext", {}).get("place"), c.get("freetext", {}).get("geoLocation"),
                       c.get("freetext", {}).get("culture") if isinstance(c.get("freetext"), dict) else None],
                      ensure_ascii=False)
    if not WORDS.search(text): return False
    if not USE_MATCH: return True
    # the word sieve finds the bird, the dye and Turkish as a style too: the record must pass the country test
    from openmuseum import country_match
    ist = c.get("indexedStructured") or {}; ft = c.get("freetext") if isinstance(c.get("freetext"), dict) else {}
    lab = lambda xs: [x.get("content") if isinstance(x, dict) else x for x in xs or []]
    geo = [v.get("content") if isinstance(v, dict) else v for g in ist.get("geoLocation") or [] if isinstance(g, dict) for v in g.values()]
    title = ((c.get("descriptiveNonRepeating") or {}).get("title") or {}).get("content")
    mt = country_match(country, place=lab(ist.get("place")) + geo + lab(ft.get("place")) + lab(ft.get("geoLocation")),
                       culture=lab(ist.get("culture")) + lab(ft.get("culture")), title=[title],
                       text=lab(ist.get("topic")) + lab(ft.get("notes"))[:3] + lab(ft.get("objectType")))
    if not mt["keep"]:
        WITHDRAWN.append({"id": rec.get("id"), "title": title, "reason": mt["reason"], "terms": mt["terms"]}); return False
    rec["_match"] = {k: v for k, v in mt.items() if k != "keep"}
    from openmuseum import blocked, withhold_extra   # the content screens (count only for the hard block; Iraq's flags in _match)
    notes = " ".join(str(x) for x in lab(ft.get("notes"))[:3] if x)
    if blocked(title, notes, json.dumps(lab(ist.get("topic")), ensure_ascii=False)):
        BLOCKED_N[0] += 1; return False
    rec["_match"].update(withhold_extra(country, title or "", notes, " ".join(str(x) for x in lab(ft.get("objectType")) if x), json.dumps(lab(ist.get("object_type")))))
    return True


if "--images" not in sys.argv:
    for unit in UNITS:
        rel = f"museums/smithsonian/{unit}/records.jsonl"
        if already_have(done, rel): print("kept", rel); continue
        try:
            idx, _, _ = fetch(f"{B}/{unit}/index.txt", L)
        except Exception as e:
            print("no unit", unit, str(e)[:80]); continue
        keep, seen, bad = [], 0, 0
        for url in idx.decode().split():
            data, _, _ = fetch(url, L, timeout=600)
            for line in data.decode("utf8", "replace").splitlines():
                if not line.strip(): continue
                seen += 1
                try: r = json.loads(line)
                except ValueError: bad += 1; continue
                if not isinstance(r, dict): bad += 1; continue
                try: ok = cc0(r) and interesting(r)
                except (AttributeError, TypeError): bad += 1; continue
                if ok: keep.append(json.dumps(r, ensure_ascii=False) if "_match" in r else line)
        write_file(rel, ("\n".join(keep) + "\n").encode())
        record("smithsonian", unit, rel, f"{B}/{unit}/index.txt", LIC, {"kind": "metadata", "records": len(keep), "scanned": seen, "unreadable_lines": bad})
        print(f"{unit}: scanned {seen:,}, kept {len(keep):,}, unreadable {bad}, withdrawn by the country test {len(WITHDRAWN):,}, blocked (count only) {BLOCKED_N[0]}", flush=True)
        if USE_MATCH:
            os.makedirs(os.path.join(ROOT, f"museums/smithsonian/{unit}"), exist_ok=True)
            with open(os.path.join(ROOT, f"museums/smithsonian/{unit}/withdrawn-not-{country}.jsonl"), "w", encoding="utf8") as f:
                for w_ in WITHDRAWN: f.write(json.dumps(w_, ensure_ascii=False) + "\n")
            WITHDRAWN.clear()
else:
    _cfgm = json.load(open(_mp, encoding="utf8")) if os.path.exists(_mp) else {}
    if _cfgm.get("smithsonian_images") is False:   # Iraq: ids.si.edu's robots.txt disallows every agent but a few search engines
        sys.exit("smithsonian_images is false for this country (ids.si.edu robots.txt: User-agent: * Disallow: /); metadata only")
    n = err = 0
    for unit in UNITS:
        p = os.path.join(ROOT, f"museums/smithsonian/{unit}/records.jsonl")
        if not os.path.exists(p): continue
        for line in open(p, encoding="utf8"):
            if not line.strip(): continue
            r = json.loads(line); rid = r.get("id")
            media = (((r.get("content") or {}).get("descriptiveNonRepeating") or {}).get("online_media") or {}).get("media") or []
            for k, m in enumerate(media):
                if m.get("type") != "Images" or (m.get("usage") or {}).get("access") != "CC0": continue
                url = m.get("content") or ""
                if "ids.si.edu" in url: url += ("&" if "?" in url else "?") + "max=3000"
                rel = f"museums/smithsonian/{unit}/images/{re.sub(r'[^A-Za-z0-9._-]', '_', rid)}-{k}.jpg"
                if already_have(done, rel): continue
                try:
                    img, _, _ = fetch(url, L, timeout=300)
                    write_file(rel, img); record("smithsonian", rid, rel, url, LIC, {"kind": "image"}); n += 1
                except Exception as e:
                    err += 1; print("ERROR", rid, str(e)[:100], flush=True)
    print(json.dumps({"images_saved": n, "errors": err}), flush=True)
