"""Wikimedia Commons categories (open licences only): files under each category, walked to a set depth.

  python3 scripts/commons.py egypt                # every set in scripts/countries/<country>-commons.json
  python3 scripts/commons.py egypt <set-name>
A set whose category is "@<file>" takes exact file titles, one per line, from scripts/countries/<file>.

Keeps files whose LicenseShortName is CC0, public domain, CC BY or CC BY-SA (any version); skips NC, ND and others.
images/commons/<set>/<pageid>.<ext> (the original if 30 MB or less, else a 3000 px rendition) and <pageid>.json
(title, URL, licence, author, credit, description). Resumable through the manifest.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record

API = "https://commons.wikimedia.org/w/api.php"
L = RateLimiter(1)
# Founder approved naming the museum to Wikimedia (23 Dec 2026); used for Wikimedia requests only.
WM_UA = "islam-museum-groundwork/1.0 (https://islam.museum; open-access research archive) python-urllib"
OK = re.compile(r"^(cc0|cc-?zero|public domain|pd\b|pd-|no restrictions|cc by(-sa)? ?[0-9.]*( [a-z]+)?$|cc-by(-sa)?-[0-9.]+|licence ouverte|etalab)", re.I)   # Licence Ouverte (Etalab 1.0/2.0): reuse with attribution, like CC BY
BAD = re.compile(r"\b(nc|nd|non-?commercial|no ?derivs?|fair use)\b", re.I)


def api(**p):
    p["format"] = "json"
    d, _, _ = fetch(API, L, data=urllib.parse.urlencode(p).encode(), timeout=120, ua=WM_UA)
    return json.loads(d)


def templates(ids):
    """{pageid: [template names of the file page]}: the licence templates (PD-..., Cc-by-...) decide what "public domain" rests on."""
    out, cont = {str(i): set() for i in ids}, {}
    while True:
        r = api(action="query", pageids="|".join(map(str, ids)), prop="templates", tlnamespace="10", tllimit="max", **cont)
        for pid, pg in r["query"]["pages"].items():
            out.setdefault(str(pid), set()).update(t["title"].split(":", 1)[1] for t in pg.get("templates", []))
        if "continue" not in r: return {k: sorted(v) for k, v in out.items()}
        cont = r["continue"]


def named(listfile, cap):
    """Exact file titles, one per line, in scripts/countries/<listfile> (a set whose category is "@<listfile>")."""
    titles = [t.strip() for t in open(os.path.join(os.path.dirname(__file__), "countries", listfile)) if t.strip().startswith("File:")]
    files = {}
    for i in range(0, len(titles), 50):
        r = api(action="query", titles="|".join(titles[i:i + 50]))
        for pid, pg in r["query"]["pages"].items():
            if int(pid) > 0: files[int(pid)] = pg["title"]
            else: print("NOT ON COMMONS", pg.get("title"), flush=True)
    return dict(list(files.items())[:cap]), 0


def members(cat, depth, cap):
    if cat.startswith("@"):
        return named(cat[1:], cap)
    files, seen, todo = {}, set(), [(cat, 0)]
    while todo and len(files) < cap:
        c, d = todo.pop(0)
        if c in seen: continue
        seen.add(c); cont = {}
        while True:
            r = api(action="query", list="categorymembers", cmtitle=c, cmlimit="500", cmtype="file|subcat", **cont)
            for m in r["query"]["categorymembers"]:
                if m["ns"] == 6: files[m["pageid"]] = m["title"]
                elif m["ns"] == 14 and d < depth: todo.append((m["title"], d + 1))
            if "continue" not in r: break
            cont = r["continue"]
    return dict(list(files.items())[:cap]), len(seen)


COUNTRY = sys.argv[1] if len(sys.argv) > 1 else ""
import collections
SCREEN = collections.Counter()
# Iraq (26 Dec 2026). The depiction rule (Egypt's D72/D74/D142): a file that depicts a prophet or a Companion, Shi'i
# devotional pictures and posters included, keeps its metadata (<pageid>.json, image_withheld) and no image. Photographs
# of the dead from the modern period, of identifiable detainees and AI-generated images are not downloaded at all.
ART_CAT = re.compile(r"\b(?:in art|in islamic art|in christian art|in jewish art|in persian art|in ottoman art|in illuminated manuscripts|"
                     r"depictions? of|icons? of|portraits? of|paintings? of|posters? of|miniatures? of|statues? of|mosaics? of|in stained glass|"
                     r"in popular culture|in film|iconography)\b", re.I)
SHIA_ART = re.compile(r"\b(?:shi['ʿ’]?a|shiite|shi['ʿ’]ite|shia islam) (?:iconography|posters?|art|devotional\w*|paintings?|imagery)\b|\bashura (?:posters?|art|paintings?|banners?)\b|"
                      r"\bta['ʿ’]?zi[yeh]+\b|\bcoffee-?house paintings?\b|\bqahve-?khaneh\b|\bpardeh\b|\bdepictions? of (?:muhammad|imams?|ali|husayn|hussein)\b|"
                      r"\bmuhammad in (?:islamic )?art\b|\bprophets? in (?:islamic )?art\b|\bqisas al-anbiya\b|\bstories of the prophets\b", re.I)
DETAINEE = re.compile(r"\b(?:detainees?|prisoners? of war|\bPOWs?\b|abu gh?raib(?! (?:district|city|town|market))|camp bucca|camp cropper|interrogat\w*|"
                      r"captured (?:iraqi|insurgents?|soldiers?|fighters?)|handcuffed|blindfolded|hooded prisoners?)\b", re.I)
AI_IMG = re.compile(r"\bAI[- ]generated\b|\bgenerated (?:by|with|using) (?:AI|artificial intelligence)\b|\bstable diffusion\b|\bmidjourney\b|\bdall[- ·]?e\b|"
                    r"\bimages? generated by (?:AI|artificial intelligence)\b|\bcreated with (?:AI|generative AI)\b", re.I)


# Syria (26 Dec 2026): the war since 2011 and the years before it. Besides Iraq's screens, a file is skipped when it shows the
# war's victims (the wounded, the refugees and the displaced as people, funerals, the Caesar photographs, the prisons of
# Saydnaya and Tadmor, barrel bombs, sarin and the chemical attacks, the Hama massacre), in English, French or Arabic.
SYRIA_WAR = re.compile(r"\bwounded\b|\binjured\b|\bfunerals? (?:of|for)\b|\bcaesar (?:photos|photographs|files|report|act)\b|"
                       r"\bsa[iy]dn[aā]ya prison\b|\bsednaya prison\b|\btadmor prison\b|\bpalmyra prison\b|\bbarrel bombs?\b|\bsarin\b|"
                       r"\bchemical (?:weapons? )?attacks?\b|\bghouta (?:chemical|attack|massacre)\b|\bkhan shaykhun\b|\bkhan sheikhoun\b|"
                       r"\bhoula\b|\bhama (?:massacre|1982)\b|\b1982 hama\b|\brefugees?\b|\bdisplaced (?:persons?|people|families|children)\b|"
                       r"\binternally displaced\b|\bidps?\b|\brefugee camps?\b|\bmigrants?\b|\basylum seekers?\b|\bprotesters? (?:killed|shot)\b|"
                       r"\bairstrikes? (?:victims?|aftermath|on)\b|\bbombing victims?\b|\bvictims?\b|(?<!forty )(?<!holy )\bmartyrs?\b(?!'? (?:square|monument|memorial|church|cathedral|chapel|shrine))|"
                       r"\bmorts?\b|\bbless[ée]s\b|\br[ée]fugi[ée]s\b|\bvictimes?\b|"
                       r"جثث|جثة|مجزرة|قتلى|جرحى|معتقل|معتقلين|لاجئ|لاجئين|نازحين|ضحايا|شهيد|شهداء", re.I)


DURA_PAINTED = re.compile(r"dura[- ]?europos synagogue|dura europos synagogue|synagogue (?:paintings|frescoe?s|murals) (?:of|from|at) dura|domus ecclesiae|dura[- ]?europos (?:church|baptistery)", re.I)


# Indonesia (26 Dec 2026): besides Iraq's screens, identifiable detainees and victims are not downloaded (the political prisoners
# of 1965 onward and Buru island, the internment camps of the Japanese occupation, the romusha), nor the dead of 1965-66, East
# Timor, the revolution and the tsunami (openmuseum.INDONESIA_DEAD). Remains other than fossils keep their record and no image;
# the Menak cycle (Amir Hamzah) and pictures naming the Prophet, Ali or the Buraq keep their record and no image.
INDONESIA_PRIVACY = re.compile(r"\btapol\b|\btahanan(?: politik)?\b|\bpolitical prisoners?\b|\bburu (?:island )?(?:prisoners?|camp|detainees?|exiles?)\b|"
                               r"\bpulau buru\b(?=.{0,60}\b(?:tahanan|tapol|prisoners?|camp|kamp)\b)|\binternment camps?\b|\binterneringskamp\w*|\bjappenkamp\w*|"
                               r"\bkamp (?:tahanan|interniran|konsentrasi)\b|\binterniran\b|\binternees?\b|\bgeïnterneerde\w*|\bromusha\b|\bcomfort women\b|"
                               r"\bjugun ianfu\b|\bg30s\b|\bgestapu\b|\bpki (?:members?|prisoners?|suspects?|detainees?)\b|\bsanta cruz\b(?=.{0,40}\b(?:dili|massacre|cemetery)\b)", re.I)
FOSSIL = re.compile(r"\bhomo (?:erectus|floresiensis|soloensis|luzonensis)\b|\bfloresiensis\b|\bpithecanthrop\w*|\bjava man\b|\bsolo man\b|\bflores (?:man|hominin|hobbit)\b|"
                    r"\bsangiran\b|\btrinil\b|\bngandong\b|\bmeganthrop\w*|\bfossils?\b|\bhominins?\b|\bhominids?\b|\bpleistocene\b|\bpalaeo\w*|\bpaleo\w*", re.I)


# Pakistan (26 Dec 2026): besides Iraq's screens, no picture of the victims, wounded, refugees or displaced people of 1947, 1971,
# Kashmir, Balochistan, the attacks since 2001, the 2005 earthquake or the floods. Monuments and shrines whose name holds
# "martyr" or "shaheed" stay. Human remains (Mehrgarh, Harappa burials) keep their record and no image; fossils are fine.
PAKISTAN_WAR = re.compile(r"\bwounded\b|\binjured\b|\bcasualt(?:y|ies)\b|\bvictims?\b|\bsurvivors?\b|\brefugees?\b|\brefugee camps?\b|\bdisplaced (?:persons?|people|families|children)\b|"
                          r"\binternally displaced\b|\bidps?\b|\bmassacres?\b(?! memorial)|\b(?:bomb|bombing|blast|drone|suicide|terror(?:ist)?) attacks?\b|\bsuicide bomb\w*|\bbomb blasts?\b|"
                          r"\bdrone strikes?\b|\bairstrikes?\b|\bcorpses?\b|\bdead bod(?:y|ies)\b|\bfunerals? (?:of|for)\b|\bmissing persons?\b|\benforced disappear\w*|\bpellet (?:gun )?(?:victims?|injur\w*)\b", re.I)


# Yemen (27 Dec 2026): no picture of a war (1962 to 1970, 1986, 1994, 2004 to 2010, since 2014), of the attack on the USS Cole, of
# air strikes, armed men or ruins of war, nor of the sick, the hungry, the wounded, refugees or the displaced. Ruins of ancient
# towns, wars before 1900 on old prints and maps, and monuments stay.
YEMEN_WAR = re.compile(r"\b(?:civil|yemeni|yemen|sa['’]?dah|saada) wars?\b|\bwar (?:in|on|of) (?:yemen|1994|sa['’]?dah|saada)\b|\b(?:yemeni|yemen) (?:civil war|crisis|conflict)\b|\baden emergency\b|\bradfan\b|"
                       r"\b(?:battle|siege|bombing|bombardment|shelling) (?:of|in|on) (?:aden|sana['’]?a|sanaa|ta['’]?iz+|hod[ei]+dah?|al[- ]hudaydah|marib|ma['’]rib|sa['’]?dah|saada)\b|\boperation (?:decisive storm|restoring hope|raahat|long arm|golden arrow|rough rider|prosperity guardian|poseidon archer)\b|"
                       r"\bair ?strikes?\b|\bair[- ]?raids?\b|\bmissiles?\b|\bbomb(?:s|ed|ing|ings)?\b|\bshell(?:ed|ing)\b|\brubble\b|\bdestroyed (?:by|in|during) (?:the |an? )?(?:war|air|saudi|coalition|bomb\w*|fighting|conflict)|\bdamaged (?:by|in|during) (?:the |an? )?(?:war|air|saudi|coalition|bomb\w*|fighting|conflict)|"
                       r"\bdrone (?:strikes?|attacks?)\b|\buss cole\b|\b(?:suicide|terror(?:ist)?) (?:attacks?|bomb\w*)\b|\bmilitia(?:s|men)?\b|\binsurgen\w*|\brebels?\b|\bgunmen\b|\bfighters? (?:of|from|in)\b|\blandmines?\b|"
                       r"\bwounded\b|\binjured\b|\bcasualt(?:y|ies)\b|\bvictims?\b|\bcorpses?\b|\bdead bod(?:y|ies)\b|\bfunerals? (?:of|for)\b|\bmassacres?\b|\bcholera\b|\bmalnutrition\b|\bmalnourished\b|\bstarv(?:ing|ation)\b|\bfamine\b|"
                       r"\brefugees?\b|\bdisplaced\b|\bidps?\b|\bmigrants?\b|\bprotesters? (?:killed|shot)\b|"
                       r"غارة|غارات|قصف|الحرب في اليمن|الحرب الأهلية|ضحايا|جرحى|قتلى|شهداء|نازحين|نازحون|لاجئين|مجزرة|ألغام", re.I)
WAR_YEARS = re.compile(r"\b(?:201[5-9]|202\d)\b")
WAR_RUIN = re.compile(r"\bdestroyed\b|\bdestruction\b|\bdamaged?\b|\bruined\b|\bcoalition\b|\bsoldiers?\b|\btroops?\b|\barmed\b|\bmilitary\b|\bmortar\b|\bburn(?:ed|t|ing)\b", re.I)   # with a year from 2015 on


def yemen_war(blob, date=""):
    return bool(YEMEN_WAR.search(blob) or (WAR_RUIN.search(blob) and WAR_YEARS.search(f"{date} {blob}")))


def iraq_screen(title, desc, cats, date=""):
    """(skip_reason, flags) for one Commons file of the Iraq run."""
    from openmuseum import MODERN_DEAD, REMAINS, HOLY_TITLE, holy_depiction
    blob = f"{title} {desc} {cats}"
    if AI_IMG.search(blob): return "ai-generated", {}
    if COUNTRY == "syria" and SYRIA_WAR.search(blob): return "war-victims-or-refugees", {}
    if COUNTRY == "pakistan" and PAKISTAN_WAR.search(blob): return "victims-refugees-or-violence", {}
    if COUNTRY == "yemen" and yemen_war(blob, date): return "war-victims-or-refugees", {}
    if MODERN_DEAD.search(blob): return "photograph-of-the-dead-or-violence", {}
    if DETAINEE.search(blob): return "privacy-detainee", {}
    if COUNTRY == "indonesia":
        from openmuseum import INDONESIA_DEAD, INDONESIA_REMAINS, INDONESIA_HOLY
        if INDONESIA_DEAD.search(blob): return "photograph-of-the-dead-or-violence", {}
        if INDONESIA_PRIVACY.search(blob): return "privacy-detainee-or-victim", {}
    flags = {"human_remains": True} if REMAINS.search(blob) else {}
    if COUNTRY in ("pakistan", "yemen") and flags.get("human_remains"):
        if FOSSIL.search(blob): flags.pop("human_remains")
        else: flags["image_withheld"] = "photograph-of-human-remains"
    if COUNTRY == "indonesia":
        if INDONESIA_REMAINS.search(blob): flags["human_remains"] = True
        if flags.get("human_remains") and FOSSIL.search(blob): flags.pop("human_remains")   # fossils are fine
        if flags.get("human_remains"): flags["image_withheld"] = "photograph-of-human-remains"
        tt = re.sub(r"^File:|\.[A-Za-z0-9]{2,5}$", "", title or "").replace("_", " ")
        if INDONESIA_HOLY.search(f"{tt} {cats}"): flags["image_withheld"] = "depicts-prophet-or-companion"
    t = re.sub(r"^File:|\.[A-Za-z0-9]{2,5}$", "", title or "").replace("_", " ")
    holy_cat = any(HOLY_TITLE.search(c) and ART_CAT.search(c) for c in (cats or "").split("|")) or SHIA_ART.search(cats or "")
    if COUNTRY == "syria" and DURA_PAINTED.search(f"{title} {cats}"): holy_cat = True   # Syria: the synagogue and church paintings of Dura-Europos depict prophets and Jesus
    if holy_cat or holy_depiction(t, desc or "", "image"): flags["image_withheld"] = "depicts-prophet-or-companion"
    return "", flags


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


_PIDS = None


def saved_pids(done):
    """Page ids already saved under any set (images/commons/<set>/<pageid>.<ext>), for the cross-set check."""
    global _PIDS
    if _PIDS is None:
        _PIDS = {m.group(1) for k in done for m in [re.match(r"images/commons/[^/]+/(\d+)\.(?!json)", k or "")] if m}
    return _PIDS


def country_test(title, desc, cats):
    """Indonesia (26 Dec 2026): a set marked {"test": true} holds files of many countries (the Tropenmuseum's and KITLV's
    uploads), so each file must pass the country test of <country>-match.json on its title, categories and description."""
    from openmuseum import country_match
    t = re.sub(r"^File:|\.[A-Za-z0-9]{2,5}$", "", title or "").replace("_", " ")
    return country_match(COUNTRY, title=[t], topics=[c for c in (cats or "").split("|") if c], text=[desc or ""], allow_text=True)


def run(name, cat, depth, cap, done, opts=None):
    opts = opts or {}
    files, ncat = members(cat, depth, opts.get("list_cap") or cap)   # a tested set lists more files than it keeps
    print(f"{name}: {len(files)} files in {ncat} categories", flush=True)
    ids = list(files)
    kept = skipped = saved = 0
    for i in range(0, len(ids), 50):
        if opts.get("test") and saved + kept >= cap: break
        r = api(action="query", pageids="|".join(map(str, ids[i:i + 50])), prop="imageinfo",
                iiprop="url|size|mime|extmetadata", iiurlwidth="3000")
        tpl = templates(ids[i:i + 50])
        for pid, p in r["query"]["pages"].items():
            ii = (p.get("imageinfo") or [{}])[0]
            em = ii.get("extmetadata", {})
            lic = strip(em.get("LicenseShortName", {}).get("value"))
            if not ii.get("url") or not lic or BAD.search(lic) or not OK.search(lic):
                skipped += 1; continue
            ext = os.path.splitext(ii["url"])[1].lower() or ".jpg"
            big = ii.get("size", 0) > 30 * 1024 * 1024 or ext in (".tif", ".tiff", ".pdf", ".djvu")
            src = ii.get("thumburl") if big and ii.get("thumburl") else ii["url"]
            ext = os.path.splitext(urllib.parse.urlparse(src).path)[1].lower() or ext
            base = f"images/commons/{name}/{pid}"
            if already_have(done, base + ext): kept += 1; continue
            if COUNTRY in ("indonesia", "pakistan", "yemen") and str(pid) in saved_pids(done):   # Indonesia: a file already saved under another set is not fetched again
                SCREEN["already-in-another-set"] += 1; continue
            meta = {"title": p["title"], "pageid": pid, "file_url": ii["url"], "downloaded_url": src,
                    "description_url": ii.get("descriptionurl"), "license": lic,
                    "license_url": strip(em.get("LicenseUrl", {}).get("value")),
                    "artist": strip(em.get("Artist", {}).get("value")), "credit": strip(em.get("Credit", {}).get("value")),
                    "date": strip(em.get("DateTimeOriginal", {}).get("value")),
                    "description": strip(em.get("ImageDescription", {}).get("value"))[:4000],
                    "categories": strip(em.get("Categories", {}).get("value")), "set": name, "templates": tpl.get(str(pid), [])}
            if opts.get("test"):
                mt = country_test(p["title"], meta["description"], meta["categories"])
                if not mt["keep"]: SCREEN["not-" + COUNTRY] += 1; skipped += 1; continue
                meta["match"] = {k: v for k, v in mt.items() if k != "keep"}
                if saved + kept >= cap: break
            from openmuseum import BLOCKED, NOT_BLOCKED   # nothing naming a designated terrorist organisation (title, description, categories)
            if BLOCKED.search(NOT_BLOCKED.sub(" ", f"{p['title']} {meta['description']} {meta['categories']}")):
                # count only: the title is not printed for the hard block from the Iraq run on (the Turkey log printed one)
                print("SCREENED (blocked organisation)" if COUNTRY not in ("iraq", "syria", "indonesia", "pakistan", "yemen") else "SCREENED blocked-organisation (count only)",
                      p["title"] if COUNTRY not in ("iraq", "syria", "indonesia", "pakistan", "yemen") else "", flush=True); skipped += 1; SCREEN["blocked-organisation"] += 1; continue
            if COUNTRY in ("iraq", "syria", "indonesia", "pakistan", "yemen"):   # Syria uses Iraq's screens and its own war screen (SYRIA_WAR); Indonesia its own (INDONESIA_*)
                why, flags = iraq_screen(p["title"], meta["description"], meta["categories"], meta["date"])
                if why:   # not downloaded at all, and nothing kept but the count (photographs of the dead, detainees, AI images)
                    SCREEN[why] += 1; skipped += 1; continue
                meta.update(flags)
                if flags.get("image_withheld"):   # the record is kept, the picture is not downloaded
                    if not already_have(done, base + ".json"):
                        write_file(base + ".json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
                        record("wikimedia-commons", pid, base + ".json", ii.get("descriptionurl") or "", lic,
                               {"kind": "metadata", "set": name, "title": p["title"], "image_withheld": flags["image_withheld"]})
                    SCREEN["image-withheld"] += 1; continue
            for k in ("artist", "credit", "description"):   # no uploader e-mail addresses on the drive
                meta[k] = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[e-mail removed]", meta[k] or "")
            try:
                img, _, _ = fetch(src, L, timeout=300, ua=WM_UA)
            except Exception as e:
                print("ERROR", p["title"], str(e)[:120], flush=True); continue
            write_file(base + ext, img)
            write_file(base + ".json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
            record("wikimedia-commons", pid, base + ext, src, lic, {"kind": "image", "set": name, "title": p["title"],
                   "artist": meta["artist"][:200], "templates": meta["templates"], **({"match_tier": meta["match"].get("tier")} if meta.get("match") else {})})
            saved += 1
            if _PIDS is not None: _PIDS.add(str(pid))
    print(json.dumps({"set": name, "saved": saved, "kept": kept, "skipped_licence_or_screen": skipped, **({"screens_so_far": dict(SCREEN)} if COUNTRY in ("iraq", "syria", "indonesia", "pakistan", "yemen") else {})}), flush=True)


if __name__ == "__main__":
    # COMMONS_SETS (Indonesia data helper, 26 Dec 2026): another set file in scripts/countries/ for the same country, e.g.
    # COMMONS_SETS=indonesia-maps-commons.json, so a second list keeps the country's screens; unset, nothing changes.
    sets = json.load(open(os.path.join(os.path.dirname(__file__), "countries", os.environ.get("COMMONS_SETS") or f"{sys.argv[1]}-commons.json")))
    done = load_manifest()
    for name, cat, depth, cap, *more in sets:   # an optional fifth element: {"test": true, "list_cap": N} (Indonesia)
        if len(sys.argv) > 2 and name != sys.argv[2]: continue
        try: run(name, cat, depth, cap, done, more[0] if more else None)
        except Exception as e: print("ERROR set", name, str(e)[:200], flush=True)
