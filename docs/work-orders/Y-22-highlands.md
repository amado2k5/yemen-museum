# Y-22 · The height the highlands

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `schema/areas.json`, `ingest/places.json` and `ingest/order.json` with the other heights when it repairs a record, and `site/addresses.lock` with all (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 40 to 80 accounts of places, the most of all heights. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: the pages of Sana'a, Sa'da and Ta'izz and the page of the height, with sections 3 and 4 of the frames open |

## Goal

The page “The highlands” tells the high plains from Sa'da through Sana'a to Ta'izz, with their towers, terraces and markets. Four towns with four histories stand beside each other.

## Read

- “A height”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.0 (“The craft of each land”), 2.3, 2.4, 2.10, 2.11 and 4.1.
- `docs/engineering/05-editorial-frames.md`, sections 1 to 4 and 6.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `area/highlands` of `schema/areas.json`; the places, monuments, events and routes whose height it is; `docs/work-orders/heights-of-the-districts.md` of Y-02.
- **Sources, in the order in which they are opened:** al-Hamdani in an edition of 1884 to 1891; the articles on Sana'a, Sa'da, Dhamar, Ibb, Ta'izz, Thula, Shaharah and Jibla, for old history only; the *Gazetteer of Arabia*, 1917, by page; Wilson 1989, read and cited; “Architecture of Yemen” Q1686763. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- The number of records of this height was not known on 26 December 2026, because the harvest had not begun: Y-09 writes it into `docs/work-orders/missing.md`.
- **Example:** `content/en/place/zabid.md` for a town; `data/area/schema-00.jsonl` for the record of a height.
- **Files that this order writes:** `content/en/area/highlands.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-22-highlands` from `main`. List the records of the height by class, era and importance.
2. **The text of the height,** as “A height”, step 1, says, under the headings “The land”, “Water”, “Crops and houses” and what this height needs beside them. It must tell, each with a source: the high plains and their mountains, with Jabal an-Nabi Shu'ayb and its metres; two times of rain; grain, grapes, qat and the terraces of Ibb; tower houses of stone, brick and plaster, and why their windows are as they are; Sana'a and its old city; Sa'da and its walls of earth; Dhamar; Ibb and Jibla; Ta'izz below Jabal Sabir; markets by days of the week; wells that go deeper every year, with who measured.
3. **The languages,** with a cited count and its year where a source has one: Arabic, with the name of the local form that a study gives of Sana'a, of the north and of Ta'izz; Razihi Q16911222, in the mountains of Sa'da.
4. **Towns and nature that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Sana'a Q2471, Sa'da Q991395, Dhamar Q955523, Ibb Q99648, Ta'izz Q466216, Rada'a Q2125362, al-Bayda Q1752951, al-Dali' Q1369593, Jabal an-Nabi Shu'ayb Q1261935, Jabal Sabir Q6757154, Thula Q880159, Shaharah Q3481209, Shibam Kawkaban Q1570798, Jibla Q1010816.
5. **Sites and buildings that must have a page:** the old city of Sana'a Q1650596, the Great Mosque of Sana'a Q2548705, Bab al-Yaman Q12195545, Ghumdan Q1521987, Dar al-Hajar Q3025692, the castle of Cairo at Ta'izz Q12233400, the Ashrafiya Q12204203, the Amiriya Madrasa Q4746764, Zafar Q140131. A name that has no record gets a row in `docs/work-orders/QUESTIONS.md` with its Q number and the reason; one row may hold several.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: places and routes. The account of a monument belongs to its era.
7. **The craft that closes a terrace on these pages:** the zigzag of brick and plaster, and beside the records in the lists the four marks of window glass, each with its word (`docs/engineering/03-information-architecture.md`, section 2.0).
8. **The pages of the eras** at `/height/highlands/<era>/`: open each that the build made. An era without a record on this height has no page: it reads “no record yet” and is no link. Compare ten records with their sources for the right height and era. A wrong one is repaired as “A repair of a record” of this folder's README says: the row in the settings file, the import, and the changed records in the same pull request.
9. Build, and look at `/height/highlands/`: the metres stand at the head, “climb” and “down” lead to the neighbours that `schema/areas.json` names: the desert rim to the east, the escarpment to the west. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No account of a place retells an event under a frame. One dated line, and the link once the framed page is read. No sentence says who holds the place today, and none says that a road is open or safe.
- This height has places of the two states before 1990: al-Dali' belonged to the south. The page says so in one sentence with a source.
- The old city of Sana'a since 2015 belongs to Y-52a, the six rounds of war in Sa'da to Y-52b, and what the government of today is called to the frames.
- “The northern highlands” is the name of a land and nothing more. No faith is the name of the people of the highlands.
- The hard block binds every sentence: section 3 of the frames.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a page of a town cannot be written without a sentence on who holds it: leave the sentence out, and say so;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 500-800 content/en/area/highlands.md` | 500 to 800; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 8/2 content/en/area/highlands.md` | 8 citations or more, from 2 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-22`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-22`, after the build | 0 without a page and without a row in `docs/work-orders/QUESTIONS.md` |
| `test -f dist/height/highlands/index.html && echo there` | there |
| `git diff --stat main -- ingest/places.json schema/record-fixes.json data` | empty, or the rows of the repair and the records that they changed |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words and citations of the page; accounts written; records whose height or era was repaired, as a number by importer.
