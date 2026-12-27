"""Official documents named in Gemini's second list: Egyptian laws and constitutions from Manshurat (each node page,
then the PDF it embeds), the 1979 treaty text from Yale's Avalon Project, two 1936 Hansard debates, and the 2012
constitution in Arabic from the Constitute Project. Manshurat asks for a crawl delay of 10 seconds; it is kept.

  python3 scripts/official_docs.py          # Egypt
  python3 scripts/official_docs.py turkey   # Turkey (list TURKEY below)
"""
import os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record

# Turkey (python3 scripts/official_docs.py turkey): constitutions, the Lausanne laws and the founding laws. robots.txt of
# www.tbmm.gov.tr (empty), www.mevzuat.gov.tr and www.resmigazete.gov.tr (rules for named search engines only) allow
# us; treaties.un.org asks for a crawl delay of 2 s. We wait 3 s between requests to the Turkish hosts.
ART31 = ("Official text, excluded from copyright by Turkish Law 5846 on Intellectual and Artistic Works, Art. 31 "
         "(laws, regulations and court decisions are not protected)")
TBMM_PAGE = ("Read and cite: TBMM page around the official text (editorial notes by the Grand National Assembly); the "
             "constitutional text itself is an official text, Law 5846 Art. 31")
CDN = "https://cdn.tbmm.gov.tr/TbmmWeb/Files/anayasa/docs/"
MEV = "https://www.mevzuat.gov.tr/MevzuatMetin/"
TURKEY = [
    ("tbmm", "1876-ilkhal-osmanlica", CDN + "1876/1876ilkmetinler/1876-ilkhal-osmanlica.pdf", "modern/law/constitutions/1876-kanun-i-esasi-original-ottoman.pdf", ART31),
    ("tbmm", "1876-ilkhal-turkce", CDN + "1876/1876ilkmetinler/1876-ilkhal-turkce.pdf", "modern/law/constitutions/1876-kanun-i-esasi-original-turkish-transcription.pdf", ART31),
    ("tbmm", "1921-ilkmetin-osmanlica", CDN + "1921/1921ilkmetin/Teşkilat-ıEsasiyeKanunuİlkMetin(Osmanlıca).pdf", "modern/law/constitutions/1921-teskilat-i-esasiye-original-ottoman.pdf", ART31),
    ("tbmm", "1921-ilkhali", CDN + "1921/1921ilkmetin/1921-ilkhali.pdf", "modern/law/constitutions/1921-teskilat-i-esasiye-original-turkish.pdf", ART31),
    ("tbmm", "1924-ilkmetin-osmanlica", CDN + "1924/1924-ilkhali/1924İlkMetin(Osmanlıca).pdf", "modern/law/constitutions/1924-teskilat-i-esasiye-original-ottoman.pdf", ART31),
    ("tbmm", "1924-ilkhali", CDN + "1924/1924-ilkhali/1924-ilkhali.pdf", "modern/law/constitutions/1924-teskilat-i-esasiye-original-turkish.pdf", ART31),
    ("tbmm", "1961-ilkhali", CDN + "1961/1961-ilkhali/1961-ilkhali.pdf", "modern/law/constitutions/1961-anayasa-original.pdf", ART31),
    ("tbmm", "1982-kanun-2709-ilkmetin", CDN + "1982/1982anayasasıilkmetin/kanundmc06502709.pdf", "modern/law/constitutions/1982-anayasa-law-2709-original.pdf", ART31),
    ("mevzuat", "1.5.2709", MEV + "1.5.2709.pdf", "modern/law/constitutions/1982-anayasa-law-2709-current-mevzuat.pdf", ART31),
    ("resmigazete", "17863", "https://www.resmigazete.gov.tr/arsiv/17863.pdf", "modern/law/resmi-gazete/1982-11-09-no17863-constitution.pdf", ART31),
    ("resmigazete", "22", "https://www.resmigazete.gov.tr/arsiv/22.pdf", "modern/law/resmi-gazete/1923-09-10-no22-lausanne-laws.pdf", ART31),
    ("mevzuat", "1.3.340", MEV + "1.3.340.pdf", "modern/law/founding-laws/law-340-1923-lausanne-peace-treaty-approval.pdf", ART31),
    ("un-treaties", "LoN-vol-28", "https://treaties.un.org/doc/Publication/UNTS/LON/Volume%2028/v28.pdf", "modern/law/treaties/league-of-nations-treaty-series-vol28-1924-lausanne.pdf",
     "Public domain: League of Nations Treaty Series vol. 28, published 1924 (before 1931); treaty texts are official texts (Treaty of Peace with Turkey, Lausanne, 24 July 1923, and the other Lausanne instruments, in French and English)"),
    ("mevzuat", "1.3.430", MEV + "1.3.430.pdf", "modern/law/founding-laws/law-430-1924-tevhid-i-tedrisat.pdf", ART31),
    ("mevzuat", "1.3.431", MEV + "1.3.431.pdf", "modern/law/founding-laws/law-431-1924-abolition-of-the-caliphate.pdf", ART31),
    ("mevzuat", "1.3.671", MEV + "1.3.671.pdf", "modern/law/founding-laws/law-671-1925-hat-law.pdf", ART31),
    ("mevzuat", "1.3.677", MEV + "1.3.677.pdf", "modern/law/founding-laws/law-677-1925-closure-of-tekkes-zaviyes-and-tombs.pdf", ART31),
    ("mevzuat", "1.3.1288", MEV + "1.3.1288.pdf", "modern/law/founding-laws/law-1288-1928-international-numerals.pdf", ART31),
    ("mevzuat", "1.3.1353", MEV + "1.3.1353.pdf", "modern/law/founding-laws/law-1353-1928-turkish-alphabet.pdf", ART31),
    ("mevzuat", "1.3.2525", MEV + "1.3.2525.pdf", "modern/law/founding-laws/law-2525-1934-surname-law.pdf", ART31),
    ("mevzuat", "1.3.2590", MEV + "1.3.2590.pdf", "modern/law/founding-laws/law-2590-1934-abolition-of-titles.pdf", ART31),
    ("mevzuat", "1.3.2596", MEV + "1.3.2596.pdf", "modern/law/founding-laws/law-2596-1934-religious-attire.pdf", ART31),
    ("mevzuat", "1.3.5846", MEV + "1.3.5846.pdf", "modern/law/founding-laws/law-5846-1951-intellectual-and-artistic-works.pdf", ART31),
] + [("tbmm", p, f"https://www.tbmm.gov.tr/anayasa/{p}", f"modern/law/constitutions/tbmm-pages/{p}.html", TBMM_PAGE)
     for p in ("yetmis-alti-kanuni-esasi-metin-degisiklik", "yirmi-bir-teskilati-esasiye-kanunu-metin-degisiklik",
               "yirmi-dort-teskilati-esasiye-kanunu-metin-degisiklik", "altmis-bir-anayasasi-metin-degisiklik",
               "seksen-iki-anayasasi-metin-degisiklik")]
if sys.argv[1:] == ["turkey"]:
    import time
    done = load_manifest(); polite = RateLimiter(1 / 3); un = RateLimiter(0.5)
    for src, sid, url, rel, lic in TURKEY:
        if already_have(done, rel): continue
        try:
            body, final, _ = fetch(url, un if src == "un-treaties" else polite, timeout=600)
            if rel.endswith(".pdf") and not body.startswith(b"%PDF"):
                print("not a PDF", url, body[:60], flush=True); continue
            write_file(rel, body); record(src, sid, rel, url, lic, {"kind": os.path.splitext(rel)[1][1:]})
            print("saved", rel, len(body), flush=True)
        except Exception as e:
            print("ERROR", url, str(e)[:200], flush=True)
    print("done", flush=True); sys.exit(0)

done = load_manifest()
slow, normal = RateLimiter(0.1), RateLimiter(1)
ART141 = "Official document, excluded from protection by Egyptian Law 82/2002 Art. 141"
MANSHURAT = [("13148", "law-82-2002-intellectual-property"), ("1676", "constitution-1923"), ("14315", "constitution-1930"),
             ("1684", "constitution-1956"), ("1688", "constitution-1971"), ("4256", "constitution-2014"),
             ("63719", "law-48-1979-supreme-constitutional-court"),
             # from ChatGPT's second list
             ("14681", "law-178-1952-agrarian-reform"), ("38836", "suez-canal-company-nationalisation-1956"),
             ("1685", "uar-provisional-constitution-1958"), ("43758", "egypt-israel-treaty-approval-1979"),
             ("14675", "constitution-2014-amended-2019")]
for node, name in MANSHURAT:
    base = f"modern/law/manshurat/{name}"
    try:
        url = f"https://manshurat.org/node/{node}"
        if already_have(done, f"{base}.pdf"): continue
        html, _, _ = fetch(url, slow)
        write_file(f"{base}.html", html)
        record("manshurat", node, f"{base}.html", url, ART141, {"kind": "page"})
        m = re.search(r"sites%2Fdefault%2Ffiles%2Fdocs%2Fpdf%2F([0-9A-Za-z_\-]+)\.pdf", html.decode("utf-8", "replace")) or \
            re.search(r"sites/default/files/docs/pdf/([0-9A-Za-z_\-]+)\.pdf", html.decode("utf-8", "replace"))
        f = re.search(r'href="(/(?:en/)?file/\d+/download\?token=[\w-]+)"', html.decode("utf-8", "replace"))
        if not m and not f:
            print("no pdf on", url, "(the law's text is in the saved HTML page)", flush=True); continue
        purl = f"https://manshurat.org/sites/default/files/docs/pdf/{m.group(1)}.pdf" if m else "https://manshurat.org" + f.group(1)
        body, _, _ = fetch(purl, slow, timeout=300)
        write_file(f"{base}.pdf", body)
        record("manshurat", node, f"{base}.pdf", purl, ART141, {"kind": "pdf", "page": url})
        print("saved", base, len(body), flush=True)
    except Exception as e:
        print("ERROR", node, str(e)[:200], flush=True)
OTHER = [
    ("avalon", "isregypt", "https://avalon.law.yale.edu/20th_century/isregypt.asp", "modern/law/treaties/egypt-israel-treaty-1979-avalon.html",
     "Treaty text: an international agreement, excluded by Egyptian Law 82/2002 Art. 141 (Avalon's page wrapper is the Lillian Goldman Law Library's)"),
    ("hansard", "commons-1936-10-29", "https://api.parliament.uk/historic-hansard/commons/1936/oct/29/egypt-treaty-of-alliance",
     "modern/law/hansard/commons-1936-10-29-egypt-treaty-of-alliance.html", "Historic Hansard (UK Parliament); read and cite"),
    ("hansard", "lords-1936-11-25", "https://api.parliament.uk/historic-hansard/lords/1936/nov/25/anglo-egyptian-treaty",
     "modern/law/hansard/lords-1936-11-25-anglo-egyptian-treaty.html", "Historic Hansard (UK Parliament); read and cite"),
    ("hansard", "commons-1882-11-02", "https://api.parliament.uk/historic-hansard/commons/1882/nov/02/egypt-the-trial-of-arabi-pasha",
     "modern/law/hansard/commons-1882-11-02-trial-of-arabi-pasha.html", "Historic Hansard (UK Parliament); read and cite"),
    ("hansard", "lords-1919-03-18", "https://api.parliament.uk/historic-hansard/lords/1919/mar/18/the-situation-in-egypt",
     "modern/law/hansard/lords-1919-03-18-the-situation-in-egypt.html", "Historic Hansard (UK Parliament); read and cite"),
    ("hansard", "commons-1956-04-25", "https://api.parliament.uk/historic-hansard/commons/1956/apr/25/egypt-aswan-high-dam",
     "modern/law/hansard/commons-1956-04-25-egypt-aswan-high-dam.html", "Historic Hansard (UK Parliament); read and cite"),
    ("elections-eg", "pres-2024-result", "https://www.elections.eg/archive/pres-2024/pres-2024-result",
     "modern/elections/pres-2024-result.html", ART141),
    ("elections-eg", "pres-2024-result-by-gov", "https://www.elections.eg/archive/pres-2024/pres-2024-result-by-gov",
     "modern/elections/pres-2024-result-by-gov.html", ART141),
    ("constitute", "Egypt_2012-ar", "https://www.constituteproject.org/constitution/Egypt_2012.pdf?lang=ar",
     "modern/law/constitute/egypt-constitution-2012-ar.pdf", ART141),
]
for src, sid, url, rel, lic in OTHER:
    if already_have(done, rel): continue
    try:
        body, _, _ = fetch(url, normal, timeout=300)
        write_file(rel, body); record(src, sid, rel, url, lic, {"kind": os.path.splitext(rel)[1][1:]})
        print("saved", rel, len(body), flush=True)
    except Exception as e:
        print("ERROR", url, str(e)[:200], flush=True)
print("done", flush=True)
