# Y-50b · The union of 1990, January 1986, the war of 1994, and 2011

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 4 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page and every card, with the sources open: neither the writer nor the corrector |

## Goal

The union of 1990 and what came before and after it can be read from both sides. The account of the north and the account of the south stand beside each other at like length, and the museum gives no verdict.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frames of this order:**

1. **The row “The union of 1990; the two republics before it; January 1986 in Aden”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: A.
   - The agreed core is taken from: Constitutions; the agreements of union; counts with who counted.
   - Perspectives, in this order: Academic consensus or debate; Official positions of the two republics; accounts of the north and the south.
   - The museum's own words: united, ruled, killed, fled.
   - Left to those who use them: "reunification" as a settled fact; "the events" as a name.

2. **The row “The war of 1994”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: A.
   - The agreed core is taken from: Security Council resolutions 924 and 931; counts with who counted.
   - Perspectives, in this order: Academic consensus; Official position of Yemen; accounts of the people of the north and of the people of the south.
   - The museum's own words: "the war of 1994 between the forces of the north and of the south".
   - Left to those who use them: "war of secession"; "war of unity"; "occupation".

3. **The row “2011 and the transition”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: A.
   - The agreed core is taken from: The agreement signed in Riyadh in November 2011; the documents of the National Dialogue.
   - Perspectives, in this order: Findings of UN bodies; Academic consensus; Official position of Yemen.
   - The museum's own words: protested, were shot, resigned, handed over.
   - Left to those who use them: "revolution" and "crisis", each under the label of who uses it.

- **Sources, by whose account they carry:** A document of the United Nations is cited by its symbol, its date and its paragraph. **The union:** the agreement of 22 April 1990 and the constitution, as published in a series of treaties or by a law faculty; the constitutions of the two republics; the articles (Q1139876, Q1276892) for the names of studies. **1994:** an academic study, and the papers of the table below. **2011:** the agreement signed in Riyadh in November 2011; the documents of the National Dialogue; an academic study, and the papers of the table below. **North and south:** books, songs in print, interviews and memoirs by people of each side who speak for themselves. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Whose own voice** (“A framed page”, step 17): yes or no for each source of the list above.

   | Source | Own voice of | Yes or no |
   |---|---|---|
   | books, songs, interviews and memoirs of people who say that they are of the north, or of the south | the people of the north; the people of the south | yes, each for its own side |
   | the constitutions of the two republics, the agreement of 1990 and statements of the governments | that state | no community: `Official position of …` |
   | the documents of the National Dialogue | several parties | no: core, with the party named |
   | the academic studies; the articles Q1139876 and Q1276892; the papers of the UN | nobody | no |

- **Papers of the United Nations and of UNESCO,** by “Papers of the United Nations and of UNESCO” of this folder's README. None is waited for:

   | Paper | What it carries | What the page tells without it | An open source that prints it |
   |---|---|---|---|
   | S/RES/924 and S/RES/931 (1994) | the call for a cease-fire of June 1994 | nothing is missing: the open copies are read | both at al-bab.com, by the table of documents below |
   | the reports of the Secretary-General on Yemen of June 1994 | talks and counts of that summer | no count of the UN; the counts of a study with who counted | none was found |
   | S/RES/2014 (2011) and S/RES/2051 (2012) | the call for the transfer of power, and the transition | the first is open and read; for the second the day and the subject, by a study | S/RES/2014 at al-bab.com, by the table of documents below; S/RES/2051: none was found |
   | A/HRC/18/21 (2011), the report of the UN human rights office on its mission | findings on the protests of 2011 | the academic account; the label of the office is left out | look at ohchr.org by the number |

   No page waits for the other papers; what each page has and lacks stands in the next table.
- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `event/the-union-of-1990` | `Academic consensus` or `Academic debate` | needed | Sheila Carapico, “The Economic Dimension of Yemeni Unity”, MERIP, 1993, `https://www.merip.org/1993/09/the-economic-dimension-of-yemeni-unity/`. Also, when it can be read: Day, *Regionalism and Rebellion in Yemen*, 2012, `10.1017/cbo9781139135443` | opened |
   | `event/the-union-of-1990` | `Official position of the Yemen Arab Republic` and `Official position of the People's Democratic Republic of Yemen` | needed | the agreement of Sana'a, 22 April 1990, which both republics signed: `https://al-bab.com/unification-yemen-sanaa-accord-1990`. Each account tells what that republic signed | opened |
   | `event/the-union-of-1990` | `The people of the north's own account` | wished | none | none known |
   | `event/the-union-of-1990` | `The people of the south's own account` | wished | Ali Nasser Muhammad, *Dhakirat watan: ʿAdan wa-l-wahda al-yamaniyya*, in Arabic: a book by a former president of the south, who was himself a party in January 1986; the page says so | found, not opened |
   | `event/january-1986-in-aden` | `Academic consensus` or `Academic debate` | needed | Fred Halliday, “Catastrophe in South Yemen”, MERIP, 1986, `https://www.merip.org/1986/03/catastrophe-in-south-yemen/`; “The Last Days of Ali Nasir”, the same journal, 1986, `https://www.merip.org/1986/07/the-last-days-of-ali-nasir.md`. Also, when it can be read: Halliday, *Revolution and Foreign Policy: The Case of South Yemen*, 1990, `10.1017/cbo9780511622366` | opened |
   | `event/january-1986-in-aden` | `Official position of the People's Democratic Republic of Yemen` | needed | none | none known |
   | `event/january-1986-in-aden` | `The people of the south's own account` | needed | Ali Nasser Muhammad, *Dhakirat watan: ʿAdan wa-l-wahda al-yamaniyya*, in Arabic: a book by a former president of the south, who was himself a party in January 1986; the page says so | found, not opened |
   | `event/the-war-of-1994` | `Finding of the UN Security Council` | wished | S/RES/924 of 1 June 1994 and S/RES/931 of 29 June 1994, printed at `https://al-bab.com/united-nations-security-council-resolution-924` and `https://al-bab.com/united-nations-security-council-resolution-931` | opened |
   | `event/the-war-of-1994` | `Academic consensus` or `Academic debate` | needed | Susanne Dahlgren, “The Snake with a Thousand Heads”, MERIP, 2010, `https://www.merip.org/2010/09/the-snake-with-a-thousand-heads/`, on the war, on what the south names as its reasons, and on what followed. Also, when it can be read: Day, *Regionalism and Rebellion in Yemen*, 2012, `10.1017/cbo9781139135443` | opened |
   | `event/the-war-of-1994` | `Official position of Yemen` | needed | none that is open; S/1994/642, S/1994/685 and S/1994/761 are its letters of that summer, by the ground work | none known |
   | `event/the-war-of-1994` | `The people of the north's own account` | wished | none | none known |
   | `event/the-war-of-1994` | `The people of the south's own account` | needed | the proclamation of the Democratic Republic of Yemen, Aden, 21 May 1994, `https://al-bab.com/proclamation-democratic-republic-yemen`: the words of leaders in Aden, and the account says that it is they who speak | opened |
   | `event/2011-and-the-transition` | `Finding of the UN Security Council` | wished | S/RES/2014 of 21 October 2011, printed at `https://al-bab.com/documents-section/yemen-un-security-council-resolution-2014` | opened |
   | `event/2011-and-the-transition` | `Finding of the UN human rights office` | wished | A/HRC/18/21, by the table of papers | not looked for yet |
   | `event/2011-and-the-transition` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Lackner, “The Role of the United Nations in the Yemen Crisis”, 2020, `10.1007/978-3-030-35578-4_2` | found, not opened |
   | `event/2011-and-the-transition` | `Official position of Yemen` | needed | President Hadi before parliament, 25 February 2012, by the state agency Saba, `https://al-bab.com/node/2260` | opened |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `event/the-union-of-1990` has every needed account.
   - `event/january-1986-in-aden` **waits**: `Official position of the People's Democratic Republic of Yemen`, `The people of the south's own account`.
   - `event/the-war-of-1994` goes in with one stated gap: `Official position of Yemen`.
   - `event/2011-and-the-transition` goes in with one stated gap: the academic account.

   Wished and not there: an own account of the people of the north, for both pages that wish for one.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; the cards; `cards` of `site/data/pages.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/the-union-and-after.json` with the step `{ "name": "the-union-and-after", "run": "selected", "stage": "library", "list": "the-union-and-after" }` at the end of `ingest/order.json`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-50b-the-union-and-after` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read. **Then look for each needed account that is not “opened”,** first in `docs/work-orders/accounts-found.md` of Y-09a, before anything is written, as “A framed page”, step 4, says; the hand-back names where you looked.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `event/the-union-of-1990`, “The union of 1990, and the two republics before it” (Q1139876) | A, `modern` | `Academic consensus` or `Academic debate`; `Official position of the Yemen Arab Republic`, `Official position of the People's Democratic Republic of Yemen`; `The people of the north's own account`, `The people of the south's own account` | `period/two-republics` |
   | `event/january-1986-in-aden`, “January 1986 in Aden” (Q1276892) | A, `modern` | `Academic consensus` or `Academic debate`; `Official position of the People's Democratic Republic of Yemen`; `The people of the south's own account` | `period/two-republics` |
   | `event/the-war-of-1994`, “The war of 1994 between the forces of the north and of the south” (Q2461485) | A, `modern` | `Finding of the UN Security Council`; `Academic consensus` or `Academic debate`; `Official position of Yemen`; `The people of the north's own account`, `The people of the south's own account` | `area/aden-and-its-coast` |
   | `event/2011-and-the-transition`, “2011 and the transition” | A, `modern` | `Finding of the UN Security Council`, `Finding of the UN human rights office`; `Academic consensus` or `Academic debate`; `Official position of Yemen` | `place/sanaa` |
3. **Write this card** in `content/tensions/`, in the shape of “The tension cards” of this folder's README, and place it in `cards` of `site/data/pages.json`:

   | Card | Readings, in the order of the framed page | Stands on |
   |---|---|---|
   | `was-1990-a-union-of-equals.json`, “Was 1990 a union of equals” | `Academic debate`; `Official position of Yemen`; `The people of the south's own account` | `event/the-union-of-1990` |
4. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row. `label` is the title of the table above. `kind`, `frame`, `desc` and `left_to_others` are given here. `frame` stands in `x.frame` of a record by hand; for a record that an importer made it is a row of `ingest/frames.json`; a word of a text under `left_to_others` stands only inside an account or a citation. If a source says the sentence of `desc` otherwise, write what the source says:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | Carries |
   |---|---|---|---|---|---|
   | `event/the-union-of-1990` | `founding` | `union-of-1990` | The union of the Yemen Arab Republic and the People's Democratic Republic of Yemen on 22 May 1990. | "reunification", "the events" | `start` 1990 |
   | `event/january-1986-in-aden` | `battle` | `union-of-1990` | The fighting in Aden in January 1986. | "reunification", "the events" | `start` 1986 |
   | `event/the-war-of-1994` | `war` | `war-of-1994` | The war between the forces of the north and of the south, May to July 1994. | "war of secession", "war of unity", "occupation" | `start` 1994 |
   | `event/2011-and-the-transition` | `protest` | `2011-and-the-transition` | The protests of 2011 and the agreement by which the president handed over his office. | "revolution", "crisis" | `start` 2011 |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
5. For a needed account without a source, write the one sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing. A page does not wait for the answer when at most one needed account lacks a source and two accounts have one; else it waits, as “A framed page”, step 4, says.
6. Two fresh readers for each page and each card, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- “United”, never “reunified” as a settled fact. “The events” is not used as a name for January 1986.
- Who fired first in January 1986 and in 1994 is told by each account, never in the core.
- In 2011: protested, were shot, resigned, handed over. No party, tribe or school is given as the cause.
- People who may be living are named only by a public office of that day.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a source of the south names a listed organisation in its title: take the fact from a UN document or leave it out;
- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page or card of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check safety` | passes |
| `for p in event/the-union-of-1990 event/january-1986-in-aden event/the-war-of-1994 event/2011-and-the-transition tension/was-1990-a-union-of-equals; do if ! grep -q "\"id\": *\"$p\"" content/reviews/pages.json; then echo $p; fi; done` | prints nothing, or only what waits: those are named with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=300-600 account=100-200 content/en/event/the-union-of-1990.md content/en/event/january-1986-in-aden.md content/en/event/the-war-of-1994.md content/en/event/2011-and-the-transition.md` | core 300 to 600 words; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-50b-five.md 5 content/en/event/the-union-of-1990.md content/en/event/january-1986-in-aden.md content/en/event/the-war-of-1994.md content/en/event/2011-and-the-transition.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 3: both governments of 1990, and in 1994 the government in Sana'a and the leaders in Aden who declared a state, stand on the page or in its list of gaps. |
| `for p in event/the-union-of-1990 event/january-1986-in-aden event/the-war-of-1994 event/2011-and-the-transition; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| `npm run check:built` | passes; it holds the pages of the kinds A, B and C to the text card and to the quiet look |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
