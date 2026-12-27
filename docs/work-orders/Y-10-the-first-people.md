# Y-10 · Era 1: The first people and the first farmers

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 5 to 12 accounts, because few sites of this era have an item. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “The first people and the first farmers” tells how people first lived in this land, made tools, and later grew grain on the first walled fields. It says at each step what is known by digging and what is not known.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/the-first-people-and-the-first-farmers` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** the article “Ancient history of Yemen” Q439700 for the names of the sites and their studies; “History of Yemen” Q900498; “Hadibu” (revision 1377370170) for the tools of Socotra; the open studies that the ground work gathers on the obsidian and the Bronze Age of the highlands; the book on rock art, `http://books.openedition.org/cefas/1630`, for its first pages alone until its licence is read. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/the-first-people-and-the-first-farmers.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-10-the-first-people` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the tools of stone, from Socotra to the edge of the desert; the change of the climate, as a study of lakes or caves states it; the first animals and the first grain; the towns of the Bronze Age in the highlands from about 2500 BCE; Sabir and Ma'laybah near Aden; pictures on rocks; what is not known, above all how the earliest kingdoms began.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Sabir and Ma'laybah have no item that this order could read: look for their records first. Hadibu Q1015916, Hoq Cave Q107288451, the Marib Dam Q2303666, whose first works the article dates to 1750 to 1700 BCE. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/the-first-people-and-the-first-farmers/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** none of its own.
7. Build, and look at `/era/the-first-people-and-the-first-farmers/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- This era is deep time: ages before the common era are written as “about 4,000 years ago” or “about 2500 BCE”, with the study that says it. No year stands without “about”.
- “More than a million years” rests on one find near Hadibu: say who found it and that it is a likelihood.
- No people of today is called the descendant of the people of this era.
- Bones and burials are told in words.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- two studies date one site more than 500 years apart: both stand, with their authors;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/the-first-people-and-the-first-farmers.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/the-first-people-and-the-first-farmers.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-10`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-10`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/the-first-people-and-the-first-farmers/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
