# Y-16 · Era 7: Ayyubids and Rasulids

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 20 to 35 accounts, from the 11 items (Q numbers) of “Steps”; the slice has the accounts of Zabid and of the Rasulids. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “Ayyubids and Rasulids” tells the era that the slice began: the brother of Saladin takes Zabid, and a house from among his officers rules for two hundred years. The colleges, the books and the brass of the sultans lead to the pages that show them.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/ayyubids-and-rasulids` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **The extract of Wikidata ties one ruler alone to the Rasulids** (27 December 2026). The sultans and their years come from al-Khazraji in the translation of Redhouse, by volume and page; the slice has 13 of them.
- **Sources, in the order in which they are opened:** Redhouse, *The Pearl-Strings*, `source/redhouse-pearl-strings-1906`, by volume and page; the studies of the slice: Kuriyama 1994 and 1999, by their English summaries, and Seifeddin 2016; the articles on the Rasulids and on Turan-Shah; the study of al-Ashraf Umar's book on farming, `https://journals.openedition.org/cmy/1892`; the objects of Y-05. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md`, `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md` and the story `content/en/story/from-zabid-up-to-taizz.md`.
- **Files that this order writes:** `content/en/period/ayyubids-and-rasulids.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-16-ayyubids-and-rasulids` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: Turan-Shah in 1174 and the Ayyubid princes; how al-Mansur Umar became sultan; al-Muzaffar and Ta'izz; the harbour of Aden and its customs; the sultans' books on stars, plants, horses and medicine; the colleges of Zabid and Ta'izz; brass and glass that were made in Cairo and Damascus for them; the imams in the highlands at the same time; how the house ended in 1454.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Rasulids Q2132267, the Ayyubids Q180114, Turan-Shah Q1400207, Tughtakin ibn Ayyub Q20390484, al-Muzaffar Yusuf Q20394105, al-Ashraf Umar II Q16123878, al-Khazraji Q16162366, the Ashrafiya Mosque Q12204203, the castle of Cairo at Ta'izz Q12233400, Ta'izz Q466216, Zabid Q138986. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/ayyubids-and-rasulids/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** “The origin of the house of Rasul” is there (`content/tensions/origin-of-the-house-of-rasul.json`) and stands on the framed page. Place it also on the state's page: `"state/rasulids":["origin-of-the-house-of-rasul"]` in `cards` of `site/data/pages.json`.
7. Build, and look at `/era/ayyubids-and-rasulids/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The schools of Zabid stay with their framed page: one paragraph, and the link.
- Kuriyama is known by the English summary alone: “the summary of Kuriyama's article says”.
- “Made for” a sultan is not “made in Yemen”: the holder's words decide.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- Redhouse and Wikidata differ on the year of a sultan: the chronicle's year stands with its page, the other in a note;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/ayyubids-and-rasulids.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/ayyubids-and-rasulids.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-16`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-16`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/ayyubids-and-rasulids/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
