"""TBMM Library open archive (acikerisim.tbmm.gov.tr, DSpace 7, no key): the PDFs of listed items.

  python3 scripts/tbmm_dspace.py turkey     # items in scripts/countries/<country>-tbmm-dspace.txt ("<item uuid> <folder>")

Writes official/tbmm/<folder>/<file> (the ORIGINAL bundle) plus _item.json (the item's DSpace metadata).
The host has no robots.txt (it serves the application page for /robots.txt); requests are spaced 2 s apart.
Files over 2 GB are reported and skipped. Resumable: files already in the manifest are skipped.
"""
import json, os, re, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, RateLimiter, fetch, load_manifest, already_have, write_file, record

API = "https://acikerisim.tbmm.gov.tr/server/api"
L = RateLimiter(0.5)
MAX = 2 * 1024 ** 3
LIC = ("Official parliamentary record of the Ottoman / Turkish parliament, public domain by age; "
       "TBMM Library open-access facsimile (acikerisim.tbmm.gov.tr)")


def getj(url):
    return json.loads(fetch(url, L, timeout=120)[0])


def stream(url, rel, tries=4):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    for t in range(tries):
        try:
            L.wait()
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=900) as r, open(path + ".part", "wb") as out:
                while True:
                    b = r.read(8 << 20)
                    if not b: break
                    out.write(b)
            os.replace(path + ".part", path); return
        except Exception as e:
            print("retry", rel, str(e)[:80], flush=True); time.sleep(30 * (t + 1))
    raise RuntimeError("gave up " + url)


done = load_manifest()
for line in open(os.path.join(os.path.dirname(__file__), "countries", f"{sys.argv[1]}-tbmm-dspace.txt"), encoding="utf8"):
    if not line.strip() or line.startswith("#"): continue
    uuid, folder = line.split()[:2]
    base = f"official/tbmm/{folder}"
    item = getj(f"{API}/core/items/{uuid}")
    rel = f"{base}/_item.json"
    if not already_have(done, rel):
        write_file(rel, json.dumps(item, ensure_ascii=False, indent=1).encode("utf8"))
        record("tbmm-acikerisim", f"{uuid}/_item", rel, f"https://acikerisim.tbmm.gov.tr/items/{uuid}", LIC)
    bundles = getj(f"{API}/core/items/{uuid}/bundles")["_embedded"]["bundles"]
    n = 0
    for b in bundles:
        if b["name"] not in ("ORIGINAL", "TEXT"): continue
        for bs in getj(b["_links"]["bitstreams"]["href"] + "?size=200")["_embedded"]["bitstreams"]:
            name = re.sub(r'[<>:"|?*\\/]+', "-", bs["name"])
            rel = f"{base}/{b['name'].lower()}/{name}"
            if already_have(done, rel): continue
            if bs["sizeBytes"] > MAX:
                print("skip (over 2 GB)", rel, bs["sizeBytes"], flush=True); continue
            url = bs["_links"]["content"]["href"]
            stream(url, rel)
            if name.lower().endswith(".pdf"):
                with open(os.path.join(ROOT, rel), "rb") as f:
                    if f.read(4) != b"%PDF":
                        os.remove(os.path.join(ROOT, rel)); print("not a PDF, removed", rel, flush=True); continue
            record("tbmm-acikerisim", f"{uuid}/{bs['uuid']}", rel, url, LIC, {"item": item.get("name"), "bundle": b["name"]})
            n += 1; print("saved", rel, bs["sizeBytes"], flush=True)
    print(f"{folder}: {n} files", flush=True)
