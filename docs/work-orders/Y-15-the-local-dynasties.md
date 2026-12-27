# Y-15 · Era 6: The local dynasties: Ziyadids, Yu'firids, the first Zaydi imams, Sulayhids and others

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 25 to 45 accounts, from the 23 items (Q numbers) of “Steps” and the rulers of ten houses. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: the paragraphs on the first imams and on the Ismaili call |

## Goal

The page “The local dynasties” makes ten houses understandable: who ruled the plain, who the highlands, who Aden, and who Sa'da, at the same time. A reader sees that the schools of law and the houses were not the same thing.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/the-local-dynasties` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** Umara in the English of Kay 1892, `yamanitsearlymed00umar`, by page (Ibn Khaldun and al-Janadi stand in the same volume); Derenbourg 1897, `kitabfihialnukat01umaruoft`; the articles on each house, with the revision; al-Hamdani in an edition of 1884 to 1891; Smith 1987 and Sadek 1998 by their pages, read and cited. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/the-local-dynasties.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-15-the-local-dynasties` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the Ziyadids at Zabid from 818; the Yu'firids at Shibam Kawkaban and Sana'a; al-Hadi and the first imams at Sa'da from 897; the Najahids, who had come as slaves from the African coast and ruled Zabid; Ali al-Sulayhi, Queen Arwa and their call for the Fatimid caliph; the Zurayids at Aden; the Hamdanids at Sana'a and the Mahdids at Zabid; al-Hamdani and Umara, who wrote this down; Jews of this land in the letters of the twelfth century; the sea trade of Aden.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Ziyadids Q207017, the Yu'firids Q614141, the Najahids Q1411866, the Sulayhids Q2364248, the Zurayids Q230385, the Hamdanids Q1573264, the Mahdids Q1884830, the imams of the Rassid line Q5261548, al-Hadi ila'l-Haqq Yahya Q2745413, Ali al-Sulayhi Q2646755, Asma bint Shihab Q16121141, Arwa al-Sulayhi Q444206, al-Hamdani Q970628, Umara al-Yamani Q12228305, Ibn Hawshab Q1655889, Ali ibn al-Fadl Q16164573, the Great Mosque of Zabid Q124255415, the Queen Arwa Mosque Q12204250, Jibla Q1010816, Ahmad al-Muhajir Q4115985, Natan'el al-Fayyumi Q6968384, the Epistle to Yemen Q1192661, Shibam Kawkaban Q1570798. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/the-local-dynasties/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** none of its own; the Zaydi imams, the schools of law and the Ismaili states belong to Y-54b: one line and the link once each page is read.
7. Build, and look at `/era/the-local-dynasties/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- “Shi'i”, “Zaydi”, “Ismaili” and “Sunni” say what a ruler taught or followed, by a source; none is a name of a side that lives on.
- A chronicle written by the enemy of a house is named as such: Umara served the Fatimids and wrote about the houses of his own time.
- Rule by a queen is told by what she did and signed, not as a wonder.
- The Najahids: “enslaved”, “freed”, “ruled”; no word of rank.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the years of a house differ between Kay and Wikidata: the book's year stands, the other in a note;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/the-local-dynasties.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/the-local-dynasties.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-15`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-15`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/the-local-dynasties/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
