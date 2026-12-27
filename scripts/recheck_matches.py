"""Re-run the country test on records already saved (after the test was sharpened), and withdraw the ones that now fail.

  HARVEST_MANIFEST=recheck python3 scripts/recheck_matches.py turkey met cleveland aic walters

For each source: reads the saved metadata, re-tests it with openmuseum.country_match (the same fields as the harvester),
deletes the metadata and image files of a record that fails, appends a "withdrawn": true line for each deleted file to
the manifest, and adds the record to the source's withdrawn-not-<country>.jsonl (so a rerun of the harvester skips it).
Run it only when the source's harvester is not running.
"""
import json, os, re, sys
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, MANIFEST, _lock, manifest_files
from openmuseum import country_match

country = sys.argv[1]
now = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def withdraw(source, rels, reason):
    n = 0
    for rel in rels:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p): continue
        os.remove(p); n += 1
        with _lock, open(MANIFEST, "a", encoding="utf8") as f:
            f.write(json.dumps({"source": source, "source_id": os.path.basename(rel).split(".")[0].split("-")[0], "local_path": rel, "source_url": "",
                                "license": "", "license_class": "withdrawn", "sha256": None, "file_size_bytes": 0, "withdrawn": True,
                                "reason": f"failed the sharpened {country} test on re-check ({reason}); file deleted", "timestamp_utc": now()}) + "\n")
    return n


def files_of(prefix_dir, rid):
    d = os.path.join(ROOT, prefix_dir)
    return [os.path.relpath(os.path.join(d, n), ROOT) for n in (os.listdir(d) if os.path.isdir(d) else [])
            if not n.startswith("._") and (n.split(".")[0] == str(rid) or n.split(".")[0].split("-")[0] == str(rid))]


def si_match(r):
    """The same fields as smithsonian.interesting()."""
    c = r.get("content") or {}
    ist = c.get("indexedStructured") or {}; ft = c.get("freetext") if isinstance(c.get("freetext"), dict) else {}
    lab = lambda xs: [x.get("content") if isinstance(x, dict) else x for x in xs or []]
    geo = [v.get("content") if isinstance(v, dict) else v for g in ist.get("geoLocation") or [] if isinstance(g, dict) for v in g.values()]
    title = ((c.get("descriptiveNonRepeating") or {}).get("title") or {}).get("content")
    return country_match(country, place=lab(ist.get("place")) + geo + lab(ft.get("place")) + lab(ft.get("geoLocation")),
                         culture=lab(ist.get("culture")) + lab(ft.get("culture")), title=[title],
                         text=lab(ist.get("topic")) + lab(ft.get("notes"))[:3] + lab(ft.get("objectType"))), title


def recheck_si(out):
    from common import sha256_file, record
    base = os.path.join(ROOT, "museums", "smithsonian")
    for unit in sorted(os.listdir(base)):
        p = os.path.join(base, unit, "records.jsonl")
        if unit.startswith("._") or not os.path.exists(p): continue
        keep, gone, changed = [], [], [0]
        for line in open(p, encoding="utf8"):
            if not line.strip(): continue
            r = json.loads(line); out["checked"] += 1
            mt, title = si_match(r)
            if mt["keep"]:
                old_m = r.get("_match")
                r["_match"] = {k: v for k, v in mt.items() if k != "keep"}
                from openmuseum import withhold_extra   # the Iraq flags (human_remains, image_withheld), as smithsonian.interesting() sets them
                c = r.get("content") or {}; ft = c.get("freetext") if isinstance(c.get("freetext"), dict) else {}
                lab = lambda xs: [x.get("content") if isinstance(x, dict) else x for x in xs or []]
                notes = " ".join(str(x) for x in lab(ft.get("notes"))[:3] if x)
                r["_match"].update(withhold_extra(country, title or "", notes, " ".join(str(x) for x in lab(ft.get("objectType")) if x)))
                if r["_match"] != old_m: changed[0] += 1
                keep.append(json.dumps(r, ensure_ascii=False))
            else: gone.append({"id": r.get("id"), "title": title, "reason": mt["reason"], "terms": mt["terms"], "rechecked": now()})
        if not gone and not changed[0]: continue
        tmp = p + ".part"
        with open(tmp, "w", encoding="utf8") as f: f.write("\n".join(keep) + "\n")
        os.replace(tmp, p)
        rel = os.path.relpath(p, ROOT)
        record("smithsonian", unit, rel, f"https://smithsonian-open-access.s3-us-west-2.amazonaws.com/metadata/edan/{unit}/index.txt",
               "CC0 1.0 (Smithsonian Open Access, metadata_usage.access=CC0)",
               {"kind": "metadata", "records": len(keep), "rechecked": f"{len(gone)} records withdrawn by the sharpened {country} test; {changed[0]} match blocks updated"})
        with open(os.path.join(base, unit, f"withdrawn-not-{country}.jsonl"), "a", encoding="utf8") as f:
            for g in gone: f.write(json.dumps(g, ensure_ascii=False) + "\n")
        out["withdrawn_records"] += len(gone)
        print(unit, "kept", len(keep), "withdrawn", len(gone), "updated", changed[0], flush=True)
    print(json.dumps(out), flush=True)


def run(source):
    out = {"source": source, "checked": 0, "withdrawn_records": 0, "files_deleted": 0}
    if source == "met":
        import met; met.COUNTRY = country
        mdir, idir, wd = "met-open-access/metadata", "met-open-access/images", f"met-open-access/withdrawn-not-{country}.jsonl"
        test = lambda d: (met.match_of(d), d.get("title"), d.get("objectID"))
    elif source == "cleveland":
        mdir, idir, wd = "cleveland-open-access/metadata", "cleveland-open-access/images", f"cleveland-open-access/withdrawn-not-{country}.jsonl"
        test = lambda r: (country_match(country, place=[r.get("find_spot")], culture=r.get("culture") or [], title=[r.get("title")],
                                        text=[r.get("description"), r.get("type"), r.get("technique")]), r.get("title"), r.get("id"))
    elif source == "aic":
        mdir, idir, wd = "museums/aic/metadata", "museums/aic/images", f"museums/aic/withdrawn-not-{country}.jsonl"
        test = lambda o: (country_match(country, place=[o.get("place_of_origin")], culture=[o.get("style_title")], title=[o.get("title")]), o.get("title"), o.get("id"))
    elif source == "walters":
        mdir, idir, wd = "museums/walters/metadata", "museums/walters/images", f"museums/walters/withdrawn-not-{country}.jsonl"
        def test(b):
            a = b["object"]
            return (country_match(country, culture=[a.get("Culture"), a.get("Period"), a.get("Dynasty"), a.get("Reign"), a.get("Style")],
                                  title=[a.get("Title")], text=[a.get("Keywords"), a.get("Description"), a.get("ObjectName")]), a.get("Title"), a.get("ObjectID"))
    elif source == "smithsonian":   # records.jsonl per unit: rewrite it without the failing records, with a new manifest line
        return recheck_si(out)
    else:
        sys.exit(f"unknown source {source}")
    d = os.path.join(ROOT, mdir)
    for name in sorted(os.listdir(d)):
        if name.startswith("._") or not name.endswith(".json"): continue
        rec = json.load(open(os.path.join(d, name), encoding="utf8")); out["checked"] += 1
        mt, title, rid = test(rec)
        if mt is None or mt["keep"]: continue
        rid = name[:-5]
        out["files_deleted"] += withdraw(source, [f"{mdir}/{name}"] + files_of(idir, rid), mt["reason"])
        out["withdrawn_records"] += 1
        with open(os.path.join(ROOT, wd), "a", encoding="utf8") as f:
            f.write(json.dumps({"id": int(rid) if rid.isdigit() else rid, "title": title, "reason": mt["reason"], "terms": mt["terms"],
                                "rechecked": now()}, ensure_ascii=False) + "\n")
    print(json.dumps(out), flush=True)


for s in sys.argv[2:]: run(s)
