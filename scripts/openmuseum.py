"""Shared pieces for the open-museum harvest (Library of Congress, SMK, Rijksmuseum, Mia, Yale, Paris Musees, ANS,
Albert-Kahn, NYPL, ETH e-pics): the Morocco test, the content screens, per-host politeness and the save helpers.

Every source script imports this and common.py, so every file lands in manifests/harvest_manifest.jsonl with a
license_class. Layout: museums/<source>/metadata/<id>.json and museums/<source>/images/<id>.<ext>.

  - polite(): at most 1 request per second per host, slower when robots.txt asks for a Crawl-delay, and never a URL
    that robots.txt disallows for our user agent.
  - morocco_terms(): which words of a record tie it to Morocco (strong terms only; "Maghreb", "Barbary", "Moorish"
    alone are too broad and do not count).
  - screen(): drops anything naming a designated terrorist organisation and figurative pictures titled as the
    Prophet; flags human remains as {"sensitive": "human-remains"}.
"""
import json, os, re, sys, threading, time, urllib.parse, urllib.request, urllib.robotparser
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, fetch, load_manifest, already_have, write_file, record, NotAnImage

MAX_IMAGES = int(os.environ.get("OPEN_MAX_IMAGES") or 3000)   # per source; OPEN_MAX_IMAGES raises it for one run

# --- politeness ------------------------------------------------------------------------------------------------
_limiters, _robots, _plock = {}, {}, threading.Lock()


class RobotsDisallowed(Exception):
    pass


def _robots_for(host_url):
    if host_url in _robots: return _robots[host_url]
    rp = urllib.robotparser.RobotFileParser()
    try:
        req = urllib.request.Request(host_url + "/robots.txt", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            rp.parse(r.read().decode("utf8", "replace").splitlines())
    except Exception:
        rp.parse([])   # no robots.txt (404 or unreachable): everything allowed
    _robots[host_url] = rp
    return rp


def polite(url, **kw):
    """fetch() with robots.txt respected and at most one request per second per host (or the host's Crawl-delay)."""
    p = urllib.parse.urlsplit(url); host_url = f"{p.scheme}://{p.netloc}"
    with _plock:
        rp = _robots_for(host_url)
        if host_url not in _limiters:
            delay = max(1.0, float(rp.crawl_delay(UA) or 0))
            _limiters[host_url] = RateLimiter(1.0 / delay)
    if not rp.can_fetch(UA, url):
        raise RobotsDisallowed(url)
    return fetch(url, _limiters[host_url], **kw)


def get_json(url, **kw):
    data, _, _ = polite(url, **kw)
    return json.loads(data)


# --- the Morocco test -------------------------------------------------------------------------------------------
STRONG = [
    (r"morocc\w*|maroc\w*|marokk\w*|marrueco\w*|marocc\w*|marocain\w*|marroqu\w*|fas\s+mint|المغرب الأقصى|مراكش", "i"),
    (r"\bFe[sz]\b|\bFès\b|\bFas\b(?=,|\s+mint|\s+\(|\s+el)|Fās|فاس", ""),
    (r"marrakech|marrakesh|marrakush|marrakesch|marrākush|maroqush|marraquex", "i"),
    (r"\bmekn[eè]s\b|\bmiknas\b|\bmequinez\b|مكناس", "i"),
    (r"\btangier\w*|\btanger\b|\btánger\b|\btanja\b|\btingis\b|طنجة", "i"),
    (r"\bt[eé]t[ou]u?[aá]n\b|\btetouan\b|\btetuan\b|\btittawin\b|تطوان", "i"),
    (r"\bmogador\b|\bessaouira\b|\bsouira\b|الصويرة", "i"),
    (r"\bSalé\b(?!\s+(?:de|des|du|of)\b)|\bSallee\b|\bSallé\b|\bSalee\b|سلا\b", ""),
    (r"(?<!Col )(?<!col )\bRabat\b(?! \(val\))(?!-vorm)|\bRABAT\b|الرباط", ""),
    (r"\bcasablanca\b|\bdar el beida\b|\bagadir\b|\btaroudan?n?t\b|\btiznit\b|\bfiguig\b|\boujda\b|\bguelmim\b", "i"),
    (r"\bSaf[fi]i\b|\bAsfi\b", ""),
    (r"\blarache\b|\bel[- ]?araish\b|\balcazarquivir\b|\bksar el[- ]kebir\b|\bazemmour\b|\bazamor\b|\bmazagan\b|\bel jadida\b", "i"),
    (r"\bceuta\b|\bsabta\b|\bmelilla\b|سبتة", "i"),
    (r"\bchefchaouen\b|\bchaouen\b|\bxauen\b|\bouarzazate\b|\btafil[a]?l[e]?t\b|\bsijil?m[aā]s+a\b|سجلماسة|\baghm[aā]t\b|أغمات|\btinm[ae]l\b", "i"),
    (r"\bvolubilis\b|\bwalili\b|\blixus\b|\bbanasa\b|\bthamusida\b|\bmauretania tingitana\b", "i"),
    (r"\bSouss?\b(?=[ -](?:valley|region|Massa)|,)|\bSouss\b|\bdr[aâ]a\b(?= valley| river|,)", ""),
    (r"\bRif(?= Mountains| War| region| Republic|kabyl|oorlog|-oorlog|krieg|gebergte)|\b(?:the|du|le|el|al-|of the) Rif\b|\bRiff(?:ian|s)?\b|\bRif(?:fi|ai)n\w*|\bRifi\b", ""),
    (r"\b(?:high|middle|anti|haut|moyen)[- ]atlas\b|\batlas mountains\b|\batlasgebergte\b|\batlasbjerg\w*", "i"),
    (r"\bberber\w*|\bamazigh\w*|\bimazighen\b|\btamazi[gɣ]ht\b|\btashelh?[ie]?y?t\b|\bchleuh\b|\bshilha\b|\bzayane\b|\bzaian\b", "i"),
    (r"\balmoravid\w*|\balmohad\w*|\bmarinid\w*|\bmerinid\w*|\bwattasid\w*|\bsa['ʿ’]?a?dian\w*|\bsaadien\w*|\balaouite\w*|\b[ʿ']?alawi dynasty|\bidrisid\w*|\bfilali\b", "i"),
    (r"\bMoulay\b|\bMulai\b|\bMuley\b|\bmellah\b", ""),
]
STRONG = [re.compile(p, re.I if f == "i" else 0) for p, f in STRONG]
HAT = re.compile(r"\b(?:a|the|red|his|her|their|wearing|with|in|and|black|felt|tall|turkish|ottoman|tasselled|tasseled|egyptian)\s+fez(?:zes|es)?\b|\bfez(?:\s+|-)(?:cap|hat|maker|makers)\b", re.I)
FABRIC = re.compile(r"cr[eê]pe[- ]?(?:de[- ]chine[- ])?marocain\w*|marocain[- ]?cr[eê]pe|\b(?:en|de|du|in) marocain\b", re.I)
FASHION = re.compile(r"\b(?:robe|toilette|manteau|costume tailleur|Feuillets de l'élégance|Très Parisien|Gazette du Bon Ton|Art - Goût - Beauté|Journal des Dames|modeplaat|modeprent)\b", re.I)
MALTA = re.compile(r"\bmalta\b|\bgozo\b|\bmdina\b", re.I)


def morocco_terms(*texts):
    """Strong Moroccan terms found in the texts (empty list: no tie to Morocco)."""
    text = " | ".join(t for t in texts if t)
    text = HAT.sub(" ", text)
    text = FABRIC.sub(" ", text)
    if FASHION.search(text): text = re.sub(r"\bmarocaine?s?\b|\bfez\b|\bcasablanca\b", " ", text, flags=re.I)
    text = re.sub(r"\b(?:jazz ?club|club|bar|café|cafe|bioscoop|cinema|film) Casablanca\b", " ", text, flags=re.I)
    if re.search(r"cura[cç]ao|antill", text, re.I): text = re.sub(r"\bRif\b", " ", text)
    found = []
    for rx in STRONG:
        for m in rx.finditer(text):
            w = m.group(0).strip()
            if rx.pattern.startswith(r"\brabat") and MALTA.search(text): continue
            if w.lower() not in [f.lower() for f in found]: found.append(w)
    return found


# --- the country test for other countries (Turkey first): scripts/countries/<country>-match.json ---------------
_MATCH = {}


def _load_match(country):
    if country not in _MATCH:
        cfg = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{country}-match.json"), encoding="utf8"))
        rx = lambda items: [re.compile(p, re.I if f == "i" else 0) for p, f in items]
        m = {k: rx(cfg[k]) for k in ("strong", "place_only", "culture", "title_culture", "scrub")}
        m["soft_place"] = rx(cfg.get("soft_place", []))
        m["region_only"] = rx(cfg.get("region_only", []))   # Iraq: Kurdistan, the Jazira, the Zagros: always the region tier, never firm
        m["needs_own_place"] = re.compile(cfg.get("needs_own_place") or r"(?!x)x", re.I)   # Iraq: Sasanian, Parthian... withdrawn with no place at all   # Iraq: Mesopotamia, Tigris, Euphrates, Kurdistan count as place only when no other country is named
        m["scrub_if"] = [(re.compile(a, re.I), re.compile(b, re.I)) for a, b in cfg.get("scrub_if", [])]
        for k in ("needs_place", "period_only", "vague"): m[k] = re.compile(cfg[k], re.I)
        m["exact"] = {s.lower() for s in cfg.get("place_exact", [])}
        m["exact_cs"] = set(cfg.get("place_exact_case", []))   # exact place names that count only with this case (Ur, Kish, Umma)
        # Turkey's defaults, so turkey-match.json (which has none of these keys) behaves exactly as before
        m["period_keep"] = re.compile(cfg.get("period_keep", r"\b(?:turkish|osmanl|türk)"), re.I)
        m["period_firm"] = re.compile(cfg.get("period_firm", r"\bottoman(?! period| era| dynasty| times| rule| province)"), re.I)
        m["period_reason"] = cfg.get("period_reason", "ottoman-period-elsewhere")
        m["style_reason"] = cfg.get("style_reason", "turkish-as-style-or-costume")
        m["withhold_depictions"] = bool(cfg.get("withhold_depictions"))
        m["scrub_if_all"] = bool(cfg.get("scrub_if_all_fields"))
        m["elsewhere_strip"] = re.compile(cfg["elsewhere_strip"], re.I) if cfg.get("elsewhere_strip") else None   # Iraq: "probably from Kish"
        m["scrub_if_ctx"] = cfg.get("scrub_if_context", "all")   # Syria: "fields" reads the scrub_if contexts in place, culture, title and subjects only, never a long description
        # Pakistan (26 Dec 2026): foreign places are read in the culture field and the title too; "British India" and "North-West India"
        # are taken out first; a bare "Pakistan" beside a named Afghan site is withdrawn. Without these keys nothing changes.
        opt = lambda k: re.compile(cfg[k], re.I) if cfg.get(k) else None
        for k in ("foreign_strip", "foreign_country", "foreign_place", "country_word", "voided_by", "ask_text"): m[k] = opt(k)
        m["region_in_culture"] = bool(cfg.get("region_in_culture"))
        _MATCH[country] = m
    return _MATCH[country]


def museum_cfg(country):
    """Per-source settings of a country (scripts/countries/<country>-museums.json), {} when there are none."""
    p = os.path.join(os.path.dirname(__file__), "countries", f"{country}-museums.json")
    return json.load(open(p, encoding="utf8")) if os.path.exists(p) else {}


def withdraw_line(source, country, entry):
    """A false match found before anything was saved: one line in museums/<source>/withdrawn-not-<country>.jsonl."""
    d = os.path.join(ROOT, "museums", source); os.makedirs(d, exist_ok=True)
    with _plock, open(os.path.join(d, f"withdrawn-not-{country}.jsonl"), "a", encoding="utf8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def _found(rxs, text):
    out = []
    for rx in rxs:
        for g in rx.finditer(text or ""):
            w = g.group(0).strip()
            if w and w.lower() not in [o.lower() for o in out]: out.append(w)
    return out


def _flat(xs):
    out = []
    for x in xs if isinstance(xs, (list, tuple)) else [xs]:
        if isinstance(x, (list, tuple)): out += _flat(x)
        elif isinstance(x, dict): out += _flat(list(x.values()))
        elif x not in (None, ""): out.append(str(x))
    return out


def country_match(country, place=(), culture=(), title=(), text=(), allow_text=False, topics=(), context=()):
    """The record-level country test. Morocco: the strong Morocco terms anywhere (morocco_terms). Other countries:
    tiers from <country>-match.json, place fields first. topics: subject headings (a library's or museum's subject terms),
    read like place and culture fields but never taken as a sign that the object was made elsewhere. context: who made it
    (an artist's nationality, a European or American department), used only to withdraw "Turkish" in a title as a style.
    Returns {"keep", "tier", "terms", "reason", ...}."""
    place, culture, title, text, topics, context = _flat(place), _flat(culture), _flat(title), _flat(text), _flat(topics), _flat(context)
    if country == "morocco":
        t = morocco_terms(*(place + culture + title + text + topics))
        return {"keep": bool(t), "tier": "text" if t else None, "terms": t, "reason": "" if t else "no-morocco-tie"}
    m = _load_match(country)
    def scrub(s, ctx=None):
        for rx in m["scrub"]: s = rx.sub(" ", s)
        if ctx is not None:
            for a, b in m["scrub_if"]:
                if b.search(ctx): s = a.sub(" ", s)
        return s
    ctx = " | ".join(place + culture + title + topics) if m["scrub_if_ctx"] == "fields" else " | ".join(place + culture + title + text + topics)
    if m["scrub_if_all"]:   # Iraq: "Babylon" in a place field beside New York or Long Island is scrubbed too
        place = [scrub(v, ctx) for v in place]; culture = [scrub(v, ctx) for v in culture]; topics = [scrub(v, ctx) for v in topics]
    else:
        place = [scrub(v) for v in place]; culture = [scrub(v) for v in culture]; topics = [scrub(v) for v in topics]
    title = [scrub(v, ctx) for v in title]; text = [scrub(v, ctx) for v in text]
    parts = lambda vals: [q.strip() for v in vals for q in re.split(r"[,;/|]|\bor\b|\band\b|\(|\)", v) if q.strip()]
    P = _found(m["strong"] + m["place_only"], " | ".join(place + culture + topics))
    P += [q for q in parts(place + culture) if (q.lower() in m["exact"] or q in m["exact_cs"]) and q not in P]
    C = _found(m["culture"], " | ".join(culture + place + topics))
    S = _found(m["soft_place"], " | ".join(place + topics)) if m["soft_place"] else []
    R = _found(m["region_only"], " | ".join(place + topics + (culture if m["region_in_culture"] else []))) if m["region_only"] else []
    known = m["strong"] + m["place_only"] + m["culture"] + m["soft_place"] + m["region_only"]
    elsewhere_key = f"made_outside_{country}"

    def elsewhere(vals):
        out = []
        for q in parts(vals):
            r = re.sub(r"\d+(?:st|nd|rd|th)?|centur\w*|period|dynasty|era|probably|possibly|perhaps|made in|found in|excavated|"
                       r"attributed to|said to be|reportedly|\bca?\.|\?|[-–]", " ", q, flags=re.I).strip()
            if m["elsewhere_strip"]: r = m["elsewhere_strip"].sub(" ", r).strip()
            if not re.search(r"[^\W\d_]{3}", r): continue
            if _found(known, r) or m["vague"].search(r) or r.lower() in m["exact"] or r in m["exact_cs"]: continue
            out.append(q)
        return out
    out = {"terms": [], "reason": ""}
    if P and m["country_word"] and m["voided_by"] and all(m["country_word"].search(q) for q in P):   # Pakistan: "Afghanistan or Pakistan, Hadda"
        void = _found([m["voided_by"]], " | ".join(place + culture + title))
        if void: return {**out, "keep": False, "tier": None, "terms": P, "reason": f"made-elsewhere: {'; '.join(void)[:120]}"}
    if P: return {**out, "keep": True, "tier": "place", "terms": P}
    away = elsewhere(place)
    if m["foreign_country"]:
        bare = lambda vals: m["foreign_strip"].sub(" ", " | ".join(vals)) if m["foreign_strip"] else " | ".join(vals)
        hits = _found([m["foreign_country"]], bare(place + culture + topics)) + _found([m["foreign_place"]], bare(place + culture + topics + title))
        away += [h for h in hits if not any(h.lower() in a.lower() for a in away)]
        if C and not away and not S and not R and m["ask_text"] and all(m["ask_text"].search(c) for c in C):   # Walters: "Mughal" and no place field
            blob = " | ".join(title + text); near = _found(m["strong"], blob)
            if near: return {**out, "keep": True, "tier": "culture", "terms": C + near, "place_from": "description"}
            far = _found([m["foreign_country"], m["foreign_place"]], bare(title + text))
            if far: return {**out, "keep": False, "tier": None, "terms": C, "reason": f"made-elsewhere (description): {'; '.join(far)[:120]}"}
        T0 = _found(m["strong"], " | ".join(title))
        if away and T0: return {**out, "keep": True, "tier": "depicts", "terms": T0, elsewhere_key: away}   # made elsewhere, but its title names Lahore or Ranjit Singh
    if (S or R) and away and not C:   # Mesopotamia, the Tigris or Kurdistan beside another country (Mari in Syria, Carrhae, Iranian Kurdistan)
        return {**out, "keep": False, "tier": None, "terms": S + R, "reason": f"made-elsewhere: {'; '.join(away)[:120]}"}
    if S and not away: return {**out, "keep": True, "tier": "place", "terms": S}
    if C:
        if away:
            soft = [c for c in C if not m["needs_place"].search(c)]
            if not soft: return {**out, "keep": False, "tier": None, "terms": C + S, "reason": f"made-elsewhere: {'; '.join(away)[:120]}"}
            if all(m["period_only"].search(" ".join(culture + place)) and not m["period_keep"].search(c) for c in soft) \
               and not m["period_firm"].search(" ".join(culture + place)):
                return {**out, "keep": False, "tier": None, "terms": C, "reason": f"{m['period_reason']}: {'; '.join(away)[:120]}"}
            return {**out, "keep": True, "tier": "culture", "terms": C + S, elsewhere_key: away}
        if not S and not R and all(m["needs_own_place"].search(c) for c in C):   # Sasanian or Parthian with no place at all: mostly Iran
            return {**out, "keep": False, "tier": None, "terms": C, "reason": f"culture-without-{country}-place"}
        return {**out, "keep": True, "tier": "culture", "terms": C + S + R}
    if R:   # Kurdistan, the Jazira or the Zagros alone: kept in the region tier (it may be Iraq, Iran, Turkey or Syria)
        return {**out, "keep": True, "tier": "region", "terms": R}
    T = _found(m["strong"], " | ".join(title))
    if T: return {**out, "keep": True, "tier": "depicts", "terms": T, **({elsewhere_key: away} if away else {})}
    TC = _found(m["title_culture"], " | ".join(title))
    if TC:
        other = [c for c in culture + context if c.strip() and not _found(m["culture"] + m["strong"] + m["place_only"], c) and not m["vague"].search(c)]
        if away or other:
            return {**out, "keep": False, "tier": None, "terms": TC, "reason": f"{m['style_reason']}: {'; '.join(away + other)[:120]}"}
        return {**out, "keep": True, "tier": "title-culture", "terms": TC}
    X = _found(m["strong"], " | ".join(text))
    if X:
        if allow_text: return {**out, "keep": True, "tier": "text", "terms": X}
        return {**out, "keep": False, "tier": None, "terms": X, "reason": "text-only"}
    return {**out, "keep": False, "tier": None, "reason": f"no-{country}-tie"}


# --- content screens --------------------------------------------------------------------------------------------
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import screen   # the names are not in this public file
BLOCKED = re.compile(screen("openmuseum:BLOCKED-4"))
NOT_BLOCKED = re.compile(r"Marj Dabiq|Ibn Hamas|Tafsir al-Manar|Islamic State of Afghanistan|Origins of the Islamic State|"
                         # Indonesia (26 Dec 2026): PKK is also the Indonesian family-welfare movement (Pemberdayaan/Pembinaan Kesejahteraan Keluarga)
                         r"(?:Tim Penggerak |TP[- ]|ibu-ibu |kader |gerakan )PKK\b|PKK (?:Kabupaten|Kota|Desa|Kelurahan|Provinsi|Pusat|Kecamatan|RW|RT|Pokja)\b|"
                         r"Pemberdayaan Kesejahteraan Keluarga|Pembinaan Kesejahteraan Keluarga", re.I)
PROPHET = re.compile(r"\b(?:prophet|profeet|profet|propheten|prophète|profeta|mahomet|mahoma|mohammed the prophet)\b", re.I)
FIGURATIVE = re.compile(r"paint|print|drawing|photo|engrav|etching|lithograph|woodcut|miniature|illustrat|portrait|schilder|prent|tekening|maleri|tegning|grafik|kobberstik|gravure|dessin|peinture|estampe", re.I)
REMAINS = re.compile(r"human remains|\bskull\w*|\bskeleton\w*|\bmumm(?:y|ies|ified)\b|\bcrani(?:um|a)\b|\bcorpses?\b|\bcadavers?\b|\bdead bod(?:y|ies)\b|"
                     r"severed heads?|decapitat\w*|\bbeheaded\b|\bheads? (?:on|over) the (?:gate|wall)|\bbones? of\b|\blijk(?:en)?\b|\bschedel\w*|"
                     r"\bkranie\w*|\bskelet\w*|\bcadavre\w*|\bcrâne\w*|\bossements\b|\bmomie\w*", re.I)


# Iraq (26 Dec 2026), Egypt's rule (decisions D72/D74/D142): an object that depicts a prophet or a Companion keeps its
# record and text, and no image is downloaded ("image_withheld": "depicts-prophet-or-companion"). Over-withholding is the
# safe side, so the names are read in the title (and the Commons categories); the description counts only with an
# explicit form ("the Prophet Jonah", "Imam Husayn", "Noah's Ark"). Abu'l-Fadl al-'Abbas and Zaynab of Karbala are
# withheld too in Shi'i devotional art (a conservative screen: they are not Companions in the strict sense).
HOLY_TITLE = re.compile(
    r"\b(?:prophet|prophets|profeet|profeten|profet|propheten|prophète|prophètes|profeta|nabi|nebi|peygamber|pejgamber|payambar)\b|"
    r"\b(?:muhammad|mu[hḥ]ammad|mohammed|mohammad|mahomet|mahoma|mahomed|mohamet|ahmad the prophet)\b(?=.{0,40}\b(?:prophet|ascen|mi['ʿ]?raj|night journey|buraq|birth|enthroned|veiled|preach))|"
    r"\b(?:mi['ʿ]?r[aā]j|buraq|bur[aā]q)\b|"
    r"\b(?:abraham|ibrahim|ibr[aā]h[iī]m|noah|n[uū][hḥ]|noach|jonah|jonas|yunus|y[uū]nus|yona|daniel|danyal|d[aā]niy[aā]l|ezekiel|ezechiel|hezekiel|"
    r"moses|mozes|musa|m[uū]s[aā]|mo[iï]se|jesus|j[eé]sus|christus|christ|ʿ[iī]s[aā]|madonna|virgin and child|nativity|crucifixion|"
    r"joseph|yusuf|y[uū]suf|solomon|salomo|sulayman the prophet|sulaym[aā]n the prophet|david|dawud|d[aā]w[uū]d|adam and eve|idris|enoch|ayyub|"
    r"elijah|elias|ilyas|elisha|khidr|khi[dḍ]r|khezr|isaac|ishaq|jacob|ya['ʿ]?qub|ishmael|isma['ʿ]?il|john the baptist|zechariah|zacharias|"
    r"zakariyya|hud|salih|shu['ʿ]?ayb|aaron|harun the prophet|seth|nahum|jeremiah|ezra|uzayr|nehemiah|nimrod and abraham)\b|"
    r"\b(?:imam|im[aā]m|hazrat|hadrat|sayyid(?:na)?)\s+(?:['ʿ’]?ali|hasan|[hḥ]asan|husayn|husain|hussein|hussain|[hḥ]usayn|abbas|['ʿ]abb[aā]s)\b|"
    r"\b['ʿ’]?ali\s+(?:ibn|b\.|bin)\s+abi\s+[tṭ][aā]lib\b|\bali and (?:his sons|hasan|husayn)\b|\b(?:hasan|[hḥ]asan) (?:and|wa) (?:husayn|husain|hussein|[hḥ]usayn)\b|"
    r"\b(?:husayn|husain|hussein|hussain|[hḥ]usayn)\b(?=.{0,40}\b(?:karbala|kerbela|martyr|battle|ta['ʿ]?ziy|shrine))|\bbattle of (?:karbala|kerbela)\b|"
    r"\bta['ʿ]?ziy[ae]h?\b|\bzu[l']?-?jan[aā]h\b|\bduldul\b|\bdhu ?l-?fiq[aā]r\b|\bfatima\b(?=.{0,30}\b(?:zahra|daughter of the prophet|hand of))|"
    r"\b(?:abu ?bakr|['ʿ]?umar ibn al-kha[tṭ][tṭ][aā]b|['ʿ]?uthm[aā]n ibn ['ʿ]aff[aā]n|companions? of the prophet|sahaba|ahl al-bayt|people of the cloak|ahl-?e ?kisa)\b",
    re.I)
HOLY_TEXT = re.compile(
    r"\b(?:the prophet|prophet (?:muhammad|mohammed|jonah|yunus|daniel|abraham|ibrahim|noah|nuh|moses|musa|ezekiel|jesus|isa|joseph|yusuf|solomon|david|idris|khidr|elijah|job|lot|isaac|jacob|ishmael|john)|"
    r"jonah and the (?:whale|fish)|noah'?s ark|ark of noah|daniel in the lions'? den|abraham'?s sacrifice|sacrifice of (?:isaac|ishmael)|"
    r"(?:imam|hazrat|im[aā]m) (?:['ʿ’]?ali|hasan|husayn|husain|hussein|abbas)|ali ibn abi talib|battle of karbala|martyrdom of (?:husayn|husain|hussein|imam)|"
    r"virgin and child|madonna and child|crucifixion|life of christ|scenes? from the life of (?:christ|the prophet)|depicts? (?:the )?(?:prophet|christ|jesus))\b",
    re.I)
FIG_KIND = re.compile(r"paint|print|drawing|photo|engrav|etching|lithograph|woodcut|miniature|illustrat|portrait|schilder|prent|tekening|"
                      r"maleri|tegning|grafik|kobberstik|gravure|dessin|peinture|estampe|manuscript|folio|leaf|page|album|poster|icon|banner|"
                      r"textile|tile|relief|sculpture|figur|statue|carving|ivory|plaque|seal|card|postcard|stamp|glass|ceramic|bowl|plate|"
                      r"vessel|beaker|ewer|metal|book|codex|scroll|image|picture|fresco|mural|mosaic", re.I)
# Photographs of the dead from the modern period are not downloaded at all (brief, 26 Dec 2026); ancient remains keep
# their record with human_remains: true.
MODERN_DEAD = re.compile(r"\bcorpses?\b|\bdead bod(?:y|ies)\b|\bbodies of\b|\bkilled\b|\bslain\b|\bmassacre\w*|\bmass graves?\b|"
                         r"\bexecutions?\b(?! of (?:the )?(?:design|work|decoration|plan|drawing|painting))|\b(?:were|was|being|been) executed\b(?! (?:in|with|on|at|for|by (?:the )?(?:artist|painter|workshop|potter|calligrapher|engraver)))|\bhanged\b|\bhanging of\b|\bvictims? of (?:the )?(?:attack|bomb\w*|massacre|gas|chemical|war|genocide|anfal|halabja)\b|"
                         r"\bgas(?:sed)? victims?\b|\bchemical attack\b|\bcasualt(?:y|ies)\b|\bwar dead\b|\bfallen soldiers?\b|\bdead soldiers?\b|"
                         r"\bdead (?:men|women|children|people)\b|\bbeheaded\b|\bdecapitat\w*|\btortur\w*|\bprisoner abuse\b|\bdetainee abuse\b|"
                         r"\babu gh?raib (?:torture|prisoner abuse|abuse)\b|\blijken\b|\bcadavres?\b|\bleichen?\b|\bgefallene\b", re.I)
PHOTO = re.compile(r"photo|foto|gelatin silver|albumen|daguerr|negative|film|lantern slide|glass plate|stereograph|snapshot|press print|\.jpe?g\b", re.I)


# Places named after a prophet or an imam (the mound of Nebi Yunus at Nineveh, the town of al-Kifl, the shrines of
# Najaf, Karbala, Kadhimiya and Samarra): a picture of the place, a building or a street is not a depiction of the person.
PLACE_NAMES = re.compile(r"\b(?:tell |tall |tel )?(?:nebi|nabi|neby) y[uū]nus\b|\b(?:al-|el-)?kifl\b|\bmusa al-?k[aā][dzẓ]him\b|\bk[aā][dzẓ]him(?:iy+a|ain|ayn)\b|"
                         r"\bimam (?:musa|ali al-h[aā]di|hasan al-['ʿ]?askari|al-?['ʿ]?askari|mu[hḥ]ammad al-jaw[aā]d|al-?jaw[aā]d)\b", re.I)
ARCH = re.compile(r"\b(?:shrines?|tombs?|mosques?|mausole(?:um|a)|mashhad|maq[aā]m|masjid|jami['ʿ]?|haram|church(?:es)?|chapel|monastery|convent|"
                  r"cathedral|domes?|minarets?|gate|street|road|avenue|bridge|hospital|school|madrasa|college|university|city|town|village|"
                  r"hill|tell|mound|district|quarter|square|airport|station|camp|province|house|courtyard|interior|exterior|fa[cç]ade|"
                  r"view of|pilgrims?|pilgrimage|procession|ceremony|crowd|mourners?|ashura|arba['ʿ]?[iī]n|graveyard|cemetery|wadi al-salam)\b", re.I)
SCENE = re.compile(r"\b(?:portrait|with (?:his|the) (?:sons?|companions?|sword)|enthroned|ascen\w*|martyrdom|battle|preach\w*|praying|in the (?:belly|mouth)|"
                   r"and the (?:whale|fish|lion)|swallowed|sacrific\w*|birth of|life of|story of|scenes? of|miniature|poster|banner|icon|ta['ʿ]?ziy\w*)\b", re.I)


NOT_FIGURE = re.compile(r"\bqur['ʾ’]?[aā]n\b|\bkoran\b|\bcoran\b|\bmus[hḥ]af\b|\bcalligraph\w*|\binscri\w*|\btablet\b|\bcoin\b|\bdinar\b|\bdirham\b|\bletter\b|\bdocument\b", re.I)


def holy_depiction(title, text="", kind=""):
    """True when the object, by its title (or an explicit phrase of its description), depicts a prophet or a Companion.
    Over-withholding is the safe side, but a photograph of a shrine, tomb or street named after one is not a depiction."""
    t, x = PLACE_NAMES.sub(" ", title or ""), PLACE_NAMES.sub(" ", text or "")
    hit_t, hit_x = HOLY_TITLE.search(t), HOLY_TEXT.search(x)
    # A description that names a prophet counts only for a figurative object, never for a Qur'an page or calligraphy
    # ("the word of God, revealed to the Prophet Muhammad" on a Qur'an folio is not a depiction).
    if hit_x and not hit_t and (NOT_FIGURE.search(t) or not FIG_KIND.search(f"{kind} {t}")): hit_x = None
    if not (hit_t or hit_x): return False
    if ARCH.search(t) and not SCENE.search(t) and not (hit_x and SCENE.search(x)): return False
    return True


# Indonesia (26 Dec 2026). The Menak cycle (wayang menak, wayang golek menak, the Serat Menak and Hikayat Amir Hamzah) tells of
# Amir Hamzah (Wong Agung Menak, Amir Ambyah), the Prophet's uncle and Companion: its figures and pictures keep their record
# and no image. So do Javanese and Malay pictures naming the Prophet, Ali or the Buraq in their Indonesian or Malay forms.
INDONESIA_HOLY = re.compile(r"\bmenak\b|\bamir ?hamz(?:a|ah|ah's)\b|\bamir ?(?:ambyah|ambiya|ambya)\b|\bwong agung\b|\bjayengrana\b|\bjayeng ?rana\b|"
                            r"\bumarmaya\b|\bumar maya\b|\bhikayat amir hamzah\b|\bserat menak\b|\bkanjeng nabi\b|\bnabi (?:muhammad|muhamad|mohammad|adam|"
                            r"yusuf|musa|isa|ibrahim|nuh|sulaiman|sulaeman|daud|yunus|ayub|ilyas|idris|khidir|hidir)\b|\brasul ?(?:allah|ullah)\b|\brasulullah\b|"
                            r"\bsay(?:y)?idina\b|\bsaidina\b|\bbaginda (?:ali|rasul|nabi)\b|\bbur[aā]q\b|\bbouraq\b|\bburoq\b|\bburak\b(?=.{0,40}\b(?:lukisan|painting|glass|kaca))", re.I)
# Human remains as the Indonesian records name them (brief, 26 Dec 2026): trophy heads, ancestor skulls, korwar figures, Toraja
# burials and effigies, Indonesian words for skull and corpse. Photographs of such remains from colonial expeditions and of the
# dead of the modern period (1965-66, East Timor, the tsunami) are not downloaded.
INDONESIA_REMAINS = re.compile(r"\btrophy heads?\b|\bhead[- ]?hunt\w*|\bkoppensnell\w*|\bkopsnell\w*|\bancestor skulls?\b|\bover-?modell?ed skulls?\b|"
                               r"\bskull (?:racks?|houses?|shelf|shelves|cult)\b|\bkorwars?\b|\btau[- ]?tau\b|\berong\b|\btoraja (?:graves?|burials?|tombs?|cliff|coffins?)\b|"
                               r"\btengkorak\b|\bmayat\b|\bjenazah\b|\bkerangka manusia\b|\btulang (?:manusia|belulang)\b|\bschedels?\b|\bsnelhoofd\w*", re.I)
INDONESIA_DEAD = re.compile(r"\b(?:tsunami|earthquake|gempa|banjir|flood) (?:victims?|dead|bodies|korban)\b|\bvictims? of the (?:tsunami|earthquake|flood|bombing)\b|"
                            r"\bkorban (?:tsunami|gempa|bom|pembantaian|g30s|1965)\b|\bpembantaian\b|\bsanta cruz massacre\b|\bdili massacre\b|\bbiak massacre\b|"
                            r"\b1965[-–]66 killings\b|\b(?:1965|1966) (?:killings|massacres?|purge)\b|\bmass killings?\b|\bbodies (?:of|in|on|lying)\b|\bremains of the dead\b|"
                            r"\bcorpses?\b|\bdead bod(?:y|ies)\b|\blijken\b|\bgesneuvelde\w*", re.I)


# Pakistan (26 Dec 2026), the words of commons.py's Pakistan branch for museum records: a photograph of the victims, wounded,
# refugees, displaced people, detainees or dead of 1947, 1971, Kashmir, Balochistan, the attacks, the 2005 earthquake or the floods
# keeps its record and no picture; so does a photograph of human remains (Mehrgarh, Harappa and Gandhara graves); fossils are fine.
PAKISTAN_WAR = re.compile(r"\bwounded\b|\binjured\b|\bcasualt(?:y|ies)\b|\bvictims?\b|\bsurvivors?\b|\brefugees?\b|\bdisplaced (?:persons?|people|families|children)\b|"
                          r"\binternally displaced\b|\bidps?\b|\bmassacres?\b(?! memorial)|\b(?:bomb|bombing|blast|drone|suicide|terror(?:ist)?) attacks?\b|\bsuicide bomb\w*|\bbomb blasts?\b|"
                          r"\bdrone strikes?\b|\bairstrikes?\b|\bcorpses?\b|\bdead bod(?:y|ies)\b|\bfunerals? (?:of|for)\b|\bmissing persons?\b|\benforced disappear\w*|\bpellet (?:gun )?(?:victims?|injur\w*)\b|"
                          r"\bdetainees?\b|\bprisoners?\b|\bpows?\b|\binternees?\b|\bexecution\b(?! of (?:the )?(?:design|work|decoration))|\bcivilian dead\b", re.I)
PAKISTAN_PERSONS = re.compile(r"\b(?:sultan )?ibrahim (?:lodh?i|adil ?shah|qutb ?shah|khan|mirza|sharqi)\b|\b(?:daud|dawud|musa|yusuf|isa|ismail|idris|ilyas|salih|adam|ayyub|ayub|yaqub) (?:khan|adil ?shah|shah|beg|mirza)\b", re.I)   # rulers and nobles, not prophets
# Yemen (27 Dec 2026): sultans and imams of Yemen bear prophets' names; an object with a sultan's name on it depicts no prophet.
YEMEN_PERSONS = re.compile(r"\bal-[mM][a-zāīū'ʾ]+ (?:\w+ al-(?:Din|din|Dīn) )?(?:Yusuf|Yūsuf|Da['ʾ]?ud|Dāwūd|Dawud|Isma['ʿ]?il|Ismāʿīl|Yahya|Yaḥyā|Ibrahim)\b|\b(?:Da['ʾ]?ud|Dawud|Dāwūd|Yusuf|Yūsuf|Isma['ʿ]?il|Yahya) (?:ibn|b\.|bin) \w+|\b(?:ibn|b\.|bin) (?:Yusuf|Yūsuf|Da['ʾ]?ud|Dawud|Isma['ʿ]?il|Yahya|Ibrahim)\b|\bimam (?:Yahya|Isma['ʿ]?il|Yusuf|Ibrahim|Ahmad)\b", re.I)
PAKISTAN_VIOLENCE = re.compile(r"\bblown from (?:the )?(?:guns?|cannons?)\b|\bexecution of\b(?! (?:the |this )?(?:design|work|decoration|plan|drawing|painting))|\b(?:being|were|was) hanged\b|\bhanging of\b|"
                               r"\bmassacres?\b(?! memorial)|\brefugees?\b|\bmutilated\b", re.I)   # prints and drawings too (Peshawar, 1857)
PAKISTAN_REMAINS = re.compile(r"\bburials?\b|\binhumations?\b|\bskeletal\b|\bcremated (?:bones?|remains)\b|\bhuman (?:bones?|teeth|tooth|hair)\b|\bgraves? (?:with|showing|containing)\b", re.I)
PAKISTAN_FOSSIL = re.compile(r"\bfossils?\b|\bhominins?\b|\bhominids?\b|\bpleistocene\b|\bmiocene\b|\bpliocene\b|\bsiwaliks?\b|\bsivapithecus\b|\bramapithecus\b|\bpalaeo\w*|\bpaleo\w*", re.I)
# Depictions of the Prophet, the prophets and the Companions as Pakistani, Mughal and devotional records name them: the Buraq of the
# painted trucks and posters, Zuljanah, the panjtan, the Hamzanama (Amir Hamza, the Prophet's uncle).
PAKISTAN_HOLY = re.compile(r"\bbur+[aā]+[qk]\b|\bzul-?jan[an]+a?h?\b|\bpan[jč]e?[- ]?t[ae]n\b|\bhamza[- ]?n[aā]m[ae]h?\b|\b(?:amir|am[iī]r|ameer|hazrat) hamz[ae]h?\b|\b(?:dastan|d[aā]st[aā]n|qissa|romance|story|adventures) (?:of |-i |-e )?(?:amir |am[iī]r )?hamz[ae]h?\b|"
                           r"\b(?:hazrat|hadrat|ḥa[zẓ]rat) (?:muhammad|mohammad|['ʿ’]?ali|['ʿ’]?umar|omar|usman|['ʿ’]?uthman|abu ?bakr|bilal|fatima|khadija|a['ʿ’]?[iy]e?sha|hasan|hussain|husain|imam|isa|musa|yusuf|ibrahim|sulaiman|sulayman|khizr|khizar|nuh|adam|ismail|ishaq|yaqub|dawud|ayub|yunus)\b|"
                           r"\b(?:nabi|rasool|rasul) ?(?:allah|ullah|pak|karim)\b|\bmaula ali\b|\bmushkil ?kusha\b|\bkhw[aā]ja (?:khizr|khizar|khi[dḍ]r)\b|\bqisas[- ]?(?:al|ul)[- ]?anbiya\b|\bya'?qub\b|\byusuf (?:and|va|o|wa|u) zula[iy]kha\b", re.I)


def withhold_extra(country, title, text="", kind="", photo_hint=""):
    """The Iraq depiction and remains flags for one record ({} for countries that do not use them)."""
    if country == "morocco": return {}
    try:
        if not _load_match(country).get("withhold_depictions"): return {}
    except (FileNotFoundError, KeyError):
        return {}
    out = {}
    if country == "pakistan": title = PAKISTAN_PERSONS.sub(" ", title or "")
    if country == "yemen": title = YEMEN_PERSONS.sub(" ", title or "")
    blob = f"{title} {text}"
    if REMAINS.search(blob) or MODERN_DEAD.search(blob): out["human_remains"] = True
    if country == "indonesia" and (INDONESIA_REMAINS.search(blob) or INDONESIA_DEAD.search(blob)): out["human_remains"] = True
    if holy_depiction(title, text, kind): out["image_withheld"] = "depicts-prophet-or-companion"
    elif country == "indonesia" and INDONESIA_HOLY.search(f"{PLACE_NAMES.sub(' ', title or '')} {kind}"): out["image_withheld"] = "depicts-prophet-or-companion"
    elif MODERN_DEAD.search(blob) and PHOTO.search(f"{kind} {photo_hint} {text}"): out["image_withheld"] = "photograph-of-the-dead"
    elif country == "indonesia" and out.get("human_remains") and PHOTO.search(f"{kind} {photo_hint} {title}"):
        out["image_withheld"] = "photograph-of-human-remains"   # colonial expedition photographs of remains and photographs of the modern dead
    if country in ("pakistan", "yemen"):   # the same screens: victims, refugees, detainees, remains, scenes of violence
        photo = PHOTO.search(f"{kind} {photo_hint} {title}")
        if PAKISTAN_REMAINS.search(blob): out["human_remains"] = True
        if out.get("human_remains") and PAKISTAN_FOSSIL.search(blob) and not MODERN_DEAD.search(blob): out.pop("human_remains")
        t = PLACE_NAMES.sub(" ", title or "")
        if PAKISTAN_HOLY.search(f"{t} {kind}") and not (ARCH.search(t) and not SCENE.search(t)): out["image_withheld"] = "depicts-prophet-or-companion"
        if not out.get("image_withheld"):
            if PAKISTAN_WAR.search(blob) and photo: out["image_withheld"] = "photograph-of-victims-refugees-or-detainees"
            elif PAKISTAN_VIOLENCE.search(blob) and FIG_KIND.search(f"{kind} {title}"): out["image_withheld"] = "picture-of-violence-or-refugees"
            elif out.get("human_remains") and photo: out["image_withheld"] = "photograph-of-human-remains"
    return out


def screen(title, text, kind="", country=None):
    """(keep, reason, extra): keep=False for blocked organisations and figurative pictures titled as the Prophet.
    A country whose <country>-match.json sets withhold_depictions (Iraq) keeps such records instead, with
    extra["image_withheld"]; the caller then saves no image."""
    if BLOCKED.search(NOT_BLOCKED.sub(" ", f"{title} {text}")): return False, "blocked-organisation", {}
    wx = withhold_extra(country, title, text, kind) if country else {}
    if PROPHET.search(title or "") and FIGURATIVE.search(f"{kind} {text}") and not wx: return False, "prophet-depiction", {}
    extra = {"sensitive": "human-remains"} if REMAINS.search(f"{title} {text}") else {}
    return True, "", {**extra, **wx}


def blocked(*texts):
    return bool(BLOCKED.search(NOT_BLOCKED.sub(" ", " ".join(t for t in texts if t))))


# --- saving -----------------------------------------------------------------------------------------------------
def safe_id(x):
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", str(x)).strip("-.")
    return s[:120] or "x"


def year_of(text):
    """Earliest plausible year in a date string, for ordering (oldest first); 9999 when none."""
    ys = [int(y) for y in re.findall(r"(?<!\d)(\d{3,4})(?!\d)", str(text or "")) if 300 <= int(y) <= 2030]
    return min(ys) if ys else 9999


class Saver:
    def __init__(self, source, license_):
        self.source, self.license = source, license_
        self.done = load_manifest()
        self.counts = {"records_kept": 0, "metadata_saved": 0, "images_saved": 0, "images_already": 0,
                       "not_image": 0, "image_errors": 0, "sensitive": 0}
        self.errors = []
        self.kept = set()

    def meta(self, rid, raw, harvest, source_url):
        rid = safe_id(rid)
        self.kept.add(rid)
        rel = f"museums/{self.source}/metadata/{rid}.json"
        self.counts["records_kept"] += 1
        if harvest.get("sensitive"): self.counts["sensitive"] += 1
        if already_have(self.done, rel): return rel
        body = {"_harvest": {"source": self.source, "id": rid, "license": self.license, **harvest}, "record": raw}
        write_file(rel, json.dumps(body, ensure_ascii=False, indent=1).encode())
        record(self.source, rid, rel, source_url, harvest.get("license") or self.license,
               {"kind": "metadata", "title": (harvest.get("title") or "")[:300], **({"sensitive": harvest["sensitive"]} if harvest.get("sensitive") else {})})
        self.counts["metadata_saved"] += 1
        return rel

    def image(self, rid, url, license_=None, ext=None, extra=None, timeout=180, tries=6):
        rid = safe_id(rid)
        ext = ext or (os.path.splitext(urllib.parse.urlsplit(url).path)[1].lower() or ".jpg")
        if ext not in (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".gif", ".jp2", ".webp"): ext = ".jpg"
        rel = f"museums/{self.source}/images/{rid}{ext}"
        if already_have(self.done, rel):
            self.counts["images_already"] += 1; return rel
        try:
            data, final, _ = polite(url, timeout=timeout, tries=tries)
            write_file(rel, data)
        except NotAnImage as e:
            self.counts["not_image"] += 1; self.errors.append(f"{rid}: {str(e)[:150]}"); return None
        except Exception as e:
            self.counts["image_errors"] += 1; self.errors.append(f"{rid}: {str(e)[:150]}"); return None
        record(self.source, rid, rel, url, license_ or self.license, {"kind": "image", **(extra or {})})
        self.counts["images_saved"] += 1
        return rel

    def prune(self):
        """After a complete run: withdraw files of records saved by an earlier run that no longer pass the screens."""
        from datetime import datetime, timezone
        from common import MANIFEST, _lock
        n = 0
        for sub in ("metadata", "images"):
            d = os.path.join(ROOT, "museums", self.source, sub)
            if not os.path.isdir(d): continue
            for name in os.listdir(d):
                if name.startswith("._") or name.endswith(".part"): continue
                rid = name[:-5] if sub == "metadata" else os.path.splitext(name)[0]
                base = rid.rsplit(".", 1)[0] if sub == "images" and (rid.endswith(".obv") or rid.endswith(".rev")) else rid
                if base in self.kept: continue
                rel = f"museums/{self.source}/{sub}/{name}"
                os.remove(os.path.join(d, name)); n += 1
                with _lock, open(MANIFEST, "a", encoding="utf8") as f:
                    f.write(json.dumps({"source": self.source, "source_id": base, "local_path": rel, "source_url": "", "license": "",
                                        "license_class": "withdrawn", "sha256": None, "file_size_bytes": 0, "withdrawn": True,
                                        "reason": "failed the Morocco or content screen on re-check; file deleted",
                                        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}) + "\n")
        self.counts["withdrawn_files"] = n

    def report(self, **more):
        out = {**self.counts, **more}
        p = os.path.join(ROOT, "museums", self.source, "harvest-summary.json")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f: json.dump({**out, "errors": self.errors[:50], "license": self.license}, f, indent=1, ensure_ascii=False)
        print(json.dumps(out, indent=1, ensure_ascii=False))
        for e in self.errors[:15]: print("ERROR", e)
