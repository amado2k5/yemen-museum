"""Add open coordinates to the gazetteer's places that Wikidata gives none (first written for Iraq, 26 Dec 2026).

  MUSEUM_RAW=<root> uv run --with openpyxl --with pyshp --with shapely python scripts/gazetteer_join.py iraq

Reads index/gazetteer/<country>-places.jsonl (built by gazetteer.py, left untouched) and writes a separate file,
index/gazetteer/<country>-coordinates-joined.jsonl: one line per place that gained a coordinate, with the source of
that coordinate, the admin unit the match was made in, and how the names matched. Summary: <country>-coordinates-joined-summary.json.

Matching rule (never by name alone across the country):
  1. Wikidata's P131 chain of each place (labels and parents fetched once, cached in
     wikidata/queries/<country>-gazetteer-join.json) is resolved top-down to OCHA's P-coded admin units: governorates by
     name, districts by name inside their resolved governorate, subdistricts by name inside their resolved district.
  2. The place's Arabic, English and Kurdish labels (and aliases) are matched, after normalisation, against the settlement
     names of one source inside the deepest resolved unit only (subdistrict, else district, else governorate); a
     subdistrict with no match is retried in its own district, never wider. The point must fall inside that unit's
     COD-AB polygon (3 km tolerance).
     A match is accepted only when it is unique in that unit (or all hits lie within 2 km of each other).
  3. Sources are tried in order: OCHA Iraq populated places 2021 (P-coded, CC BY-IGO), OCHA settlements 2014 (IOM
     placename database, CC BY-IGO), HOT OpenStreetMap populated places (ODbL 1.0, share-alike).
     Syria: OCHA Syria humanitarian locations 2020 (P-coded communities, CC BY-IGO), then HOT OpenStreetMap populated
     places (ODbL 1.0); admin units from the same OCHA workbook (SY P-codes), polygons from COD-AB 2026.
Licences of the inputs: Wikidata CC0; OCHA COD CC BY-IGO; OSM ODbL (credit "© OpenStreetMap contributors"; a database
derived from it must stay under ODbL, so every OSM-sourced line says so).
"""
import json, math, os, re, sys, time, unicodedata, urllib.parse, urllib.request, zipfile
from collections import defaultdict

ROOT = os.environ.get("MUSEUM_RAW") or "."
UA = "islam.museum research (https://islam.museum)"
COUNTRY = sys.argv[1]
CFG = {"iraq": dict(
    ocha21="places/hdx/ocha-populated-places-2021/iraq-populated-places-2021-p-coded.xlsx",
    ocha14="places/hdx/ocha-settlements-2014/irq_pplp_ocha_20140722.zip",
    hot="places/hdx/hotosm-populated-places/hotosm_irq_populated_places_osm_geojson.zip",
    codab="places/hdx/cod-ab-irq/irq_admin_boundaries.geojson.zip",
    governorate_class="Q841753"),
    # Syria (26 Dec 2026): OCHA Syria humanitarian locations 2020 (P-coded communities, CC BY-IGO) in place of Iraq's
    # 2021 and 2014 lists, then HOT OSM; COD-AB 2026 polygons carry the same SY P-codes as adm<n>_srcid.
    "syria": dict(
    ocha20="places/hdx/ocha-populated-places-2020/syr_humanitarian_locations_20200816.xlsx",
    hot="places/hdx/hotosm-populated-places/hotosm_syr_populated_places_osm_geojson.zip",
    codab="places/hdx/cod-ab-syr/syr_admin_boundaries.geojson.zip",
    governorate_class="Q517351"),
    # Indonesia (26 Dec 2026): OCHA COD-AB (BPS 2020 units, CC BY-IGO) gives the admin units (sheets idn_admin1-3 of the
    # workbook, keyed by their BPS codes, adm<n>_srcid: ID11 / ID1101 / ID1101010) and the desa and kelurahan points
    # (idn_adminpoints.geojson, level 4, 83,000 villages with their BPS codes); then HOT OpenStreetMap populated places,
    # which carry the same BPS codes as adm1-3_pcode. Polygons from the same COD-AB zip, streamed and simplified.
    "indonesia": dict(
    codab_xlsx="places/hdx/cod-ab-idn/idn_admin_boundaries.xlsx",
    hot="places/hdx/hotosm-populated-places/hotosm_idn_populated_places_osm_geojson.zip",
    codab="places/hdx/cod-ab-idn/idn_admin_boundaries.geojson.zip",
    governorate_class="Q5098")}[COUNTRY]
P = lambda *a: os.path.join(ROOT, *a)

# ---------------------------------------------------------------- names
PREFIX_AR = r"^(محافظة|محافظه|قرية|قريه|ناحية|ناحيه|قضاء|مجمع|حي|محلة|محله|منطقة|منطقه|مدينة|مدينه|تل|كوند|گوند|گوندی|دێی|گوندی)\s+"
PREFIX_EN = r"^(village of|qaryat|qaryah|qarya|nahiyat|nahia|nahiya|hay|hayy|mujamma|mojamaa|tall|tal|tel|gund|gundi)\s+"
SUFFIX_EN = r"\s+(governorate|province|village|town|city|district|sub-?district|nahiya|qada|qadha|qadaa|center|centre|markaz)$"


PREFIX_ID = r"^(provinsi|propinsi|daerah khusus ibukota|daerah khusus ibu kota|daerah istimewa|dki|kabupaten|kab\.?|kota administrasi|kota|kecamatan|kec\.?|distrik|desa|kelurahan|kampung|nagari|gampong|negeri)\s+"
SUFFIX_ID = r"\s+(regency|city|district|subdistrict|sub-district|village|province|special region)$"


def norm(s, ar=False):
    s = unicodedata.normalize("NFKC", s or "").strip().lower()
    if COUNTRY == "indonesia":   # Indonesian unit words (Kabupaten, Kota, Kecamatan, Desa ...), stripped before the shared rules
        s = re.sub(r"\(.*?\)", " ", s).strip(); s = re.sub(PREFIX_ID, "", s); s = re.sub(SUFFIX_ID, "", s)
    s = re.sub(r"\(.*?\)|⁦|⁩", " ", s).strip()
    s = re.sub(PREFIX_AR, "", s); s = re.sub(PREFIX_EN, "", s); s = re.sub(SUFFIX_EN, "", s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[\u064b-\u0652\u0640\u0670]", "", s)
    for a, b in (("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ٱ", "ا"), ("ة", "ه"), ("ى", "ي"), ("ی", "ي"), ("ک", "ك"), ("ە", "ه"),
                 ("ھ", "ه"), ("ۆ", "و"), ("ێ", "ي"), ("ڕ", "ر"), ("ڵ", "ل"), ("گ", "ك"), ("چ", "ج"), ("پ", "ب"), ("ڤ", "ف"), ("ژ", "ز")):
        s = s.replace(a, b)
    s = re.sub(r"^(al|el|ad|adh|ar|as|ash|at|az|an|ath)[\s\-']+", "", s)
    s = re.sub(r"^ال(?=..)", "", s)
    return re.sub(r"[^a-z0-9\u0621-\u064a]+", "", s)


def skel(s):
    """English consonant skeleton: tolerates vowel and doubling differences in transliteration (e.g. Hamdaniya/Hamdaniyah)."""
    s = norm(s)
    if not s or not s.isascii(): return None
    s = s.replace("kh", "x").replace("gh", "g").replace("sh", "s").replace("th", "t").replace("dh", "d").replace("q", "k")
    s = re.sub(r"[aeiouyhw']", "", s)
    s = re.sub(r"(.)\1+", r"\1", s)
    return s if len(s) >= 3 else None


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


# ---------------------------------------------------------------- Wikidata (labels, aliases, P131 chain)
def sparql(q):
    body = urllib.parse.urlencode({"query": q, "format": "json"}).encode()
    for k in range(6):
        try:
            req = urllib.request.Request("https://query.wikidata.org/sparql", data=body,
                                         headers={"User-Agent": UA, "Content-Type": "application/x-www-form-urlencoded"})
            out = json.loads(urllib.request.urlopen(req, timeout=300).read().decode("utf8"), strict=False)["results"]["bindings"]
            time.sleep(2); return out
        except Exception as e:
            print("wikidata retry", k, str(e)[:80], flush=True); time.sleep(20 * (k + 1))
    raise SystemExit("Wikidata query failed")


LANGS = ("ar", "en", "ckb", "ku", "mul", "arz", "fa", "tr", "syc", "arc")
ALIAS_LANGS = ("ar", "en", "ckb", "ku")
if COUNTRY == "indonesia":   # Indonesian and the regional languages with Wikipedias
    LANGS = ("id", "en", "mul", "jv", "su", "ms", "min", "ban", "bjn", "ace", "bug", "mad", "nl")
    ALIAS_LANGS = ("id", "en", "jv", "su", "ms")


def fetch_items(ids, cache):
    todo = [i for i in ids if i not in cache["items"]]
    for k in range(0, len(todo), 250):
        vals = " ".join("wd:" + i for i in todo[k:k + 250])
        q = f"""SELECT ?i ?l ?alias ?parent ?cls WHERE {{ VALUES ?i {{ {vals} }}
          OPTIONAL {{ ?i rdfs:label ?l FILTER(lang(?l) IN ({",".join('"%s"' % x for x in LANGS)})) }}
          OPTIONAL {{ ?i skos:altLabel ?alias FILTER(lang(?alias) IN ({",".join('"%s"' % x for x in ALIAS_LANGS)})) }}
          OPTIONAL {{ ?i wdt:P131 ?parent }} OPTIONAL {{ ?i wdt:P31 ?cls }} }}"""
        for b in sparql(q):
            i = b["i"]["value"].rsplit("/", 1)[1]
            e = cache["items"].setdefault(i, {"labels": {}, "aliases": [], "parents": [], "classes": []})
            if "l" in b: e["labels"][b["l"]["xml:lang"]] = b["l"]["value"]
            if "alias" in b and b["alias"]["value"] not in e["aliases"]: e["aliases"].append(b["alias"]["value"])
            if "parent" in b:
                p = b["parent"]["value"].rsplit("/", 1)[1]
                if p not in e["parents"]: e["parents"].append(p)
            if "cls" in b:
                c = b["cls"]["value"].rsplit("/", 1)[1]
                if c not in e["classes"]: e["classes"].append(c)
        for i in todo[k:k + 250]: cache["items"].setdefault(i, {"labels": {}, "aliases": [], "parents": [], "classes": []})
        print(f"wikidata items {min(k + 250, len(todo))}/{len(todo)}", flush=True)


# ---------------------------------------------------------------- sources
def load_ocha21():
    import openpyxl
    wb = openpyxl.load_workbook(P(CFG["ocha21"]), read_only=True)
    ws = [w for w in wb.worksheets if "master" in w.title.lower()] or wb.worksheets[:1]
    rows = list(ws[0].iter_rows(values_only=True)); h = rows[0]; out = []
    for r in rows[2:]:
        d = dict(zip(h, r))
        if not d.get("LONGITUDE"): continue
        out.append(dict(names_ar=[d.get("PLACE_AR"), d.get("PLACE_ALT")], names_en=[d.get("PLACE_EN")],
                        adm1=d["ADM1_PCODE"], adm2=d["ADM2_PCODE"], adm3=d["ADM3_PCODE"], id=d.get("ADM4_PCODE"),
                        lat=float(d["LATITUATE"]), lon=float(d["LONGITUDE"]),
                        label_en=d.get("PLACE_EN"), label_ar=d.get("PLACE_AR")))
    return out, rows


def admin_units(rows21):
    """OCHA admin names (2021 P-codes, IQGxxQxxNxx) per level, from the populated places table."""
    h = rows21[0]; units = {}
    for r in rows21[2:]:
        d = dict(zip(h, r))
        for lvl in (1, 2, 3):
            pc = d.get(f"ADM{lvl}_PCODE")
            if pc and pc not in units:
                units[pc] = dict(level=lvl, pcode=pc, en=d.get(f"ADM{lvl}_EN"), ar=d.get(f"ADM{lvl}_AR"),
                                 parent=d.get(f"ADM{lvl - 1}_PCODE") if lvl > 1 else None)
    return units


def load_ocha14(units):
    """2014 settlements: their own codes (IQ-G01, IQ-D001); districts mapped to 2021 P-codes by English name inside the governorate."""
    import shapefile, io
    z = zipfile.ZipFile(P(CFG["ocha14"]))
    base = [n[:-4] for n in z.namelist() if n.endswith(".shp") and not os.path.basename(n).startswith("._")][0]
    rd = shapefile.Reader(shp=io.BytesIO(z.read(base + ".shp")), dbf=io.BytesIO(z.read(base + ".dbf")), encoding="utf-8")
    gov = {norm(u["en"]): pc for pc, u in units.items() if u["level"] == 1}
    gov.update({"babylon": "IQG06", "babil": "IQG06", "dahuk": "IQG09", "duhok": "IQG09", "missan": "IQG14", "maysan": "IQG14", "ninewa": "IQG15", "ninawa": "IQG15", "salahaldin": "IQG18", "salahal-din": "IQG18", "thiqar": "IQG17",
                "sulaymaniyah": "IQG11", "sulaimaniya": "IQG11", "erbil": "IQG08", "arbil": "IQG08"})
    out, miss = [], set()
    for rec in rd.iterRecords():
        d = dict(zip([f[0] for f in rd.fields[1:]], rec))
        g = gov.get(norm(d["A1NameEn"]))
        a2 = None
        if g:
            cands = [pc for pc, u in units.items() if u["level"] == 2 and u["parent"] == g and (norm(u["en"]) == norm(d["A2NameEn"]) or skel(u["en"]) == skel(d["A2NameEn"]))]
            if len(cands) == 1: a2 = cands[0]
        if not g: miss.add(d["A1NameEn"])
        out.append(dict(names_ar=[d["PNameAr"]], names_en=[d["PNameEn"], d.get("PNameAlt1")], adm1=g, adm2=a2, adm3=None, id=d["PCode"],
                        lat=float(d["Latitude"]), lon=float(d["Longitude"]), label_en=d["PNameEn"], label_ar=d["PNameAr"]))
    if miss: print("2014 governorates not mapped:", sorted(miss), flush=True)
    return out


def load_hot():
    from shapely.geometry import shape
    z = zipfile.ZipFile(P(CFG["hot"]))
    name = [n for n in z.namelist() if n.endswith(".geojson") and not os.path.basename(n).startswith("._")][0]
    out = []
    for f in json.loads(z.read(name))["features"]:
        pr = f["properties"]
        if not (pr.get("name") or pr.get("name_ar") or pr.get("name_en")): continue
        if f["geometry"]["type"] not in ("Point", "Polygon", "MultiPolygon"): continue
        c = shape(f["geometry"]).representative_point() if f["geometry"]["type"] != "Point" else shape(f["geometry"])
        out.append(dict(names_ar=[pr.get("name_ar"), pr.get("name")], names_en=[pr.get("name_en"), pr.get("name"), pr.get("name_latin")],
                        adm1=pr.get("adm1_pcode"), adm2=pr.get("adm2_pcode"), adm3=pr.get("adm3_pcode"), id=pr.get("id"),
                        lat=c.y, lon=c.x, label_en=pr.get("name_en") or pr.get("name"), label_ar=pr.get("name_ar"), place=pr.get("place")))
    return out


def load_ocha20_syria():
    """Syria: OCHA humanitarian locations 2020 (sheet Location: communities and their admin1-4 P-codes, SY01 / SY0100 /
    SY010000 / Cxxxx) and the admin units of the sheets admin1, admin2 and admin3. Arabic subdistrict names that begin with
    "مركز" (the centre subdistrict of a district) are matched without that word."""
    import openpyxl
    wb = openpyxl.load_workbook(P(CFG["ocha20"]), read_only=True)
    units = {}
    for lvl in (1, 2, 3):
        rows = list(wb[f"admin{lvl}"].iter_rows(values_only=True)); h = rows[0]
        for r in rows[1:]:
            d = dict(zip(h, r)); pc = d.get(f"admin{lvl}Pcode")
            if not pc: continue
            ar = re.sub(r"^مركز\s+", "", d.get(f"admin{lvl}Name_ar") or "")
            units[pc] = dict(level=lvl, pcode=pc, en=d.get(f"admin{lvl}Name_en"), ar=ar, parent=d.get(f"admin{lvl - 1}Pcode") if lvl > 1 else None)
    rows = list(wb["Location"].iter_rows(values_only=True)); h = rows[0]; out = []
    for r in rows[1:]:
        d = dict(zip(h, r))
        if not d.get("Longitude_x") or not d.get("Latitude_y"): continue
        out.append(dict(names_ar=[d.get("LocationName_ar")], names_en=[d.get("LocationName_en")],
                        adm1=d.get("admin1Pcode"), adm2=d.get("admin2Pcode"), adm3=d.get("admin3Pcode"), id=d.get("Location_Pcode"),
                        lat=float(d["Latitude_y"]), lon=float(d["Longitude_x"]), label_en=d.get("LocationName_en"), label_ar=d.get("LocationName_ar"),
                        place=d.get("location_type")))
    return out, units


def load_codab_indonesia():
    """Indonesia: admin units 1-3 from the COD-AB workbook, keyed by BPS code (adm<n>_srcid), and the desa/kelurahan
    points (level 4) of idn_adminpoints.geojson; a point's units are the prefixes of its BPS code (ID11 / ID1101 / ID1101010)."""
    import openpyxl
    wb = openpyxl.load_workbook(P(CFG["codab_xlsx"]), read_only=True)
    units = {}
    for lvl in (1, 2, 3):
        rows = wb[f"idn_admin{lvl}"].iter_rows(values_only=True); h = next(rows)
        for r in rows:
            d = dict(zip(h, r)); pc = d.get(f"adm{lvl}_srcid")
            if not pc: continue
            units[pc] = dict(level=lvl, pcode=pc, en=d.get(f"adm{lvl}_name"), ar="", parent=d.get(f"adm{lvl - 1}_srcid") if lvl > 1 else None,
                             codab_pcode=d.get(f"adm{lvl}_pcode"))
    z = zipfile.ZipFile(P(CFG["codab"])); out = []
    for f in json.loads(z.read("idn_adminpoints.geojson"))["features"]:
        pr = f["properties"]; sid = pr.get("srcid") or ""
        if pr.get("level") != 4 or len(sid) < 10 or not pr.get("name"): continue
        lon, lat = f["geometry"]["coordinates"][:2]
        out.append(dict(names_ar=[], names_en=[pr.get("name"), pr.get("name1")], adm1=sid[:4], adm2=sid[:6], adm3=sid[:9], id=pr.get("pcode"),
                        lat=float(lat), lon=float(lon), label_en=pr.get("name"), label_ar=None, place="desa/kelurahan", bps=sid))
    return out, units


def load_hot_indonesia():
    """HOT OSM populated places of Indonesia: adm1-3_pcode are BPS codes, the same keys as the COD-AB units."""
    out = load_hot()
    for r in out:
        r["names_en"] = r["names_en"] + r.pop("names_ar", [])
        r["names_ar"] = []
    return out


def unit_shapes_indonesia():
    """COD-AB polygons of Indonesia (admin1-3), streamed with ijson and simplified (0.005 degree, about 500 m) before the
    3 km buffer, keyed by BPS code; the three files are 470 MB of GeoJSON, too large to load whole on this Mac."""
    import ijson
    from shapely.geometry import shape
    from shapely.prepared import prep
    z = zipfile.ZipFile(P(CFG["codab"])); out = {}
    for lvl in (1, 2, 3):
        with z.open(f"idn_admin{lvl}.geojson") as fh:
            for f in ijson.items(fh, "features.item", use_float=True):
                out[f["properties"][f"adm{lvl}_srcid"]] = prep(shape(f["geometry"]).simplify(0.005).buffer(0.03))
    return out


def unit_shapes():
    """COD-AB polygons (2026 edition), keyed by the 2021 P-code each carries as its source id (adm<n>_srcid)."""
    from shapely.geometry import shape
    from shapely.prepared import prep
    z = zipfile.ZipFile(P(CFG["codab"])); out = {}
    for lvl in (1, 2, 3):
        n = [x for x in z.namelist() if x.endswith(f"admin{lvl}.geojson") and not os.path.basename(x).startswith("._")][0]
        for f in json.loads(z.read(n))["features"]:
            out[f["properties"][f"adm{lvl}_srcid"]] = prep(shape(f["geometry"]).buffer(0.03))   # about 3 km of tolerance
    return out


def index(src):
    """(unit pcode, normalised name) -> [records], at every admin level the record carries."""
    ix = defaultdict(list)
    for r in src:
        keys = set()
        for n in r["names_ar"] + r["names_en"]:
            if n:
                keys.add(("n", norm(n)))
                if skel(n): keys.add(("s", skel(n)))
        for lvl in ("adm3", "adm2", "adm1"):
            if r.get(lvl):
                for k in keys:
                    if k[1]: ix[(r[lvl],) + k].append(r)
    return ix


# ---------------------------------------------------------------- main
def main():
    places = [json.loads(l) for l in open(P("index", "gazetteer", f"{COUNTRY}-places.jsonl"))]
    nocoord = [p for p in places if not p.get("coord")]
    cpath = P("wikidata", "queries", f"{COUNTRY}-gazetteer-join.json")
    cache = json.load(open(cpath)) if os.path.exists(cpath) else {"items": {}}
    fetch_items([p["id"][3:] for p in nocoord], cache)
    for depth in range(6):   # the P131 chain, up to six levels
        need = {q for e in list(cache["items"].values()) for q in e["parents"]} - set(cache["items"])
        if not need: break
        fetch_items(sorted(need), cache)
    cache["fetched"] = cache.get("fetched") or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    cache["note"] = "Labels (ar, en, ckb, ku, mul, ...), aliases, P131 and P31 of the gazetteer's places without coordinates and of their admin ancestors. Wikidata, CC0."
    os.makedirs(os.path.dirname(cpath), exist_ok=True)
    json.dump(cache, open(cpath, "w"), ensure_ascii=False)
    items = cache["items"]

    if COUNTRY == "indonesia":
        desa, units = load_codab_indonesia()
        sources = [("cod-ab-idn-desa-kelurahan-points", desa, "CC BY-IGO (OCHA COD-AB Indonesia, HDX dataset cod-ab-idn, idn_adminpoints level 4; source BPS Statistics Indonesia, 2020 units)"),
                   ("hotosm-populated-places", load_hot_indonesia(), "ODbL 1.0 (© OpenStreetMap contributors, via HOT export on HDX hotosm_idn_populated_places); share-alike: a database derived from it must stay under ODbL")]
    elif COUNTRY == "syria":
        ocha20, units = load_ocha20_syria()
        sources = [("ocha-humanitarian-locations-2020", ocha20, "CC BY-IGO (OCHA Syria, HDX dataset syrian-arab-republic-pop-places, SYR_humanitarian_loc_20200816)"),
                   ("hotosm-populated-places", load_hot(), "ODbL 1.0 (© OpenStreetMap contributors, via HOT export on HDX hotosm_syr_populated_places); share-alike: a database derived from it must stay under ODbL")]
    else:
      ocha21, rows21 = load_ocha21()
      units = admin_units(rows21)
      sources = [("ocha-populated-places-2021", ocha21, "CC BY-IGO (OCHA Iraq, HDX dataset iraq-populated-places-2021; sources OSM, IOM-DTM, DIVA)"),
               ("ocha-settlements-2014", load_ocha14(units), "CC BY-IGO (OCHA Iraq, HDX dataset settlements-villages-towns-cities; IOM placename database)"),
               ("hotosm-populated-places", load_hot(), "ODbL 1.0 (© OpenStreetMap contributors, via HOT export on HDX hotosm_irq_populated_places); share-alike: a database derived from it must stay under ODbL")]
    idx = [(n, index(s), lic) for n, s, lic in sources]
    from shapely.geometry import Point
    shapes = unit_shapes_indonesia() if COUNTRY == "indonesia" else unit_shapes()

    def names_of(i):
        e = items.get(i, {})
        return [v for v in e.get("labels", {}).values()] + e.get("aliases", [])

    # resolve admin items top-down
    resolved = {}
    def resolve(i, seen=()):
        if i in resolved: return resolved[i]
        if i in seen: return None
        e = items.get(i)
        if not e: return None
        parent_units = [resolve(p, seen + (i,)) for p in e["parents"]]
        parent_units = [u for u in parent_units if u]
        nn = {norm(n) for n in names_of(i)} - {""}
        sk = {skel(n) for n in names_of(i)} - {None}
        best = None
        if CFG["governorate_class"] in e["classes"] or not parent_units:
            cands = [u for u in units.values() if u["level"] == 1 and (norm(u["en"]) in nn or norm(u["ar"]) in nn)]
            if len(cands) == 1: best = cands[0]
        if not best and parent_units:
            pu = max(parent_units, key=lambda u: u["level"])
            for lvl in (pu["level"] + 1, pu["level"] + 2):
                cands = [u for u in units.values() if u["level"] == lvl and u["pcode"].startswith(pu["pcode"]) and
                         (norm(u["en"]) in nn or norm(u["ar"]) in nn or skel(u["en"]) in sk)]
                if len(cands) == 1: best = cands[0]; break
            if not best: best = pu   # an unresolved unit (a neighbourhood, a village cluster) inherits its parent's unit
        resolved[i] = best
        return best

    out, stats = [], defaultdict(int)
    for p in nocoord:
        q = p["id"][3:]
        units_here = [resolve(x) for x in items.get(q, {}).get("parents", [])]
        units_here = [u for u in units_here if u]
        if not units_here: stats["no admin unit resolved"] += 1; continue
        unit = max(units_here, key=lambda u: u["level"])
        nm = [n for n in [p.get("ar"), p.get("en")] + names_of(q) if n]
        if not nm: stats["no usable name"] += 1; continue
        hit = None
        tries = [unit] + ([units[unit["parent"]]] if unit["level"] == 3 and unit.get("parent") in units else [])
        for unit in tries:   # the subdistrict first, then its district (Wikidata's and OCHA's subdistrict lines differ)
          for sname, ix, lic in idx:
              for kind in ("n", "s"):
                  found = {}
                  for n in nm:
                      key = norm(n) if kind == "n" else skel(n)
                      if not key or len(key) < 2: continue
                      for r in ix.get((unit["pcode"], kind, key), []):
                          found[id(r)] = (r, n)
                  if not found: continue
                  recs = list(found.values())
                  spread = max(km((a["lat"], a["lon"]), (b["lat"], b["lon"])) for a, _ in recs for b, _ in recs)
                  if len(recs) == 1 or spread <= 2.0:
                      r, n = recs[0]
                      shp = shapes.get(unit["pcode"])
                      if shp is not None and not shp.contains(Point(r["lon"], r["lat"])):
                          stats[f"rejected: point outside the unit's COD-AB polygon ({sname})"] += 1; break
                      hit = dict(source=sname, license=lic, kind=kind, rec=r, name=n, n=len(recs),
                                 checked=shp is not None, unit=unit); break
                  stats[f"ambiguous in unit ({sname})"] += 1
                  break
              if hit: break
          if hit: break
        if not hit: stats["no match in unit"] += 1; continue
        unit = hit["unit"]
        r = hit["rec"]
        out.append({"id": p["id"], "wikidata": q, "en": p.get("en"), "ar": p.get("ar"),
                    "label_used": hit["name"], "lat": round(r["lat"], 6), "lon": round(r["lon"], 6),
                    "coord_source": hit["source"], "coord_source_id": r.get("id"), "coord_source_name_en": r.get("label_en"),
                    "coord_source_name_ar": r.get("label_ar"), "license": hit["license"],
                    "admin_unit": {"pcode": unit["pcode"], "level": unit["level"], "en": unit["en"], "ar": unit["ar"]},
                    "match": "normalised name" if hit["kind"] == "n" else "English consonant skeleton (medium confidence)",
                    "candidates_in_unit": hit["n"], "inside_unit_polygon": hit["checked"]})
        stats[f"joined: {hit['source']}"] += 1
        stats[f"joined at admin level {unit['level']}"] += 1
    path = P("index", "gazetteer", f"{COUNTRY}-coordinates-joined.jsonl")
    with open(path, "w", encoding="utf8") as f:
        for o in out: f.write(json.dumps(o, ensure_ascii=False) + "\n")
    summ = {"places": len(places), "with_wikidata_coordinates": len(places) - len(nocoord), "without": len(nocoord),
            "gained_a_coordinate": len(out), "stats": dict(sorted(stats.items())), "admin_items_resolved": sum(1 for v in resolved.values() if v),
            "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "rule": __doc__.split("Matching rule")[1].split("Licences")[0].strip()}
    json.dump(summ, open(P("index", "gazetteer", f"{COUNTRY}-coordinates-joined-summary.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(summ, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
