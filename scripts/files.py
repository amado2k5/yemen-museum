"""Static files (dumps, charts, fonts) listed in scripts/countries/<country>-files.json:
[source, source_id, url, local path, licence]. Resumable through the manifest.

  python3 scripts/files.py egypt
"""
import json, os, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record

limiter = RateLimiter(1)
# Hosts whose robots.txt asks for a crawl delay (seconds).
CRAWL_DELAY = {"digitallibrary.un.org": 5, "manshurat.org": 10, "treaties.un.org": 2,
               # Iraq source resolver (26 Dec 2026), from each host's robots.txt
               "journals.plos.org": 30, "www.archives.gov": 10, "www.awm.gov.au": 10, "www.loc.gov": 5,
               # Syria source resolver (26 Dec 2026), from each host's robots.txt
               "opencontext.org": 20,
               # Indonesia data helper (26 Dec 2026), from each host's robots.txt
               "www.ngdc.noaa.gov": 60, "digitalcollections.universiteitleiden.nl": 10,
               # Indonesia source resolver (26 Dec 2026), from each host's robots.txt
               "data.beltim.go.id": 10, "data.rembangkab.go.id": 10}
country = sys.argv[1]
done = load_manifest()
for source, sid, url, rel, lic in json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{country}-files.json"))):
    if already_have(done, rel):
        print("kept", rel); continue
    time.sleep(CRAWL_DELAY.get(urllib.parse.urlparse(url).hostname, 0))
    try:
        data, final, _ = fetch(url, limiter, timeout=900)
        write_file(rel, data); record(source, sid, rel, url, lic, {"kind": "file"})
        print(f"saved {rel} ({len(data):,} bytes)", flush=True)
    except Exception as e:
        print(f"ERROR {rel}: {str(e)[:200]}", flush=True)
