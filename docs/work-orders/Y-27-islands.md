# Y-27 · The height the islands

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `schema/areas.json`, `ingest/places.json` and `ingest/order.json` with the other heights when it repairs a record, and `site/addresses.lock` with all (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 8 to 18 accounts of places. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “The islands” tells Socotra and its neighbours in the ocean and the small islands of the Red Sea. A reader learns what grows there, who lives there, and that people live there and not only trees.

## Read

- “A height”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.0 (“The craft of each land”), 2.3, 2.4, 2.10, 2.11 and 4.1.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `area/islands` of `schema/areas.json`; the places, monuments, events and routes whose height it is; `docs/work-orders/heights-of-the-districts.md` of Y-02.
- **Sources, in the order in which they are opened:** the articles on Socotra, Hadibu, Abd al Kuri, the Hoq Cave, Kamaran, Zuqar and Hanish; Bent 1900, `southernarabia00bentuoft`; Moser 1918, `nationalgeograp331918nati`; the open studies on the plants and on Soqotri that the ground work gathers; the Periplus on the island. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- The number of records of this height was not known on 26 December 2026, because the harvest had not begun: Y-09 writes it into `docs/work-orders/missing.md`.
- **Example:** `content/en/place/zabid.md` for a town; `data/area/schema-00.jsonl` for the record of a height.
- **Files that this order writes:** `content/en/area/islands.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-27-islands` from `main`. List the records of the height by class, era and importance.
2. **The text of the height,** as “A height”, step 1, says, under the headings “The land”, “Water”, “Crops and houses” and what this height needs beside them. It must tell, each with a source: Socotra's mountains, plains and winds, with metres; the dragon's blood tree and other plants found nowhere else, with how many and who counted; goats, dates, fishing and pearls; the texts in the Hoq Cave, in many scripts; Christians on the island in the travellers' books; its tie to Mahra; Abd al Kuri; Kamaran and its quarantine; Zuqar and Hanish with the award of 1998 in one line; Perim lies with Aden or here, as Y-02 decided.
3. **The languages,** with a cited count and its year where a source has one: Soqotri Q13283, Arabic.
4. **Towns and nature that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Socotra Q82859, Hadibu Q1015916, Abd al Kuri Q307268, Kamaran Q1320260, Zuqar Q230265, the Hanish Islands Q1417843, the dragon's blood tree Q133560.
5. **Sites and buildings that must have a page:** the Hoq Cave Q107288451. A name that has no record gets a row in `docs/work-orders/QUESTIONS.md` with its Q number and the reason; one row may hold several.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: places and routes. The account of a monument belongs to its era.
7. **The craft that closes a terrace on these pages:** a plain rule and no craft, as the design decided for this height.
8. **The pages of the eras** at `/height/islands/<era>/`: open each that the build made. An era without a record on this height has no page: it reads “no record yet” and is no link. Compare ten records with their sources for the right height and era. A wrong one is repaired as “A repair of a record” of this folder's README says: the row in the settings file, the import, and the changed records in the same pull request.
9. Build, and look at `/height/islands/`: the metres stand at the head, “climb” and “down” lead to the neighbours that `schema/areas.json` names: the sea on every side. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No account of a place retells an event under a frame. One dated line, and the link once the framed page is read. No sentence says who holds the place today, and none says that a road is open or safe.
- The islands of the Red Sea and their awards belong to Y-51. No page says whose an island “really” is.
- The people of Socotra tell of themselves on their own page (Y-30c).
- “Alien”, “lost world” and “untouched” are words of visitors.
- Who holds or runs the island since 2018 is told by Y-52a, from a UN document alone.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a tree or an animal has two scientific names by two lists: the newer list with its year stands;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 500-800 content/en/area/islands.md` | 500 to 800; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 8/2 content/en/area/islands.md` | 8 citations or more, from 2 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-27`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-27`, after the build | 0 without a page and without a row in `docs/work-orders/QUESTIONS.md` |
| `test -f dist/height/islands/index.html && echo there` | there |
| `git diff --stat main -- ingest/places.json schema/record-fixes.json data` | empty, or the rows of the repair and the records that they changed |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words and citations of the page; accounts written; records whose height or era was repaired, as a number by importer.
