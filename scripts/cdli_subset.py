"""A country subset of the CDLI catalogue and ATF texts, cut from another country's read-only copy of cdli-gh/data
(Syria ground work, 26 December 2026; Iraq's copy at /Volumes/LaCie/iraq-museum-raw/texts/cdli, never written to).

  HARVEST_MANIFEST=texts-cdli python3 -u scripts/cdli_subset.py syria /Volumes/LaCie/iraq-museum-raw/texts/cdli

Rows are kept when their provenience is in the country's hand-made list (PROVENIENCES below, exact strings as CDLI
writes them). Files: texts/cdli/<country>/cdli_cat_<country>.csv, cdliatf_<country>.atf (the ATF blocks of those
P-numbers) and _proveniences.json. Licence: read-only, as for the full copy (CDLI states no open licence).
"""
import csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, record, write_file

LIC = ("read-only: CDLI terms of use allow free copying and re-use of text data 'according to common and fair academic "
       "practice' with citation; no open licence is stated (images are non-commercial). Read and cite; do not republish wholesale")
# Sites in today's Syria. Left out as uncertain or outside Syria: Alalakh and Tell Ta'yinat (Turkey), Tell al-Hawa, Tell
# Abta and Tell Jidr (Iraq), Tell Basher, Tell Sabaa, Tell Abu Hajar, Tell Kar, Kian (Tell Shmid), "Hamat (mod. uncertain)".
PROVENIENCES = {"syria": [
    "Mari (mod. Tell Hariri)", "Mari (mod. Tell Hariri) ?", "Ebla (mod. Tell Mardikh)", "Ugarit (mod. Ras Shamra)",
    "Ugarit (mod. Ras Shamra) ?", "Emar (mod. Tell Meskene)", "Emar (mod. Tell Meskene) ?", "Emar? (mod. Tell Meskene?)",
    "Dur-Katlimmu (mod. Tall Shekh Hamad)", "Šubat-Enlil (mod. Leilan)", "Šubat-Enlil (mod. Leilan) ?",
    "Tuttul (mod. Tell Bi'a)", "Ašnakkum (mod. Chagar Bazar)", "Chagar Bazar", "uncertain (mod. Beydar)",
    "Nagar (mod. Tell Brak)", "Nagar (mod. Tell Brak) ?", "Nagar (mod. Tell Brak), ", "Terqa (mod. Ashara)",
    "Terqa (mod. Ashara) ?", "Guzana (mod. Tell Halaf)", "Ekalte (mod. Tell Munbaqa)", "Ḫarbe (mod. Tell Chuera)",
    "uncertain (mod. Ras Ibn Hani)", "Burmarina (mod. Tell Shiukh Fawqani)", "Urkesh (mod. Tell Mozan)",
    "Til Barsip (mod. Tell Ahmar)", "uncertain (mod. Abu Halawa)", "Hamath (mod. Hama)", "Hamath (mod. Hama) ",
    "Uncertain (Mod. Tell Sabi Abyad)", "uncertain (mod. Tell Fakhariyah)", "uncertain (mod. Hadidi)",
    "Tabetu (mod. Tell Taban)", "uncertain (mod. Tell Taban)", "Ḫadatu (mod. Arslan Tash)", "Kahat (mod. Tell Barri)",
    "Šaddikanni (mod. Tell Ajaja)", "uncertain (mod. Tell Ghdairife)", "uncertain (mod. Tell Hammam et-Turkman)",
    "uncertain (mod. Tell Sweyhat)", "uncertain (mod. Tell Fray)", "uncertain (mod. Tell Sukas)"]}


def main():
    country, src = sys.argv[1], sys.argv[2]
    keep = set(PROVENIENCES[country]); csv.field_size_limit(10 ** 9)
    out = f"texts/cdli/{country}"; os.makedirs(os.path.join(ROOT, out), exist_ok=True)
    ids, counts = set(), {}
    cat_rel = f"{out}/cdli_cat_{country}.csv"
    with open(os.path.join(src, "cdli_cat.csv"), encoding="utf8", errors="replace", newline="") as f, \
         open(os.path.join(ROOT, cat_rel), "w", encoding="utf8", newline="") as g:
        r = csv.DictReader(f); w = csv.DictWriter(g, fieldnames=r.fieldnames); w.writeheader()
        for row in r:
            p = row.get("provenience", "")
            if p in keep:
                w.writerow(row); counts[p] = counts.get(p, 0) + 1
                pid = (row.get("id_text") or row.get("id") or "").strip()
                if pid: ids.add("P" + pid.lstrip("P").zfill(6))
    atf_rel = f"{out}/cdliatf_{country}.atf"; n_atf = 0
    with open(os.path.join(src, "cdliatf_unblocked.atf"), encoding="utf8", errors="replace") as f, \
         open(os.path.join(ROOT, atf_rel), "w", encoding="utf8") as g:
        on = False
        for line in f:
            if line.startswith("&"):
                m = re.match(r"&(P\d+)", line); on = bool(m and m.group(1) in ids); n_atf += on
            if on: g.write(line)
    base = "https://github.com/cdli-gh/data (copy in " + src + ")"
    record("cdli", f"cdli_cat_{country}.csv", cat_rel, base, LIC, {"kind": "catalogue-subset", "rows": sum(counts.values()), "copied_from": src})
    record("cdli", f"cdliatf_{country}.atf", atf_rel, base, LIC, {"kind": "atf-subset", "texts": n_atf, "copied_from": src})
    meta = {"note": f"{country.title()} subset of CDLI (cdli-gh/data, last updated August 2022), cut from {src}: catalogue rows whose "
            "provenience is a site in today's Syria, by a hand-made list of CDLI provenience strings. Read-only: CDLI states no open licence.",
            "rows": sum(counts.values()), "atf_texts": n_atf, "proveniences": sorted(counts.items(), key=lambda x: -x[1])}
    write_file(f"{out}/_proveniences.json", json.dumps(meta, ensure_ascii=False, indent=1).encode())
    record("cdli", "_proveniences.json", f"{out}/_proveniences.json", base, "CC0 1.0 (list compiled by islam.museum)", {"kind": "metadata"})
    print(sum(counts.values()), "catalogue rows,", n_atf, "ATF texts,", len(counts), "proveniences", flush=True)


if __name__ == "__main__":
    main()
