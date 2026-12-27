# yemen.islam.museum: the ground work, folder by folder

Gathered on 26 and 27 December 2026 by Claude Code (Opus 5.6). Every downloaded file has one line in `manifests/harvest_manifest-<harvester>.jsonl` with its source, address, licence, checksum, size and time. `manifests/harvest_manifest.classified.jsonl` holds all lines together, each with a class of licence. `START-HERE.md` says what is still running.

**Scope (founder, 26 December 2026).** Today's Yemen with Socotra in every era: the first people and farmers, the South Arabian kingdoms, Himyar, the rule of Aksum and Persia, the coming of Islam, the dynasties of Zabid, Sana'a, Ta'izz and Aden, the Zaydi imams, the Ottomans, British Aden and the sultanates, the two republics, unity, and today. Contested history is told with labelled perspectives.

| Folder | What it holds | Made by | Licence | How to use it |
|---|---|---|---|---|
| `index/wikidata/compact.jsonl.gz` | 100,973 items, one line each: names, statements, dates, coordinates, links | `scripts/run/yemen_wikidata.sh` | CC0 | The backbone for facts, never for prose. It still holds items the lists leave out |
| `wikidata/` | The full Wikidata files behind it | `scripts/wikidata.py`, `wikidata_extra.py` | CC0 | Read the compact file instead |
| `index/must-not-miss/` | States, rulers, people, places, buildings, events and works | `scripts/must_not_miss.py yemen` | CC0 | Every row gets a record or a written reason. The order follows fame on Wikipedia: weigh the eras yourself |
| `index/gazetteer/` | 117,556 places | `scripts/gazetteer.py yemen`, `gazetteer_join.py` | CC0 (Wikidata), ODbL (OpenStreetMap) | Skip the 9,783 without a name. Five have wrong coordinates: see the decisions |
| `places/admin-divisions/`, `places/hdx/` | Outlines of the country, governorates and districts; settlements, waterways and cultural places | `scripts/files.py`, `hdx.py` | One licence for each file, in the manifest | Check that Socotra stands as its own governorate before use |
| `places/pleiades`, `awmc`, `al-thurayya`, `natural-earth` | Ancient, early Islamic and modern map layers | copied from the Syria folder, checksums kept | CC BY, ODbL, CC BY, public domain | Ancient places and routes |
| `land/` | Copernicus heights, ESA land cover, HydroATLAS rivers and basins | `scripts/big_files.py`, `tools/dem_margin.py` | Copernicus licence; CC BY 4.0 | Relief, terraces, wadis. Credit DLR and Airbus for the heights |
| `datasets/zenodo/` | 24 records: inscriptions with readings, religion before Islam, Najran, languages, Shibam, earthquakes, the Ottoman divisions | `scripts/zenodo.py yemen` | CC BY 4.0; the Louvre data CC BY-SA 4.0 | The best source of inscriptions as text so far. Many are in Arabic |
| `articles/` | Open articles, still arriving | `scripts/article_pdfs.py yemen` | CC BY or CC BY-SA, read on each page | Cite. Pages under other licences are links only |
| `modern/` | Population, displacement, cholera, food security, storms, World Bank indicators | `scripts/hdx.py`, `files.py` | One licence for each file | Give source and year with each figure |
| `texts/wikisource/` | 208 files: *al-Tijan*, the Himyarite Ode, al-Hammadi, the *Epistle to Yemen*, the Treaty of Taif, the unity agreement, laws, the National Dialogue, resolutions | `scripts/wikisource.py yemen` | CC BY-SA 4.0 for the copy; the text as its page says | Check each text against its source before a quotation |
| `modern/treaties/pa-x/`, `modern/law/` | Peace agreements; the constitution of 1991 as changed until 2015, and the draft of 2015; the agreement on the transition of 2011 | `scripts/files.py yemen-docs` | Read and cite only | The agreements name parties of the wars: screen what you take |
| `met-open-access/`, `cleveland-open-access/`, `museums/` | Objects. Pictures were saved for the Met (37) and Cleveland (2) only | the museum scripts, `scripts/run/yemen-open-museums-*.sh` | CC0 mostly; one licence for each line | `withdrawn-not-yemen.jsonl` in each folder lists false matches |
| `periods/periodo/` | Definitions of periods with their sources | `scripts/files.py` | CC0 | Names and dates of the eras |
| `scripts-and-languages/` | Typefaces and Unicode charts | copied from the Syria folder | OFL; Unicode terms | The South Arabian and Arabic scripts. There is no Hebrew face yet |
| `scripts/countries/yemen-*` | The lists: 68 books, 117 Commons sets, 54 articles, 24 Zenodo records, land files | written by hand | — | Add to a list, then run its script again |
| `sources-raw/` | Decisions, leads, the check of the archive.org scans | the ground work | — | Read `decisions.md` first |

Not taken, with the reasons: `sources-raw/decisions.md`, points 12 to 19.
