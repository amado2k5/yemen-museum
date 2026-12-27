# Y-20 · The height the Tihama

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `schema/areas.json`, `ingest/places.json` and `ingest/order.json` with the other heights when it repairs a record, and `site/addresses.lock` with all (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 12 to 30 accounts of places. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “The Tihama” tells the hot plain between the Red Sea and the mountains, with its towns, its water and its houses of brick and reed. A visitor from here finds the home town with its own name.

## Read

- “A height”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.0 (“The craft of each land”), 2.3, 2.4, 2.10, 2.11 and 4.1.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `area/tihama` of `schema/areas.json`; the places, monuments, events and routes whose height it is; `docs/work-orders/heights-of-the-districts.md` of Y-02.
- **Sources, in the order in which they are opened:** Umara in the English of Kay 1892, `yamanitsearlymed00umar`; Niebuhr in the English of Heron, 1792, by page; the articles on the Tihamah, al-Hudaydah, Zabid, Bayt al-Faqih and al-Luhayyah, for old history only; the study of the canals of Zabid that the ground work gathers. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- The number of records of this height was not known on 26 December 2026, because the harvest had not begun: Y-09 writes it into `docs/work-orders/missing.md`.
- **Example:** `content/en/place/zabid.md` for a town; `data/area/schema-00.jsonl` for the record of a height.
- **Files that this order writes:** `content/en/area/tihama.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-20-tihama` from `main`. List the records of the height by class, era and importance.
2. **The text of the height,** as “A height”, step 1, says, under the headings “The land”, “Water”, “Crops and houses” and what this height needs beside them. It must tell, each with a source: the plain, its width and its heat; the wadis that bring the water of the mountains, and how a town shares it; sorghum, dates, cotton and salt; houses of carved brick at Zabid and of reed in the villages; fishing and boats; the harbours of Mokha, al-Luhayyah and al-Hudaydah in their order; the towns' ties with the African coast; that Zabid stands on the list of World Heritage in Danger since 2000, by a document of the United Nations.
3. **The languages,** with a cited count and its year where a source has one: Arabic, with the name of the local form that a study gives of the Tihama.
4. **Towns and nature that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Tihamah Q1127195, Zabid Q138986, al-Hudaydah Q270041, Bayt al-Faqih Q579291, al-Luhayyah Q292439, Mokha Q339258.
5. **Sites and buildings that must have a page:** the Great Mosque of Zabid Q124255415. A name that has no record gets a row in `docs/work-orders/QUESTIONS.md` with its Q number and the reason; one row may hold several.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: places and routes. The account of a monument belongs to its era.
7. **The craft that closes a terrace on these pages:** the carved brick and plaster of Zabid, as `schema/areas.json` names it for this height.
8. **The pages of the eras** at `/height/tihama/<era>/`: open each that the build made. An era without a record on this height has no page: it reads “no record yet” and is no link. Compare ten records with their sources for the right height and era. A wrong one is repaired as “A repair of a record” of this folder's README says: the row in the settings file, the import, and the changed records in the same pull request.
9. Build, and look at `/height/tihama/`: the metres stand at the head, “climb” and “down” lead to the neighbours that `schema/areas.json` names: the escarpment above, the Red Sea and the islands below. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No account of a place retells an event under a frame. One dated line, and the link once the framed page is read. No sentence says who holds the place today, and none says that a road is open or safe.
- The people of the coast are described by their work and their words. No sentence speaks of a skin colour, and none calls them half of another land.
- The port of al-Hudaydah since 2014 belongs to Y-52a.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a district's seat lies on the plain and most of its villages in the hills: look at the row of Y-02 and ask;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 500-800 content/en/area/tihama.md` | 500 to 800; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 8/2 content/en/area/tihama.md` | 8 citations or more, from 2 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-20`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-20`, after the build | 0 without a page and without a row in `docs/work-orders/QUESTIONS.md` |
| `test -f dist/height/tihama/index.html && echo there` | there |
| `git diff --stat main -- ingest/places.json schema/record-fixes.json data` | empty, or the rows of the repair and the records that they changed |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words and citations of the page; accounts written; records whose height or era was repaired, as a number by importer.
