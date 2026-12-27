# Y-19a · Era 11: A kingdom in the north; a colony and protectorates in the south

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-19 for the form of the two columns |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 18 to 35 accounts, from the 14 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: whether the two columns have like weight, and every sentence on a frame |

## Goal

The page tells the kingdom of the imams in the north and the colony and protectorates in the south, in two columns of equal weight. A reader from either side finds the story of the grandparents told in full.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- `docs/engineering/05-editorial-frames.md`, sections 1 to 4 and 6.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** the chronology of 1904 to 1970, `https://journals.openedition.org/cy/67`; “Kingdom of Yemen” (revision 1388340239); Aitchison, volume xi, `in.ernet.dli.2015.49919`; Stark 1936, `in.ernet.dli.2015.76158`; Gavin 1975, `adenunderbritish0000gavi`: the last three read and cited; the reports of the Colonial Office on Aden, when the ground work has them; the Yearbooks of the United Nations. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-19a-a-kingdom-a-colony-and-protectorates` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says, in two columns. It must tell, each with a source: in the north: Imam Yahya and his rule from 1918; the treaty of 1934 in one line; schools, the army and the closed door; the killing of Yahya in 1948 and Imam Ahmad; the joining with Egypt and Syria from 1958 to 1961; in the south: the colony of 1937; the port and the refinery; unions and newspapers; the peace that Ingrams and the sayyids arranged in Hadramawt in 1937; hunger in the 1940s with who counted; the Federation; what the two shared: workers who went from the north to Aden, and people of both who went to Cardiff, Djibouti, East Africa and Java.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Kingdom of Yemen Q580188, Imam Yahya Q163945, Imam Ahmad Q400961, Muhammad al-Badr Q711230, the events of February and March 1948 Q8046810 (the label of its item holds a refused word: “Settled names that hold a refused word” of this folder's README, b), the Colony of Aden Q49910, the Federation of South Arabia Q834486, the Protectorate of South Arabia Q1517772, the Mahra Sultanate Q1885093, Dar al-Hajar Q3025692, the palace of Seiyun Q22935578, Freya Stark Q292480, Yosef Qafih Q2911194, the National Liberation Front Q6974114. A name without a record is counted and not listed: “An era”, step 4.
4. **The two columns.** In the text stand, after the first paragraph, the headings `## The north` and `## The south`, and between them words of like number; after them `## What the two shared`. The template of Y-19 sets them side by side, with the line “Both columns are told in full. Neither is the main one.”
5. **“Who ruled where”:** open `/era/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
6. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
7. **The tension cards:** “What to call 26 September 1962” is written by Y-50a and stands on the page of its frame.
8. Build, and look at `/era/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The links to the pages of Y-50a and Y-51 are set when those pages have passed their readers. This order does not wait: a subject whose page is not there has its dated line without a link, and the pull request names it.
- The imams are told by what they did, signed and built. “Backward”, “medieval” and “closed” belong to those who used them.
- The war and the treaty of 1934 belong to Y-51, the airlift of 1949 and 1950, slavery, and the armed struggle from 1963 to Y-50a: one dated line each, and the link once each page is read.
- The front that became the government in 1967 is named; armed wings are not.
- 1962 to 1967: the north is told in the next era, the south here.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a picture of the hanged, the wounded or prisoners is the only picture of an event: the page stands without a picture;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 700-1100 content/en/period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south.md` | 700 to 1,100; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py columns content/en/period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south.md` | “The north” and “The south” are both there; the longer is at most 1.2 times the shorter |
| `python3 -I docs/work-orders/proof.py accounts Y-19a`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-19a`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
