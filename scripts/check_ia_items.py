"""Check Internet Archive identifiers before they go on a <country>-books.json list (Indonesia books helper, 26 Dec 2026).

  python3 scripts/check_ia_items.py <candidates.tsv> <out.jsonl>

The candidates file has one item per line: identifier, status, language, label (tab-separated). For each identifier the
script reads archive.org/metadata/<id> (one request a second) and writes one JSON line: present or not, lending-only
(access-restricted-item, or a lending collection, or every PDF private), the PDFs (derived <name>_text.pdf dropped where
<name>.pdf exists, as books.py does) with their total size, under 2 GB or not, the catalogue date, volume, title,
creator, language, licence fields, and whether the title, description, subjects or creator trip the hard-block screen
(scripts/indonesia_screen.py). Resumable: identifiers already in <out.jsonl> are skipped. Downloads nothing else.
"""
import json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from indonesia_screen import blocked

UA = "islam.museum research (https://islam.museum)"
LENDING = {"inlibrary", "printdisabled", "lendinglibrary", "internetarchivebooks", "browserlending"}
src, out = sys.argv[1], sys.argv[2]
seen = set()
if os.path.exists(out):
    for line in open(out, encoding="utf8"):
        try: seen.add(json.loads(line)["id"])
        except Exception: pass
fo = open(out, "a", encoding="utf8")
for line in open(src, encoding="utf8"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 4 or parts[0] in seen: continue
    ident, status, lang, label = parts[:4]
    r = {"id": ident, "status": status, "lang": lang, "label": label}
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://archive.org/metadata/{ident}", headers={"User-Agent": UA}), timeout=90) as h:
            m = json.load(h)
    except Exception as e:
        r["error"] = str(e)[:100]; fo.write(json.dumps(r, ensure_ascii=False) + "\n"); fo.flush(); time.sleep(1); continue
    md = m.get("metadata") or {}
    r["present"] = bool(md)
    def s(k):
        v = md.get(k, ""); return "; ".join(map(str, v)) if isinstance(v, list) else str(v)
    coll = set(md.get("collection", []) if isinstance(md.get("collection"), list) else [md.get("collection", "")])
    pdfs = [f for f in m.get("files", []) if f["name"].lower().endswith(".pdf")]
    names = {f["name"] for f in pdfs}
    pdfs = [f for f in pdfs if not (f["name"].endswith("_text.pdf") and f["name"][:-9] + ".pdf" in names)]
    public = [f for f in pdfs if str(f.get("private", "")).lower() != "true"]
    r.update({"title": s("title")[:200], "date": s("date"), "year": s("year"), "volume": s("volume"), "creator": s("creator")[:120],
              "language": s("language"), "licenseurl": s("licenseurl"), "rights": s("rights")[:200], "possible_copyright": s("possible-copyright-status")[:80],
              "collections": sorted(c for c in coll if c), "lending": md.get("access-restricted-item") in ("true", True) or bool(coll & LENDING) or (pdfs and not public),
              "pdfs": len(public), "pdf_mb": round(sum(int(f.get("size") or 0) for f in public) / 1048576, 1),
              "djvu_txt": any(f["name"].endswith("_djvu.txt") for f in m.get("files", [])),
              "blocked": blocked(s("title"), s("description"), s("subject"), s("creator"))})
    r["ok"] = r["present"] and not r["lending"] and r["pdfs"] > 0 and r["pdf_mb"] < 2048 and not r["blocked"]
    fo.write(json.dumps(r, ensure_ascii=False) + "\n"); fo.flush()
    print(("OK  " if r["ok"] else "BAD ") + ident, r["pdf_mb"], r["date"][:10], r["volume"][:20], flush=True)
    time.sleep(1)
