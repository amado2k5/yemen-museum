"""Books from the Internet Archive listed in scripts/countries/<country>-books.json: every PDF of each item, into
books-public-domain/archive-org/<identifier>/, plus the item's metadata JSON. Resumable through the manifest.

  python3 scripts/books.py egypt
  BOOKS_COPY_FROM=/Volumes/LaCie/iraq-museum-raw:/Volumes/LaCie/turkey-museum-raw HARVEST_MANIFEST=books python3 -u scripts/books.py syria

BOOKS_COPY_FROM (Syria, 26 Dec 2026): other countries' roots, read-only. A file another root's manifest already records
at the same books-public-domain/archive-org/<identifier>/<name> path, with the size the Internet Archive gives, is copied
from there instead of fetched again (recorded with copied_from). Files over 100 MB are streamed to disk.
"""
import glob, json, os, re, shutil, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, fetch, load_manifest, already_have, write_file, record

limiter = RateLimiter(1)
cfg = json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{sys.argv[1]}-books.json")))
done = load_manifest()
LIC = {"pd": "Public domain (published before 1931; US)",
       "egypt-pd": "Public domain in Egypt (author or legal-person term of 50 years expired, Law 82/2002 Arts. 160-162); US status not checked: read and cite, republish only after checking",
       "official": "Official document, excluded from protection by Egyptian Law 82/2002 Art. 141",
       "morocco-pd": "Public domain in Morocco by the author's death (Law 2-00 as amended by Law 34-05); US status not checked: read and cite, republish only after checking",
       "official-ma": "Official text, excluded from protection by Moroccan Law 2-00 Art. 8",
       "read-only": "Edition may be in copyright: read and cite only, never republish",
       # Iraq (added 26 Dec 2026)
       "crown-expired": "UK Crown copyright expired (published 1945 or earlier; 50 years from publication, CDPA 1988 s.163); expired before 1996, so not restored in the US: public domain",
       "us-gov": "Work of the US federal government, not protected (17 U.S.C. 105)",
       "official-iq": "Official text, excluded from protection by Iraqi Copyright Law No. 3 of 1971 Art. 6(3) (laws, regulations, international agreements, judgments and other official documents)",
       # Syria (added 26 Dec 2026)
       "official-sy": "Official text, excluded from protection by Syrian Legislative Decree No. 62 of 2013 (Law on the Protection of Copyright and Related Rights) Art. 4(a)(3) (laws, regulations, judgments, international agreements, administrative decisions and other official documents)",
       "pd-author": "Public domain by the author's death more than 70 years ago (Syrian term: life + 50 years, Decree 62/2013 Art. 19); the edition is from 1931 or later, so its US status is not checked: read and cite, republish only after checking"}
COPY = {}
for other in filter(None, os.environ.get("BOOKS_COPY_FROM", "").split(":")):
    for mf in glob.glob(os.path.join(other, "manifests", "harvest_manifest*.jsonl")):
        if ".classified" in mf: continue
        for line in open(mf, encoding="utf8", errors="replace"):
            if '"archive-org"' not in line: continue
            try: e = json.loads(line)
            except ValueError: continue
            if e.get("source") == "archive-org": COPY.setdefault(e["local_path"], os.path.join(other, e["local_path"]))


def copied(rel, size):
    """Copy rel from another country's folder when it is there at the expected size; return the source path or None."""
    src = COPY.get(rel)
    if not src or not os.path.exists(src) or (size and os.path.getsize(src) != int(size)): return None
    dst = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst + ".part"); os.replace(dst + ".part", dst)
    return src


def stream(url, rel, tries=4):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    for t in range(tries):
        try:
            limiter.wait()
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=3600) as r, open(path + ".part", "wb") as out:
                while True:
                    b = r.read(8 << 20)
                    if not b: break
                    out.write(b)
            os.replace(path + ".part", path); return os.path.getsize(path)
        except Exception as e:
            print("retry", rel, str(e)[:80], flush=True); time.sleep(60 * (t + 1))
    raise RuntimeError("gave up " + url)
# An item is [identifier, label, status, lang] or [identifier, label, status, lang, regex]: with a regex, only PDFs whose
# name matches it are fetched. A derived "<name>_text.pdf" is skipped when "<name>.pdf" is in the item (we OCR ourselves).
for item in cfg["items"]:
    ident, label, status, lang = item[:4]
    only = re.compile(item[4]) if len(item) > 4 else None
    base = f"books-public-domain/archive-org/{ident}"
    try:
        data, _, _ = fetch(f"https://archive.org/metadata/{ident}", limiter)
        meta = json.loads(data)
        if not already_have(done, f"{base}/_meta.json"):
            write_file(f"{base}/_meta.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
            record("archive-org", ident, f"{base}/_meta.json", f"https://archive.org/metadata/{ident}", LIC[status],
                   {"kind": "metadata", "label": label, "lang": lang})
        pdfs = [f for f in meta.get("files", []) if f["name"].lower().endswith(".pdf")]
        names = {f["name"] for f in pdfs}
        pdfs = [f for f in pdfs if not (f["name"].endswith("_text.pdf") and f["name"][:-9] + ".pdf" in names)]
        if only: pdfs = [f for f in pdfs if only.search(f["name"])]
        # The Internet Archive's own OCR (_djvu.txt), so every book is searchable before the build starts
        for t in [f for f in meta.get("files", []) if f["name"].endswith("_djvu.txt")]:
            if only and not only.search(t["name"].replace("_djvu.txt", ".pdf")): continue
            trel = f"{base}/{t['name'].replace('/', '_')}"
            if already_have(done, trel): continue
            turl = f"https://archive.org/download/{ident}/{urllib.parse.quote(t['name'])}"
            src = copied(trel, t.get("size"))
            if src:
                record("archive-org", ident, trel, turl, LIC[status], {"kind": "ocr-text", "label": label, "lang": lang, "copied_from": src}); continue
            try:
                body, _, _ = fetch(turl, limiter, timeout=600); write_file(trel, body)
                record("archive-org", ident, trel, turl, LIC[status], {"kind": "ocr-text", "label": label, "lang": lang})
            except Exception as e:
                print(f"NO TEXT {ident}: {str(e)[:120]}", flush=True)
        if not pdfs: print("NO PDF", ident, flush=True); continue
        for f in pdfs:
            rel = f"{base}/{f['name'].replace('/', '_')}"
            if already_have(done, rel): continue
            url = f"https://archive.org/download/{ident}/{urllib.parse.quote(f['name'])}"
            extra = {"kind": "pdf", "label": label, "lang": lang, "ia_sha1": f.get("sha1"),
                     "rights": meta.get("metadata", {}).get("rights") or meta.get("metadata", {}).get("licenseurl")}
            src = copied(rel, f.get("size"))
            if src:
                extra["copied_from"] = src; n = os.path.getsize(os.path.join(ROOT, rel))
            elif int(f.get("size") or 0) > 100 * 1024 * 1024:
                n = stream(url, rel)
            else:
                body, _, _ = fetch(url, limiter, timeout=3600); write_file(rel, body); n = len(body)
            record("archive-org", ident, rel, url, LIC[status], extra)
            print(f"{'copied' if src else 'saved'} {rel} ({n:,} bytes)", flush=True)
    except Exception as e:
        print(f"ERROR {ident}: {str(e)[:200]}", flush=True)
print("done", flush=True)
