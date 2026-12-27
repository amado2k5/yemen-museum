# Y-30c · Peoples: the Mahris, the Soqotris, the people of the north, the people of the south

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a; Y-30b |
| May run beside | every other order of group B but Y-30a to Y-30c: these three run one after the other, because all write `ingest/selected/communities.json`; with the others it shares `schema/perspectives.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 4 pages, each of 400 to 700 words and at least 5 citations. Counted from the list of labels in section 1 of the frames (13 communities) |
| Second reader | yes, two fresh readers for every page, with the sources open: neither the writer nor the corrector |

## Goal

The Mahris and the Soqotris have pages in which their own languages stand first. The people of the north and the people of the south have pages as the labels of the museum name them, so that the pages of 1990 and 1994 have a voice to stand on.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, sections 2.17, 2.24 and 2.32; `docs/engineering/02-journeys.md`, section 2.7.

## Inputs

- **The frame of this order:**

1. **The row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: D.
   - The agreed core is taken from: each community's own published sources; UN reports on arrests and trials.
   - Perspectives, in this order: The community's own account first; Academic consensus; findings of UN bodies stand in the agreed core, dated.
   - The museum's own words: the name the community uses for itself; arrested, tried, expelled, by "the authorities in Sana'a" as a UN body reports.
   - Left to those who use them: names given by others; "sect"; "heretic"; "dialect" for a language.

- **A gap of the frames:** section 2 has no row for the people of the north and the people of the south, though section 1 has their labels and the information architecture, section 2.32, asks for their pages. They take the form of the row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra” (kind D, own account first). The gap is reported; nobody waits for it.
- **Sources of the communities themselves, and beside them:** The Mahris: poems and tales with the speaker's name in open recordings; the article (Q3375759). The Soqotris: books and recordings by islanders with their names; the article (Q16699315). The people of the north and of the south: memoirs, songs and interviews in print by people who speak of themselves as such; the census figures of the two republics of 1986 and 1988, when the ground work has them. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Whose own voice** (“A framed page”, step 17): yes or no for each source of the list above.

   | Source | Own voice of | Yes or no |
   |---|---|---|
   | poems and tales in open recordings, with a named Mahri speaker | the Mahris | yes, with the scholar named who recorded them |
   | books and recordings by islanders with their names | the Soqotris | yes |
   | memoirs, songs and interviews in print by people who say that they are of the north, or of the south | the people of the north; the people of the south | yes, each for its own side |
   | the articles Q3375759 and Q16699315; the census figures of the two republics | nobody | no: core and academic view |

- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `group/mahris` | `The Mahris' own account` | needed | the poems, with the names of their poets, that Liebhaber prints in “Mahri Oral Poetry and Arabic Nabaṭī Poetry”, 2015, `10.4000/cy.2973` | found, not opened |
   | `group/mahris` | `Academic consensus` or `Academic debate` | needed | Susanne Dahlgren, “The Saudis Bring War to Yemen’s East”, MERIP, 2019, `https://www.merip.org/2019/03/the-saudis-bring-war-to-yemens-east/`: on the people of al-Mahra and their protest. Also, when it can be read: Watson, *The Structure of Mehri*, 2014, `10.2307/j.ctvc16p1b` | opened |
   | `group/soqotris` | `The Soqotris' own account` | needed | the tales, with the names of their tellers, in *Corpus of Soqotri Oral Literature*, 2015, `10.1163/9789004278400`, and its second volume, 2018, `10.1163/9789004376205` | found, not opened |
   | `group/soqotris` | `Academic consensus` or `Academic debate` | needed | Nathalie Peutz, “Revolution in Socotra”, MERIP, 2012, `https://www.merip.org/2012/05/revolution-in-socotra/`. Also, when it can be read: the notes of the editors in the same two volumes | opened |
   | `group/people-of-the-north` | `The people of the north's own account` | needed | none | none known |
   | `group/people-of-the-north` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Willis, *Unmaking North and South*, 2013, `10.1093/acprof:oso/9780199327003.001.0001`; Day, *Regionalism and Rebellion in Yemen*, 2012, `10.1017/cbo9781139135443` | found, not opened |
   | `group/people-of-the-south` | `Academic consensus` or `Academic debate` | needed | Susanne Dahlgren, “The Snake with a Thousand Heads”, MERIP, 2010, `https://www.merip.org/2010/09/the-snake-with-a-thousand-heads/`. Also, when it can be read: Willis, *Unmaking North and South*, 2013, `10.1093/acprof:oso/9780199327003.001.0001`; Day, *Regionalism and Rebellion in Yemen*, 2012, `10.1017/cbo9781139135443` | opened |
   | `group/people-of-the-south` | `The people of the south's own account` | needed | Ali Nasser Muhammad, *Dhakirat watan: ʿAdan wa-l-wahda al-yamaniyya*, in Arabic: a book by a former president of the south, who was himself a party in January 1986; the page says so | found, not opened |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `group/mahris` **waits**: `The Mahris' own account`.
   - `group/soqotris` **waits**: `The Soqotris' own account`.
   - `group/people-of-the-north` **waits**: `The people of the north's own account`, the academic account.
   - `group/people-of-the-south` **waits**: `The people of the south's own account`.

   When the page of the south goes in before that of the north, its closing part says that the page of the north is not written yet.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is. A page of kind D has the community's own account first.
- Record class: `group`. The slice has none: see the engine's `docs/engineering/02-architecture.md`, section 5, and `fixture/data/group/test-00.jsonl`.
- **Files that this order writes:** `content/en/group/<slug>.md` with its `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; `content/reviews/pages.json`; the records that Y-04 did not make, by “Records by hand”, in `ingest/selected/communities.json` (Y-30a wrote its step); `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-30c-mahri-soqotri-north-south` from `main`. Look in `data/group/` and `data/topic/` for each community by its item. If Y-04 made a record of the class `group`, its id stands. If not, write it by hand, with the slug below. **Each record carries `tie`,** the sentence of the table, with its source in `x.s.tie`, and where a source names a town or a valley also the edge `["lived_in","place/<id>",{"s":<n>}]`. Without one of them a community gets no page, and no check says so. If the source says it otherwise, write what the source says.
2. **The pages:**

   | Community | Record | Item | `tie`, to be read in a source | Label of its account |
   |---|---|---|---|---|
   | the Mahris | `group/mahris` | Q3375759 | “Mahris live in al-Mahra and on Socotra.” | `The Mahris' own account` |
   | the Soqotris | `group/soqotris` | Q16699315 | “Soqotris live on Socotra.” | `The Soqotris' own account` |
   | the people of the north | `group/people-of-the-north` | none was read | “They lived in the Yemen Arab Republic until 1990.” | `The people of the north's own account` |
   | the people of the south | `group/people-of-the-south` | none was read | “They lived in the People's Democratic Republic of Yemen until 1990.” | `The people of the south's own account` |

   Write the pages of the north and of the south together, and give them to the same two readers.
3. **The record and the frame of each page.** `label` is the community's name as the first column of the table above has it, with a capital letter and without “the”. `kind` of the frame is D; it has no `order`, because the engine asks for one only in the kinds A and E. `labels`: the community's account first, then `Academic consensus` or `Academic debate`. Names that others gave are added to `left_to_others` as the cited sources print them:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | `way_out` |
   |---|---|---|---|---|---|
   | `group/mahris` | `people` | `communities-of-yemen` | The people of al-Mahra, who speak Mehri. | "dialect", "sect", "heretic" | `area/mahra` |
   | `group/soqotris` | `people` | `communities-of-yemen` | The people of Socotra, who speak Soqotri. | "dialect", "sect", "heretic" | `area/islands` |
   | `group/people-of-the-north` | `community` | `people-of-the-north-and-the-south` | The people of the land that was the Yemen Arab Republic until 1990. | "backward", "tribal" | `area/highlands` |
   | `group/people-of-the-south` | `community` | `people-of-the-north-and-the-south` | The people of the land that was the People's Democratic Republic of Yemen until 1990. | "separatist", "secessionist" | `area/aden-and-its-coast` |

4. **The text of each page:** the agreed facts (“Where they live and lived”, numbers with who counted and when, languages, since when they are attested, what they made); “The order of these accounts is fixed and says nothing about their weight.”; the community's own account from its own source; the academic view beside it; the names that others gave, with who used them; the way out.
5. **When no source of the community's own can be read,** the page waits, as “A framed page”, step 4, says, and nothing of it is committed; the record keeps `"flags":["below-floor"]`, and `contested` where it has it; one row in `docs/work-orders/QUESTIONS.md` names the source that is wanted; the other pages of this order are merged without it. Look for it before anything is written, first in `docs/work-orders/accounts-found.md` of Y-09a, then for each account that is not “opened” in the table, and name in the hand-back where you looked, in this order: the harvest; a society, council or temple trust of the community that has a public page; a printed book or a recorded interview by a member. Send what is missing to `ground-work`. The page `/peoples/` then prints “Its page is not written yet.” behind the name.
6. Two fresh readers for each page, one after the other. Repair, read again, and write the lines. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The title is the name that the community uses for itself, with the source that shows it.
- No sentence says what a community “really” is, believes or comes from. The verbs are “says”, “tells”, “keeps”.
- Living members are not named as examples, unless they have a record of their own. No community is a side in a war.
- No total of a community is printed without its counter and its year; where two differ, both stand.
- The hard block binds every sentence: section 3 of the frames.
- Mehri and Soqotri are languages. “Dialect” stands only with who uses it.
- **“The people of the north” and “the people of the south” are names for two states' citizens before 1990,** with one page each of like length. They are no peoples by descent, no faiths and no armies. The page says so in its first sentence.
- “The north” is never the name of a side in the war since 2014.
- Forces that sought a separate south since 2007 are no account of the people of the south: a party's statement is a party's statement. They are told by Y-52a in the words of the frames.
- Poems and tales are given with the speaker's name as the recording gives it, and at most 25 words from a work that is not free.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- an author of the south speaks for a party that a list holds: the source is not used;
- the pages of the north and the south differ in length by more than a fifth;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py views page=400-700 account=100-200 content/en/group/mahris.md content/en/group/soqotris.md content/en/group/people-of-the-north.md content/en/group/people-of-the-south.md` | 400 to 700 words on the whole page; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-30c-five.md 5 content/en/group/mahris.md content/en/group/soqotris.md content/en/group/people-of-the-north.md content/en/group/people-of-the-south.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 4: a memoir of one person is “one writer of the south”, not “the south says”. |
| `for p in group/mahris group/soqotris group/people-of-the-north group/people-of-the-south; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines. Where Y-04 made the record, use its id |
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page of this order as unread |
| `node .engine/bin/museum.ts check frames`, `check own-voice` and `check safety` | all pass |
| `/peoples/`, read in the built page | behind each name that the loop above prints stands “Its page is not written yet.”; each other name of this order is a link |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: a table by community: record made by whom, own source, academic source, answers of the readers, or why it waits.
