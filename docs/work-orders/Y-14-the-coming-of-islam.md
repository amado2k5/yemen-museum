# Y-14 · Era 5: The coming of Islam and the governors of the caliphs

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 12 to 25 accounts, from the 9 items (Q numbers) of “Steps” and the governors of the check lists. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: every sentence on the Prophet, the Companions and the first mosques |

## Goal

The page “The coming of Islam and the governors of the caliphs” tells how the people of this land became Muslims, and how governors ruled from Sana'a, al-Janad and Hadramawt. The honorifics and the order of the sources are those of the engine.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/the-coming-of-islam-and-the-governors-of-the-caliphs` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** the records of islam.museum of Y-03; “History of Islam in Yemen” (revision 1389929237); al-Baladhuri, the chapters on Yemen, in the English of Hitti, 1916, when the ground work has it, by page; the articles on the mosques of al-Janad and Sana'a; the articles on the scholars. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/the-coming-of-islam-and-the-governors-of-the-caliphs.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-14-the-coming-of-islam` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the letters and envoys to the people of this land, as the Sunni collections tell them; Badhan; Mu'adh ibn Jabal at al-Janad; the rising of al-Aswad al-Ansi and its end in 632; the people of Yemen in the armies and towns of Syria, Iraq and Egypt; the governors of the Umayyads and the Abbasids; the scholars of Sana'a, from Wahb to Abd al-Razzaq; the great mosque of Sana'a in its first form; Jews and Christians under the governors, by what the sources say of treaties and taxes.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Janad Mosque Q12204214, the Great Mosque of Sana'a Q2548705, al-Aswad al-Ansi Q1658041, Tawus ibn Kaysan Q7689344, Wahb ibn Munabbih Q439374, Hammam ibn Munabbih Q12250065, Abd al-Razzaq al-San'ani Q8084038, Badhan Q3815482, Sana'a Q2471. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/the-coming-of-islam-and-the-governors-of-the-caliphs/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** none of its own; the card on the leaves of the Great Mosque belongs to Y-54b.
7. Build, and look at `/era/the-coming-of-islam-and-the-governors-of-the-caliphs/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- Sunni sources first, by the collection and its number, then the academic view. A Companion is a record without a picture.
- The Prophet Muhammad has the honorific by the engine's own mark. No portrait and no figure of him or of a Companion stands anywhere.
- Al-Aswad is told by what the chronicles say that he did; words of blame are quoted with who used them.
- Zayd ibn Ali lived in another land: one line, and the way to the Zaydi page of Y-30b.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a hadith is cited without a number in the source: look for the collection's own page, or leave the sentence out;
- a record of islam.museum says it otherwise: the page follows the copied record, and the pull request names the difference;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/the-coming-of-islam-and-the-governors-of-the-caliphs.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/the-coming-of-islam-and-the-governors-of-the-caliphs.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-14`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-14`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/the-coming-of-islam-and-the-governors-of-the-caliphs/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
