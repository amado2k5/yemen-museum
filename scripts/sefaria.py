"""Sefaria texts by Moroccan authors, version by version, only where the version's own licence is open.

  python3 scripts/sefaria.py morocco
  HARVEST_MANIFEST=sefaria python3 scripts/sefaria.py iraq   # the Babylonian Talmud, the Geonim, Yosef Hayyim of Baghdad
  HARVEST_MANIFEST=texts-sefaria python3 scripts/sefaria.py syria   # the Hebrew Bible after the Aleppo Codex (one version)

For each index title: the version list from the Sefaria API (www.sefaria.org/api/texts/versions/<title>), then each
version whose licence is Public Domain, CC0, CC-BY or CC-BY-SA from Sefaria's public bulk export bucket
(storage.googleapis.com/sefaria-export, json/<categories>/<title>/<Language>/<versionTitle>.json). The 'merged'
files are never taken (they mix differently licensed editions). Versions marked 'unknown' or NC/ND are listed in
_versions.json only. Files: texts/sefaria/<title>/<Language>/<versionTitle>.json and texts/sefaria/<title>/_versions.json.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record

L_SEF, L_GCS = RateLimiter(1.0), RateLimiter(1.0)
TITLES = {"morocco": [("Or HaChaim on Genesis", "Hayyim ibn Attar (1696-1743), born in Salé, Morocco")],
          # Turkey: works written in Ottoman Istanbul, Edirne and Izmir. Me'am Lo'ez (Ya'akov Culi, Istanbul 1730) is
          # not on Sefaria (name API, 25 Dec 2026), so it is not here.
          "turkey": [("Shevet Musar", "Elijah ha-Kohen ha-Itamari of Izmir (d. 1729); first printed Constantinople 1712"),
                     ("Mizrachi", "Elijah Mizrachi (c. 1455-1526), chief rabbi of Constantinople; supercommentary on Rashi"),
                     ("Beit Yosef", "Joseph Karo (1488-1575) began the Beit Yosef in Adrianople (Edirne) in 1522, before settling in Safed"),
                     ("Yefeh To'ar on Vayikra Rabbah", "Samuel Jaffe Ashkenazi (16th c.), rabbi in Constantinople")],
          # Iraq: the Babylonian Talmud (redacted in the academies of Sura and Pumbedita, 3rd-7th c.), the Geonim of
          # Sura, Pumbedita and Baghdad, and Yosef Hayyim of Baghdad. Titles checked against the Sefaria index API on
          # 26 Dec 2026; only versions with an open licence are downloaded (the William Davidson edition is CC-BY-NC).
          "iraq": [(t, "Babylonian Talmud: redacted in the academies of Babylonia (Sura, Pumbedita, Nehardea), in today's Iraq")
                   for t in ("Berakhot", "Shabbat", "Eruvin", "Pesachim", "Rosh Hashanah", "Yoma", "Sukkah", "Beitzah",
                             "Taanit", "Megillah", "Moed Katan", "Chagigah", "Yevamot", "Ketubot", "Nedarim", "Nazir",
                             "Sotah", "Gittin", "Kiddushin", "Bava Kamma", "Bava Metzia", "Bava Batra", "Sanhedrin",
                             "Makkot", "Shevuot", "Avodah Zarah", "Horayot", "Zevachim", "Menachot", "Chullin",
                             "Bekhorot", "Arakhin", "Temurah", "Keritot", "Meilah", "Tamid", "Niddah")] + [
                   ("Epistle of Rav Sherira Gaon", "Sherira Gaon of Pumbedita (d. 1006), history of the Babylonian academies (987)"),
                   ("Teshuvot HaGeonim", "Responsa of the Geonim of Sura and Pumbedita (Babylonia, c. 600-1040)"),
                   ("Halakhot Gedolot", "Attributed to Shimon Kayyara (9th c., Basra) of the Babylonian geonic school"),
                   ("Sheiltot d'Rav Achai Gaon", "Ahai of Shabha (8th c.), of the academy of Pumbedita"),
                   ("HaEmunot veHaDeot", "Saadia Gaon (882-942), head of the academy of Sura, written in Baghdad (933)"),
                   ("Saadia Gaon on Genesis", "Saadia Gaon (882-942), gaon of Sura, lived in Baghdad"),
                   ("Saadia Gaon on Exodus", "Saadia Gaon (882-942), gaon of Sura, lived in Baghdad"),
                   ("Ben Ish Hai", "Yosef Hayyim of Baghdad (1835-1909), the leading rabbi of Baghdad's Jews")],
          # Syria (26 Dec 2026): the Hebrew Bible in the edition "Miqra according to the Masorah" (CC BY-SA, from Hebrew
          # Wikisource), whose text follows the Aleppo Codex (the Keter of Aleppo, kept by the Jews of Aleppo from c. 1375
          # to 1947), and only that version (third element: the versionTitles to keep). Hayyim Vital's Damascus writings
          # (Sefer ha-Hezyonot) and Israel Najara's poems are not on Sefaria (index API, 26 Dec 2026).
          "syria": [(t, "Hebrew Bible, the Miqra according to the Masorah edition, which follows the Aleppo Codex", {"Miqra according to the Masorah"})
                    for t in ("Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "I Samuel",
                              "II Samuel", "I Kings", "II Kings", "Isaiah", "Jeremiah", "Ezekiel", "Hosea", "Joel", "Amos",
                              "Obadiah", "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah", "Haggai", "Zechariah",
                              "Malachi", "Psalms", "Proverbs", "Job", "Song of Songs", "Ruth", "Lamentations",
                              "Ecclesiastes", "Esther", "Daniel", "Ezra", "Nehemiah", "I Chronicles", "II Chronicles")]}
OPEN = {"public domain": "Public Domain", "cc0": "CC0 1.0", "cc-by": "CC BY", "cc-by-sa": "CC BY-SA"}


def main():
    done = load_manifest()
    for title, why, *only in TITLES[sys.argv[1]]:
        only = only[0] if only else None
        slug = title.replace(" ", "_")
        index = json.loads(fetch(f"https://www.sefaria.org/api/v2/raw/index/{slug}", L_SEF)[0])
        vurl = f"https://www.sefaria.org/api/texts/versions/{slug}"
        versions = json.loads(fetch(vurl, L_SEF)[0])
        prefix = "json/" + "/".join(index["categories"]) + "/" + title + "/"
        lst = f"https://storage.googleapis.com/storage/v1/b/sefaria-export/o?prefix={urllib.parse.quote(prefix)}&fields=items(name,size)"
        objects = {o["name"]: int(o["size"]) for o in json.loads(fetch(lst, L_GCS)[0]).get("items", [])}
        base = f"texts/sefaria/{title}"
        listing = []
        for v in versions:
            if only and v["versionTitle"] not in only: continue
            lang = "Hebrew" if v["language"] == "he" else "English"
            name = f"{prefix}{lang}/{v['versionTitle']}.json"
            lic = (v.get("license") or "unknown").strip()
            key = lic.lower()
            entry = {"versionTitle": v["versionTitle"], "language": v["language"], "actualLanguage": v.get("actualLanguage"),
                     "license": lic, "versionSource": v.get("versionSource"), "export_object": name if name in objects else None}
            if key not in OPEN:
                entry["kept"] = False; entry["reason"] = f"licence '{lic}' is not open (only Public Domain, CC0, CC-BY, CC-BY-SA are kept)"
            elif name not in objects:
                entry["kept"] = False; entry["reason"] = "no per-version file in the export bucket"
            else:
                rel = f"{base}/{lang}/{v['versionTitle'].strip()}.json"
                entry["kept"] = True; entry["local_path"] = rel
                if not already_have(done, rel):
                    url = "https://storage.googleapis.com/sefaria-export/" + urllib.parse.quote(name)
                    data = fetch(url, L_GCS, timeout=300)[0]
                    json.loads(data)  # must parse
                    write_file(rel, data)
                    licence = (f"{OPEN[key]} (Sefaria version licence for '{v['versionTitle']}', "
                               f"https://www.sefaria.org/{slug}?tab=versions; version source {v.get('versionSource')})")
                    record("sefaria", f"{title}|{v['language']}|{v['versionTitle']}", rel, url, licence,
                           {"kind": "text", "title": title, "author": ", ".join(index.get("authors") or []),
                            "language": v["language"], "versionTitle": v["versionTitle"], f"why_{sys.argv[1]}": why})
                    print("saved", rel, len(data), flush=True)
            listing.append(entry)
        meta = {"title": title, f"why_{sys.argv[1]}": why, "categories": index["categories"], "authors": index.get("authors"),
                "heTitle": index.get("heTitle"), "versions_api": vurl, "versions": listing,
                "note": "Facts about the versions, compiled from the Sefaria versions API; only versions with kept=true were downloaded."}
        rel = f"{base}/_versions.json"
        if already_have(done, rel): continue
        write_file(rel, json.dumps(meta, ensure_ascii=False, indent=1).encode("utf8"))
        record("sefaria", f"{title}|versions", rel, vurl,
               "CC0 1.0 (bibliographic facts compiled by islam.museum from the Sefaria versions API; no text reproduced)",
               {"kind": "metadata", "title": title})
        print(title, sum(e["kept"] for e in listing), "of", len(listing), "versions kept", flush=True)


if __name__ == "__main__":
    main()
