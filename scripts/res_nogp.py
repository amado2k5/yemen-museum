"""Iraq's National Open Government Portal (nogp.gov.iq), every public dataset through its read-only API.

The API (https://nogp.gov.iq/ApiDocs.aspx, read 26 Dec 2026) needs no key, says "Bulk collection is a legitimate use of
open data", allows 30 requests a minute and 2,000 a day, and publishes every answer under CC BY 4.0 ("Data retrieved
through this API is published under CC BY 4.0 ... You may reuse it, including commercially, provided you credit the
source"). robots.txt disallows only /Admin/, /bin/, /App_Code/, /App_Data/. One request every 2.5 s.

Saved to modern/nogp/: _catalogue/datasets-p<N>.json, <dataset id>/_dataset.json, _resources.json and each file.
Titles are screened with res_screen.blocked (hard block); a dropped dataset is counted, never named.

  HARVEST_MANIFEST=res-nogp python3 scripts/res_nogp.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import RateLimiter, fetch, load_manifest, already_have, write_file, record
from res_screen import blocked

L = RateLimiter(0.4)
API = "https://nogp.gov.iq/api/v1"
LIC = "CC BY 4.0 (Iraq National Open Government Portal API terms, https://nogp.gov.iq/ApiDocs.aspx: 'Data retrieved through this API is published under CC BY 4.0'; credit: National Open Government Portal, Iraq)"
MAX = 500 * 1024 ** 2
done = load_manifest()
B = "modern/nogp"


def get_json(url):
    body, _, _ = fetch(url, L, timeout=120)
    return body, json.loads(body)


datasets, page = [], 1
while True:
    rel = f"{B}/_catalogue/datasets-p{page}.json"
    body, d = get_json(f"{API}/datasets?page_size=50&lang=both&page={page}")
    write_file(rel, body)
    if not already_have(done, rel): record("nogp", f"datasets-p{page}", rel, f"{API}/datasets?page_size=50&lang=both&page={page}", LIC, {"kind": "metadata"})
    datasets += d["data"]
    if page >= (d.get("meta") or {}).get("total_pages", 1): break
    page += 1
print(len(datasets), "datasets", flush=True)
dropped = 0
fails = 0   # the download endpoint answered 500 INTERNAL_ERROR for every file on 26 Dec 2026: after 3 failures in a row only metadata is taken
for ds in datasets:
    did = ds["id"]; text = json.dumps(ds, ensure_ascii=False)
    if blocked(text):
        dropped += 1; continue
    base = f"{B}/{did}"
    try:
        body, meta = get_json(f"{API}/datasets/{did}?lang=both")
        if not already_have(done, base + "/_dataset.json"):
            write_file(base + "/_dataset.json", body); record("nogp", f"{did}/_dataset", base + "/_dataset.json", f"{API}/datasets/{did}?lang=both", LIC, {"kind": "metadata"})
        body, res = get_json(f"{API}/datasets/{did}/resources")
        if not already_have(done, base + "/_resources.json"):
            write_file(base + "/_resources.json", body); record("nogp", f"{did}/_resources", base + "/_resources.json", f"{API}/datasets/{did}/resources", LIC, {"kind": "metadata"})
    except Exception as e:
        print("ERROR dataset", did, str(e)[:120], flush=True); continue
    for r in res.get("data", []):
        name = re.sub(r"[^\w.\-]+", "_", r.get("name") or str(r["id"]), flags=re.U).strip("._")[:120]
        rel = f"{base}/{r['id']}-{name}"
        if already_have(done, rel): continue
        if fails >= 3: continue
        if blocked(r.get("name") or ""):
            dropped += 1; continue
        try:
            data, _, _ = fetch(r["download_url"].replace("http://", "https://"), L, timeout=900, tries=1)
            if len(data) > MAX: print("SKIP size", rel, len(data), flush=True); continue
            write_file(rel, data)
            record("nogp", f"resource/{r['id']}", rel, r["download_url"], LIC, {"kind": "dataset-file", "dataset": did, "format": r.get("format"), "title": (ds.get("name") or "")[:200]})
            print(f"saved {rel} ({len(data):,} bytes)", flush=True); fails = 0
        except Exception as e:
            print("ERROR resource", r["id"], str(e)[:120], flush=True); fails += 1
print("done; dropped by the hard block:", dropped, "; downloads stopped after failures:" , fails >= 3, flush=True)
