# Y-12 · Era 3: Himyar

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 12 to 25 accounts, from the 7 items (Q numbers) of “Steps” and the kings of the check lists. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: the part on the kings and their faith, and on Najran |

## Goal

The page “Himyar” tells how the kings of Zafar joined the older kingdoms, turned to one God, and ruled until an army came from across the sea. A reader understands what the inscriptions say, and what later books tell.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/himyar` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** “Himyar” (revision 1392732161); the inscriptions of Y-08; the articles on Shammar Yahri'sh, Abu Karib and Dhu Nuwas for the studies that they name; Robin 2015 by its pages, when the ground work has its licence; Nashwan al-Himyari and al-Hamdani as later tellers, in open editions. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/himyar.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-12-himyar` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the beginning about 110 BCE and the seat at Zafar; the wars with Saba and Hadramawt; the joining of the kingdoms about 275 to 300; the titles of the kings; the turn to one God in the fourth century, as the inscriptions show it; Jews and Christians under the kings; the land's farms, terraces and roads; King Dhu Nuwas, the killing at Najran in 523 and the war with Aksum, as inscriptions and letters of the time tell them, each named; what later books made of these kings.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Himyar Q289577, Zafar Q140131, Shammar Yahri'sh Q2276688, Abu Karib Q1965311, Dhamar Ali Yahbur II Q12193584, Dhu Nuwas Q878766, Nashwan al-Himyari Q16123037. The language Himyaritic is named in the text without a link: Y-31 makes its page only if a source with words of the language can be read. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/himyar/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** none of its own; the People of the Ditch belong to Y-54a.
7. Build, and look at `/era/himyar/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- What the kings believed is told by their inscriptions and by who reads them how: “Jewish”, “close to Judaism” and “of one God” each have a scholar.
- The killing at Najran is told in one paragraph with who counted; the tradition of the People of the Ditch is not mixed into it. The town lies in Saudi Arabia today.
- No king is a hero or a tyrant in the museum's voice, and no people of today is held to answer for them.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a source gives a number of the dead without saying who counted: leave it out and note it;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/himyar.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/himyar.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-12`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-12`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/himyar/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
