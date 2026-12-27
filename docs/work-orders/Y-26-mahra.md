# Y-26 · The height Mahra

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `schema/areas.json`, `ingest/places.json` and `ingest/order.json` with the other heights when it repairs a record, and `site/addresses.lock` with all (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 5 to 12 accounts of places. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “Mahra” tells the far eastern coast and its desert, whose people speak a language of their own beside Arabic. It is short where the sources are short, and says so.

## Read

- “A height”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.0 (“The craft of each land”), 2.3, 2.4, 2.10, 2.11 and 4.1.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `area/mahra` of `schema/areas.json`; the places, monuments, events and routes whose height it is; `docs/work-orders/heights-of-the-districts.md` of Y-02.
- **Sources, in the order in which they are opened:** the articles on al-Mahra, al-Ghaydah, Qishn, Sayhut, the Mahra Sultanate and Mehri; Miles 1919, `countriestribeso01mileuoft`; the open studies on Mehri that the ground work gathers; the Gazetteer of Arabia, 1917, by page. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- The number of records of this height was not known on 26 December 2026, because the harvest had not begun: Y-09 writes it into `docs/work-orders/missing.md`.
- **Example:** `content/en/place/zabid.md` for a town; `data/area/schema-00.jsonl` for the record of a height.
- **Files that this order writes:** `content/en/area/mahra.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-26-mahra` from `main`. List the records of the height by class, era and importance.
2. **The text of the height,** as “A height”, step 1, says, under the headings “The land”, “Water”, “Crops and houses” and what this height needs beside them. It must tell, each with a source: the coast, the monsoon's fog at Hawf and the desert behind; fishing, camels and frankincense; al-Ghaydah, Qishn and Sayhut; the Mahra Sultanate and its tie to Socotra in one line; Mehri, who speaks it and where, by a study; the border agreed with Oman in 1992 in one line with the link; what no source has told the museum yet.
3. **The languages,** with a cited count and its year where a source has one: Mehri Q13361, Hobyot Q33299, Arabic.
4. **Towns and nature that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): al-Ghaydah Q310626, Qishn Q280123, the district of Sayhut Q1656398.
5. **Sites and buildings that must have a page:** the Mahra Sultanate Q1885093 as a state. A name that has no record gets a row in `docs/work-orders/QUESTIONS.md` with its Q number and the reason; one row may hold several.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: places and routes. The account of a monument belongs to its era.
7. **The craft that closes a terrace on these pages:** a plain rule and no craft, as the design decided for this height.
8. **The pages of the eras** at `/height/mahra/<era>/`: open each that the build made. An era without a record on this height has no page: it reads “no record yet” and is no link. Compare ten records with their sources for the right height and era. A wrong one is repaired as “A repair of a record” of this folder's README says: the row in the settings file, the import, and the changed records in the same pull request.
9. Build, and look at `/height/mahra/`: the metres stand at the head, “climb” and “down” lead to the neighbours that `schema/areas.json` names: Hadramawt to the west, Oman beyond the border. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No account of a place retells an event under a frame. One dated line, and the link once the framed page is read. No sentence says who holds the place today, and none says that a road is open or safe.
- Mehri is a language: never “dialect”.
- The people of al-Mahra tell of themselves on their own page (Y-30c); nothing here speaks for them.
- Foreign forces in al-Mahra since 2017 belong to Y-52a, by a UN document alone.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- fewer than ten places have a second source: say what is missing, and ask `ground-work` for it;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 500-800 content/en/area/mahra.md` | 500 to 800; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 8/2 content/en/area/mahra.md` | 8 citations or more, from 2 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-26`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-26`, after the build | 0 without a page and without a row in `docs/work-orders/QUESTIONS.md` |
| `test -f dist/height/mahra/index.html && echo there` | there |
| `git diff --stat main -- ingest/places.json schema/record-fixes.json data` | empty, or the rows of the repair and the records that they changed |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words and citations of the page; accounts written; records whose height or era was repaired, as a number by importer.
