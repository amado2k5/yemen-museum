"""ESA multimedia images of a country, only those whose page states CC BY-SA 3.0 IGO.

  python3 scripts/esa.py morocco

Discovery through the site's own search API (www.esa.int/api/search, category=multimedia, contentType=image) for the
country's words; an image is kept only when its title or description names the country or one of its places. For each:
the media page (www.esa.int/media/<slug>) gives the credit line and the licence; the image is kept only when the
licence names CC BY-SA 3.0 IGO (ESA offers 'CC BY-SA 3.0 IGO or ESA Standard Licence': we take the CC option) and
the credit does not name a third party's copyright. The original JPEG (the page's ?dl link on media.esa.int) is saved,
with a JSON of title, credit, licence, date, description and source page. Files: images/esa/<mediaId>-<slug>.jpg/.json.
"""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record, NotAnImage

L_WWW, L_MEDIA = RateLimiter(1 / 4), RateLimiter(1.0)  # the search API answers 429 at about 1 request a second
QUERIES = {"iraq": ['Iraq', 'Baghdad', 'Mesopotamia', 'Tigris', 'Euphrates', 'Mesopotamian Marshes', 'Iraq marshes', 'Basra', 'Mosul', 'Mosul Dam', 'Haditha Dam', 'Lake Tharthar', 'Shatt al-Arab', 'Erbil', 'Kurdistan Iraq', 'Babylon', 'Lake Razzaza', 'Hammar Marsh', 'Persian Gulf Iraq', 'Iraq dust storm'],
           "morocco": ["Morocco", "Moroccan", "Maroc", "Ouarzazate", "Marrakesh", "Marrakech", "Atlas Mountains", "Rabat",
                       "Casablanca", "Tangier", "Fez", "Agadir", "Strait of Gibraltar", "Draa", "Noor", "Essaouira",
                       "Erg Chebbi", "Al Haouz", "Anti-Atlas", "Sebou", "Oum Er-Rbia"],
           "turkey": ['Turkey', 'Türkiye', 'Turkiye', 'Istanbul', 'Bosporus', 'Bosphorus', 'Dardanelles', 'Anatolia', 'Cappadocia', 'Ankara', 'Izmir', 'Antalya', 'Lake Van', 'Mount Ararat', 'Tuz', 'Euphrates Turkey', 'Tigris Turkey', 'Atatürk Dam', 'Kahramanmaras', 'Hatay', 'Sea of Marmara', 'Black Sea Turkey', 'Pamukkale', 'Konya']}
QUERIES["syria"] = ['Syria', 'Syrian', 'Damascus', 'Aleppo', 'Palmyra', 'Orontes', 'Lake Assad', 'Tabqa', 'Euphrates Syria', 'Khabur', 'Golan', 'Mount Hermon', 'Latakia', 'Homs', 'Hama', 'Jabal al-Arab', 'Syrian Desert', 'Levant', 'Syria dust storm', 'Syria earthquake', 'Lake Qattinah']   # Syria ground work, 26 Dec 2026
PLACES = {"iraq": '\\biraq|baghdad|mesopotam|\\btigris|euphrates|basra|basrah|mosul|shatt al|tharthar|haditha|\\berbil\\b|\\barbil\\b|kirkuk|sulaymaniy|sulaimani|najaf|karbala|samarra|babylon|nineveh|ninawa|ninevah|hawizeh|huwaiz|hammar marsh|central marsh|marsh arab|mesopotamian marsh|ahwar|al-?anbar|ramadi|fallujah|dukan|darbandikhan|razzaza|milh lake|habbaniy|halabja|kurdistan region|nimrud|hatra|ashur\\b|\\buruk\\b|\\bur of|ziggurat|ctesiphon|kufa|wasit|amarah|nasiriy|diwaniy|kut\\b',
          "morocco": r"\bmorocc|\bmaroc|ouarzazate|marrak|atlas mountains|anti-atlas|high atlas|\brabat\b|casablanca|tangier|"
                     r"\btanger|\bfez\b|\bfès|\bagadir|strait of gibraltar|\bdr[aâ]a\b|essaouira|erg chebbi|al haouz|sebou|"
                     r"oum er|meknes|tetouan|nador|laayoune|souss|merzouga|ifrane|toubkal",
          "turkey": '(?-i:\\bTurkey\\b)(?! [Tt]rot| [Dd]ay| [Dd]inner| [Ff]east| [Ss]andwich| [Pp]ardon| [Ss]hoot)|t[uü]rkiye|istanbul|bosp[h]?orus|dardanelles|anatolia|cappadocia|ankara|izmir|antalya|lake van|ararat|\\btuz g[oö]l|lake tuz|atat[uü]rk dam|kahramanmara|hatay|antakya|gaziantep|marmara|pamukkale|konya|trabzon|bursa|adana|mersin|diyarbak|erzurum|sinop|samsun|izmit|kocaeli|g[oö]kova|bodrum|seyhan|ceyhan|kızılırmak|kizilirmak|\\bvan\\b.*turk|east anatolian fault|north anatolian fault'}
PLACES["syria"] = r"\bsyria|damascus|\baleppo|\bhalab\b|palmyra|tadmur|orontes|\bal-?assi\b|lake assad|tabqa|thawra dam|khabur|khabour|golan|mount hermon|jabal al-?shaykh|latakia|lattakia|\bhoms\b|\bhama\b|tartus|tartous|jabal al-?arab|jebel druze|hauran|\bdaraa\b|\bdera'?a\b|bosra|\bbusra\b|deir ez-?zor|deir al-?zour|\braqqa|hasakah|hasakeh|qamishli|idlib|\bmanbij\b|qattinah|syrian desert|badiyat al-?sham|dura-?europos|ebla\b|ugarit|\bmari\b(?= (?:syria|tell|ancient))|krak des chevaliers"

MAX_QUERY_PAGES = 6
# dropped on review (25 Dec 2026): the country is only named in passing (Rio de Janeiro, Dakhla in Egypt, central
# Algeria, Saharan Atlas snow, eclipse map, Western Europe temperatures, Atlantic ship tracks)
OFF_TOPIC = {"morocco": ("164849", "263502", "177935", "206978", "297694", "402634", "207707")}
BAD_CREDIT = r"©|copyright|courtesy|getty|reuters|afp\b|shutterstock"


def text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h or ""))).strip()


def page_fields(s):
    out = {}
    for m in re.finditer(r'credits-label">([^<]+)</p>\s*<p class="interactive-media-modal__credits-text[^"]*">(.*?)</p>', s, re.S):
        out[text(m.group(1)).lower()] = text(m.group(2))
    m = re.search(r'class="interactive-media-modal__article-text">(.*?)</div>', s, re.S)
    if m: out["article_text"] = text(m.group(1))
    return out


def main():
    country = sys.argv[1]; pat = re.compile(PLACES[country], re.I); done = load_manifest()
    seen, hits = set(), []
    for q in QUERIES[country]:
        page = 1
        while True:
            url = f"https://www.esa.int/api/search?q={urllib.parse.quote(q)}&category=multimedia&contentType=image&page={page}&pageSize=50"
            d = json.loads(fetch(url, L_WWW)[0])["hits"].get("images") or {}
            for r in d.get("results", []):
                mid = r.get("mediaId")
                if not mid or mid in seen: continue
                seen.add(mid)
                if mid in OFF_TOPIC.get(country, ()): continue
                if country == "syria":   # the Syria screen (English and Arabic); kept when the title names a place or the description names Syria
                    from syria_screen import blocked as _sb
                    if _sb(r.get("title", ""), text(r.get("description"))): print("hard block: one item dropped", flush=True); continue
                    if not (pat.search(r.get("title", "")) or re.search(r"\bsyria", text(r.get("description")), re.I)): continue
                elif not (pat.search(r.get("title", "")) or re.search(r"morocc|\bmaroc", text(r.get("description")), re.I)): continue
                hits.append(r)
            pg = d.get("pagination") or {}
            print("query", q, "page", page, pg.get("results"), "results", flush=True)
            # results are ranked by relevance and loose words ('Atlas', 'solar') match thousands of items: read at most 6 pages
            if page >= min(pg.get("totalPages") or 0, MAX_QUERY_PAGES): break
            page += 1
    print(len(seen), "images found,", len(hits), "name the country", flush=True)
    n = skipped = 0; log = []
    for r in hits:
        mid = r["mediaId"]; ctas = r.get("cta") or []
        dl = next((c["url"] for c in ctas if "media.esa.int" in (c.get("url") or "")), None)
        open_url = next((c["url"] for c in ctas if (c.get("url") or "").startswith("/media/")), None)
        if not dl or not open_url:
            log.append({"mediaId": mid, "title": r["title"], "kept": False, "reason": "no download or page link"}); continue
        slug = open_url.rsplit("/", 1)[-1]; base = f"images/esa/{mid}-{slug}"
        ext = os.path.splitext(urllib.parse.urlparse(dl).path)[1].lower() or ".jpg"
        rel = base + ext
        if already_have(done, rel): continue
        page_url = "https://www.esa.int" + open_url
        f = page_fields(fetch(page_url, L_WWW)[0].decode("utf8", "replace"))
        lic, credit = f.get("licence", ""), f.get("credits", "")
        if "CC BY-SA 3.0 IGO" not in lic:
            log.append({"mediaId": mid, "title": r["title"], "kept": False, "reason": f"licence on page: {lic or 'none'}"}); skipped += 1; continue
        if re.search(BAD_CREDIT, credit, re.I) and "ESA" not in credit:
            log.append({"mediaId": mid, "title": r["title"], "kept": False, "reason": f"third-party credit: {credit}"}); skipped += 1; continue
        try:
            data = fetch(dl, L_MEDIA, timeout=600)[0]
            write_file(rel, data)
        except NotAnImage:
            log.append({"mediaId": mid, "title": r["title"], "kept": False, "reason": "download was not an image"}); continue
        licence = f"CC BY-SA 3.0 IGO (ESA page states '{lic}'; the CC BY-SA 3.0 IGO option is used). Credit: {credit or 'ESA'}"
        meta = {"title": r["title"], "credit": credit, "licence": "CC BY-SA 3.0 IGO", "licence_as_stated": lic,
                "licence_url": "https://creativecommons.org/licenses/by-sa/3.0/igo/",
                "terms_url": "https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos",
                "date": r.get("date"), "description": text(r.get("description")) or f.get("article_text", ""),
                "kicker": (r.get("kicker") or {}).get("label"), "source_page": page_url, "image_url": dl, "mediaId": mid}
        record("esa", mid, rel, dl, licence, {"kind": "image", "title": r["title"][:200], "page": page_url})
        jrel = base + ".json"
        write_file(jrel, json.dumps(meta, ensure_ascii=False, indent=1).encode("utf8"))
        record("esa", mid, jrel, page_url, licence, {"kind": "image-metadata"})
        log.append({"mediaId": mid, "title": r["title"], "kept": True, "local_path": rel, "bytes": len(data)}); n += 1
        print("saved", rel, len(data), flush=True)
    os.makedirs("logs", exist_ok=True)
    with open("logs/esa-images.jsonl", "a", encoding="utf8") as fh:
        for e in log: fh.write(json.dumps(e, ensure_ascii=False) + "\n")
    print(f"{n} saved, {skipped} skipped for licence or credit", flush=True)


if __name__ == "__main__":
    main()
