# Y-18 · Era 9: The Qasimi imams and the coffee ports

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 18 to 35 accounts, from the 14 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: the sentences on Mawza, on the Jews of Yemen and on enslaved people |

## Goal

The page “The Qasimi imams and the coffee ports” tells how coffee from the terraces went down to Mokha and out to the world, and how the imams who taxed it ruled for two hundred years. The people who picked, carried and traded stand beside the imams.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/the-qasimi-imams-and-the-coffee-ports` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** Niebuhr in the English of Heron, 1792, by page; Ukers 1935, `allabouttea00uker`, read and cited (free in the United States only); “Qasimid State” (revision 1378720224); the articles on Mokha, Bayt al-Faqih and al-Luhayyah; the open studies on the coffee trade that the ground work gathers. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/the-qasimi-imams-and-the-coffee-ports.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-18-the-qasimi-imams-and-the-coffee-ports` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: al-Mu'ayyad Muhammad and al-Mutawakkil Isma'il, whose rule reached Hadramawt for some years; the taxes and the market of Bayt al-Faqih; the Dutch, English and French houses at Mokha; Indian merchants and Jewish craftsmen; the exile of the Jews to Mawza in one dated line; al-Shawkani as judge and scholar; the Danish journey of 1761 to 1767 and what became of its members; the sultans of Lahij, free of the imam from the eighteenth century; Abd Allah al-Haddad in Tarim; how coffee from other lands ended the great days of Mokha.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Qasimid State Q85816686, al-Mu'ayyad Muhammad Q4702920, al-Mutawakkil Isma'il Q4702988, al-Mahdi Ahmad Q4348583, al-Shawkani Q4325822, Mokha Q339258, Bayt al-Faqih Q579291, al-Luhayyah Q292439, al-Hudaydah Q270041, the Sultanate of Lahej Q404774, Abd Allah al-Haddad Q6003118, Carsten Niebuhr Q57420, Shalom Shabazi Q2916129, Shaharah Q3481209. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/the-qasimi-imams-and-the-coffee-ports/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** “Where coffee was first drunk” is written by Y-32 and stands on the page `topic/coffee-trade`; this text links to it once its readers have passed it, and does not wait.
7. Build, and look at `/era/the-qasimi-imams-and-the-coffee-ports/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The exile to Mawza belongs to Y-50a: one dated line and the link once that page is read. The poet Shabazi has his account from his own work.
- The merchants' books of the companies give prices and ships; their judgments of people are not repeated.
- Slaves on the ships and in the houses are named where a source names them: “enslaved”.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a number of bales, ships or prices has no year or no counter: leave it out;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/the-qasimi-imams-and-the-coffee-ports.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/the-qasimi-imams-and-the-coffee-ports.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-18`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-18`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/the-qasimi-imams-and-the-coffee-ports/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
