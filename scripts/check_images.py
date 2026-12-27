"""Check every saved image by its magic bytes (a server may answer an image URL with a refusal page).

  python3 scripts/check_images.py met cleveland wellcome ...   # names of manifests/harvest_manifest-<name>.jsonl

Reads the last manifest line of each file, skips withdrawn ones, and reads the first 16 bytes of each image."""
import json, os, sys, collections
R = __import__("os").environ.get("MUSEUM_RAW") or __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
MAGIC = (b"\xff\xd8\xff", b"\x89PNG", b"II*\x00", b"MM\x00*", b"GIF8", b"RIFF", b"\x00\x00\x00\x0cjP")
out = collections.Counter(); bad = []
for name in sys.argv[1:]:
    print("checking", name, flush=True)
    last = {}
    for l in open(f"{R}/manifests/harvest_manifest-{name}.jsonl"):
        if l.strip(): e = json.loads(l); last[e["local_path"]] = e
    for p, e in last.items():
        if e.get("withdrawn") or e.get("kind") != "image": continue
        fp = f"{R}/{p}"
        if not os.path.exists(fp): out[(name, "missing")] += 1; continue
        with open(fp, "rb") as f: h = f.read(16)
        if h.startswith(MAGIC): out[(name, "image")] += 1
        elif h.lstrip().startswith((b"<svg", b"<?xml")) and p.endswith(".svg"): out[(name, "svg")] += 1
        elif h.startswith(b"%PDF"): out[(name, "pdf")] += 1
        else: out[(name, "NOT-AN-IMAGE")] += 1; bad.append((p, h))
    print({k: v for k, v in out.items() if k[0] == name}, flush=True)
for k, v in sorted(out.items()): print(k, v)
for b in bad[:30]: print("BAD", b)
