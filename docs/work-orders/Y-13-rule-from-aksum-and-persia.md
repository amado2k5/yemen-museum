# Y-13 · Era 4: Rule from Aksum and from Persia

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 8 to 15 accounts, from the 9 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: each sentence that touches Mecca, the church and the Persian army |

## Goal

The page “Rule from Aksum and from Persia” tells the hundred years in which kings and governors from two sides of the sea ruled this land. The inscriptions that they left stand first, and what later books tell stands beside them.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/rule-from-aksum-and-from-persia` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** “Abraha” (revision 1392354026) and his inscription of 548 CE by its number; the inscription of Sumyafa Ashwa at Bir Ali; “Sasanian Yemen”; “Aksumite–Persian wars”; “Sayf ibn Dhi Yazan”; Bosworth and Potts in the Encyclopaedia Iranica, read and cited. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/rule-from-aksum-and-from-persia.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-13-rule-from-aksum-and-persia` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the army of Aksum between 525 and 530; Sumyafa Ashwa and then Abraha, who seized the rule; the repair of the dam and the envoys who came to Marib, by Abraha's own inscription; the church at Sana'a; the coming of the Persians about 570 to 575 and what the sources say of who asked for them; the governors to Badhan; trade and the harbours; how thin the sources are for ordinary people.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Abraha Q323363, Sumyafa Ashwa Q12219120, Kaleb Q705378, Sasanian Yemen Q60789097, the wars of Aksum and Persia Q15211574, Sayf ibn Dhi Yazan Q252170, Badhan Q3815482, the church al-Qalis Q21153119, the palace of Ghumdan Q1521987. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/rule-from-aksum-and-from-persia/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** the year of the Elephant belongs to Y-54a: one dated line and the link once that page is read.
7. Build, and look at `/era/rule-from-aksum-and-from-persia/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The march on Mecca is not told here as an event with a date: it belongs to the frame.
- The companions of Sayf, his sons and his fame in later epics are told as told: “the epic tells”.
- “Abyssinian” and “Ethiopian” are words of later books; the museum writes “from Aksum”.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- an inscription and a chronicle differ on who ruled when: the inscription stands first, and both stand;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/rule-from-aksum-and-from-persia.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/rule-from-aksum-and-from-persia.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-13`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-13`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/rule-from-aksum-and-from-persia/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
