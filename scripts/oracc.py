"""Oracc (the Open Richly Annotated Cuneiform Corpus) project data as JSON zips, for Iraq's cuneiform heritage.

  HARVEST_MANIFEST=oracc python3 -u scripts/oracc.py iraq            # download
  HARVEST_MANIFEST=oracc python3 -u scripts/oracc.py iraq --list     # list the zips that would be fetched
  HARVEST_MANIFEST=oracc python3 -u scripts/oracc.py syria           # Syria: the aemw family (Ugarit, Alalakh, Amarna)

Oracc publishes every public project as a zip of JSON at https://oracc.museum.upenn.edu/json/<project>[-<sub>].zip
(its opendata service, http://oracc.org/doc/opendata/). A top-level zip holds the project's indexes and portal; the
texts (corpusjson/) of a project with subprojects are in the subproject zips, so every zip of a chosen family is taken.
Each zip carries metadata.json with the project's own licence statement ("license", "license-url"); that statement is
recorded for every file. A zip whose statement is not CC0, CC BY, CC BY-SA or public domain is deleted again and
listed in texts/oracc/_not-open.json. Downloads use curl (see fetch). robots.txt: Oracc serves no robots.txt (the path returns its 404 page), so
the general etiquette applies: one request a second, our user agent.
Files: texts/oracc/<zip name>, texts/oracc/_index.json (every zip with project name, licence and size).
"""
import io, json, os, re, subprocess, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, load_manifest, already_have, write_file, record

L = RateLimiter(1.0)


def fetch(url, limiter, timeout=600):
    """Oracc's server sends an incomplete certificate chain, which Python's ssl refuses ("unable to verify the first
    certificate"); macOS curl completes the chain from the system store, so the files are fetched with curl (TLS still
    verified, never -k)."""
    limiter.wait()
    r = subprocess.run(["curl", "-sSfL", "--retry", "4", "--retry-delay", "10", "--max-time", str(timeout), "-A", UA, url],
                       capture_output=True)
    if r.returncode: raise RuntimeError(f"curl {r.returncode}: {r.stderr.decode()[:120]}")
    return r.stdout, url, {}
BASE = "https://oracc.museum.upenn.edu/json/"
# Families for Iraq: Sumerian, Akkadian and Aramaic-era Mesopotamia. Left out: aemw (Amarna, Ugarit, Alalakh: the
# Levant, Egypt, Anatolia), ecut (Urartu, harvested for Turkey), cdli (Oracc's copy of the CDLI corpus, harvested from
# CDLI itself), doc (Oracc's documentation).
FAMILIES = {"iraq": ["adsd", "amgg", "ario", "armep", "asbp", "atae", "babcity", "blms", "borsippa", "btmao", "btto",
                     "caspo", "ccpo", "ckst", "cmawro", "csik", "dcclt", "dccmt", "dsst", "eisl", "epsd2", "etcsri",
                     "geonames", "glass", "hbtin", "iraq", "nere", "nimrud", "obabat", "obel", "obmc", "obta", "ogsl",
                     "oimea", "osl", "pnao", "qcat", "riao", "ribo", "rimanum", "rinap", "saao", "suhu", "tcma", "tsae",
                     "urap", "xcat"],
            # Syria (26 Dec 2026): aemw, Akkadian of the Ancient Mediterranean World (Ugarit, Alalakh, Amarna: the
            # letters of the kings of Ugarit, Qatna, Damascus and Amurru), which Iraq left out. The Syrian sites of other
            # families (atae-burmarina, -durkatlimmu, -guzana, -tilbarsip; dcclt-ebla) are copied from Iraq's
            # texts/oracc/ by scripts/copy_from_country.py, not fetched again.
            "syria": ["aemw"]}
OPEN = re.compile(r"\bCC0\b|publicdomain|public domain|creativecommons\.org/licenses/by(-sa)?/|"
                  r"\bCC[- ]BY(?![- ]N)|Attribution", re.I)
NOT_OPEN = re.compile(r"\bNC\b|non-?commercial|\bND\b|no ?deriv|by-nc|by-nd", re.I)


def main():
    country = sys.argv[1]
    fams = FAMILIES[country]
    listing = fetch(BASE, L)[0].decode("utf8", "replace")
    zips = sorted(set(re.findall(r'href="/json/([a-z0-9-]+\.zip)"', listing)))
    zips = [z for z in zips if z[:-4].split("-")[0] in fams]
    print(len(zips), "zips in the chosen families", flush=True)
    if "--list" in sys.argv:
        print("\n".join(zips)); return
    done = load_manifest(); index, refused = [], []
    idx_path = os.path.join(ROOT, "texts/oracc/_index.json")
    if os.path.exists(idx_path):
        index = json.load(open(idx_path))["zips"]
    have = {e["zip"] for e in index}
    for z in zips:
        rel = f"texts/oracc/{z}"
        if already_have(done, rel) and z in have: continue
        url = BASE + z
        try:
            data = fetch(url, L, timeout=1800)[0]
            zf = zipfile.ZipFile(io.BytesIO(data))
            metas = [n for n in zf.namelist() if n.endswith("/metadata.json")]
            meta = json.loads(zf.read(sorted(metas, key=len)[0])) if metas else {}
        except Exception as e:
            print("ERROR", z, str(e)[:150], flush=True); continue
        lic = (meta.get("license") or "").strip(); lic_url = (meta.get("license-url") or "").strip()
        cfg = meta.get("config") or {}
        entry = {"zip": z, "project": meta.get("project"), "name": cfg.get("name"), "source": meta.get("source"),
                 "license": lic, "license_url": lic_url, "bytes": len(data), "timestamp": meta.get("UTC-timestamp")}
        statement = f"{lic} {lic_url}".strip()
        if not statement or NOT_OPEN.search(statement) or not OPEN.search(statement):
            entry["kept"] = False; refused.append(entry)
            print("NOT OPEN", z, statement[:100], flush=True); continue
        write_file(rel, data)
        licence = f"{statement} (Oracc project '{meta.get('project')}' metadata.json in {url}; Oracc opendata)"
        record("oracc", z[:-4], rel, url, licence, {"kind": "dataset-zip", "project": meta.get("project"),
                                                    "name": cfg.get("name"), "oracc_timestamp": meta.get("UTC-timestamp")})
        entry["kept"] = True; index = [e for e in index if e["zip"] != z] + [entry]
        print(f"saved {rel} ({len(data):,} bytes) {lic[:60]}", flush=True)
        write_file("texts/oracc/_index.json", json.dumps({"note": "Oracc JSON zips harvested for " + country +
                   "; licence as each project's metadata.json states it", "zips": index}, ensure_ascii=False, indent=1).encode())
    if refused:
        write_file("texts/oracc/_not-open.json", json.dumps(refused, ensure_ascii=False, indent=1).encode())
    for rel in ("texts/oracc/_index.json",) + (("texts/oracc/_not-open.json",) if refused else ()):
        if os.path.exists(os.path.join(ROOT, rel)) and not already_have(load_manifest(), rel):
            record("oracc", rel.rsplit("/", 1)[1], rel, BASE, "CC0 1.0 (list compiled by islam.museum from Oracc metadata)",
                   {"kind": "metadata"})
    print("done:", sum(e.get("kept", False) for e in index), "kept,", len(refused), "not open", flush=True)


if __name__ == "__main__":
    main()
