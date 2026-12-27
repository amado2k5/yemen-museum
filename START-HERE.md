# yemen.islam.museum: start here

This is the ground work for the museum of Yemen: the sources, the lists and the notes a builder needs. The museum itself is built from the work orders in `docs/work-orders/` of `amado2k5/yemen-museum`.

**Where things live.** The working folder is `/Volumes/LaCie/yemen-museum-raw`. Git holds the scripts, the source lists, the check lists, the manifests and these notes. Books, pictures, data and large indexes stay on the drive. Set `MUSEUM_RAW=/Volumes/LaCie/yemen-museum-raw` before you run a script.

## Read in this order

1. `sources-raw/decisions.md`: what was decided while gathering, the traps, and what may not be shown.
2. `GROUNDWORK.md`: every folder with its source, script, licence and use.
3. `groundwork-summary.json`: the counts on the disk. Run `python3 scripts/groundwork_summary.py` for fresh ones.
4. `sources-raw/gemini-leads-2026-12-27.md`: leads to check. They are never a source.

## State on 27 December 2026, about 04:40 UTC

**Ready**

- Wikidata: 100,990 items in `index/wikidata/compact.jsonl.gz`.
- Check lists in `index/must-not-miss/`: 66 states and dynasties (19 with rulers, 926 ruler rows), 1,439 people, 1,000 places (999 in Git: decision 6), 800 buildings and sites, 150 events (repaired on 27 December: whole kinds of event were missing; see the end of `sources-raw/decisions.md`), 46 works. 87 rows were left out by the hard block.
- Places: 117,556 in `index/gazetteer/`; 84,930 have coordinates and 107,041 an Arabic name.
- Land: heights, land cover, rivers and basins. Outlines of the country, governorates and districts.
- Open data on Zenodo: 24 records, most of them articles on inscriptions, languages and Shibam.
- Modern: population, displacement, cholera, food security and storm data, and the World Bank's indicators.
- Museums: the Metropolitan Museum, the Walters, Cleveland, Chicago, Penn, Minneapolis, the Rijksmuseum and Wellcome are done.

**Not ready**

- Books: 68 are on the list (2.5 GB). None has arrived.
- Pictures from Wikimedia Commons: 117 sets are on the list. None has arrived.
- Smithsonian and open articles: still running.
- Text recognition (OCR): not started. It needs the books.
- Inscriptions: the request asks for at least 30 with text. About 20 are in hand.
- United Nations papers, treaties, constitutions and census tables: not gathered.

## Jobs

Each job can be started again: it skips what its manifest already holds. First check that it is not running (`ps -p <pid>`).

| Job | Pid | Log | Start again |
|---|---|---|---|
| Smithsonian, then the picture check | 57375 (21429) | `logs/smithsonian.log` | `scripts/run/yemen-open-museums-C.sh` |
| Open articles | 61703 | `logs/articles.log` | `HARVEST_MANIFEST=articles python3 -u scripts/article_pdfs.py yemen` |
| Books, then their index | 79460, waits for Pakistan's books (97217) | `logs/books-waiter.log`, `logs/books.log` | `scripts/run/yemen_books_after_pakistan.sh <pid to wait for>` |
| Commons pictures, then the picture check | 79470, waits for Pakistan's pictures (84091) | `logs/commons-waiter.log`, `logs/commons.log` | `scripts/run/yemen_commons_after_pakistan.sh <pid to wait for>` |

One download at a time from archive.org, two Commons jobs and two OCR workers at most on the whole Mac.

## When the jobs have ended

1. Look at the pictures: no picture of the war, no dead or wounded, no human remains.
2. Queue the Arabic books for OCR.
3. Run `scripts/manifest_index.py yemen`, `scripts/classify_manifest.py` and `scripts/groundwork_summary.py`.
4. If the check lists were built again, repeat the safety reading before anything becomes public.
