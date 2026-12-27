# Y-19c · Era 13: One republic

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-50b; Y-51; Y-52a; Y-52b |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 5 to 15 accounts, because most subjects of this era stand under a frame. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: a fresh reader with sections 3 and 4 of the frames open, for every sentence |

## Goal

The page “One republic” tells the years since 22 May 1990 in the neutral words that the founder decided, with documents of the United Nations where they could be read. The land and the people of today stand beside the wars, and nobody who is listed is named.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- `docs/engineering/05-editorial-frames.md`, whole.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/one-republic` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** the framed pages of Y-50b, Y-51, Y-52a and Y-52b and the documents that they cite. This order asks for no paper of its own: what those pages lack, this text lacks too, and says so (“Papers of the United Nations and of UNESCO” of this folder's README). Then “Yemeni unification” (revision 1382064900); the census of 2004 as a study or the statistics office of Yemen prints it; Wikidata for elections and offices. No newspaper is needed. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md` for a page whose words are bound by a frame.
- **Files that this order writes:** `content/en/period/one-republic.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-19c-one-republic` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: the union of 1990 and the vote of 1993; the war of 1994 in the words of the frames; the borders agreed in 2000; the awards on the islands; the sentences 1 to 12 of section 4 of the frames, each filled from the document that Y-52a and Y-52b cite, and no other sentence on the war. A sentence whose document is not here stays out, and the part “what is not known” names it: “The museum has not read the paper of the United Nations on …”. The era is written in full without it; how people live: qat and coffee, water and wells, workers abroad, the schools; poets, singers and builders of these years; what is not known, because nobody could count.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Yemen Q805, Sana'a Q2471, Aden Q131694, Socotra Q82859, the old city of Sana'a Q1650596, the dragon's blood tree Q133560. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/one-republic/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** “How many have died since 2014” belongs to Y-52a, “Was 1990 a union of equals” to Y-50b.
7. Build, and look at `/era/one-republic/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The hard block binds every sentence: section 3 of the frames. A source whose title or address names a listed organisation is not opened and not cited.
- Two forms, and no other: “an armed movement from the northern highlands” until September 2014, and “the authorities in Sana'a” after. The engine leaves out whom it must, and no page speaks of it.
- “The internationally recognised government”, “a coalition of states led by Saudi Arabia”, “forces that sought a separate south”: letter by letter.
- The account does not end with the truce of 2022: sentence 12 is told. The page carries the day to which it was written.
- No picture of a war, a soldier, a demonstration or a camp. Living persons are named only by a public office of the state.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- who holds Aden has changed since a document was written: write the document's day;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/one-republic.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/one-republic.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-19c`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-19c`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/one-republic/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
