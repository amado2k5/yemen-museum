#!/usr/bin/env python3
"""Count what the groundwork really holds, from the disk and the manifest, and write groundwork-summary.json.
Run it after the downloads stop; START-HERE.md quotes its numbers. Usage: groundwork_summary.py
"""
import json, os, sys, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.environ.get("MUSEUM_RAW") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", "node_modules", "logs"}
IMG = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".gif", ".webp", ".jp2"}


def walk(top):
    files = bytes_ = 0
    ext = collections.Counter()
    for d, dirs, fs in os.walk(top):
        dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith("._")]
        for f in fs:
            if f.startswith("._") or f == ".DS_Store":
                continue
            try:
                s = os.path.getsize(os.path.join(d, f))
            except OSError:
                continue
            files += 1; bytes_ += s; ext[os.path.splitext(f)[1].lower()] += 1
    return files, bytes_, ext


def main():
    folders = {}
    for name in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, name)
        if not os.path.isdir(p) or name in SKIP or name.startswith("."):
            continue
        n, b, ext = walk(p)
        folders[name] = {"files": n, "gb": round(b / 1e9, 3), "images": sum(v for k, v in ext.items() if k in IMG),
                         "pdf": ext.get(".pdf", 0), "top_ext": dict(ext.most_common(6))}
        sub = {}
        for s in sorted(os.listdir(p)):
            sp = os.path.join(p, s)
            if os.path.isdir(sp) and not s.startswith("._"):
                sn, sb, se = walk(sp)
                sub[s] = {"files": sn, "gb": round(sb / 1e9, 3), "images": sum(v for k, v in se.items() if k in IMG)}
        if sub:
            folders[name]["sub"] = sub
    man = collections.Counter(); lic = collections.Counter(); kinds = collections.Counter(); n = 0
    from common import manifest_files
    # The classified copy (scripts/classify_manifest.py) gives every line a class; use it when it is there, so the
    # summary and START-HERE agree. Lines added since it was written are not in it: run the classifier first.
    classified = os.path.join(ROOT, "manifests", "harvest_manifest.classified.jsonl")
    sources = [classified] if os.path.exists(classified) else manifest_files()
    for line in (l for p in sources for l in open(p, encoding="utf-8")):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        n += 1; man[r.get("source", "?")] += 1; lic[r.get("license_class", "unclassified")] += 1
        kinds[(r.get("extra") or {}).get("kind", "file") if isinstance(r.get("extra"), dict) else "file"] += 1
    out = {"written": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "manifest_lines": n, "manifest_counted_from": os.path.relpath(sources[0], ROOT) if sources == [classified] else "manifests/harvest_manifest*.jsonl", "manifest_by_source": dict(man.most_common()), "manifest_by_license_class": dict(lic.most_common()),
           "folders": folders}
    import glob   # every country's gazetteer summary (Iraq ground work, 26 Dec 2026: the Turkey name was hard-coded)
    for extra in sorted(os.path.relpath(g, ROOT) for g in glob.glob(os.path.join(ROOT, "index/gazetteer/*summary.json"))) + ["index/wikidata/compact-summary.json", "index/must-not-miss/summary.json"]:
        p = os.path.join(ROOT, extra)
        if os.path.exists(p):
            out[extra] = json.load(open(p))
    json.dump(out, open(os.path.join(ROOT, "groundwork-summary.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("written", "manifest_lines", "manifest_by_license_class")}, indent=1))
    for k, v in folders.items():
        print(f"{k:28} {v['files']:>8} files {v['gb']:>8} GB  {v['images']:>7} images {v['pdf']:>5} pdf")


if __name__ == "__main__":
    main()
