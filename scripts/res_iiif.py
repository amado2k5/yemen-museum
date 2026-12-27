"""Page images of one public-domain book from a IIIF Presentation 2 manifest (Syria source resolver, 26 Dec 2026).

  HARVEST_MANIFEST=res-iiif python3 -u scripts/res_iiif.py <manifest url> <dest folder> <crawl delay s> <licence>

Saves the manifest as <dest>/manifest.json and each canvas image as <dest>/<nnnn>.jpg through the IIIF Image API
(<service>/full/1600,/0/default.jpg), one request every <crawl delay> seconds. Written for Paul Sbath's catalogue at
ULB Bonn: that host's robots.txt asks ClaudeBot for a 10-second crawl delay and disallows /download/ (the PDF and the
web-cache images) for every agent, while /i3f/ (IIIF) is allowed. Resumable through the manifest.
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record

url, dest, delay, lic = sys.argv[1], sys.argv[2].rstrip("/"), float(sys.argv[3]), sys.argv[4]
L = RateLimiter(1.0 / delay)
done = load_manifest()
body, _, _ = fetch(url, L)
if not already_have(done, f"{dest}/manifest.json"):
    write_file(f"{dest}/manifest.json", body); record("iiif", url, f"{dest}/manifest.json", url, lic, {"kind": "metadata"})
m = json.loads(body)
canvases = m["sequences"][0]["canvases"]
n = 0
for i, c in enumerate(canvases, 1):
    rel = f"{dest}/{i:04d}.jpg"
    if already_have(done, rel): continue
    svc = c["images"][0]["resource"]["service"]["@id"]
    img = f"{svc}/full/1600,/0/default.jpg"
    try:
        data, _, _ = fetch(img, L, timeout=120)
        write_file(rel, data); record("iiif", f"{url}#{i}", rel, img, lic, {"kind": "page-image", "label": c.get("label")})
        n += 1
        if n % 50 == 0: print(f"{n} pages saved (page {i} of {len(canvases)})", flush=True)
    except Exception as e:
        print(f"ERROR page {i}: {str(e)[:150]}", flush=True)
print(f"done: {n} new pages, {len(canvases)} in the manifest", flush=True)
