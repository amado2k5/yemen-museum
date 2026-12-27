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
- Museums: the Metropolitan Museum, the Walters, Cleveland, Chicago, Penn, Minneapolis, the Rijksmuseum, Wellcome and the Smithsonian are done. 17 open articles are saved.
- Laws and agreements: the constitution of 1991 (as changed until 2015) and the draft of 2015, the Treaty of Taif of 1934, the unity agreement of 1990, the pledge of 1994, the Gulf initiative and the agreement on the transition of 2011, the National Dialogue of 2014, the Riyadh declaration of 2015, and the peace agreements of the PA-X database.
- Texts of Wikisource: 208 files, among them *al-Tijan*, the Himyarite Ode of Nashwan, al-Hammadi on the Batinis, and Maimonides' *Epistle to Yemen*.

**Not ready**

- Books: 68 are on the list (2.5 GB). None has arrived.
- Pictures from Wikimedia Commons: 117 sets are on the list. None has arrived.
- 37 other articles stay links.
- Text recognition (OCR): not started. It needs the books.
- Inscriptions: the request asks for at least 30 with text. About 20 are in hand.
- Missing: most papers of the United Nations and the census tables.

## Jobs

Each job can be started again: it skips what its manifest already holds. The queues of all countries lie on the Mac's own disk, in `~/.cache/ground-work-lanes/`, each with a log.

| Job | Queue | Its place |
|---|---|---|
| Books, then their index | `lane.sh books` | after Indonesia and Pakistan |
| Commons pictures, then the picture check | `lane2.sh commons-b` | after Pakistan |

One download at a time from archive.org, two Commons jobs and two OCR workers at most on the whole Mac.

## When the jobs have ended

1. Look at the pictures: no picture of the war, no dead or wounded, no human remains.
2. Queue the Arabic books for OCR.
3. Run `scripts/manifest_index.py yemen`, `scripts/classify_manifest.py` and `scripts/groundwork_summary.py`.
4. If the check lists were built again, repeat the safety reading before anything becomes public.
