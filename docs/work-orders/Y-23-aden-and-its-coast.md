# Y-23 · The height Aden and its coast

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `schema/areas.json`, `ingest/places.json` and `ingest/order.json` with the other heights when it repairs a record, and `site/addresses.lock` with all (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 12 to 25 accounts of places. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “Aden and its coast” tells a town in a dead volcano and the coast east and west of it. It is the harbour of many peoples, and it has been one for two thousand years.

## Read

- “A height”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.0 (“The craft of each land”), 2.3, 2.4, 2.10, 2.11 and 4.1.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `area/aden-and-its-coast` of `schema/areas.json`; the places, monuments, events and routes whose height it is; `docs/work-orders/heights-of-the-districts.md` of Y-02.
- **Sources, in the order in which they are opened:** the Periplus in the English of Schoff 1912; Umara in the English of Kay 1892; Playfair's history of Aden, 1859, when the ground work has it; the articles on Aden, the cisterns, Sira, Lahij, Abyan and Zinjibar, for old history only; Gavin 1975, `adenunderbritish0000gavi`, read and cited. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- The number of records of this height was not known on 26 December 2026, because the harvest had not begun: Y-09 writes it into `docs/work-orders/missing.md`.
- **Example:** `content/en/place/zabid.md` for a town; `data/area/schema-00.jsonl` for the record of a height.
- **Files that this order writes:** `content/en/area/aden-and-its-coast.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-23-aden-and-its-coast` from `main`. List the records of the height by class, era and importance.
2. **The text of the height,** as “A height”, step 1, says, under the headings “The land”, “Water”, “Crops and houses” and what this height needs beside them. It must tell, each with a source: the crater, the harbour and the lack of water; the cisterns of Tawila and what is not known of their age; Aden in the Periplus and in the letters of the merchants of the twelfth century; Sira; the delta of Lahij and of Abyan with their cotton and gardens; Zinjibar; Perim and the strait; the harbour of 1839 to 1967 in one line; the peoples who lived here together: Arabs, Somalis, Indians, Jews, Parsis.
3. **The languages,** with a cited count and its year where a source has one: Arabic, with the name of the local form that a study gives of Aden, in which words of many harbours stand.
4. **Towns and nature that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Aden Q131694, Lahij Q249175, Zinjibar Q204391, Bab al-Mandab Q83318, Perim Q1160017.
5. **Sites and buildings that must have a page:** the Sira Fortress Q1527588, the Cisterns of Tawila Q5122310, Bir Ali Q2904319. A name that has no record gets a row in `docs/work-orders/QUESTIONS.md` with its Q number and the reason; one row may hold several.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: places and routes. The account of a monument belongs to its era.
7. **The craft that closes a terrace on these pages:** a plain rule. If the pictures of Y-06 and an open study show how houses are built here, write the craft in one sentence with its source as a question for the design into `docs/work-orders/QUESTIONS.md`; draw nothing new.
8. **The pages of the eras** at `/height/aden-and-its-coast/<era>/`: open each that the build made. An era without a record on this height has no page: it reads “no record yet” and is no link. Compare ten records with their sources for the right height and era. A wrong one is repaired as “A repair of a record” of this folder's README says: the row in the settings file, the import, and the changed records in the same pull request.
9. Build, and look at `/height/aden-and-its-coast/`: the metres stand at the head, “climb” and “down” lead to the neighbours that `schema/areas.json` names: the highlands above, the sea below. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No account of a place retells an event under a frame. One dated line, and the link once the framed page is read. No sentence says who holds the place today, and none says that a road is open or safe.
- British rule, the armed struggle and slavery belong to Y-50a, January 1986 to Y-50b, the armed groups of Abyan to Y-52b.
- “Crater” is the name of the quarter; nobody is “native” in the museum's voice.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the cisterns are given two ages by two scholars: both stand;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 500-800 content/en/area/aden-and-its-coast.md` | 500 to 800; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 8/2 content/en/area/aden-and-its-coast.md` | 8 citations or more, from 2 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-23`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-23`, after the build | 0 without a page and without a row in `docs/work-orders/QUESTIONS.md` |
| `test -f dist/height/aden-and-its-coast/index.html && echo there` | there |
| `git diff --stat main -- ingest/places.json schema/record-fixes.json data` | empty, or the rows of the repair and the records that they changed |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words and citations of the page; accounts written; records whose height or era was repaired, as a number by importer.
