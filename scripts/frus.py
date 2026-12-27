"""FRUS (Foreign Relations of the United States, HistoryAtState/frus on GitHub): pick the volumes with chapters on
one country, from the tables of contents, and add them to the country's file list for files.py.

  python3 scripts/frus.py turkey        # 1. every frus-toc/*.xml at the pinned commit -> modern/frus/toc/
                                        # 2. volumes whose TOC heads match the country's pattern -> modern/frus/_selection.json
                                        # 3. those volumes appended to scripts/countries/<country>-r2-files.json
  python3 scripts/files.py turkey-r2    # then downloads the volume XML files

Licence: U.S. government work, public domain in the U.S., and CC0 1.0 worldwide (LICENSE.md of HistoryAtState/frus).
Only raw.githubusercontent.com (no robots.txt) and two GitHub API calls are used.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record

L = RateLimiter(1.0)
REPO = "HistoryAtState/frus"
LIC = ("CC0 1.0 and U.S. public domain (U.S. government work, Office of the Historian; LICENSE.md of HistoryAtState/frus: "
       "'public domain within the United States' and 'CC0 1.0 Universal public domain dedication' worldwide)")
PATTERNS = {"turkey": r"\bTurk|Ottoman|Constantinople|Dardanelles|Bosp?h?orus|Straits(?! Settlements)|Smyrna|Lausanne|Anatolia|Armenia|Kurd|Cyprus|Sublime Porte|Ankara|Angora|Istanbul|Baghdad Pact|CENTO|Central Treaty Organization|Eastern Mediterranean"}
# Iraq (26 Dec 2026): the country, its cities and rivers, the Mandate and the monarchy, the Baghdad Pact, the Kurds, Kuwait 1990-91.
PATTERNS["iraq"] = (r"\bIraq|Mesopotamia|Baghdad|Bagdad|Basra|Bussorah|Mosul|Mosu?l\b|Kirkuk|Arbil|Erbil|Kurd|Shatt al-?Arab|Tigris|Euphrates|"
                    r"Faisal|Feisal|Hashemite|Nuri (al-)?Sa['’]?id|Qasim|Kassem|Ba['’]?th|Saddam|Iraq Petroleum|Turkish Petroleum Company|"
                    r"Kuwait|Persian Gulf War|Desert Storm|Assyrian")

# Syria (26 Dec 2026): the country, its cities, the Mandate and its states, the union with Egypt (UAR), the Golan and the
# 1974 disengagement, Hatay/Alexandretta, the Tapline, the leaders of 1946-1980. Volumes from 1919 to 1980 only (YEARS).
PATTERNS["syria"] = (r"\bSyria|Damascus|Aleppo|Alep\b|\bHoms\b|\bHama\b|Latakia|Lattakia|Golan|Quneitra|Kuneitra|Alexandretta|Hatay|"
                     r"Levant States|Etats du Levant|Jebel Druze|Druze|Alawite|Alaouite|United Arab Republic|\bUAR\b|"
                     r"Trans-?Arabian Pipe ?line|Tapline|Shishakli|Quwatli|Kuwatly|Husni (al-)?Za['’]?im|Hafiz al-?Asad|Hafez al-?Assad|"
                     r"Disengagement|Euphrates Dam|Tabqa")
YEARS = {"syria": (1919, 1980)}
# Indonesia (26 Dec 2026): the Netherlands East Indies in the war, the Revolution and the transfer of sovereignty, the West
# New Guinea dispute, Sukarno's and Suharto's Indonesia, 1965-66, Konfrontasi, East Timor 1974-80. Volumes 1941-1980 (the
# brief asked for 1945-1976; the war years and the Carter volumes are kept because they hold the occupation and East Timor).
PATTERNS["indonesia"] = (r"\bIndonesia|Netherlands (?:East )?Indies|Dutch East Indies|Netherlands-Indonesian|\bJava\b|Javanese|Sumatra|"
                         r"\bBorneo|Kalimantan|Celebes|Sulawesi|Moluccas|Maluku|\bBali\b|Lombok|\bTimor|West New Guinea|West Irian|\bIrian|"
                         r"Netherlands New Guinea|Papua(?! New Guinea)|Djakarta|Jakarta|Batavia|Surabaya|Soerabaja|Bandung|Sukarno|Soekarno|"
                         r"Suharto|Soeharto|\bHatta\b|Sjahrir|Linggad?jati|Linggarjati|Renville|Konfrontasi|Aceh|Atjeh|Bandung Conference|"
                         r"Asian-African Conference|Pertamina|Freeport")
YEARS["indonesia"] = (1941, 1980)

# Hard block (islam.museum AGENTS.md): a volume whose table of contents names a designated organisation is dropped whole.
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import screen   # the names are not in this public file
BLOCKED = re.compile(screen("frus:BLOCKED-2"), re.I)   # last line added for Iraq, 26 Dec 2026


def heads(xml):
    """The entry titles of the TOC (an HTML list of <a> links: chapters, compilations, documents), tags stripped."""
    import html
    return [html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h))).strip() for h in re.findall(r"<a\b[^>]*>(.*?)</a>", xml, re.S)]


def main():
    country = sys.argv[1]; pat = re.compile(PATTERNS[country]); done = load_manifest()
    sha = json.loads(fetch(f"https://api.github.com/repos/{REPO}/commits/HEAD", L, accept="application/vnd.github+json")[0])["sha"]
    root = json.loads(fetch(f"https://api.github.com/repos/{REPO}/git/trees/{sha}", L, accept="application/vnd.github+json")[0])
    sub = {t["path"]: t["sha"] for t in root["tree"]}
    toc = json.loads(fetch(f"https://api.github.com/repos/{REPO}/git/trees/{sub['frus-toc']}", L, accept="application/vnd.github+json")[0])
    vols = json.loads(fetch(f"https://api.github.com/repos/{REPO}/git/trees/{sub['volumes']}", L, accept="application/vnd.github+json")[0])
    vsize = {t["path"]: t.get("size") for t in vols["tree"] if t["type"] == "blob"}
    sel, dropped = [], []
    for t in toc["tree"]:
        if t["type"] != "blob" or not t["path"].endswith("-toc.xml"): continue
        rel = f"modern/frus/toc/{t['path']}"; url = f"https://raw.githubusercontent.com/{REPO}/{sha}/frus-toc/{t['path']}"
        if already_have(done, rel):
            data = open(os.path.join(ROOT, rel), "rb").read()
        else:
            try: data = fetch(url, L, timeout=120)[0]
            except Exception as e: print("ERROR", t["path"], str(e)[:80], flush=True); continue
            write_file(rel, data); record("frus", f"{REPO}@{sha}/frus-toc/{t['path']}", rel, url, LIC, {"kind": "toc"})
        if country in YEARS:
            import re as _re
            y = _re.match(r"frus(\d{4})", t["path"])
            if not y or not (YEARS[country][0] <= int(y.group(1)) <= YEARS[country][1]): continue
        hs = heads(data.decode("utf8", "replace"))
        hits = [h for h in hs if pat.search(h)]
        bad = [h for h in hs if BLOCKED.search(h)]
        if country == "syria":   # the wider English and Arabic screen of the Syria ground work, on every head
            from syria_screen import blocked as _sb
            bad += [h for h in hs if _sb(h)]
        if country == "indonesia":   # the Indonesia screen (scripts/indonesia_screen.py), on every head
            from indonesia_screen import blocked as _ib
            bad += [h for h in hs if _ib(h)]
        if hits and bad:
            print(f"DROP {t['path']}: its table of contents names a blocked organisation ({bad[0][:60]})", flush=True)
            dropped.append({"volume": t["path"][:-len("-toc.xml")], "reason": "TOC names a blocked or designated organisation"}); continue
        if hits:
            vid = t["path"][:-len("-toc.xml")]
            sel.append({"volume": vid, "first_entries": hs[:3], "matching_heads": hits[:40], "n_matching": len(hits),
                        "xml": f"volumes/{vid}.xml", "size": vsize.get(f"{vid}.xml")})
            print(f"{vid}: {len(hits)} heads, e.g. {hits[0][:80]}", flush=True)
    meta = {"repo": REPO, "commit": sha, "pattern": PATTERNS[country], "licence": LIC, "volumes": sel, "dropped": dropped,
            "total_bytes": sum(v["size"] or 0 for v in sel)}
    write_file("modern/frus/_selection.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
    record("frus", f"{REPO}@{sha}/_selection", "modern/frus/_selection.json", f"https://github.com/{REPO}/tree/{sha}/frus-toc", LIC,
           {"kind": "metadata"})
    lst = os.path.join(os.path.dirname(__file__), "countries", f"{country}-r2-files.json")
    rows = json.load(open(lst)) if os.path.exists(lst) else []
    have = {r[3] for r in rows}
    for v in sel:
        rel = f"modern/frus/volumes/{v['volume']}.xml"
        if rel in have: continue
        rows.append(["frus", v["volume"], f"https://raw.githubusercontent.com/{REPO}/{sha}/volumes/{v['volume']}.xml", rel, LIC])
    with open(lst, "w", encoding="utf8") as f: json.dump(rows, f, ensure_ascii=False, indent=1)
    print(f"{len(sel)} volumes selected, {meta['total_bytes'] / 1e9:.2f} GB; file list now {len(rows)} rows", flush=True)


if __name__ == "__main__":
    main()
