# Y-17 · Era 8: Tahirids, the first Ottoman rule, the Kathiri sultans

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 12 to 25 accounts, from the 11 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page tells three rules side by side: the Tahirids of Rada'a, the first Ottoman province, and the Kathiri sultans in Hadramawt. A reader sees why the west and the east of the land have two histories here.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/tahirids-the-first-ottoman-rule-the-kathiri-sultans` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** Tuchscherer, the chronology of Yemen 1506 to 1635, `https://journals.openedition.org/cy/11`, read and cited by paragraph; “Tahirid Sultanate” (revision 1391186153); “Yemen Eyalet”; Whiteway 1899, `riseportuguesep00whitgoog`, for the Portuguese before Aden in 1513; the articles on the imams and on the Kathiri. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/tahirids-the-first-ottoman-rule-the-kathiri-sultans.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-17-tahirids-ottomans-kathiris` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the Tahirids at Rada'a and Aden; the Amiriya at Rada'a; the ships of the Portuguese before Aden and on Socotra and Kamaran; the Mamluks from Egypt in 1516 and 1517; the Ottomans in Zabid, Aden and Sana'a; the imams Sharaf al-Din and al-Mutahhar; the Kathiri sultans at Shihr and Seiyun; the tomb and the Sufis of Aden; coffee as a drink of the Sufis; al-Mansur al-Qasim and the end of the first Ottoman rule in 1636.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Tahirids Q2342941, the Amiriya Madrasa Q4746764, the Kathiri Q1296908, the Yemen Eyalet Q3934843, Hadım Suleiman Pasha Q3826903, Özdemir Pasha Q3818634, al-Mutawakkil Yahya Sharaf al-Din Q4702989, al-Mutahhar Q4702981, al-Mansur al-Qasim Q4702822, Abu Bakr al-Aydarus Q3698991, Rada'a Q2125362. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/tahirids-the-first-ottoman-rule-the-kathiri-sultans/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** “Where coffee was first drunk” is written by Y-32 and stands on the page `topic/coffee-trade`; this text links to it once its readers have passed it, and does not wait.
7. Build, and look at `/era/tahirids-the-first-ottoman-rule-the-kathiri-sultans/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- “The first Ottoman rule”: no “occupation” and no “liberation” in the museum's voice.
- Hadramawt has its own paragraph, and is no edge of the story of Sana'a.
- A battle between imams and governors is told with who won which town, not as a war of two schools of law.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a source gives the end of Ottoman rule by another year than 1636: write both, and keep the limit of the era;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/tahirids-the-first-ottoman-rule-the-kathiri-sultans.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/tahirids-the-first-ottoman-rule-the-kathiri-sultans.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-17`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-17`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/tahirids-the-first-ottoman-rule-the-kathiri-sultans/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
