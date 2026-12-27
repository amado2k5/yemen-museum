"""Open-access research articles (PubMed Central, PLOS among them) on one country's archaeology: PDF plus JATS XML.

  python3 scripts/articles.py morocco

Discovery: Europe PMC search (open access, with PDF) for each site query, plus the PMC ids and DOIs named in the
source list. Files come from the PMC Open Access dataset on AWS (pmc-oa-opendata, public, no key): for each article
its newest version's .pdf, .xml and .json (which carries license_code). Kept only when license_code is CC BY, CC0 or
CC BY-SA; NC or ND articles are listed in articles/pmc/_link_only.json and not downloaded.
Files: articles/pmc/<PMCID>/.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record

L_EPMC, L_S3 = RateLimiter(0.1), RateLimiter(1.0)   # www.ebi.ac.uk robots.txt: Crawl-Delay 10
S3 = "https://pmc-oa-opendata.s3.amazonaws.com"
OK = {"CC BY", "CC0", "CC BY-SA"}
QUERIES = {"morocco": dict(
    queries=['TITLE_ABS:("Taforalt" OR "Grotte des Pigeons")', 'TITLE_ABS:("Jebel Irhoud" OR "Djebel Irhoud")', 'TITLE_ABS:"Rhafas"',
             'TITLE_ABS:"Larache" AND TITLE_ABS:(footprint* OR archaeolog* OR Pleistocene OR hominin*)',
             'TITLE_ABS:("Thomas Quarry" OR "Thomas I Quarry" OR ("Casablanca" AND Acheulean))',
             'TITLE_ABS:"Aterian" AND TITLE_ABS:(Morocco OR Moroccan OR Maghreb)',
             'TITLE_ABS:("Dar es-Soltan" OR "El Mnasra" OR "Contrebandiers" OR "El Harhoura")'],
    pmcids=["PMC11090808", "PMC10806055", "PMC8319413"],
    dois=["10.1371/journal.pone.0202021", "10.1371/journal.pone.0162280"]),
    # Turkey: Anatolian archaeology, Ottoman history and the 1999 and 2023 earthquakes; at most `cap` hits per query
    # (Europe PMC relevance order), so the set stays at 20-40 articles.
    "turkey": dict(cap=4, queries=[
        'TITLE_ABS:("Çatalhöyük" OR "Catalhoyuk" OR "Çatalhöyük")', 'TITLE_ABS:("Göbekli Tepe" OR "Gobekli Tepe" OR "Karahan Tepe")',
        'TITLE_ABS:("Aşıklı Höyük" OR "Asikli Hoyuk" OR "Boncuklu")', 'TITLE_ABS:"Anatolia" AND TITLE_ABS:("ancient DNA" OR genomes OR Neolithic)',
        'TITLE_ABS:("Hattusa" OR "Boğazköy" OR "Bogazkoy" OR "Hittite")', 'TITLE_ABS:("Kültepe" OR "Kanesh" OR "Kanes")',
        'TITLE_ABS:("Troy" OR "Troia") AND TITLE_ABS:(Bronze OR archaeolog* OR excavation)',
        'TITLE_ABS:("Ottoman") AND TITLE_ABS:(Istanbul OR Anatolia OR archaeolog* OR history OR skeletal OR plague)',
        'TITLE_ABS:("Byzantine") AND TITLE_ABS:(Anatolia OR Constantinople OR Istanbul)',
        'TITLE_ABS:("Izmit" OR "Kocaeli" OR "Düzce") AND TITLE_ABS:(1999 AND earthquake)',
        'TITLE_ABS:("Kahramanmaraş" OR "Kahramanmaras" OR "Pazarcık") AND TITLE_ABS:earthquake',
        'TITLE_ABS:("Türkiye" OR "Turkey") AND TITLE_ABS:("February 2023" AND earthquake*)'],
        pmcids=[], dois=[],
        exclude=["PMC13739612", "PMC13141018", "PMC9943996"]),
    # Iraq (26 Dec 2026): archaeology and ancient DNA of Mesopotamia and the Zagros, the marshes, the rivers and dust,
    # Abbasid and later history, heritage and reconstruction, the 2017 earthquake. Titles naming a blocked group are dropped.
    "iraq": dict(cap=4, queries=[
        'TITLE_ABS:("Mesopotamia" OR "Mesopotamian") AND TITLE_ABS:(archaeolog* OR "ancient DNA" OR Neolithic OR Bronze OR cuneiform)',
        'TITLE_ABS:("Shanidar" OR "Jarmo" OR "Zawi Chemi" OR "Shimshara" OR "Bestansur")',
        'TITLE_ABS:("Nineveh" OR "Nimrud" OR "Assur" OR "Ashur" OR "Khorsabad") AND TITLE_ABS:(Assyrian OR archaeolog* OR heritage)',
        'TITLE_ABS:("Uruk" OR "Ur III" OR "Lagash" OR "Girsu" OR "Nippur" OR "Eridu") AND TITLE_ABS:(archaeolog* OR Sumer* OR excavat*)',
        'TITLE_ABS:("Babylon" OR "Babylonian") AND TITLE_ABS:(archaeolog* OR astronom* OR tablet* OR excavat*)',
        'TITLE_ABS:("Mesopotamian marshes" OR "Iraqi marshes" OR "Hawizeh" OR "Hammar marsh" OR "Marsh Arabs")',
        'TITLE_ABS:("Tigris" AND "Euphrates") AND TITLE_ABS:(water OR river OR dam OR drought OR basin)',
        'TITLE_ABS:("Iraq") AND TITLE_ABS:("dust storm*" OR "sand storm*")',
        'TITLE_ABS:("Iraq" OR "Iraqi") AND TITLE_ABS:(Abbasid OR Ottoman OR "medieval" OR manuscript*)',
        'TITLE_ABS:("Iraq" OR "Mosul" OR "Kurdistan") AND TITLE_ABS:("cultural heritage" OR "heritage site*" OR reconstruction)',
        'TITLE_ABS:("Halabja" OR "Sarpol-e Zahab" OR "Sarpol-e-Zahab") AND TITLE_ABS:earthquake',
        'TITLE_ABS:("Iraq" OR "Iraqi") AND TITLE_ABS:(Yazidi OR Mandaean OR Assyrian OR Turkmen OR Shabak) AND TITLE_ABS:(genetic* OR history OR heritage OR language)'],
        pmcids=[], dois=[], exclude=[]),
    # Syria (26 Dec 2026): the Palaeolithic and the first farmers, the Bronze Age kingdoms, the classical and late antique
    # cities, the Islamic centuries, the peoples of Syria, the rivers and drought, heritage damage and restoration, the
    # 2023 earthquake. Titles are also screened with scripts/syria_screen.py (English and Arabic names).
    "syria": dict(cap=4, queries=[
        'TITLE_ABS:("Abu Hureyra" OR "Mureybet" OR "Jerf el Ahmar" OR "Tell Halula" OR "Dja\'de" OR "Tell Qaramel" OR "Tell Aswad")',
        'TITLE_ABS:("Syria" OR "Syrian") AND TITLE_ABS:(Neolithic OR Natufian OR "ancient DNA" OR domestication OR Epipalaeolithic)',
        'TITLE_ABS:("Dederiyeh" OR "Umm el Tlel" OR "El Kowm" OR "Latamne" OR "Nadaouiyeh") OR (TITLE_ABS:Syria AND TITLE_ABS:(Neanderthal* OR Palaeolithic OR Paleolithic))',
        'TITLE_ABS:("Ebla" OR "Mari" OR "Ugarit" OR "Qatna" OR "Tell Brak" OR "Tell Leilan" OR "Tell Mozan" OR "Urkesh" OR "Emar") AND TITLE_ABS:(Bronze OR archaeolog* OR excavat* OR tablet*)',
        'TITLE_ABS:("Palmyra" OR "Palmyrene" OR "Dura-Europos" OR "Dura Europos" OR "Apamea" OR "Bosra") AND TITLE_ABS:(archaeolog* OR Roman OR heritage OR inscription* OR textile*)',
        'TITLE_ABS:("Syria" OR "Syrian" OR "Levant") AND TITLE_ABS:(Byzantine OR "Late Antique" OR "late antiquity") AND TITLE_ABS:(archaeolog* OR settlement* OR plague)',
        'TITLE_ABS:("Damascus" OR "Aleppo" OR "Homs" OR "Hama") AND TITLE_ABS:(Umayyad OR Ayyubid OR Mamluk OR Ottoman OR medieval OR "old city" OR historic*)',
        'TITLE_ABS:("Syria" OR "Syrian") AND TITLE_ABS:("cultural heritage" OR "heritage site*" OR looting OR "satellite imagery") AND TITLE_ABS:(damage OR destruction OR restoration OR reconstruction OR monitoring)',
        'TITLE_ABS:("Euphrates" OR "Orontes" OR "Khabur" OR "Tabqa" OR "Lake Assad") AND TITLE_ABS:(Syria OR dam OR drought OR water)',
        'TITLE_ABS:("Syria" OR "Syrian") AND TITLE_ABS:(drought OR "groundwater" OR "land cover" OR desertification) AND TITLE_ABS:(satellite OR climate OR agricultur*)',
        'TITLE_ABS:("Syria" OR "Syrian") AND TITLE_ABS:("February 2023" OR "2023 earthquake" OR "Kahramanmaras" OR "Kahramanmaraş") AND TITLE_ABS:earthquake',
        'TITLE_ABS:("Syria" OR "Syrian" OR "Levant") AND TITLE_ABS:(Druze OR Alawite OR Armenian OR Assyrian OR Circassian OR Kurdish OR Bedouin OR Aramaic) AND TITLE_ABS:(genetic* OR history OR heritage OR language)'],
        pmcids=[], dois=[], exclude=[])}
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import screen   # the names are not in this public file
BLOCKED = __import__("re").compile(screen("articles:BLOCKED-1"))   # dropped on review: Ottoman Lebanon, a paediatric cohort, nasal surgery


def epmc(query, first_page_only=True):
    out, cursor = [], "*"
    while True:
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
            {"query": query, "format": "json", "pageSize": 100, "resultType": "lite", "cursorMark": cursor})
        d = json.loads(fetch(url, L_EPMC)[0]); rs = d["resultList"]["result"]; out += rs
        if not rs or d.get("nextCursorMark") in (None, cursor) or (first_page_only and QUERIES[sys.argv[1]].get("cap")): return out
        cursor = d["nextCursorMark"]


def newest(pmcid):
    body = fetch(f"{S3}/?list-type=2&prefix={pmcid}.&max-keys=1000", L_S3)[0].decode()
    vers = sorted({int(v) for v in re.findall(rf"<Key>{pmcid}\.(\d+)/", body)})
    return f"{pmcid}.{vers[-1]}" if vers else None


def main():
    C = QUERIES[sys.argv[1]]; done = load_manifest(); found = {}
    for q in C["queries"]:
        k = 0
        for r in epmc(f"({q}) AND OPEN_ACCESS:y AND LICENSE:\"cc by\"" if C.get("cap") else f"({q}) AND OPEN_ACCESS:y"):
            if C.get("cap") and k >= C["cap"]: break
            if r.get("pmcid") and r["pmcid"] not in found:
                found[r["pmcid"]] = dict(title=r.get("title"), doi=r.get("doi"), query=q); k += 1
    for p in C["pmcids"]: found.setdefault(p, dict(query="named in the source list"))
    for doi in C["dois"]:
        for r in epmc(f'DOI:"{doi}"'):
            if r.get("pmcid"): found.setdefault(r["pmcid"], dict(title=r.get("title"), doi=doi, query="named in the source list"))
    for p in C.get("exclude", []): found.pop(p, None)
    blocked = [p for p, i in found.items() if BLOCKED.search(i.get("title") or "")]
    if sys.argv[1] == "syria":   # the wider English and Arabic screen of the Syria ground work
        from syria_screen import blocked as _syria_blocked
        blocked += [p for p, i in found.items() if p not in blocked and _syria_blocked(i.get("title") or "")]
    for p in blocked: found.pop(p)
    if blocked: print(len(blocked), "articles dropped: the title names a blocked organisation (hard block)", flush=True)
    print(len(found), "articles found", flush=True)
    link_only, n, size = [], 0, 0
    for pmcid, info in sorted(found.items()):
        ver = newest(pmcid)
        if not ver: link_only.append(dict(pmcid=pmcid, reason="not in the PMC open-access dataset", **info)); continue
        meta_b = fetch(f"{S3}/{ver}/{ver}.json", L_S3)[0]; meta = json.loads(meta_b)
        lic = meta.get("license_code") or ""
        if lic not in OK:
            link_only.append(dict(pmcid=pmcid, license=lic, url=f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/", **info)); continue
        base = f"articles/pmc/{pmcid}"; licence = f"{lic} (PMC Open Access dataset, {ver}; {meta.get('citation', '')})"
        for ext in ("json", "pdf", "xml"):
            rel = f"{base}/{ver}.{ext}"
            if already_have(done, rel): continue
            url = f"{S3}/{ver}/{ver}.{ext}"
            try: data = meta_b if ext == "json" else fetch(url, L_S3, timeout=600)[0]
            except Exception as e: print("ERROR", url, str(e)[:80], flush=True); continue
            write_file(rel, data); size += len(data)
            record("pmc", f"{ver}.{ext}", rel, url, licence, {"kind": f"article-{ext}", "title": (meta.get("title") or "")[:200],
                                                              "doi": meta.get("doi"), "query": info.get("query")})
        n += 1
        print(f"{pmcid} {lic}: {(meta.get('title') or '')[:70]}", flush=True)
    write_file("articles/pmc/_link_only.json", json.dumps(link_only, ensure_ascii=False, indent=1).encode())
    print(f"{n} articles saved ({size / 1e6:.1f} MB), {len(link_only)} link-only", flush=True)


if __name__ == "__main__":
    main()
