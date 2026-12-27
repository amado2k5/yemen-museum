# Y-09 · Flags, gaps, and the sharing out of the accounts

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-03; Y-04; Y-05; Y-06; Y-07; Y-08 |
| May run beside | Y-09a, which touches no record; no other: it reads every record |
| Model | Sonnet; the second reader Opus |
| Size | every record of `data/`, counted with `wc -l data/*/*.jsonl`; estimated 10,000 to 40,000 after Y-04. The slice has 24 records by hand |
| Second reader | yes: every record that is flagged never shown, human remains, modern dead or contested, and a sample of 200 that were not flagged |

## Goal

Every record carries the flags that protect it, before anybody writes about it. The museum knows what it lacks, and each later order knows exactly which records are its own to tell.

## Read

- The engine's `docs/engineering/03-data-and-ingest.md`, sections 6 and 7; `docs/engineering/08-editorial-method.md`, sections 6, 7 and 11.
- `docs/engineering/05-editorial-frames.md`, sections 2, 3 and 6.
- “The look at a picture”, “A repair of a record” and “How the accounts are shared out” of this folder's README.

## Inputs

- `data/`, `ingest/reports/`, `schema/flags.lock.json`, `contested` of `ingest/places.json` and `ingest/wikidata.json`, `schema/living.json`, and the lists of `index/must-not-miss/`.
- Files to write: `docs/work-orders/accounts.md`, `ingest/reports/missing.json`, `docs/work-orders/missing.md`, `schema/record-fixes.json`.
- Example of a record that carries a frame: `topic/rasulid-sultans-and-the-schools-of-zabid` in `data/topic/selected-first-00.jsonl`, with its frame in `schema/perspectives.json`.

## Steps

1. Run the whole import once more with every step, and `node .engine/bin/museum.ts flags:lock`; commit `schema/flags.lock.json`.
2. List every flag with its number, and every flagged record by class. The second reader reads each of these records against its sources.
3. For each row of the frames, section 2, find the records that it covers, and look that each has `contested` or its frame: persons, events, places, monuments, groups. What is missing goes into `contested` of `ingest/places.json` (a place) or of `ingest/wikidata.json` (a person, an event, a state, a work, a group), or as `"flags":["contested"]` into the list of a record by hand; then the import runs again. `schema/caution.json` leaves people out and flags nobody: it is not touched.
4. **North and south between 1962 and 1967.** A record of the south with a year from 26 September 1962 to 30 November 1967 falls into “Two republics”, because that era is the shorter one. List these records: their place lies in the governorates Aden, Lahij, Abyan, Al Dali', Shabwa, Hadramawt, Al Mahra or Socotra, or their state is the Colony of Aden, the Aden Protectorate, the Federation or the Protectorate of South Arabia. Give each the edge `in_period` to `period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south` by a row of `rels` in `schema/record-fixes.json`, with the source of its place or state.
5. Read 200 records that have no flag, chosen as every n-th over all classes, and look for a prophet, a Companion, remains, the modern dead, a tie to a blocked organisation, and a living private person. A record that should not be there is said to the lead by “Ask the ground work”, never in the repository.
6. Every picture that waits gets its look, and the import and the packing run again.
7. Write `docs/work-orders/accounts.md` as “How the accounts are shared out” says: one table with the columns record (the id between backticks), label, class, era, height, importance, order. The order is the last column, and nothing else stands in it: the proof of each later order reads it. One order for each record. A record of two eras goes to the era of its beginning, a record of two heights to the first in the fixed order.
8. Write `docs/work-orders/missing.md` from `ingest/reports/missing.json`: for each class, how many records have no date, place, picture, licence or second source; for each era and each height, how many records there are, and for each era from 1839 to 1990 how many of the north and how many of the south; how many rows of each list of `index/must-not-miss/` have no record: one count for each list, without a name or a reason. Send it to `ground-work` as one request, with what is still open of the list “What the orders of Yemen need”.
9. Second reader, repair in the settings, import again, check, build.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No protective flag is taken out of `schema/flags.lock.json`, `contested` least of all: a framed page needs its frame and its readers. A flag that seems wrong is a row in `docs/work-orders/QUESTIONS.md` with the id of the record.
- The reports name no private person and no id of a private list.
- If the south or the north has less than a third of the records of an era from 1839 to 1990, say so in `docs/work-orders/missing.md` and ask for more on that side.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a record carries a flag that no rule explains;
- an era or a height has fewer than 20 record pages (`floors.chapter_pages`): name the class that is missing and the source that could fill it.

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-09-reader.md 200` | one row for each flagged record and for 200 others, by id; 0 open |
| `python3 -I docs/work-orders/proof.py accounts all` | no record twice, no order that this folder lacks, the number for each order; the records of importance 1 without a row are eras, heights, sources and records under a frame: name any other |
| `node .engine/bin/museum.ts ingest --on <today>` a second time, then `git status --short` | no new change |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |
| `node .engine/bin/museum.ts private:check` | 0 |

## Hand back

“Hand back, in every order” of this folder's README. Also: the table of flags; the table of records by era and height; the table of accounts by order: it is the size of each order of group B.
