# Y-25 · The height Hadramawt

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `schema/areas.json`, `ingest/places.json` and `ingest/order.json` with the other heights when it repairs a record, and `site/addresses.lock` with all (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 15 to 35 accounts of places. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “Hadramawt” tells the long valley with its towns of mud brick, the high stony plain around it, and the coast of al-Shihr and al-Mukalla. It has its own history, and is no edge of another.

## Read

- “A height”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.0 (“The craft of each land”), 2.3, 2.4, 2.10, 2.11 and 4.1.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `area/hadramawt` of `schema/areas.json`; the places, monuments, events and routes whose height it is; `docs/work-orders/heights-of-the-districts.md` of Y-02.
- **Sources, in the order in which they are opened:** Bent 1900, `southernarabia00bentuoft`; Stark 1936, `in.ernet.dli.2015.76158`, read and cited; the Encyclopaedia Britannica of 1911 on Hadramut; Jerome, Chiari and Borelli 1999 on building with mud, when the ground work has its licence; the articles on Shibam, Seiyun, Tarim, al-Mukalla, al-Shihr and Wadi Dawan, for old history only. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- The number of records of this height was not known on 26 December 2026, because the harvest had not begun: Y-09 writes it into `docs/work-orders/missing.md`.
- **Example:** `content/en/place/zabid.md` for a town; `data/area/schema-00.jsonl` for the record of a height.
- **Files that this order writes:** `content/en/area/hadramawt.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-25-hadramawt` from `main`. List the records of the height by class, era and importance.
2. **The text of the height,** as “A height”, step 1, says, under the headings “The land”, “Water”, “Crops and houses” and what this height needs beside them. It must tell, each with a source: the valley and the plain above it, with metres; floods, wells and palms; honey of Wadi Dawan; the towers of Shibam, how high they are and how they are kept up each year; Seiyun and its palace; Tarim, its libraries and mosques; al-Mukalla and al-Shihr; the two sultanates in one line; the people who went to Java, Singapore, Hyderabad and East Africa and the houses that they sent home; the flood of 2008 with who counted.
3. **The languages,** with a cited count and its year where a source has one: Arabic of Hadramawt; Mehri at the eastern edge.
4. **Towns and nature that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Hadhramaut Q1517159, Shibam Q192518, Seiyun Q2320876, Tarim Q1014010, al-Mukalla Q310772, al-Shihr Q286843, Wadi Dawan Q12250589.
5. **Sites and buildings that must have a page:** the palace of Seiyun Q22935578. A name that has no record gets a row in `docs/work-orders/QUESTIONS.md` with its Q number and the reason; one row may hold several.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: places and routes. The account of a monument belongs to its era.
7. **The craft that closes a terrace on these pages:** courses of mud brick, as `schema/areas.json` names it for this height.
8. **The pages of the eras** at `/height/hadramawt/<era>/`: open each that the build made. An era without a record on this height has no page: it reads “no record yet” and is no link. Compare ten records with their sources for the right height and era. A wrong one is repaired as “A repair of a record” of this folder's README says: the row in the settings file, the import, and the changed records in the same pull request.
9. Build, and look at `/height/hadramawt/`: the metres stand at the head, “climb” and “down” lead to the neighbours that `schema/areas.json` names: the desert rim to the west, Mahra to the east. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No account of a place retells an event under a frame. One dated line, and the link once the framed page is read. No sentence says who holds the place today, and none says that a road is open or safe.
- The kingdom of Hadramawt with its seat at Shabwa lies on another height today: one sentence says so, with the link.
- The grave of Hud belongs to Y-54a, the Sufis of Hadramawt to Y-54b, the Hadramis abroad to Y-30a.
- Al-Mukalla in 2015 and 2016 belongs to Y-52b, in its words “an armed group held al-Mukalla from <date> to <date>”.
- “Manhattan of the desert” is a phrase of visitors and not the museum's.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the number of the towers of Shibam differs by source: both stand, with their years;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 500-800 content/en/area/hadramawt.md` | 500 to 800; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 8/2 content/en/area/hadramawt.md` | 8 citations or more, from 2 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-25`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-25`, after the build | 0 without a page and without a row in `docs/work-orders/QUESTIONS.md` |
| `test -f dist/height/hadramawt/index.html && echo there` | there |
| `git diff --stat main -- ingest/places.json schema/record-fixes.json data` | empty, or the rows of the repair and the records that they changed |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words and citations of the page; accounts written; records whose height or era was repaired, as a number by importer.
