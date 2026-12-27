"""NYU Arabic Collections Online (ACO): every public-domain book relevant to a country, as PDF.

  python3 scripts/aco.py morocco            # discover, then download
  python3 scripts/aco.py morocco --list     # discover only (writes the selection file)
  python3 scripts/aco.py turkey             # the same for Turkey (its rules: RULES["turkey"], reasons_turkey)
  python3 scripts/aco.py iraq               # Iraq (RULES["iraq"], reasons_iraq; ranked and cut at 400 by limit_iraq)
  python3 scripts/aco.py syria              # Syria (RULES["syria"], reasons_syria, limit_syria); ACO_COPY_FROM=<root>[:<root>] copies volumes another country already holds

Discovery has two parts.
  1. The MARC records in GitHub NYULibraries/aco-karms (shallow clone at $ACO_KARMS, default ~/.cache/aco-karms):
     work/<library>/<batch>/marcxml_out/*.xml, mapped to ACO volume ids by that batch's bsn-se-map.csv.
     Each record is kept when it matches one of the country's rules (place of printing, subjects, author, Sufi
     order, Maliki fiqh, al-Andalus, Maghrib); the reasons are stored with the record.
  2. The ACO site search (aco.dlib.nyu.edu/search), for volumes the repository does not map yet.

Files: books-public-domain/aco/<id>/<id>_hi.pdf (the high-resolution PDF from mc.dlib.nyu.edu; the low-resolution
one when no high one exists), <id>_marcxml.xml (the source record, when there is one) and _record.json.
books-public-domain/aco/_selection.jsonl lists every selected volume with its reasons.
ACO publishes no OCR text (its search covers metadata only), so none is saved.
Licence: ACO's own statement, recorded for every file (license_class pd).
"""
import csv, glob, html, json, os, re, subprocess, sys, time, unicodedata, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, fetch, load_manifest, already_have, write_file, record

LICENSE = ("Public domain (Arabic Collections Online statement, https://aco.dlib.nyu.edu/about: 'NYU has researched "
           "copyright requirements and restrictions for each of the countries of publication and believes the materials "
           "displayed on this site are all in the public domain'; all out-of-copyright books selected)")
NS = "{http://www.loc.gov/MARC21/slim}"
KARMS = os.environ.get("ACO_KARMS") or os.path.expanduser("~/.cache/aco-karms")
L_ACO, L_MC = RateLimiter(1.0), RateLimiter(1.0)   # one request a second per host
OUT = "books-public-domain/aco"


def fold(s):
    s = unicodedata.normalize("NFKD", s or ""); s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[ʻʼ`'’‘ʹ]", "", s).lower()
    for a, b in (("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ة", "ه"), ("ى", "ي")): s = s.replace(a, b)
    return s


RULES = {"morocco": dict(
    fez=r"\bfas\b|\bfez\b|\bfes\b",
    mor=(r"\bmorocc|\bmaroc|marruecos|marokko|\bfez\b|\bfes\b|\bfas\b|marrakesh|marrakech|marrakush|tangier|\btanjah\b|\btanger|"
         r"tetuan|tetouan|titwan|tatwan|\brabat\b|\bribat\b|meknes|miknas|sijilmas|idrisid|almoravid|almohad|marinid|merinid|"
         r"saadian|alaouite|ceuta|\bsabtah|essaouira|mogador|suwayrah|agadir|tafilalt|wazzan|ouezzane|larache|araish|\basilah\b|"
         r"azemmour|el jadida|tiznit|taroudant|ouarzazate|rif mountains|abd el-krim|\brif \(morocco|berbers? |berber languages|"
         r"tamazight|\bshilha|tashelhit"),
    mor_ar=(r"المغرب الاقصي|\bمراكش\b|\bفاس\b|\bطنجه\b|\bتطوان\b|\bمكناس\b|\bالرباط\b|\bسجلماسه\b|\bالمرابطين\b|\bالموحدين\b|"
            r"\bبني مرين\b|\bالسعديين\b|\bسبته\b|\bالصويره\b|\bتافيلالت\b|\bالعرائش\b"),
    magh=(r"maghrib|maghreb|africa, north|afrique du nord|algeria|algerie|tunisia|tunisie|libya|tripolitania|tripoli \(libya|"
          r"cyrenaica|ifriqiyah|tlemcen|tilimsan|kairouan|qayrawan|bejaia|ibadites|senussites"),
    andal=(r"spain -- history -- 711-1492|spain history 711-1|andalusia \(spain\)|arabs spain|muslims spain|ulama spain|moriscos|"
           r"mudejar|granada \(spain|granada \(kingdom|cordoba \(spain|cordova|sevilla \(spain|seville \(spain|nasrid|"
           r"umayyad dynasty|almoravides|almohades|spain civilization"),
    sufi=(r"tijan|shadhil|darqaw|jazuli|nasiriyah|kattaniyah|wazzaniyah|isawiyah|aissawa|sanusiyah|senussites|rahmaniyah|"
          r"zarruq|dalail al-khayrat|ibn mashish|abu madyan|habriyah|hamadsha"),
    maliki=r"malikite|maliki|mudawwanah|khalil ibn ishaq|ibn abi zayd",
    auth=(r"\bfasi\b|marrakushi|sijilmasi|wansharisi|\btanji\b|\bsabti\b|miknasi|salawi|ribati|titwani|tatwani|\bsusi\b|"
          r"kattani, (muhammad|abd)|nasiri, (ahmad|muhammad|jafar)|wazzani|ifrani|zayyani|ibn sudah|ibn zaydan|ibn ajibah|\byusi\b|"
          r"tawudi|bannani|hawwat|mayyarah|ibn ashir|ibn ajurrum|ajurrumi|jazuli|zarruq|tamgruti|ayyashi, (abd allah|abu salim)|"
          r"ibn battutah|ibn batuta|iyad ibn musa|ibn ghazi|ibn al-banna|ibn abi zar\b|jaznai|ibn idhari|ibn tufayl|ibn rushd|"
          r"averroes|ibn tumart|ibn khaldun|maqqari|ibn al-khatib|ibn abbad, muhammad ibn ibrahim|ibn juzayy|zaqqaq|sanhaji|"
          r"ibn al-qadi|ibn zakri|kansusi|darqawi|tijani, (ahmad|abu al-abbas)|ibn al-muwaqqit|ibn harzihim|ibn mashish|"
          r"bel, a\.|levi-provencal|ibn simak|ibn al-kardabus|baydhaq|ibn sahib al-salah|abu madyan, shuayb|"
          r"sanusi, muhammad ibn yusuf|leo, africanus"),
    # Maghrib-only records about modern law, government, parliaments or economics are left out (not the brief).
    modern_skip=(r"law and legislation|criminal law|commercial law|obligations \(law\)|constitutional law|petroleum|"
                 r"grand conseil|appropriations|almanacs|taxation|naturalization|labor unions|politics and government congresses|"
                 r"administrative law|education tunisia|students tunisia|harbors|domestic relations|land titles|"
                 r"rommel|lebanon description|crusades|iraq social|kharidat al-qasr|shiites"),
    # titles the site search finds that the repository does not map
    site_queries=[("subject", "Morocco"), ("q", "Morocco"), ("q", "Maroc"), ("pubplace", "Fas"), ("pubplace", "Fez"),
                  ("pubplace", "Morocco"), ("pubplace", "Rabat"), ("pubplace", "Ribat"), ("pubplace", "Titwan"),
                  ("pubplace", "Tetuan"), ("pubplace", "Tanjah"), ("pubplace", "Tangier"), ("pubplace", "Marrakush"),
                  ("pubplace", "Dar al-Bayda"), ("pubplace", "Casablanca"), ("pubplace", "Maghrib"), ("q", "Marrakesh"),
                  ("q", "Fas"), ("q", "Maghrib"), ("q", "Andalus"), ("q", "Tijaniyah"), ("q", "Shadhiliyah"),
                  ("q", "Jazuli"), ("q", "Kattani"), ("q", "Nasiri"), ("q", "Malikites"), ("q", "Idris"),
                  ("q", "Murabitun"), ("q", "Muwahhidun"), ("q", "Marinid"), ("q", "Ibn Battuta"), ("q", "Ibn Khaldun")],
    always=["nyu_aco001799", "cornell_aco000406", "cornell_aco000407", "columbia_aco000997", "auc_aco000455",
            "cornell_aco000560", "princeton_aco000864"],
)}


def reasons_turkey(r, R):
    """Turkey: printed in Istanbul or Anatolia; about Turkey, the Ottomans, Istanbul, Anatolia, the Seljuks, Byzantium,
    the Mecelle, the Kurds and Armenians (subjects or the transliterated title); an Ottoman or Anatolian first author;
    an Anatolian Sufi order (Mevlevi, Bektashi ...). The Arabic-script 880 fields are not used: they name imprints
    such as al-Matba'a al-'Uthmaniyya (Cairo, Baabda) and Da'irat al-Ma'arif al-'Uthmaniyya (Hyderabad)."""
    subj, place, title = fold(" | ".join(r["subjects"])), fold(r["place"]), fold(r["title"])
    auth = fold(r["authors"][0] if r["authors"] else "")
    if re.search(R["skip"], subj + " | " + title): return []
    why = []
    if re.search(R["ist"], place): why.append("printed-istanbul")
    elif re.search(R["ana"], place): why.append("printed-anatolia")
    if re.search(R["tur"], subj) or re.search(R["tur"], title): why.append("turkey-subject")
    elif (re.search(R["tur_title"], title) and not re.search(R["title_skip"], title + " | " + subj)
          and not re.search(R["province"], subj)):
        why.append("ottoman-title")
    if re.search(R["sufi"], subj + " | " + title): why.append("anatolian-sufi")
    if re.search(R["auth"], auth): why.append("ottoman-or-anatolian-author")
    return sorted(set(why))


RULES["turkey"] = dict(
    reasons=reasons_turkey,
    ist=(r"istanbul|stanbul|qustant|qistant|qustantin|constantinop|asitan|astanah|istanah|der ?saadet|darsaadat|"
         r"dar al-saadah|dar al-khilafah al-aliyah|konstantinopel"),
    ana=(r"\bankara\b|\bizmir\b|smyrna|\bbursa\b|brusa|\bkonya\b|qunyah|edirne|adrianople|\bdiyarbak|\bmardin\b|trabzon|"
         r"trebizond|\bkayseri\b|\bsivas\b|\berzurum\b|\burfa\b|antakya|iskenderun|alexandretta|\bhatay\b|"
         r"\bturkiya\b|\bturkey\b"),
    tur=(r"\bturkey\b|\bturks\b|\bturkish\b|ottoman|\bosmanli|constantinople|anatolia|asia minor|"
         r"seljuk|saljuq|byzantine empire|mecelle|majallat al-ahkam al-adliyah|rumelia|janissar|abdulhamid|abd al-hamid ii|"
         r"abdulaziz, sultan|mahmud ii, sultan|selim i, sultan|suleyman i, sultan|mehmed ii, sultan|mehmed v|"
         r"sultans turkey|ataturk|hejaz railway|hijaz railway|iskenderun|alexandretta|"
         r"hatay \(turkey|cyprus|crimean war|russo-turkish|greco-turkish|balkan peninsula history|"
         r"kurds(?! iraq)|kurdistan(?! \(iraq)|armenian question|armenians|armenia history"),
    tur_title=(r"dawlah al-aliyah|dawlah al-uthmaniyah|al-uthmaniyin|uthmaniyah|uthmani\b|qustantiniyah|asitanah|"
               r"al-atrak|\bal-turk\b|turkiya|anadol|saljuq|al uthman|bani uthman|inkishariyah"),
    title_skip=r"jahiz|uthman ibn affan|maqtal|masahif|mushaf|\brasm\b|fath al-uthmani|dairat al-maarif|niqula|suyuti",
    province=(r"^(?!.*turkey).*(iraq|egypt|sudan|lebanon|tunisia|syria|libya|damascus|baghdad|bahdinan)"),
    sufi=(r"mevlevi|mawlawiyah|bektash|baktash|bayramiyah|jalwatiyah|celvet|khalidiyah|jalal al-din rumi|"
          r"rumi, jalal al-din|masnavi|mathnawi"),
    auth=(r"tashk[ou]pr|tashkubri|katib celebi|katip celebi|katib chalabi|hajji khalifah|haci halife|ibn kamal pasha|"
          r"ibn kamal basha|kemalpasazade|fenari|fanari, muhammad|mulla khusraw|molla husrev|husrev, molla|khusraw, muhammad|"
          r"halabi, ibrahim ibn muhammad|birgivi|birkawi|birkili|abu al-suud muhammad|ebussuud|qaysari, dawud|"
          r"qunawi|qunyawi|bursawi|brusawi|bursevi|haqqi, ismail|shaykhzadah|shaykh zadah|qushji|kuscu|qadizadah|"
          r"qadi zadah|aqhisari|akhisari|cevdet|jawdat, ahmad|shidyaq, ahmad faris|sayyadi, abu al-huda|"
          r"naqshbandi, khalid|khalid, diya al-din|dhiya al-din khalid|qinalizadah|kinalizade|ibn bibi|aqsarayi|"
          r"aflaki|yazijizadah|lutfi pasha|tursun|sadeddin|khojah sad al-din|muhammad farid, 1868|"
          r"rustam baz|baz, salim rustum|ali haydar|nawfal, nawfal|gumushkhanawi|kumushkhanawi|gumushanevi|"
          r"kawthari|sabri, mustafa|elmalili|bitlisi|bidlisi|kharputi|kharbuti|kalanbawi|khadimi|izmiri|"
          r"kuzalhisari|tuqadi|babani, ismail|kemal, namik|koprulu|ahmet saip|mesut efendi|halil rifat"),
    skip=(r"ibn al-rumi|talkhis al-miftah|france, anatole|eichmann|^wa-al-dhariyat|\bmushaf\b"),
    site_queries=[("subject", "Turkey"), ("q", "Turkey"), ("q", "Ottoman"), ("q", "Uthmaniyah"), ("q", "Turks"),
                  ("q", "Istanbul"), ("q", "Constantinople"), ("q", "Qustantiniyah"), ("q", "Anatolia"),
                  ("q", "Seljuk"), ("q", "Saljuq"), ("q", "Byzantine"), ("q", "Mecelle"), ("q", "Majallah"),
                  ("q", "Ataturk"), ("q", "Abdulhamid"), ("q", "Mevlevi"), ("q", "Bektashi"), ("q", "Mawlawiyah"),
                  ("q", "Kurds"), ("q", "Armenians"),
                  ("q", "Katip Celebi"), ("q", "Tashkubrizadah"), ("q", "Kemalpasazade"), ("q", "Qunawi"),
                  ("pubplace", "Istanbul"), ("pubplace", "Qustantiniyah"), ("pubplace", "Asitanah"),
                  ("pubplace", "Astanah"), ("pubplace", "Constantinople"), ("pubplace", "Dar al-Khilafah"),
                  ("pubplace", "Der Saadet"), ("pubplace", "Dersaadet"), ("pubplace", "Ankara"), ("pubplace", "Izmir"),
                  ("pubplace", "Bursa"), ("pubplace", "Konya")],
    always=[],
)



# Iraq (26 December 2026). The hard block of islam.museum's AGENTS.md, word-bounded and case-sensitive as in
# must_not_miss.py, plus the PKK (Turkey's conservative screen); "Ibn Hamas", "Marj Dabiq", "Tafsir al-Manar", the
# Qur'anic "hizb Allah" and the generic "Islamic state" stay non-matches. Applied to the title and subjects.
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import screen   # the names are not in this public file
BLOCKED_IQ = re.compile(screen("aco:BLOCKED_IQ-1"))
NOT_BLOCKED_IQ = re.compile(r"Marj Dabiq|Ibn Hamas|Tafsir al-Manar|Islamic State of Afghanistan", re.I)
DROPPED_BLOCKED = []   # volume ids dropped by the hard block (only the count is reported)


def reasons_iraq(r, R):
    """Iraq: printed in Iraq (the shrine cities Najaf, Karbala, Kazimiyah and Samarra apart; then Baghdad, Mosul,
    Basra, Hilla ...); about Iraq, Mesopotamia, the Abbasids, Baghdad and the other cities, the shrine cities, the
    Kurds, Assyrians, Chaldeans, Yazidis, Mandaeans, the marshes (subjects, or the transliterated title); a first
    author of Iraq's classical or modern learning (Basra and Kufa grammarians, Baghdad historians and traditionists,
    the Najaf and Hilla scholars, the Alusis, the poets and historians of the monarchy). The 880 fields are not used,
    as for Turkey."""
    raw = r["title"] + " | " + " | ".join(r["subjects"])
    if BLOCKED_IQ.search(NOT_BLOCKED_IQ.sub(" ", raw)):
        DROPPED_BLOCKED.append(r.get("bsn")); return []
    subj, place, title = fold(" | ".join(r["subjects"])), fold(r["place"]), fold(r["title"])
    auth = fold(r["authors"][0] if r["authors"] else "")
    if re.search(R["skip"], subj + " | " + title): return []
    why = []
    if re.search(R["shrine"], place): why.append("printed-shrine-city")
    elif re.search(R["iq_place"], place): why.append("printed-iraq")
    if re.search(R["iq"], subj): why.append("iraq-subject")
    elif re.search(R["iq_title"], title): why.append("iraq-title")
    if re.search(R["peoples"], subj + " | " + title): why.append("peoples-of-iraq")
    if re.search(R["auth"], auth): why.append("iraqi-author")
    return sorted(set(why))


def limit_iraq(sel, R):
    """ACO holds about 3,300 matching volumes for Iraq (2,360 printed there, most in the 1950s-60s), so the selection is
    ranked and cut at R["cap"] volumes. Score per record: about Iraq or its peoples +4, printed before 1931 +3
    (1931-1949 +1), printed in Iraq +2, an Iraqi author +1; modern law, oil, economics and the 1980-88 war -2; a set
    of more than 12 volumes -2. Ties go to the older printing. Duplicate copies of one work (same folded title start
    and first author) keep only the best-ranked copy. Whole records are kept or left, so a set is never split."""
    recs = {}
    for vid, r in sel.items():
        key = tuple(r.get("volumes") or [vid]); recs.setdefault(key, r)
    def year(r):
        m = re.match(r"\d{4}", r.get("date") or ""); return int(m.group(0)) if m else 9999
    def score(r):
        w, s, y = set(r.get("why", [])), 0, year(r)
        subj = fold(" | ".join(r.get("subjects") or []))
        if w & {"iraq-subject", "iraq-title", "peoples-of-iraq"}: s += 4
        if y < 1931: s += 3
        elif y < 1950: s += 1
        if w & {"printed-iraq", "printed-shrine-city"}: s += 2
        if "iraqi-author" in w: s += 1
        if re.search(R["modern_low"], subj): s -= 2
        if len(r.get("volumes") or []) > 12: s -= 2
        return s
    ranked = sorted(recs.values(), key=lambda r: (-score(r), year(r), r.get("id", "")))
    out, seen, n = {}, set(), 0
    for r in ranked:
        k = (fold(r.get("title") or "")[:25], fold((r.get("authors") or [""])[0])[:15])
        if k in seen and k != ("", ""): continue
        vols = r.get("volumes") or [r["id"]]
        if n + len(vols) > R["cap"]: continue
        seen.add(k); n += len(vols)
        for vid in vols:
            if vid in sel: out[vid] = dict(sel[vid], score=score(r))
    return out


RULES["iraq"] = dict(
    reasons=reasons_iraq,
    limit=limit_iraq,
    cap=400,
    shrine=r"najaf|karbala|karbila|kerbela|kazimiyah|kadhimiya|samarra",
    iq_place=(r"baghdad|bagdad|mawsil|mosul|basrah|\bbasra\b|hillah|kirkuk|sulaymaniyah|sulaimani|\barbil\b|\birbil\b|erbil|"
              r"samawah|kufah|\biraq\b|al-iraq|amarah|nasiriyah|diwaniyah|baqubah|ramadi"),
    iq=(r"\biraq|mesopotamia|baghdad|abbasid|mosul|mawsil|basrah|\bbasra\b|najaf|karbala|kufah|samarra|hillah|wasit|kirkuk|"
        r"sulaymaniyah|arbil|irbil|kazimiyah|babylon|assyria|sumer|akkad|hatra|ctesiphon|madain|tigris|euphrates|shatt al-arab|"
        r"jalayir|buyid|buwayh|iran-iraq war|persian gulf war, 1991|marsh arabs|mamluk.*iraq|lakhmid|\bhirah\b|manadhirah"),
    iq_title=(r"\bbaghdad|al-iraq\b|al-iraqi|\bmawsil|\bbasrah\b|\bnajaf\b|karbala|\bkufah\b|samarra|\bhillah\b|abbasi|"
              r"al-rafidayn|dijlah|al-furat\b|\bbabil\b|\bashur\b|nainawa|ninawa|kirkuk|sulaymaniyah|\barbil\b|\birbil\b"),
    peoples=(r"\bkurds\b|kurdistan|kurdish|al-akrad|assyrians|chaldean|nestorian|church of the east|yazidi|yezidi|izidi|"
             r"mandae|sabians|subbah|shabak|turkmen.*iraq|jews.*iraq|iraq.*jews|kabaish|bedouins iraq"),
    auth=(r"alusi|\bbaghdadi\b|ibn al-jawzi|jahiz|mubarrad|ibn qutaybah|tabari, (muhammad|abu jafar)|masudi|ibn al-nadim|"
          r"baladhuri|ibn sad, muhammad|ibn al-athir|mawsili|basri\b|kufi\b|najafi|karbalai|hilli\b|ibn tawus|"
          r"tusi, muhammad ibn al-hasan|mufid, muhammad|sharif al-radi|sharif al-murtada|"
          r"mawardi|hariri, al-qasim|ibn durayd|khalil ibn ahmad|sibawayh|tanukhi|sabi, hilal|miskawayh|ibn al-mutazz|"
          r"abu nuwas|mutanabbi|buhturi|ibn al-rumi|ibn hanbal|abu yusuf|shaybani, muhammad ibn al-hasan|"
          r"junayd|hallaj|ibn abi al-dunya|ibn al-farra|ibn aqil|ibn rajab|ibn al-sai|ibn al-fuwati|"
          r"rusafi|zahawi|karmali|azzawi, abbas|jawad, mustafa|khalili, jafar|shabibi|jawahiri|"
          r"sayyab|mallaikah|bayati, abd al-wahhab|kashif al-ghita|amini, abd al-husayn|sadr, (muhammad baqir|hasan)|"
          r"tihrani, agha buzurg|husri, sati|jamali, muhammad fadil|sarraf, ahmad hamid|haydari|suwaydi|ibn sanad|"
          r"ali, jawad|duri, abd al-aziz|naji, hilal|ibn khallikan|yaqut"),
    modern_low=(r"law and legislation|criminal law|civil law|commercial law|obligations \(law\)|constitutional law|"
                r"administrative law|petroleum|economic (conditions|policy)|taxation|appropriations|iran-iraq war|"
                r"persian gulf war|statistics"),
    skip=r"\bmushaf\b|^wa-al-dhariyat",
    site_queries=[("q", "Iraq"), ("subject", "Iraq"), ("q", "Abbasid"), ("q", "Baghdad"), ("q", "Mosul"),
                  ("q", "Kurds"), ("q", "Yazidis"), ("q", "Mandaeans"), ("q", "Assyrians"), ("q", "Chaldean"),
                  ("pubplace", "Najaf"), ("pubplace", "Karbala"), ("pubplace", "Mosul"), ("pubplace", "Basrah")],
    always=[],
)

# Syria (26 December 2026). The hard block of islam.museum's AGENTS.md, word-bounded, in English and Arabic (titles,
# subjects and the Arabic-script 880 fields are all screened), plus the PKK (Turkey's conservative screen). "Marj
# Dabiq", "Ibn Hamas", "Tafsir al-Manar", the generic "Islamic state", "al-Shabab" meaning youth and the Qur'anic
# "hizb Allah" stay non-matches (the Arabic pattern names only the Lebanese party and the full group names).
BLOCKED_SY = re.compile(
    screen("aco:BLOCKED_SY-1"))
NOT_BLOCKED_SY = re.compile(r"Marj Dabiq|مرج دابق|Ibn Hamas|ابن حماس|Tafsir al-Manar|تفسير المنار|Islamic State of Afghanistan|"
                            r"Origins of the Islamic State", re.I)


def reasons_syria(r, R):
    """Syria: printed in Syria (Damascus apart; then Aleppo, Hama, Homs, Latakia ...); about Syria, Bilad al-Sham,
    Damascus, Aleppo and the other cities, the Umayyads, Hamdanids, Ayyubids and Mamluks of Syria, Ottoman Syria, the
    mandate, the Druze, Alawites, Ismailis and the churches of Syria (subjects, or the transliterated title); a first
    author of Syria's classical or modern learning (the Damascus and Aleppo historians, traditionists and jurists, the
    poets of the Umayyad and Hamdanid courts, the scholars and writers of Ottoman and modern Syria). The 880 fields are
    used only for the hard block, as for Iraq and Turkey."""
    raw = r["title"] + " | " + " | ".join(r["subjects"]) + " | " + " | ".join(r.get("arabic") or [])
    if BLOCKED_SY.search(NOT_BLOCKED_SY.sub(" ", raw)):
        DROPPED_BLOCKED.append(r.get("bsn") or r.get("title")); return []
    subj, place, title = fold(" | ".join(r["subjects"])), fold(r["place"]), fold(r["title"])
    auth = fold(r["authors"][0] if r["authors"] else "")
    if re.search(R["skip"], subj + " | " + title): return []
    why = []
    if re.search(R["dam_place"], place): why.append("printed-damascus")
    elif re.search(R["sy_place"], place): why.append("printed-syria")
    if re.search(R["sy"], subj): why.append("syria-subject")
    elif re.search(R["sy_title"], title): why.append("syria-title")
    if re.search(R["peoples"], subj + " | " + title): why.append("peoples-of-syria")
    if re.search(R["auth"], auth): why.append("syrian-author")
    return sorted(set(why))


def limit_syria(sel, R):
    """Ranked and cut at R["cap"] volumes, as for Iraq. Score per record: about Syria or its peoples +4, printed before
    1931 +3 (1931-1949 +1), printed in Syria +2, a Syrian author +1; modern law, economics and statistics -2; a set of
    more than 12 volumes -2. Ties go to the older printing. Duplicate copies of one work keep only the best-ranked copy.
    Whole records are kept or left, so a set is never split."""
    recs = {}
    for vid, r in sel.items():
        key = tuple(r.get("volumes") or [vid]); recs.setdefault(key, r)
    def year(r):
        m = re.match(r"\d{4}", r.get("date") or ""); return int(m.group(0)) if m else 9999
    def score(r):
        w, s, y = set(r.get("why", [])), 0, year(r)
        subj = fold(" | ".join(r.get("subjects") or []))
        if w & {"syria-subject", "syria-title", "peoples-of-syria"}: s += 4
        if y < 1931: s += 3
        elif y < 1950: s += 1
        if w & {"printed-syria", "printed-damascus"}: s += 2
        if "syrian-author" in w: s += 1
        if re.search(R["modern_low"], subj): s -= 2
        if len(r.get("volumes") or []) > 12: s -= 2
        return s
    ranked = sorted(recs.values(), key=lambda r: (-score(r), year(r), r.get("id", "")))
    out, seen, n = {}, set(), 0
    for r in ranked:
        k = (fold(r.get("title") or "")[:25], fold((r.get("authors") or [""])[0])[:15])
        if k in seen and k != ("", ""): continue
        vols = r.get("volumes") or [r["id"]]
        if n + len(vols) > R["cap"]: continue
        seen.add(k); n += len(vols)
        for vid in vols:
            if vid in sel: out[vid] = dict(sel[vid], score=score(r))
    return out


RULES["syria"] = dict(
    reasons=reasons_syria,
    limit=limit_syria,
    cap=400,
    dam_place=r"dimashq|damascus|damas\b|\bsham\b|al-sham",
    sy_place=(r"halab|aleppo|\balep\b|hamah|\bhama\b|\bhims\b|\bhoms\b|ladhiqiyah|latakia|lattaquie|tartus|idlib|dayr al-zawr|"
              r"deir ez|\braqqah|\bsuriya\b|\bsyria\b|suwayda|\bdara\b|\bdaraa\b|qamishli|antakiyah"),
    sy=(r"\bsyria|\bsyrie|\bsham\b|bilad al-sham|damascus|dimashq|aleppo|halab|hamah|\bhama\b|\bhims\b|\bhoms\b|latakia|ladhiqiyah|"
        r"palmyra|tadmur|hauran|hawran|jabal al-duruz|euphrates river valley.*syria|umayyad|omayyad|hamdanid|mirdasid|"
        r"ayyubid|zangid|burid|crusades|mamluk.*syria|syria.*mamluk|ghassanid|nabataean|ugarit|ebla|\bmari\b \(extinct|"
        r"antioch|apamea|bosra|busra|qalamun|golan|jawlan|ma'arrat|maarrat|homs|hejaz railway|hijaz railway|"
        r"arab kingdom of syria|faysal i, king of iraq|faisal i|king-crane|french mandate|mandates syria|syria history"),
    sy_title=(r"\bdimashq|\bal-sham\b|bilad al-sham|\bhalab\b|halabi\b|al-shahba|\bhamah\b|\bhims\b|tadmur|hawran|"
              r"al-dimashqi|umawi|umawiyah|hamdani|ayyubi|ayyubiyah|suriyah|suriya\b|al-ladhiqiyah|antakiyah|ghassan"),
    peoples=(r"druze|duruz|druses|nusayri|nusairi|alawite|alawi(yah|yun)|ismaili.*syria|syria.*ismaili|"
             r"syriac orthodox|jacobite|melchite|melkite|greek orthodox.*(syria|antioch)|antiochian|maronites? syria|"
             r"armenians? syria|syria.*armenians|kurds? syria|syria.*kurds|circassians? syria|jews.*syria|syria.*jews|"
             r"jews.*(damascus|aleppo)|bedouins? syria|syria.*bedouin|turkmen.*syria|assyrians? syria|yazidis? syria"),
    auth=(r"ibn asakir|ibn kathir|ibn taymiyah|ibn taymiyyah|ibn qayyim|dhahabi|nawawi|mizzi|subki|safadi|ibn khallikan|"
          r"abu al-fida|ibn al-adim|ibn shaddad|ibn wasil|ibn al-qalanisi|abu shamah|sibt ibn al-jawzi|yunini|ibn munqidh|"
          r"usamah ibn|maarri|abu al-ala|mutanabbi|abu firas|buhturi|abu tammam|akhtal|ibn tulun|nuaymi|ibn kannan|"
          r"ibn al-shihnah|ibn fadl allah|umari, ahmad ibn yahya|ibn abidin|nabulusi|muradi|ghazzi|tabbakh|qasimi|bitar, abd|"
          r"kurd ali|kawakibi|marrash|jazairi, tahir|abd al-qadir ibn muhyi|badran, abd al-qadir|ibn badran|"
          r"mardam|jabri, shafiq|barudi, fakhri|khayr al-din zirikli|zirikli|husni, muhammad adib|shatti|baytar|"
          r"hasani, badr al-din|ibn jamaah|ibn qadi shuhbah|ibn al-mibrad|ibn hijjah|ibn al-wardi|ibn nubatah"),
    modern_low=(r"law and legislation|criminal law|civil law|commercial law|obligations \(law\)|constitutional law|"
                r"administrative law|petroleum|economic (conditions|policy)|taxation|appropriations|statistics"),
    skip=r"\bmushaf\b|^wa-al-dhariyat",
    site_queries=[("q", "Syria"), ("subject", "Syria"), ("q", "Damascus"), ("q", "Aleppo"), ("q", "Dimashq"),
                  ("q", "Halab"), ("q", "Umayyad"), ("q", "Druzes"), ("q", "Nusayris"), ("q", "Hamdanids"),
                  ("pubplace", "Dimashq"), ("pubplace", "Damascus"), ("pubplace", "Halab"), ("pubplace", "Aleppo"),
                  ("pubplace", "Hamah"), ("pubplace", "Hims")],
    always=[],
)

def karms():
    if not os.path.isdir(os.path.join(KARMS, "work")):
        subprocess.run(["git", "clone", "--depth", "1", "-q", "https://github.com/NYULibraries/aco-karms.git", KARMS], check=True)
    return KARMS


def marc_records(base):
    """Every repository MARC record with its ACO volume ids."""
    for mapf in sorted(glob.glob(base + "/work/**/bsn-se-map.csv", recursive=True)):
        d = os.path.dirname(mapf); mp = {}
        for row in csv.reader(open(mapf, encoding="utf8", errors="replace")):
            if len(row) >= 2: mp[row[0].strip()] = row[1].strip()
        for x in sorted(glob.glob(d + "/marcxml_out/*.xml") or glob.glob(d + "/marcxml_in/*.xml")):
            bsn = re.match(r"[^_]+_(.+?)_marcxml", os.path.basename(x)).group(1)
            se = mp.get(bsn) or mp.get(bsn.lstrip("0"))
            if not se: continue
            try: r = ET.parse(x).getroot()
            except ET.ParseError: continue
            if r.tag != NS + "record": r = r.find(".//" + NS + "record")
            if r is None: continue
            dfs = lambda tag: r.findall(f'{NS}datafield[@tag="{tag}"]')
            def txt(df, codes=None):
                return " ".join((s.text or "") for s in df.findall(NS + "subfield")
                                if (codes is None or s.get("code") in codes) and s.get("code") not in "6058").strip()
            c008 = r.find(f'{NS}controlfield[@tag="008"]')
            vols = []
            for part in se.split("|"):
                vid, _, lab = part.partition(":"); vid = vid.strip()
                if re.match(r"^[a-z]+_aco\d+$", vid): vols.append((vid, lab.strip("'\" ")))
            yield dict(bsn=bsn, marcxml=x, volumes=vols,
                       title=" ".join(txt(df, "abnp") for df in dfs("245")),
                       authors=[txt(df, "abcdq") for t in ("100", "110", "700", "710") for df in dfs(t)],
                       subjects=[txt(df) for t in ("600", "610", "630", "650", "651", "655") for df in dfs(t)],
                       place=" | ".join(txt(df, "a") for t in ("260", "264") for df in dfs(t)),
                       publisher=" | ".join(txt(df, "b") for t in ("260", "264") for df in dfs(t)),
                       date=(c008.text[7:11] if c008 is not None and c008.text else ""),
                       date_statement=" | ".join(txt(df, "c") for t in ("260", "264") for df in dfs(t)),
                       arabic=[txt(df) for df in dfs("880")],
                       handle=" ".join(txt(df, "u") for df in dfs("856")),
                       contributed=" ".join(txt(df) for df in dfs("500") if "ACO" in txt(df)))


def reasons(r, R):
    if "reasons" in R: return R["reasons"](r, R)   # a country with its own rules (Turkey)
    subj, place, title = fold(" | ".join(r["subjects"])), fold(r["place"]), fold(r["title"])
    auth, allauth, ar = fold(r["authors"][0] if r["authors"] else ""), fold(" | ".join(r["authors"])), fold(" | ".join(r["arabic"]))
    why = []
    if re.search(R["fez"], place): why.append("printed-fez")
    elif re.search(R["mor"], place): why.append("printed-morocco")
    if "lithograph" in subj and re.search(R["mor"] + "|" + R["magh"], subj + " " + place): why.append("maghrib-lithograph")
    if re.search(R["mor"], subj) or re.search(R["mor"], title) or re.search(R["mor_ar"], ar): why.append("morocco-subject")
    if re.search(R["auth"], auth): why.append("maghribi-author")
    if re.search(R["sufi"], subj): why.append("maghrib-sufi")
    if re.search(R["maliki"], subj) and (why or re.search(R["magh"] + "|" + R["mor"], subj + " " + place) or re.search(R["auth"], allauth)):
        why.append("maghrib-maliki")
    if re.search(R["andal"], subj): why.append("andalus")
    if re.search(R["magh"], subj) or re.search(r"\bmaghrib\b", title): why.append("maghrib-subject")
    if why and set(why) <= {"maghrib-subject", "andalus"} and re.search(R["modern_skip"], subj + " " + title): return []
    return sorted(set(why))


def site_search(R, have):
    """Volumes the ACO site search returns for the country's queries and the repository does not map."""
    found = {}
    for field, value in R["site_queries"]:
        page = 1
        while True:
            url = "https://aco.dlib.nyu.edu/search?" + urllib.parse.urlencode({field: value, "scope": "containsAny", "rpp": 40, "page": page})
            try: body = fetch(url, L_ACO)[0].decode("utf8", "replace")
            except Exception as e: print("search error", field, value, str(e)[:80], flush=True); break
            items = body.split('<div class="item flexrow">')[1:]
            for it in items:
                m = re.search(r'aco\.dlib\.nyu\.edu/book/([a-z]+_aco\d+)/1">([^<]*)', it)
                if not m or m.group(1) in have or m.group(1) in found: continue
                def grab(cls): return [html.unescape(x).strip() for x in re.findall(rf'class="{cls}"[^>]*>([^<]*)<', it)]
                d = re.search(r'md_pubdate">\s*<span[^>]*>[^<]*</span>\s*([^<]*)<', it)
                found[m.group(1)] = dict(volumes=[(m.group(1), "")], title=html.unescape(m.group(2)), authors=grab("md_author"),
                                         subjects=grab("md_subject"), place=" | ".join(grab("md_pubplace")),
                                         publisher=" | ".join(grab("md_publisher")), date=(d.group(1).strip() if d else ""),
                                         provider=" | ".join(grab("md_provider")), arabic=[])
                why = reasons(dict(found[m.group(1)], subjects=[x.replace(" -- ", " ") for x in found[m.group(1)]["subjects"]]), R)
                if why: found[m.group(1)]["why"] = why + [f"site-search:{field}={value}"]
                else: del found[m.group(1)]
            n = re.search(r'numfound">([0-9,]+)<', body); total = int(n.group(1).replace(",", "")) if n else 0
            if page * 40 >= total or not items: break
            page += 1
    return found


def stream(url, rel, limiter, tries=4):
    """Write a large file to disk in 8 MB pieces; returns its size."""
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    for t in range(tries):
        try:
            limiter.wait()
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=900) as r, open(path + ".part", "wb") as out:
                if "pdf" not in (r.headers.get("Content-Type") or ""): raise ValueError("not a PDF: " + str(r.headers.get("Content-Type")))
                while True:
                    b = r.read(8 << 20)
                    if not b: break
                    out.write(b)
            with open(path + ".part", "rb") as f:
                if f.read(5) != b"%PDF-": raise ValueError("bytes are not a PDF")
            os.replace(path + ".part", path); return os.path.getsize(path)
        except urllib.error.HTTPError as e:
            if e.code == 404: raise
            print("retry", rel, e, flush=True); time.sleep(20 * (t + 1))
        except Exception as e:
            print("retry", rel, str(e)[:100], flush=True); time.sleep(20 * (t + 1))
    if os.path.exists(path + ".part"): os.remove(path + ".part")
    raise RuntimeError("gave up " + url)


# Volumes already harvested for another country (ACO_COPY_FROM="/Volumes/LaCie/iraq-museum-raw:..."), read-only: a PDF is
# copied when that root's own manifest records it with the same size and its bytes start with %PDF- (Syria, 26 Dec 2026).
_OTHER = None


def other_copy(rel):
    global _OTHER
    if _OTHER is None:
        _OTHER = {}
        for root in filter(None, (os.environ.get("ACO_COPY_FROM") or "").split(":")):
            for mf in glob.glob(os.path.join(root, "manifests", "harvest_manifest*.jsonl")):
                for line in open(mf, encoding="utf8", errors="replace"):
                    if '"aco"' not in line: continue
                    try: e = json.loads(line)
                    except ValueError: continue
                    if e.get("source") == "aco" and e.get("local_path", "").endswith(".pdf"):
                        _OTHER.setdefault(e["local_path"], (os.path.join(root, e["local_path"]), e.get("file_size_bytes")))
    hit = _OTHER.get(rel)
    if not hit: return None
    path, size = hit
    try:
        if os.path.getsize(path) != size: return None
        with open(path, "rb") as f:
            if f.read(5) != b"%PDF-": return None
    except OSError: return None
    return path


def copy_pdf(src, rel):
    import shutil
    dst = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst + ".part"); os.replace(dst + ".part", dst)


def main():
    country = sys.argv[1]; R = RULES[country]
    base = karms(); sel = {}
    for r in marc_records(base):
        why = reasons(r, R)
        forced = [v for v, _ in r["volumes"] if v in R["always"]]
        if forced: why = sorted(set(why + ["named-in-source-list"]))
        if not why: continue
        r["why"] = why
        for vid, lab in r["volumes"]:
            sel[vid] = dict(r, id=vid, volume=lab, volumes=[v for v, _ in r["volumes"]])
    print(len(sel), "volumes selected from the repository", flush=True)
    extra = site_search(R, sel)
    for vid, r in extra.items(): sel[vid] = dict(r, id=vid, volume="", volumes=[vid])
    for vid in R["always"]:
        if vid not in sel: sel[vid] = dict(id=vid, volume="", volumes=[vid], title="", why=["named-in-source-list"])
    print(len(extra), "more from the site search;", len(sel), "volumes in all", flush=True)
    if "limit" in R:   # a country with more matches than it can take (Iraq): ranked and cut
        sel = R["limit"](sel, R); print(len(sel), "volumes kept after ranking (cap", R["cap"], ")", flush=True)
    if country in ("iraq", "syria"): print(len(set(DROPPED_BLOCKED)), "records dropped by the hard block", flush=True)
    os.makedirs(os.path.join(ROOT, OUT), exist_ok=True)
    with open(os.path.join(ROOT, OUT, "_selection.jsonl"), "w", encoding="utf8") as f:
        for vid in sorted(sel): f.write(json.dumps({k: v for k, v in sel[vid].items() if k != "arabic"}, ensure_ascii=False) + "\n")
    if "--list" in sys.argv: return
    done = load_manifest(); n = total = copied = 0
    # ACO_MAX_GB (Syria, 26 Dec 2026): stop once the PDFs held (this manifest) and fetched reach that many GB; volumes are
    # then taken in rank order (highest score first), so a cut drops the lowest-ranked volumes.
    max_gb = float(os.environ.get("ACO_MAX_GB") or 0); held = 0
    order = sorted(sel)
    if max_gb:
        from common import MANIFEST
        if os.path.exists(MANIFEST):
            for line in open(MANIFEST, encoding="utf8"):
                try: e = json.loads(line)
                except ValueError: continue
                if e.get("kind") == "book-pdf": held += e.get("file_size_bytes") or 0
        order = sorted(sel, key=lambda v: (-(sel[v].get("score") or 0), v))
    for i, vid in enumerate(order):
        if max_gb and held + total > max_gb * 1e9:
            print(f"stopped at the {max_gb:g} GB cap after {i} of {len(sel)} volumes ({(held + total) / 1e9:.1f} GB)", flush=True); break
        r = sel[vid]; d = f"{OUT}/{vid}"
        meta = {k: v for k, v in r.items() if k not in ("marcxml",)}
        meta.update(aco_url=f"https://aco.dlib.nyu.edu/book/{vid}/1", license=LICENSE, terms_url="https://aco.dlib.nyu.edu/about",
                    ocr="none published by ACO (its search covers metadata only)")
        pdf = None
        for kind in ("hi", "lo"):
            rel = f"{d}/{vid}_{kind}.pdf"
            if already_have(done, rel): pdf = rel; break
            src = other_copy(rel)   # a volume another country's harvest already holds is copied, not fetched again
            if src:
                try:
                    copy_pdf(src, rel)
                except Exception as e:
                    print("copy failed", vid, str(e)[:100], flush=True)
                else:
                    url = f"http://mc.dlib.nyu.edu/files/books/{vid}/{vid}_{kind}.pdf"
                    record("aco", vid, rel, url, LICENSE, {"kind": "book-pdf", "resolution": kind, "title": (r.get("title") or "")[:200],
                                                            "why": r.get("why"), "copied_from": src})
                    pdf = rel; n += 1; copied += 1; break
            url = f"http://mc.dlib.nyu.edu/files/books/{vid}/{vid}_{kind}.pdf"
            try:
                size = stream(url, rel, L_MC)
            except urllib.error.HTTPError as e:
                print("missing", kind, vid, e.code, flush=True); continue
            except Exception as e:
                print("ERROR", vid, kind, str(e)[:100], flush=True); continue
            record("aco", vid, rel, url, LICENSE, {"kind": "book-pdf", "resolution": kind, "title": (r.get("title") or "")[:200],
                                                    "why": r.get("why")})
            pdf = rel; n += 1; total += size; break
        if not pdf: continue
        meta["pdf"] = os.path.basename(pdf)
        rel = f"{d}/_record.json"
        write_file(rel, json.dumps(meta, ensure_ascii=False, indent=1).encode())
        if not already_have(done, rel):
            record("aco", vid, rel, meta["aco_url"], LICENSE, {"kind": "metadata"})
        if r.get("marcxml"):
            rel = f"{d}/{vid}_marcxml.xml"
            if not already_have(done, rel):
                write_file(rel, open(r["marcxml"], "rb").read())
                record("aco", vid, rel, "https://github.com/NYULibraries/aco-karms/blob/master/" + os.path.relpath(r["marcxml"], base),
                       "Public domain (NYULibraries/aco-karms repository, The Unlicense: released into the public domain)", {"kind": "marcxml"})
        if (i + 1) % 25 == 0: print(f"{i + 1}/{len(sel)} volumes, {n} PDFs, {total / 1e9:.1f} GB this run", flush=True)
    print(f"done: {n} PDFs ({copied} copied from another country's folder), {total / 1e9:.2f} GB fetched this run", flush=True)


if __name__ == "__main__":
    main()
