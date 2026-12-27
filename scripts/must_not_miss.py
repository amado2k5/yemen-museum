#!/usr/bin/env python3
"""Lists the build must not miss, from index/wikidata/compact.jsonl.gz:
states and dynasties tied to Morocco, their rulers (in order where Wikidata has it), and
the most-linked people, places, events, buildings and works. Writes index/must-not-miss/*.json and a README.
"""
import gzip, json, os, re, sys
from collections import defaultdict

ROOT = os.environ.get("MUSEUM_RAW") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "index", "must-not-miss")
# A country position held without a jurisdiction in Wikidata, mapped to the state it belongs to (scripts/countries/<c>.json
# "position_states"). Usage: python3 scripts/must_not_miss.py <country>; Morocco's mapping is the default.
COUNTRY = sys.argv[1] if len(sys.argv) > 1 else "morocco"
_cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "countries", f"{COUNTRY}.json")))
POSITION_STATES = _cfg.get("position_states") or {"Q14566719": "Q1028", "Q14566713": "sultan-of-morocco"}
POSITION_LABELS = _cfg.get("position_labels") or {"sultan-of-morocco": "Sultan of Morocco (position)"}
STATE_CLASSES = {"Q3024240", "Q417175", "Q1250464", "Q28171280", "Q164950", "Q48349", "Q7275", "Q6256",
                 "Q1307214", "Q133311", "Q3624078", "Q12759805", "Q20181813", "Q107390", "Q1763527",
                 "Q50068795", "Q2577883", "Q7270", "Q11514315", "Q112099", "Q2101636"}
DYNASTY = {"Q164950", "Q171541", "Q13417114", "Q8436"}
HUMAN = "Q5"
PLACE = {"Q515", "Q486972", "Q532", "Q1549591", "Q3957", "Q15284", "Q839954", "Q123705", "Q174782", "Q5084",
         "Q2154459", "Q1637706", "Q15640612", "Q20202352", "Q17305746", "Q8502", "Q4022", "Q23397", "Q34763"}
BUILDING = {"Q32815", "Q44613", "Q1081138", "Q16970", "Q23413", "Q57821", "Q33506", "Q41176", "Q13226383",
            "Q1497364", "Q160742", "Q12518", "Q839954", "Q1195942", "Q2087181", "Q11303"}
EVENT = {"Q178561", "Q188055", "Q645883", "Q124734", "Q180684", "Q1190554", "Q8465", "Q198", "Q467011",
         "Q350604", "Q3024240", "Q175331", "Q2223653", "Q13418847", "Q831663", "Q1656682", "Q131569"}
# Found missing on 27 December 2026 (scripts/event_gaps.py): wars of independence and liberation, conquest, expedition, crusade,
# naval battle, bombardment, blockade, massacre, protest, riot, coup, referendum, peace treaty, congress, expulsion, earthquake.
# Sport, conferences, clinical trials and single years stay out.
EVENT |= {"Q21994376", "Q1006311", "Q1361229", "Q1384277", "Q1827102", "Q1261499", "Q27653727", "Q1959141", "Q3199915", "Q273120",
          "Q124757", "Q45382", "Q43109", "Q2515494", "Q625298", "Q2495862", "Q837556", "Q7944", "Q98607365"}
WORK = {"Q7725634", "Q571", "Q47461344", "Q87167", "Q1371849", "Q5185279", "Q3331189", "Q838948"}


# The hard block (islam.museum AGENTS.md): a row whose label or description names a blocked organisation or its media is
# left out of every list, word-bounded so that "Parthamaspates" or "Marj Dabiq" stay. Only the count is kept.
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import by_office_only, screen, tied_ids   # the names are not in this public file
BLOCKED = re.compile(screen("must_not_miss:BLOCKED-2"))
NOT_BLOCKED = re.compile(r"Marj Dabiq|Ibn Hamas|Tafsir al-Manar|Islamic State of Afghanistan", re.I)


ABBR = re.compile(screen("must_not_miss:ABBR"))
TIED = tied_ids()   # members of a listed organisation and pages about them: their own label does not name it


def blocked(r):
    if r.get("id") in TIED: return True
    t = " ".join(str(r.get(k) or "") for k in ("en", "desc", "fr", "position"))
    return bool(BLOCKED.search(NOT_BLOCKED.sub(" ", t)))


def year(t):
    try:
        s = t[0]["time"]
        return int(s[:5].replace("+", "")) if s[0] == "+" else -int(s[1:5])
    except Exception:
        return None


def main():
    items = {}
    for line in gzip.open(os.path.join(ROOT, "index", "wikidata", "compact.jsonl.gz"), "rt", encoding="utf-8"):
        e = json.loads(line)
        items[e["id"]] = e
    def ids(e, k):
        return [v["id"] if isinstance(v, dict) else v for v in e.get(k, [])]
    def label(q):
        e = items.get(q)
        return (e or {}).get("label", {}).get("en") or (e or {}).get("label", {}).get("ar") or (e or {}).get("label", {}).get("fr") or q
    def row(e, extra=None):
        r = {"id": e["id"], "en": e["label"].get("en"), "ar": e["label"].get("ar"), "fr": e["label"].get("fr"),
             "zgh": e["label"].get("zgh"), "desc": e.get("description", {}).get("en"), "sitelinks": e.get("sitelinks", 0),
             "wiki_en": e.get("wiki", {}).get("en")}
        if extra:
            r.update(extra)
        return {k: v for k, v in r.items() if v not in (None, "", [])}

    # The land filter (scripts/countries/<c>.json "land"; Turkey's lesson): the backbone holds every item with any tie to
    # the country (a concert, an ambassador, an empire's far provinces), so the lists keep only what lies in, comes from
    # or ruled the land. Off when the config has no "land" block, so Morocco's lists are as they were.
    LAND = _cfg.get("land")
    core = set((LAND or {}).get("states", []))
    near = set((LAND or {}).get("not_land_countries", []))
    modern = _cfg.get("wikidata", {}).get("country")
    bbox = (LAND or {}).get("bbox")
    def in_bbox(e):
        c = e.get("coord")
        if not (bbox and c): return False
        lat, lon = (c[0], c[1]) if isinstance(c, list) else (c.get("lat"), c.get("lon"))
        return lat is not None and bbox[1] <= lat <= bbox[3] and bbox[0] <= lon <= bbox[2]
    land_memo = {}
    def in_land(q, depth=0):
        if q in land_memo: return land_memo[q]
        e = items.get(q)
        if not e or depth > 2: return False
        land_memo[q] = False
        cs = set(ids(e, "country"))
        # a place belongs to the land by today's country or by its point, never by a past empire (Rome, Mecca and Cairo
        # all list the Byzantine or Ottoman Empire as a country)
        ok = (modern in cs and not (cs & near and e.get("coord") and not in_bbox(e))) or (in_bbox(e) and not (cs & near)) or \
            any(in_land(x, depth + 1) for x in ids(e, "located_in") + ids(e, "location")
                if not (set(ids(items.get(x, {}), "instance_of")) & STATE_CLASSES))   # never walk through an empire
        if e.get("coord") and (cs & near) and not in_bbox(e): ok = False   # Pakistan: Chittagong and Dhaka were in Pakistan until 1971
        land_memo[q] = ok
        return ok
    EVENT.update((LAND or {}).get("event_types", []))   # kinds of event this land needs besides the common ones (scripts/event_gaps.py)
    ALSO = set((LAND or {}).get("also_items", []))   # looked at by hand: of this land, though Wikidata names no place
    def person_in_land(e):
        return e["id"] in ALSO or bool(set(ids(e, "citizenship")) & core) or any(in_land(x) for x in ids(e, "birth_place") + ids(e, "death_place"))
    def event_in_land(e):
        return e["id"] in set((LAND or {}).get("also_events", [])) or in_land(e["id"]) or bool(set(ids(e, "participant")) & core)
    def work_in_land(e):
        return e["id"] in ALSO or bool(set(ids(e, "origin")) & core) or in_land(e["id"]) or \
            any(person_in_land(items[a]) for a in ids(e, "author") + ids(e, "creator") + ids(e, "architect") if a in items)
    # Wars and periods carry state-like types on Wikidata (World War I as a "historical period"); the wider pass already
    # leaves them out (wikidata_extra.NOT_STATES), so the state list does too (Iraq's lesson).
    NOT_STATES = {"Q198", "Q103495", "Q350604", "Q178561", "Q11514315", "Q6428674", "Q1190554", "Q13418847", "Q124734", "Q180684", "Q645883", "Q8465"}
    states = [e for e in items.values() if set(ids(e, "instance_of")) & STATE_CLASSES and not (set(ids(e, "instance_of")) & ({HUMAN} | NOT_STATES))]
    if LAND:
        also = set(LAND.get("also_states", []))
        states = [e for e in states if e["id"] in core | also or in_land(e["id"]) or
                  any(in_land(x) for x in ids(e, "capital"))]
    dynasties = [e for e in items.values() if set(ids(e, "instance_of")) & DYNASTY]
    if LAND:
        dynasties = [e for e in dynasties if e["id"] in core or in_land(e["id"]) or
                     bool(set(ids(e, "country") + ids(e, "origin")) & core)]
    drop = set((LAND or {}).get("drop", []))   # looked at by hand: not of this land
    states, dynasties = [e for e in states if e["id"] not in drop], [e for e in dynasties if e["id"] not in drop]
    state_ids = {e["id"] for e in states} | {e["id"] for e in dynasties}
    # Rulers: anyone whose position has a jurisdiction in the state set, whose family is a dynasty in the set,
    # or who holds a position whose own jurisdiction or 'part of' is in the set.
    pos_of_state = defaultdict(set)
    for e in items.values():
        for j in ids(e, "jurisdiction") + ids(e, "country"):
            if j in state_ids and set(ids(e, "instance_of")) & {"Q4164871", "Q294414", "Q48352", "Q2285706", "Q83493", "Q12097", "Q116"}:
                pos_of_state[e["id"]].add(j)
    rulers = defaultdict(list)
    for e in items.values():
        if HUMAN not in ids(e, "instance_of"):
            continue
        for p in e.get("position", []):
            pid = p["id"] if isinstance(p, dict) else p
            juris = (p.get("jurisdiction") if isinstance(p, dict) else None)
            targets = set(pos_of_state.get(pid, set()))
            if juris in state_ids:
                targets.add(juris)
            if pid in POSITION_STATES:
                targets.add(POSITION_STATES[pid])
            for t in targets:
                rulers[t].append(row(e, {"position": label(pid), "position_id": pid,
                                         "start": (p.get("start") or {}).get("time") if isinstance(p, dict) else None,
                                         "end": (p.get("end") or {}).get("time") if isinstance(p, dict) else None,
                                         "born": year(e.get("born", [])), "died": year(e.get("died", []))}))
        for f in ids(e, "family"):
            if f in state_ids:
                rulers["family:" + f].append(row(e, {"born": year(e.get("born", [])), "died": year(e.get("died", []))}))
    # Many rulers carry no formal link to their state: Wikidata says it only in words ("third Rasulid sultan") or through
    # a crowned father or son. Such rows are added with `linked_by`, so that a reader can tell them apart (Yemen's lesson).
    RULER_IDS = {"Q12097", "Q116", "Q1097498", "Q43292", "Q39018", "Q166382"}   # king, monarch, ruler, sultan, emperor, emir
    RULER_WORDS = re.compile(r"^(?:(?!(?:of|to|for|in|under|by|with|from|at)\b)[\w'’.-]+\s+){0,5}(?:sultan|king|queen(?! consort)|ruler|emir|amir|imam|monarch|emperor|founder|(?:shah|khan)(?= of\b))\b(?!\s+[\w-]+['’]s)|"
                             r"^(?:(?:أول|ثاني|ثالث|رابع|خامس|سادس|سابع|ثامن|تاسع|عاشر|آخر|أحد|من)\s+)?(?:ملوك|ملك|ملكة|سلاطين|سلطان|حاكم|حكام|أمراء|أئمة|مؤسس)\s", re.I)
    NOT_RULER = re.compile(r"\b(?:wife|mother|daughter|consort|son|brother|vizier|general|poet of|physician|nurse|prince|princess|consort|padshah begum|president|minister)\b|زوجة|والدة|ابنة|وزير|شاعر البلاط|قائد|أمير في الدولة", re.I)
    NEVER_RULER = re.compile(r"\b(?:valide|haseki|client (?:king|queen|ruler)|spiritual founder|vassal|eunuch|consort|provincial governor)\b", re.I)
    def core_names(e):
        out = set()
        for lang in ("en", "ar"):
            for n in [(e.get("label") or {}).get(lang)] + list((e.get("aliases") or {}).get(lang) or []):
                if not n: continue
                if lang == "en":
                    m = re.fullmatch(r"(?:The )?([A-Z][\w'’ʽ-]{4,}?)s?(?: (?:dynasty|sultanate|emirate|kingdom|state|imamate|caliphate|empire))?", n, re.I)
                    if m: out.add(m.group(1)); out.add(n)
                elif len(n.split()) >= 2:
                    out.add(n); out.add(n.replace("بنو ", "بني "))
        return out
    broad = core_names(items.get(modern, {})) if modern else set()
    DEMONYMS = {"Indian", "British", "Persian", "Arabian", "Yemeni", "Pakistani", "Ottoman Turkish", "Turkish", "Iranian"}
    # a state that shares its name with a region ("Sindh"): the words may mean any age of the region, so the row goes to the region
    region = {}
    for x in items.values():
        n = (x.get("label") or {}).get("en")
        if n and (x.get("coord") or x.get("located_in")) and x.get("sitelinks", 0) >= 40 and not (set(ids(x, "instance_of")) & (DYNASTY | {HUMAN})) and x["id"] not in state_ids:
            if x.get("sitelinks", 0) > region.get(n, ("", -1))[1]: region[n] = (x["id"], x.get("sitelinks", 0))
    name_rx = {}
    for e in states + dynasties:
        if e["id"] == modern: continue
        ns = {n for n in core_names(e) if n not in broad and n not in DEMONYMS}
        if ns: name_rx[e["id"]] = re.compile("(?<!\\w)(?:" + "|".join(sorted(map(re.escape, ns), key=len, reverse=True)) + ")(?!\\w)")
    have = {(k.split(":")[-1], r["id"]) for k, v in rulers.items() for r in v}
    span = {e["id"]: (year(e.get("inception", [])) or year(e.get("start", [])), year(e.get("dissolved", [])) or year(e.get("end", []))) for e in states + dynasties}
    def fits(sid, e):
        a, b = span.get(sid, (None, None)); d = year(e.get("died", []))
        return d is None or ((a is None or d >= a - 5) and (b is None or d <= b + 60))
    def crowned(e): return bool(RULER_IDS & set(ids(e, "occupation") + ids(e, "position") + ids(e, "noble_title")))
    def add(sid, e, how):
        have.add((sid, e["id"]))
        rulers[sid].append(row(e, {"born": year(e.get("born", [])), "died": year(e.get("died", [])), "linked_by": how}))
    humans = [e for e in items.values() if HUMAN in ids(e, "instance_of")]
    for e in humans:
        ds = [x for k, x in (e.get("description") or {}).items() if k in ("en", "ar")]
        if any(NEVER_RULER.search(x) for x in ds): continue
        if any(NOT_RULER.search(x) and not RULER_WORDS.search(x) for x in ds): continue
        if any(re.match(r"أمير(?: و\S+(?: \S+)?)? في الدولة", x) for x in ds): continue   # an officer of the state, not its ruler
        for sid, rx in name_rx.items():
            if (sid, e["id"]) in have or not fits(sid, e): continue
            hit = next((rx.search(x) for x in ds if rx.search(x) and RULER_WORDS.search(x)), None)
            if not hit: continue
            if hit.group(0) in region:
                key = "region:" + region[hit.group(0)][0]
                if (key, e["id"]) not in have: add(key, e, "description")
            else: add(sid, e, "description")
    for _ in range(6):   # crowned fathers and sons of a ruler found by words, as far as the line goes
        found = False
        for sid in name_rx:
            line = {r["id"] for r in rulers.get(sid, []) if r.get("linked_by")}
            if not line: continue
            for e in humans:
                if (sid, e["id"]) in have or not crowned(e) or not fits(sid, e) or year(e.get("died", [])) is None: continue
                ds = [x for k, x in (e.get("description") or {}).items() if k in ("en", "ar")]
                if ds and not any(RULER_WORDS.search(x) for x in ds): continue
                if line & set(ids(e, "father") + ids(e, "child")): add(sid, e, "father or son of a listed ruler"); found = True
        if not found: break
    def sort_key(r):
        s = r.get("start") or ""
        return (s[0:1] != "+", s.replace("+", "").replace("-", "") if s else str(r.get("born") or 9999))
    out_states = []
    seen_ids = set()  # a dynasty can also be a state: list it once (Morocco's and Turkey's lesson)
    for e in sorted([x for x in states + dynasties if not (x["id"] in seen_ids or seen_ids.add(x["id"]))], key=lambda e: (year(e.get("inception", [])) or year(e.get("start", [])) or 9999)):
        out_states.append(row(e, {"kind": [label(c) for c in ids(e, "instance_of")][:4],
                                  "from": year(e.get("inception", [])) or year(e.get("start", [])),
                                  "to": year(e.get("dissolved", [])) or year(e.get("end", [])),
                                  "capital": [label(c) for c in ids(e, "capital")][:4],
                                  "rulers_found": len(rulers.get(e["id"], [])) + len(rulers.get("family:" + e["id"], []))}))
    os.makedirs(OUT, exist_ok=True)
    out_states = [r for r in out_states if not blocked(r)]
    json.dump(out_states, open(os.path.join(OUT, "states-and-dynasties.json"), "w"), ensure_ascii=False, indent=1)
    life = {e["id"]: (year(e.get("inception", [])) or year(e.get("start", [])),
                      year(e.get("dissolved", [])) or year(e.get("end", []))) for e in states + dynasties}
    def in_life(k, r):
        a, b = life.get(k.split(":")[-1], (None, None)); y = r.get("start")
        try: y = int(y[:5].replace("+", "")) if y and y[0] == "+" else (-int(y[1:5]) if y else None)
        except Exception: y = None
        return y is None or ((a is None or y >= a - 25) and (b is None or y <= b + 25))
    rul = {}
    for k, v in rulers.items():
        v = [r for r in v if in_life(k, r)]
        seen = {}
        for r in v:
            seen.setdefault((r["id"], r.get("position_id")), r)
        name = k if k.startswith(("family:", "sultan")) else k
        rul[name] = {"state": POSITION_LABELS.get(k) or label(k.split(":")[-1]),
                     "rulers": sorted(seen.values(), key=sort_key)}
    json.dump(rul, open(os.path.join(OUT, "rulers-by-state.json"), "w"), ensure_ascii=False, indent=1)

    def top(classes, n, extra_filter=None):
        sel = [e for e in items.values() if e["id"] not in drop and set(ids(e, "instance_of")) & classes and (not extra_filter or extra_filter(e))
               and (not LAND or (classes is EVENT and event_in_land(e)) or (classes is WORK and work_in_land(e))
                    or (classes not in (EVENT, WORK) and in_land(e["id"])))]
        sel.sort(key=lambda e: -e.get("sitelinks", 0))
        sel = sel[:n]
        if classes is WORK: sel += [items[q] for q in sorted(ALSO) if q in items and HUMAN not in ids(items[q], "instance_of") and items[q] not in sel]
        return [row(e, {"kind": [label(c) for c in ids(e, "instance_of")][:3], "coord": e.get("coord")}) for e in sel]
    people = [e for e in items.values() if e["id"] not in drop and HUMAN in ids(e, "instance_of") and (not LAND or person_in_land(e))]
    people.sort(key=lambda e: -e.get("sitelinks", 0))
    listed_states = {r["id"] for r in json.load(open(os.path.join(OUT, "states-and-dynasties.json")))}
    lists = {
        "people-top-1500.json": [row(e, {"born": year(e.get("born", [])), "died": year(e.get("died", [])),
                                         "occupation": [label(c) for c in ids(e, "occupation")][:4]}) for e in people[:1500] + [x for x in people[1500:] if x["id"] in ALSO]],
        "places-top-1000.json": top(PLACE, 1000),
        "buildings-and-sites-top-800.json": top(BUILDING, 800),
        "events-top-800.json": top(EVENT, 800, lambda e: e["id"] not in listed_states),   # a former state is not an event
        "works-top-500.json": top(WORK, 500),
    }
    screened = 0
    for f in list(lists):
        keep = [r for r in lists[f] if not blocked(r)]; screened += len(lists[f]) - len(keep); lists[f] = keep
    for k in list(rul):
        keep = [r for r in rul[k]["rulers"] if not blocked(r)]; screened += len(rul[k]["rulers"]) - len(keep); rul[k]["rulers"] = by_office_only(keep)
    json.dump(rul, open(os.path.join(OUT, "rulers-by-state.json"), "w"), ensure_ascii=False, indent=1)
    lists = {f: by_office_only(v) for f, v in lists.items()}
    for v in [*lists.values(), *[x["rulers"] for x in rul.values()], out_states]:   # innocent rows whose description names an organisation by its initials
        for r in v:
            if ABBR.search(r.get("desc") or ""): r["desc"] = None
    json.dump(rul, open(os.path.join(OUT, "rulers-by-state.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(out_states, open(os.path.join(OUT, "states-and-dynasties.json"), "w"), ensure_ascii=False, indent=1)
    for f, v in lists.items():
        json.dump(v, open(os.path.join(OUT, f), "w"), ensure_ascii=False, indent=1)
    summ = {"states_and_dynasties": len(out_states), "state_keys_with_rulers": len(rul),
            "ruler_rows": sum(len(v["rulers"]) for v in rul.values()), **{f: len(v) for f, v in lists.items()},
            "rows_left_out_by_the_hard_block": screened}
    json.dump(summ, open(os.path.join(OUT, "summary.json"), "w"), indent=1)
    print(summ)


if __name__ == "__main__":
    main()
