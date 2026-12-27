# Y-19b · Era 12: Two republics

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-19 for the form of the two columns |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 15 to 30 accounts, from the 9 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: whether the two columns have like weight, and every sentence on a frame |

## Goal

The page “Two republics” tells two states with one name for their people, each with its own laws, schools and wars, in two columns of equal weight. Neither is told as a mistake that 1990 put right.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- `docs/engineering/05-editorial-frames.md`, sections 1 to 4 and 6.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/two-republics` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** the constitutions and the agreements between the two states, when the ground work has them; the chronology to 1970, `https://journals.openedition.org/cy/67`; “Yemen Arab Republic” (revision 1390201169) and “South Yemen” for dates. The UN observation mission of 1963 and 1964 (S/RES/179) is told by a study: its own papers come by “Papers of the United Nations and of UNESCO” of this folder's README, and the text does not wait. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/two-republics.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-19b-two-republics` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says, in two columns. It must tell, each with a source: in the north: 26 September 1962 in the words of the frames; the war to 1970 in one dated line; local councils and money sent home by workers abroad; the presidents and how each rule ended; oil at Marib in the 1980s; in the south: 30 November 1967; the party and the plan; the family law of 1974 and what it said; schools for girls and for the Bedouin; January 1986 in one dated line; what the two shared: the border wars of 1972 and 1979 and the agreement after each, the songs and poems, and the talks of union.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Yemen Arab Republic Q267584, South Yemen Q199841, Abdullah al-Sallal Q317752, Abdul Rahman al-Eryani Q317420, Ibrahim al-Hamdi Q715482, Qahtan al-Shaabi Q3034053, Salim Rubaya Ali Q2214390, Abdul Fattah Ismail Q307211, Abdullah al-Baradouni Q4665920. A name without a record is counted and not listed: “An era”, step 4.
4. **The two columns.** In the text stand, after the first paragraph, the headings `## The north` and `## The south`, and between them words of like number; after them `## What the two shared`. The template of Y-19 sets them side by side, with the line “Both columns are told in full. Neither is the main one.”
5. **“Who ruled where”:** open `/era/two-republics/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
7. **The tension cards:** “Was 1990 a union of equals” is written by Y-50b, “What to call 26 September 1962” by Y-50a.
8. Build, and look at `/era/two-republics/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The links to the pages of Y-50a and Y-50b are set when those pages have passed their readers. This order does not wait: a subject whose page is not there has its dated line without a link, and the pull request names it.
- “The officers overthrew the imam on 26 September 1962”; “republicans” and “royalists”. “Revolution” and “coup” stand only under the label of who uses them.
- Each president has his years, his offices and how his rule ended, as a source states it; who ordered a killing is told only when a court or a named scholar says so, as their word.
- The south is “the People's Republic of South Yemen”, then “the People's Democratic Republic of Yemen”, by their years; “Marxist” is told as the party's own word with its document.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a source says who killed a president and another denies it: both stand, or neither;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 700-1100 content/en/period/two-republics.md` | 700 to 1,100; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/two-republics.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py columns content/en/period/two-republics.md` | “The north” and “The south” are both there; the longer is at most 1.2 times the shorter |
| `python3 -I docs/work-orders/proof.py accounts Y-19b`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-19b`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/two-republics/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
