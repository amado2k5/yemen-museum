# The work orders of The Terraces, the museum of Yemen

61 orders turn the thin slice of this museum into the whole museum: 10 of the foundation (group A), 46 of content and of the museum's own pages (group B), 5 that end the work (group C). 35 of them end with
a second reader. Each order is one branch and one pull request, and an agent that has read nothing else can do it: it reads the engine's
`docs/work-orders/README.md` (the rules of every order), the order, and the passages of this file that the order names.

Written on 26 December 2026 by Claude Opus 5.6, from the museum's documents, the slice on `main` at `2eecef1`, the engine's `main`, and single articles that
were read that day. **Of the harvest only the first part stands** (27 December 2026): the extract of Wikidata, the check lists and the extract of OpenStreetMap. Their numbers stand under “What stands, and what does not yet”; every other size
says “estimated” and from what. Y-01 and after it Y-09a can be done at once; Y-02 to Y-09 begin as that part says.

`STATE.md` has one line for each order; `QUESTIONS.md` takes what an order cannot decide; `proof.py` and `waiting.mjs` hold the proofs that no command of the engine gives.

## The orders

| ID | Title | Needs | May run beside | Model | Second reader | Size |
|---|---|---|---|---|---|---|
| Y-01 | [The base lists](Y-01-base-lists.md) | the thin slice (merged as pull request 12) | nothing: every other order of this folder waits for it | Sonnet | no | 13 eras, 8 heights, 14 holders, 25 sources, 22 governorates; 20 files of the slice (counted with `wc -l … |
| Y-02 | [Places: the gazetteer, and the metres of every height](Y-02-places.md) | Y-01; E-01 with its step for heights; E-09 for the outline; the harvest as far as “What stands, and what does not yet” of the README says; the manifest lines for `index/` | Y-09a, and Y-08 | Sonnet | no | estimated: 4,000 to 12,000 records, from the four countries of the engine's `contracts/places.md`, section 8. Wikipedia … |
| Y-03 | [islam.museum's records of this land](Y-03-islam-museum-records.md) | Y-02; E-02; the harvest as far as “What stands, and what does not yet” of the README says | Y-09a, and Y-08 | Haiku | no | estimated: 100 to 1,100 records, from the four counts of `contracts/im.md`, section 8 (472, 1,085, 709 and 98). Yemen … |
| Y-04 | [States, rulers, persons, events and works](Y-04-states-rulers-persons.md) | Y-03; E-03; the harvest as far as “What stands, and what does not yet” of the README says; the manifest lines for `index/` | Y-09a, and Y-08 | Sonnet | yes | estimated: 5,000 to 30,000 records, from `contracts/wikidata.md`, with `max_records` 80000; 33 states and dynasties in … |
| Y-05 | [Objects from the open collections](Y-05-objects.md) | Y-04; E-13; the harvest as far as “What stands, and what does not yet” of the README says | Y-09a, and Y-08 | Sonnet | yes | estimated: 150 to 1,000 records, from the numbers of the sister museum of Pakistan (500 to 1,000). The slice has four … |
| Y-06 | [Pictures](Y-06-pictures.md) | Y-05; E-14; the harvest as far as “What stands, and what does not yet” of the README says | Y-09a, and Y-07 and Y-08 | Sonnet for the import; Opus for every look | yes | estimated: 500 to 5,000 pictures, from the plan of the ground work for the sister museum of Pakistan (13,745 files at … |
| Y-07 | [Roads and sea roads](Y-07-routes.md) | Y-02; E-12 | Y-09a, and Y-03 to Y-06 | Sonnet | no | 10 roads by hand (the table of “Steps”); how many Itiner-e or another data set adds is counted on the day |
| Y-08 | [The library: books, articles, inscriptions](Y-08-library.md) | Y-01; E-10; E-11; the harvest as far as “What stands, and what does not yet” of the README says | Y-09a, and Y-02 to Y-07 | Sonnet | no | estimated: 50 to 200 books and articles, from the list “What the orders of Yemen need” of this folder's README; … |
| Y-09 | [Flags, gaps, and the sharing out of the accounts](Y-09-flags-and-gaps.md) | Y-03; Y-04; Y-05; Y-06; Y-07; Y-08 | Y-09a, which touches no record; no other: it reads every record | Sonnet; the second reader Opus | yes | every record of `data/`, counted with `wc -l data/*/*.jsonl`; estimated 10,000 to 40,000 after Y-04. The slice has 24 … |
| Y-09a | [Open sources for the framed pages](Y-09a-open-sources-for-the-framed-pages.md) | Y-01 | every other order of group A: it reads the harvest and the web, and changes no record. It shares … | Opus | yes | 45 pages with 75 needed accounts that are not in hand; at most 20 minutes a page, so 15 hours at the most. Counted from … |
| Y-10 | [Era 1: The first people and the first farmers](Y-10-the-first-people.md) | Y-09 | every other order of group B | Opus | no | estimated: 5 to 12 accounts, because few sites of this era have an item. The exact number of accounts is the row count … |
| Y-11 | [Era 2: The caravan kingdoms: Saba, Ma'in, Qataban, Hadramawt, Awsan](Y-11-the-caravan-kingdoms.md) | Y-09 | every other order of group B | Opus | no | estimated: 20 to 40 accounts, from the 19 items (Q numbers) of “Steps”. The exact number of accounts is the row count … |
| Y-12 | [Era 3: Himyar](Y-12-himyar.md) | Y-09 | every other order of group B | Opus | yes | estimated: 12 to 25 accounts, from the 7 items (Q numbers) of “Steps” and the kings of the check lists. The exact … |
| Y-13 | [Era 4: Rule from Aksum and from Persia](Y-13-rule-from-aksum-and-persia.md) | Y-09 | every other order of group B | Opus | yes | estimated: 8 to 15 accounts, from the 9 items (Q numbers) of “Steps”. The exact number of accounts is the row count of … |
| Y-14 | [Era 5: The coming of Islam and the governors of the caliphs](Y-14-the-coming-of-islam.md) | Y-09 | every other order of group B | Opus | yes | estimated: 12 to 25 accounts, from the 9 items (Q numbers) of “Steps” and the governors of the check lists. The exact … |
| Y-15 | [Era 6: The local dynasties: Ziyadids, Yu'firids, the first Zaydi imams, Sulayhids and others](Y-15-the-local-dynasties.md) | Y-09 | every other order of group B | Opus | yes | estimated: 25 to 45 accounts, from the 23 items (Q numbers) of “Steps” and the rulers of ten houses. The exact number … |
| Y-16 | [Era 7: Ayyubids and Rasulids](Y-16-ayyubids-and-rasulids.md) | Y-09 | every other order of group B | Opus | no | estimated: 20 to 35 accounts, from the 11 items (Q numbers) of “Steps”; the slice has the accounts of Zabid and of the … |
| Y-17 | [Era 8: Tahirids, the first Ottoman rule, the Kathiri sultans](Y-17-tahirids-ottomans-kathiris.md) | Y-09 | every other order of group B | Opus | no | estimated: 12 to 25 accounts, from the 11 items (Q numbers) of “Steps”. The exact number of accounts is the row count … |
| Y-18 | [Era 9: The Qasimi imams and the coffee ports](Y-18-the-qasimi-imams-and-the-coffee-ports.md) | Y-09 | every other order of group B | Opus | yes | estimated: 18 to 35 accounts, from the 14 items (Q numbers) of “Steps”. The exact number of accounts is the row count … |
| Y-19 | [Era 10: Two powers: the British at Aden, the Ottomans in the highlands](Y-19-two-powers.md) | Y-09 | every other order of group B | Opus | yes | estimated: 15 to 30 accounts, from the 12 items (Q numbers) of “Steps”. The exact number of accounts is the row count … |
| Y-19a | [Era 11: A kingdom in the north; a colony and protectorates in the south](Y-19a-a-kingdom-a-colony-and-protectorates.md) | Y-09; Y-19 for the form of the two columns | every other order of group B | Opus | yes | estimated: 18 to 35 accounts, from the 14 items (Q numbers) of “Steps”. The exact number of accounts is the row count … |
| Y-19b | [Era 12: Two republics](Y-19b-two-republics.md) | Y-09; Y-19 for the form of the two columns | every other order of group B | Opus | yes | estimated: 15 to 30 accounts, from the 9 items (Q numbers) of “Steps”. The exact number of accounts is the row count of … |
| Y-19c | [Era 13: One republic](Y-19c-one-republic.md) | Y-09; Y-50b; Y-51; Y-52a; Y-52b | every other order of group B | Opus | yes | estimated: 5 to 15 accounts, because most subjects of this era stand under a frame. The exact number of accounts is the … |
| Y-20 | [The height the Tihama](Y-20-tihama.md) | Y-09 | every other order of group B | Opus | no | estimated: 12 to 30 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-21 | [The height the escarpment](Y-21-escarpment.md) | Y-09 | every other order of group B | Opus | no | estimated: 8 to 20 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-22 | [The height the highlands](Y-22-highlands.md) | Y-09 | every other order of group B | Opus | yes | estimated: 40 to 80 accounts of places, the most of all heights. The exact number of accounts is the row count of this … |
| Y-23 | [The height Aden and its coast](Y-23-aden-and-its-coast.md) | Y-09 | every other order of group B | Opus | no | estimated: 12 to 25 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-24 | [The height the desert rim](Y-24-desert-rim.md) | Y-09 | every other order of group B | Opus | no | estimated: 10 to 25 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-25 | [The height Hadramawt](Y-25-hadramawt.md) | Y-09 | every other order of group B | Opus | no | estimated: 15 to 35 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-26 | [The height Mahra](Y-26-mahra.md) | Y-09 | every other order of group B | Opus | no | estimated: 5 to 12 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-27 | [The height the islands](Y-27-islands.md) | Y-09 | every other order of group B | Opus | no | estimated: 8 to 18 accounts of places. The exact number of accounts is the row count of this order in … |
| Y-30a | [Peoples: the Muhamasheen, the Tihamis, the Hadramis, the Hadramis abroad](Y-30a-muhamasheen-tihami-hadrami.md) | Y-09; Y-09a | every other order of group B but Y-30a to Y-30c: these three run one after the other, because all write … | Opus; both readers Opus | yes | 4 pages, each of 400 to 700 words and at least 5 citations. Counted from the list of labels in section 1 of the frames … |
| Y-30b | [Peoples: the Zaydis, the Shafi'is, the Ismailis, the Jews of Yemen, the Baha'is](Y-30b-the-faiths.md) | Y-09; Y-09a; Y-30a | every other order of group B but Y-30a to Y-30c: these three run one after the other, because all write … | Opus; both readers Opus | yes | 5 pages, each of 400 to 700 words and at least 5 citations. Counted from the list of labels in section 1 of the frames … |
| Y-30c | [Peoples: the Mahris, the Soqotris, the people of the north, the people of the south](Y-30c-mahri-soqotri-north-south.md) | Y-09; Y-09a; Y-30b | every other order of group B but Y-30a to Y-30c: these three run one after the other, because all write … | Opus; both readers Opus | yes | 4 pages, each of 400 to 700 words and at least 5 citations. Counted from the list of labels in section 1 of the frames … |
| Y-31 | [Scripts and languages](Y-31-scripts-and-languages.md) | Y-08; Y-09 | every other order of group B | Opus for the texts; Sonnet for the records | no; each text in a script is compared with its source letter by letter by a second run of the writer | 9 languages and 5 scripts: 13 texts and 1 short record. Counted from the concept, section 6, the page type of the … |
| Y-32 | [The trades: incense, coffee, the roads, the crops, and the works of hands](Y-32-the-trades.md) | Y-07; Y-09 | every other order of group B | Opus; the readers of the card Opus | yes | 6 pages of 400 to 700 words, 1 short record and 1 card. Counted from section 2.19 of the information architecture (five … |
| Y-40 | [Stories: the first walk, and the choice of the next nineteen](Y-40-stories.md) | Y-09; Y-07 for the roads | every other order of group B | Opus | no | 1 story and a list of 30 candidates; the floor of `museum.json` is 20 stories, so 19 are chosen |
| Y-40a | [Stories 1 to 6](Y-40a-stories-1-to-6.md) | Y-40 | every other order of group B, the other two orders of stories among them | Opus | no | Six stories of 600 to 1,200 words, each with five to eight parts |
| Y-40b | [Stories 7 to 12](Y-40b-stories-7-to-12.md) | Y-40 | every other order of group B, the other two orders of stories among them | Opus | no | Six stories of 600 to 1,200 words, each with five to eight parts |
| Y-40c | [Stories 13 to 19](Y-40c-stories-13-to-19.md) | Y-40 | every other order of group B, the other two orders of stories among them | Opus | no | Seven stories of 600 to 1,200 words, each with five to eight parts |
| Y-50a | [The airlift of 1949, Aden before 1967, the year 1962, and slavery](Y-50a-jews-aden-1962-slavery.md) | Y-09; Y-09a; Y-32 for the way out of two pages | every other order of group B | Opus; both readers Opus | yes | 5 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 … |
| Y-50b | [The union of 1990, January 1986, the war of 1994, and 2011](Y-50b-the-union-and-after.md) | Y-09; Y-09a | every other order of group B | Opus; both readers Opus | yes | 4 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 … |
| Y-51 | [The borders with Saudi Arabia and Oman, and the islands of the Red Sea](Y-51-borders-and-islands.md) | Y-09; Y-09a | every other order of group B | Opus; both readers Opus | yes | 4 pages; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the … |
| Y-52a | [The war since 2014, the hunger, the damage, and the old city of Sana'a](Y-52a-the-war-since-2014.md) | Y-09; Y-09a; Y-32 for the way out of one page | every other order of group B | Opus; both readers Opus | yes | 4 pages and 1 card; 12 states and Yemen, 13 communities; the core of each page 400 to 600 words, each account 100 to … |
| Y-52b | [The six rounds of war in Sa'da, the strikes, and the attacks](Y-52b-sada-and-the-strikes.md) | Y-09; Y-09a; Y-52a for the form of the pages of kind C | every other order of group B | Opus; both readers Opus | yes | 3 pages; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the … |
| Y-53 | [Peoples for whom the museum has no label yet](Y-53-peoples-without-a-label.md) | Y-09a; Y-30a; Y-30b; Y-30c | every other order of group B | Opus; both readers Opus | yes | estimated: 5 to 15 peoples as records, and a page for each that has a published source of its own; the list of step 1 … |
| Y-54a | [The Queen of Saba, the dam, the People of the Ditch, the Elephant, and the grave of Hud](Y-54a-what-is-told-of-saba.md) | Y-09; Y-09a | every other order of group B | Opus; both readers Opus | yes | 5 pages and 2 cards; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 … |
| Y-54b | [The Zaydi imams, the schools, the Ismaili states, the Sufis, and the leaves of the Great Mosque](Y-54b-imams-schools-sufis-and-leaves.md) | Y-09; Y-09a | every other order of group B | Opus; both readers Opus | yes | 5 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 … |
| Y-55 | [Inscriptions and bronzes abroad, looting, and the preserved bodies](Y-55-bronzes-inscriptions-and-bodies.md) | Y-05; Y-09; Y-09a; Y-31 for the way out of one page | every other order of group B | Opus; both readers Opus | yes | 4 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 … |
| Y-60 | [The maps](Y-60-maps.md) | Y-02 for the outline; Y-09, so that every place has its record and its importance; E-09; E-15; the extract of OpenStreetMap and the terrain in the harvest | every order of group B; it changes no record. It shares `site/templates/tools.ts` with Y-62 and Y-64, each … | Sonnet; the reader Opus | yes | frame `[41.5, 11.5, 55, 19.5]` of `museum.json`, zooms 4 to 12; the number of tiles comes from the plan of the builder. … |
| Y-61 | [Search](Y-61-search.md) | Y-09; Y-31 for the names of languages | every other order of group B; it changes `schema/search.json` and `schema/search-guides.json`, which no other … | Sonnet | no | 50 guides, 12 typed queries and 40 known people (`floors` of `museum.json`), and a list of 200 questions |
| Y-62 | [The graph and the stair](Y-62-graph.md) | Y-09 | every other order of group B | Haiku; Sonnet for the template of step 4 | no | the number of records after Y-09; limits 170,000 nodes and 340,000 relations (85% is 144,500 and 289,000). The floor … |
| Y-62a | [The profile, drawn from the heights of the land](Y-62a-the-profile-from-the-land.md) | Y-02 for the districts of each height; Y-08 for the records of sources; Y-09 | every other order of group B but Y-19 and Y-63 | Opus for the sources; Sonnet for the drawing; the reader Opus | yes | 8 heights, counted from `areas` of `schema/areas.json`; for each a lowest and a highest number of metres, so 16 … |
| Y-63 | [The landing pages and the profile](Y-63-landing-pages-and-home.md) | Y-10, Y-11, Y-12, Y-13, Y-14, Y-15, Y-16, Y-17, Y-18, Y-19, Y-19a, Y-19b, Y-19c; Y-20, Y-21, Y-22, Y-23, Y-24, Y-25, Y-26, Y-27; Y-32; Y-62a for the drawing of the profile | Y-50a to Y-55, Y-61, Y-62 | Opus for the words; Sonnet for the templates | no; a fresh reader comes in Y-71 | the landing pages of `docs/engineering/03-information-architecture.md`, sections 2.1, 2.2, 2.5, 2.7, 2.8, 2.9, 2.23, … |
| Y-64 | [The pages about the museum](Y-64-pages-about-the-museum.md) | Y-06; Y-08; Y-09; Y-60 for the credits of the maps | every other order of group B; no other order writes `aboutPages` in `site/templates/tools.ts` | Opus; the reader Opus | yes | 7 pages, counted from section 2.30 of the information architecture; their texts stand in `site/templates/tools.ts`, … |
| Y-65 | [The lines of the governorates](Y-65-the-lines-of-the-governorates.md) | Y-05; Y-09 | every other order of group B; no other order of this group writes `ingest/unit-lines.json` | Opus; the reader Sonnet | yes | 22 units (21 governorates and the capital city) by 13 eras: 286 entries, counted from `units` of `schema/admin.json` … |
| Y-70 | [Every screen and every reader](Y-70-every-screen-and-every-reader.md) | all of group B: Y-10 to Y-19c, Y-20 to Y-27, Y-30a to Y-30c, Y-31, Y-32, Y-40 to Y-40c, Y-50a to Y-55, Y-60 to Y-65 | nothing: it reads and repairs the whole site | Sonnet; Opus for what a screen reader hears | no | six screens by two themes by 30 kinds of pages: 360 looks, and the whole site by `check:browser` |
| Y-71 | [Ready to open](Y-71-ready-to-open.md) | Y-70, which needs all of group B: Y-10 to Y-19c fill the floors of the eras; these, Y-20 to Y-27, Y-30a to Y-30c, Y-31, Y-32, Y-53 and Y-50a to Y-55 the accounts and the … | nothing | Sonnet; the reader Opus | yes | 8 journeys, 5 workflows, one list of launch checks |
| Y-72 | [After the founder's first deploy](Y-72-after-the-first-deploy.md) | Y-71; the founder's first deploy to production | Y-81 | Sonnet | no | one deploy; a second one of at most 50 changed files |
| Y-80 | [The final import](Y-80-final-import.md) | Y-09; Y-65; `HARVEST-STATUS.md` gives Yemen as FINAL. Its last step, `check:launch`, needs the orders that fill the floors: Y-02, Y-06, Y-10 to Y-19c, Y-20 to Y-27, … | Y-70 to Y-72 wait for it when it starts first; else nothing | Sonnet; Opus for the looks and the reader | yes | the difference between the count of that day and the counts in the pull requests of Y-02 to Y-08. On 27 December 2026 … |
| Y-81 | [A second language, proved on ten pages](Y-81-second-language.md) | Y-63; Y-64; question 1 of the README | Y-72; Y-80 | Opus; the reader Opus, and a person who speaks the language … | yes | 10 pages and the 220 strings of `site/strings/en.json` (counted with `grep -c '": "' site/strings/en.json` on 26 … |

## What can run at the same time

- **Y-01 first, alone.** Then Y-02 to Y-05 one after the other; Y-06 after Y-05; Y-07 after Y-02; Y-08 beside any of them. Y-09 closes group A.
- **Y-09a needs Y-01 alone and runs beside all the others of group A.** It searches and touches no record. The orders with framed pages (Y-30a to Y-30c, Y-50a to Y-55, Y-53) wait for it.
  **The framed pages today,** counted from the tables of the orders by `python3 -I docs/work-orders/proof.py sources`: **47 pages; 2 have every needed account in hand; 5 have one gap; 40 would wait.** 75 accounts on 45 pages are to be looked for. This is a warning and no decision: Y-09a searches first, and then the order of the page.
- **Group B after Y-09:** up to six orders at the same time. Orders that share a file merge one after the other (“Files that several orders write”).
- **First in group B:** the example pages, because later orders take their form: Y-51 (kind B), Y-30a (D) and Y-54a (E) at once; Y-50a (A) and Y-52a (C) after Y-32; Y-55 (G) after Y-31. The page of kind F is there.
- **One after the other:** Y-30a, Y-30b, Y-30c, then Y-53. Y-32 before Y-50a and Y-52a (the way out of three pages). Y-52a before Y-52b.
- **The eras with two columns:** Y-19 before Y-19a and Y-19b. The last era, Y-19c, after Y-50b, Y-51, Y-52a and Y-52b.
- **Y-60 as soon as** E-15 is there: it needs no text of group B. **Y-40 before** Y-40a, Y-40b and Y-40c, which run beside each other.
- **Y-62a as soon as** Y-09 is merged: its sources need time, and the home page waits for it. **Y-63 after** all eras, all heights, Y-32 and Y-62a. Y-65 after Y-05 and Y-09, best when most accounts are written.
- **Group C one after the other:** Y-70, Y-71, the founder's deploy, Y-72. Y-80 runs on the day the harvest is FINAL, wherever the others stand. Y-81 waits for question 1.

## Open for the founder

| No. | Question | Answers to choose from | Waits | Until the answer |
|---|---|---|---|---|
| 1 | Which language comes first after English? | (a) Arabic, the language of nearly all visitors from this land and of its books: this is the advice of the author of these orders. (b) Hebrew, for the families of the Jews of Yemen. (c) Indonesian, for the families from Hadramawt. | Y-81 alone | the museum is in English, with names in their own scripts |
| 2 | May the museum write to anybody for a source: the National Museum in Sana'a, a society of the Muhamasheen, of the Baha'is, of the Jews of Yemen, or a scholar of Mehri and Soqotri? | (a) No contact; published sources alone. (b) Yes, and the founder names whom and signs the letter. | nothing | no order writes to anybody; an account without a published source of its own is named as missing |

Everything else is settled, and an order that meets it does as the frames, the concept or this README say.

**Settled by the founder's decisions of 26 December 2026 or by the engine, and not to be asked again:** that the map draws no border, in this museum as in the seven others (Y-60); the words for the parties to the war since 2014 (section 4 of the frames; sentences 1 to 13); that sentence 12 is told; where a page waits for its readers; the private lists (`private:check`, one number); which picture passes (the engine's `tools/safety/pictures/rule.ts` and `flags:lock`); the order of accounts (the engine's `schema/perspectives.json`); how the twenty stories are chosen (Y-40); that a people gets a label only with a published source of its own (Y-53); that a book which is free in the United States alone is read and cited, and not copied.

## What the orders of Yemen need

What has come since 26 December 2026 stands under “What stands, and what does not yet”. Y-01 sends the rest of this list to `ground-work`. A general request for four museums stands already in
`/Volumes/LaCie/country-museums/REQUESTS-pakistan-yemen-sudan-algeria.md`; this list says it for each order. Licences are to be read by the ground work; “read and cite” means that no text is copied.

| What | For which orders | Note |
|---|---|---|
| **First of all:** manifest lines for the files of `index/`. All of them stand; without the lines the importers stop. The exact list is row 1 of `QUESTIONS.md` | Y-02, Y-04, Y-09 | without them group A does not go beyond its settings |
| Items that the orders name and the extract lacks: 70, above all the Hamdanids of Sana'a Q1573264, Turan-Shah Q1400207, the Queen of Saba Q159888, the airlift Q113016, the year of the Elephant Q1265281; the years and fathers of the Rasulid sultans | Y-04, Y-15, Y-16, Y-50a, Y-54a | the orders make by hand what does not come |
| The 21 governorates, the capital city and the 333 districts: items, outlines, licence; an outline of the country | Y-02 makes the file; Y-03, Y-60 and Y-65 read it | an outline that has Socotra as its own governorate |
| Pleiades, al-Thurayya, Copernicus heights, ESA WorldCover, Natural Earth, the extract of OpenStreetMap | Y-02, Y-60 | frame 41.5 to 55 east, 11.5 to 19.5 north |
| Open collections by origin, with provenance and pictures: Metropolitan Museum, Walters, Cleveland, Chicago, Minneapolis, Smithsonian (National Museum of Asian Art above all), Penn Museum, Wellcome; later the Rijksmuseum and the coin cabinet of Berlin | Y-05, Y-55 | the words to look for stand in Y-05 |
| Pictures on Wikimedia Commons by height: terraces, tower houses, Shibam, Zabid, Sana'a before 2014, Marib, Socotra, Aden; old maps before 1900 with maker and year | Y-06, Y-20 to Y-27 | no picture of the war |
| Ancient South Arabian inscriptions as text with reading and translation, and the terms of the corpus DASI, `https://dasi.cnr.it/` | Y-08, Y-11 to Y-13, Y-31 | at least 30 inscriptions, among them RES 3945, RES 3946 and that of Abraha of 548 CE |
| Palm-stick texts with edition; a Sabaic dictionary and grammar; a Mehri and a Soqotri lexicon; open recordings with the speaker's name | Y-26, Y-27, Y-30c, Y-31 | |
| Scanned books, by page: Kay 1892 `yamanitsearlymed00umar`; Derenbourg 1897 `kitabfihialnukat01umaruoft`; Bent 1900 `southernarabia00bentuoft`; Miles 1919 `countriestribeso01mileuoft`; Whiteway 1899 `riseportuguesep00whitgoog`; Budge 1922 `queenofshebahero00budgrich`; Niebuhr in the English of Heron, 1792; Schoff's Periplus, 1912; Playfair on Aden, 1859; Strabo and al-Baladhuri in English; al-Hamdani, edition of 1884 to 1891; the *Gazetteer of Arabia*, 1917 | Y-07, Y-11 to Y-27, Y-54a | |
| Read and cite: Aitchison xi 1931 `in.ernet.dli.2015.49919`; Stark 1936 `in.ernet.dli.2015.76158`; Ukers 1935 `allabouttea00uker`; Gavin 1975 `adenunderbritish0000gavi`; Wilson 1989; Smith 1987; Sadek 1998; Robin 2015; Avanzini 2016 | Y-15 to Y-25, Y-32, Y-50a | |
| Open articles: the two chronologies `https://journals.openedition.org/cy/11` and `https://journals.openedition.org/cy/67`; al-Ashraf Umar on farming `https://journals.openedition.org/cmy/1892`; rock art `http://books.openedition.org/cefas/1630`; studies on obsidian, terraces, Zabid's canals, mud building, the coffee trade, the leaves of the Great Mosque, the preserved bodies | Y-10, Y-17 to Y-25, Y-32, Y-54b, Y-55 | licence of each |
| Papers of the United Nations and of UNESCO, for the list that the founder saves by hand: S/RES/179 (1963) with the reports on the observation mission; A/RES/1949 (XVIII); S/RES/924 and 931 (1994) with the reports of the Secretary-General of that June; S/RES/2014 (2011); S/RES/2051 (2012); S/RES/2140 (2014); S/RES/2201 and 2216 (2015); S/RES/2451 (2018) and the later ones on Yemen and on the ships of the Red Sea; S/RES/2199 and 2347; the yearly reports of the Panel of Experts from S/2016/73 and S/2018/68 on; A/HRC/18/21, A/HRC/42/17, A/HRC/45/6, A/HRC/48/20; A/68/382 and A/68/389; SC/13780 and the other press statements on attacks; the studies of the UN Development Programme on the dead of the war; the counts of cholera and of food security by year; the decisions of the World Heritage Committee on Zabid (2000), Sana'a and Shibam (2015) | Y-19b, Y-19c, Y-30b, Y-50a, Y-50b, Y-52a, Y-52b, Y-55 | no order waits: “Papers of the United Nations and of UNESCO”. A/HRC/39/43 and S/2015/217 were read in open copies |
| The treaties of 1934, 1992 and 2000 and the awards of 1998 and 1999, as text | Y-51 | |
| Red Cross reports on poison gas, 1967; League of Nations and Anti-Slavery Society on slavery; the laws and decrees on its end; constitutions of the two republics, the union agreement of 1990, the agreement of November 2011 | Y-19b, Y-50a, Y-50b | |
| Own published sources of the communities: Muhamasheen, Tihami, Hadrami and Hadrami abroad, Zaydi, Shafi'i, Ismaili (Sulaymani and Tayyibi), Jewish, Baha'i, Mahri, Soqotri, of the north, of the south | Y-30a to Y-30c, Y-50a, Y-50b, Y-54b | no page without one; no source whose title or author the hard block holds |
| Sunni, Zaydi and Ismaili chronicles and biographies in open editions; al-Khazraji in Arabic beside Redhouse; statements of Sunni scholars on the leaves of Sana'a | Y-15, Y-16, Y-54b | an Arabic book of 1931 or later is a citation only |
| Statements of holders on their South Arabian things: British Museum, Louvre, Kunsthistorisches Museum, National Museum of Yemen; seizures and returns by court or customs papers | Y-55 | |
| Three typefaces as files with their licence: Noto Sans Old South Arabian, Noto Serif Hebrew, Noto Serif Ethiopic (each under the SIL Open Font License 1.1) | Y-31, Y-11 to Y-13 | the museum has no file of them; until they are there the pages give the signs in words and in Latin letters |
| The heights of the land, step by step: a geological survey on the landforms; a national report with the zones of the land and their metres; an atlas or a gazetteer for Mahra and the islands | Y-62a | by page; no website was opened for this row, and no title is known yet |
| Census figures of 1986, 1988, 1994 and 2004; speakers by language, with counter and year | Y-20 to Y-27, Y-30c, Y-31 | |
| Papers that are closed to our programs or not found, for the list that the founder saves by hand: S/1994/642, S/1994/685 and S/1994/761, letters of the government of Yemen; S/2018/618, a letter of the United Arab Emirates; the agreement of 1 October 1992 between Yemen and Oman, in the treaty series of the United Nations; the awards of 1998 and 1999 and Yemen's pleadings, case 81 at pca-cpa.org; the report of the Red Cross on Yemen of 1967 at casebook.icrc.org; the statements of the Baha'i International Community on Yemen at bic.org; the release of the National Museum of Asian Art of February 2023 | Y-30b, Y-50a, Y-50b, Y-51, Y-52a, Y-55 | these sites answer our programs with a refusal, and no order tries to get past it |
| Accounts that were looked for on 26 and 27 December 2026 and not found: the position of Israel on the airlift; of Yemen on the airlift, on January 1986 (the People's Democratic Republic), on the war of 1994, on Sa'da, on the strikes, on the hunger and on the border with Oman; a Zaydi account of 1962; an own account of the people of the north, of the Tihamis, and of the Jews of Yemen on Mawza; a study on the attacks | Y-09a, Y-30a, Y-30c, Y-50a to Y-52b | Y-09a searches for them again, and each framed order names them under “What is not in hand today” |

## Passages that several orders share

An order points to a passage by its heading. The passage then belongs to the order, word for word.

### How a website is opened

The founder decided on 27 December 2026 that every website is opened in Chrome on their Mac, single pages and large collections alike.

- **In Chrome, with the browser tools.** No API of a website, no `curl`, no `wget`, no script that asks a website for pages, and no header of our own: Chrome sends its own.
- **`https://<host>/robots.txt` first,** in Chrome too, and written down with its day. **It no longer closes a site to a visit in Chrome:** the founder decided on 27 December 2026, in this project's own chat, that sites whose `robots.txt` turns AI readers or programs away may be visited in Chrome on their Mac, and files downloaded from them, under their authority. It still binds every script and program, without exception. Where an order says that a host is "closed to us" because of its `robots.txt` or names `schema/closed-sites.json`, this line goes before it. Go gently there: one page at a time, only the pages that a named account needs, never a whole collection.
- **No login, no paywall, no bot check, no CAPTCHA.** Where one appears, or the site refuses the page (403), the page is closed to us, and no other way in is tried: write it down and go on. The licence of a file still decides whether it is published or only cited.
- **An AI is never denied.** If a site or a person asks whether an AI is at work, the answer is yes.
- **Tabs of your own,** closed when you are done. One session at a time works in the browser: ask for it by the mailbox. Never sign out, never change an account.
- **A download goes through Chrome too,** books included: the founder agreed to it on 27 December 2026. Only a work that is free to download and that its licence or its age lets us keep; no pirate copy; nothing that the manifests, the catalogue or the queues of the ground work already hold. The file goes from the download folder to `MUSEUM_OWN_RAW`, with its line in the manifest.
- **A scan without a text layer is read with Apple Vision** on the Mac, with `country-museums/tools/ocr_book.py`, one book at a time. The ground work reads its books on the same Mac: ask it by the mailbox before you start.
- **A large collection is the ground work's.** Its own downloads go on by script (the founder, 27 December 2026: "Keep downloads running"). Ask it by the mailbox for what is missing, write the request into `QUESTIONS.md`, and go on with what the harvest already holds.

This passage stands above every other line of these orders that speaks of opening a page.

### The engine

```sh
npm run engine
```

It fetches the version of the engine that `museum.json` names into `.engine`. Then the commands of the order run. If it stops, stop and tell. `museum <command>` in an order means
`node .engine/bin/museum.ts <command>`. The pin in `museum.json` (`engine.ref`, `engine.sha`) is moved by the lead for all museums together: no order changes it.

An order after Y-09 that imports runs `private:check` and `flags:lock`.

### Where an open source is looked for

Y-09a goes this way for every framed page, and each framed order after it for what is still missing. The places, in this order:

1. The harvest and `own/`: `grep -il <word> "$MUSEUM_RAW"/manifests/*.jsonl`, `ls "$MUSEUM_OWN_RAW"`.
2. **Open studies:** DOAJ, OAPEN, DOAB, OpenEdition, the repositories and theses of universities, and the open issues of a journal. Search the subject in English, French, German and Arabic.
3. The community's own associations, mosques, synagogues, foundations, archives and newspapers, in its own language too.
4. Ministries, the state's news agency, the official journals and the debates of parliaments.
5. Wikisource and the Internet Archive, for texts out of copyright alone (“A book that is not in the harvest”).

The rules, for each of them:

- **`robots.txt` first,** in a command of its own; look at the answer; the page comes in a later command, and with a pause between two pages.
- **Look where an address leads before you open it.** A DOI, a short link and a link in a study lead elsewhere: `curl -sI <address>` without `-L`, read `location:`, and ask again at that host's `robots.txt`. When it names a closed host, stop there. On 26 December 2026 two links of an open site led to the closed documents of the United Nations.
- No login, no form, no way around a bot check or a pay wall, no mirror of a book in copyright. The hosts of `schema/closed-sites.json` stay closed; so do the document sites of the United Nations and of UNESCO, and Persée.
- **What was found on 27 December 2026:** `www.merip.org`, `www.arab-reform.net`, `quran.com`, `www.sefaria.org`, `en.wikisource.org`, `library.oapen.org`, `directory.doabooks.org`, `doaj.org`, `archive.org`, `brill.com` and `www.iis.ac.uk` let us in by their `robots.txt`; OAPEN, DOAB and DOAJ close their pages of search, so go by the address of the work. `www.iranicaonline.org` asks
  for twenty seconds between two pages. **OpenEdition** allows us in its `robots.txt` and then answers with a bot check: nothing was read there, and nobody goes around it. `dash.harvard.edu` answered with an empty page of the code 202, and `link.springer.com` and `bmcpublichealth.biomedcentral.com` with the code 503. Read each again on the day: it can change.
- **The academic account never rests on a book in copyright alone.** The first document that a page cites for it is one that anyone can open; a book in copyright stands beside it when you could read it.
- **A page that is read is saved** to `MUSEUM_OWN_RAW`, with its line in `ingest/own-manifest.jsonl`, only when it is out of copyright or its licence is CC0, CC BY or CC BY-SA. Everything else is read and cited: the address, the day and the place in the text are noted, and no copy is kept.
- A summary by a search engine or by another program is no reading. Whoever writes a row has opened the text and stands at the place.
- A source whose title or address the hard block stops is not cited, and it is not written down anywhere.

### Shared subjects

The engine's `registry/subjects.json` names 29 subjects for this museum, and `check:launch` asks for each. **The id is fixed, letter by letter.** No order makes a record of the same subject under
another id; a name that this folder or an article uses beside the label goes into `names` of that record with `"type":"variant"`. Where another museum is the home, the record has `own`, is short
(`kind`, `label`, `desc`, `tie`, sources) and gets no account here. `proof.py shared` compares the table with the records.

| `id` | `label` | Home | `own` | Made by | Item |
|---|---|---|---|---|---|
| `route/frankincense-route` | Incense road | yemen | no key | Y-07 | Q754999 |
| `state/aden-protectorates` | Aden protectorates | yemen | no key | Y-04 | Q1865132 |
| `state/british-aden` | British Aden | yemen | no key | Y-04 | Q49910 |
| `state/hadramawt` | Hadramawt | yemen | no key | Y-04 | Q369778 |
| `state/himyar` | Himyar | yemen | no key | Y-04 | Q289577 |
| `state/kingdom-of-main` | Ma'in | yemen | no key | Y-04 | Q1177379 |
| `state/qataban` | Qataban | yemen | no key | Y-04 | Q748595 |
| `state/rasulids` | Rasulids | yemen | no key | there, from the slice | Q2132267 |
| `state/saba` | Saba | yemen | no key | Y-04 | Q216068 |
| `state/sulayhids` | Sulayhids | yemen | no key | Y-04 | Q2364248 |
| `state/tahirids` | Tahirids | yemen | no key | Y-04 | Q2342941 |
| `state/zaydi-imams` | Zaydi imams | yemen | no key | Y-04 | Q5261548 |
| `state/ziyadids` | Ziyadids | yemen | no key | Y-04 | Q207017 |
| `topic/coffee-trade` | Coffee trade | yemen | no key | Y-32 | – |
| `topic/hadrami-diaspora` | Hadrami families abroad | yemen | no key | Y-30a | – |
| `topic/musnad` | Musnad (Old South Arabian) | yemen | no key | Y-31 | Q446074 |
| `route/pilgrim-sea-route-from-the-islands` | Sea road of the pilgrims from the islands | indonesia | `"indonesia"` | Y-07 | – |
| `state/abbasid-caliphate` | Abbasid Caliphate | iraq | `"iraq"` | Y-04 | Q12536 |
| `state/achaemenid-empire` | Achaemenid Empire | none in the registry | no key, and a `tie` that was read | Y-04 | Q389688 |
| `state/ayyubids` | Ayyubids | egypt | `"egypt"` | Y-04 | Q180114 |
| `state/fatimid-caliphate` | Fatimid Caliphate | egypt | `"egypt"` | Y-04 | Q160307 |
| `state/muhammad-ali-dynasty` | Muhammad 'Ali dynasty | egypt | `"egypt"` | Y-04 | Q142913 |
| `state/ottoman-empire` | Ottoman Empire | turkey | `"turkey"` | Y-04 | Q12560 |
| `state/parthian-empire` | Parthian Empire | iraq | `"iraq"` | Y-04 | Q1986139 |
| `state/rashidun-caliphate` | Rashidun Caliphate | im | `"im"` | Y-04 | Q12490507 |
| `state/sasanian-empire` | Sasanian Empire | iraq | `"iraq"` | Y-04 | Q83891 |
| `state/umayyad-caliphate` | Umayyad Caliphate | syria | `"syria"` | Y-04 | Q8575586 |
| `topic/arabic-script` | Arabic script and its hands | im | `"im"` | Y-31 | – |
| `topic/spice-trade` | Spice trade of the islands | indonesia | `"indonesia"` | Y-32 | – |

The items were read on 26 December 2026. A record whose `tie` no source gives is not made: its row stands in `docs/work-orders/QUESTIONS.md`, and `check:launch` then waits for the founder.

### Papers of the United Nations and of UNESCO

The document sites `documents.un.org`, `docs.un.org`, `un.org` with all its hosts, `undocs.org` and `whc.unesco.org` are closed to our programs. No order opens them, not even one page. **An open address can lead there:** a link of another site often sends the reader on to one of them. So look where an address leads before you open it: `curl -sI <address>` without `-L`, read `location:`, and stop when it names a closed host; never let a program follow by itself (`-L`). The founder saves the
papers by hand from a list that the ground work keeps. So:

1. The order names each paper by its document number, and one message to `ground-work` asks for all of them (“Ask the ground work”). Look first whether a paper has come: `grep -l "<number>" "$MUSEUM_RAW"/manifests/*.jsonl`.
2. **No order waits for a paper.** The page is written from what can be read, as the table of the order says. A label `Finding of <body>` stands in the frame only when the paper, or an open source that prints it, was read.
3. **The closing part of the page names the gap:** “The museum has not read the paper of the United Nations on <subject> (<document number>) yet.” An era names it under “what is not known”.
4. A finding may stand on a page through another open source that prints it, and the page names both: the paper by its number and paragraph, and the source where it was read. On 26 December 2026
   the `robots.txt` of `www.ohchr.org` and of `www.securitycouncilreport.org` allowed our program; read it again on the day, in a command of its own, before the first page is fetched.
5. The document numbers in these orders are pointers: the number is compared with the head of the paper before it is cited. A paper that names a listed organisation is cited by number and paragraph, and
   the fact is told in the museum's words; its name stands in no file, no note and no message.
6. When a paper comes later, Y-80, step 7, opens the page again, with two fresh readers.

### Work folders

Every command that imports needs these. `<id>` is the order's id in small letters, for example `y-02`.

```sh
export MUSEUM_WORK=/Volumes/country-build/work/<id>/yemen
export MUSEUM_RAW=/Volumes/LaCie/yemen-museum-raw
export MUSEUM_OWN_RAW=/Volumes/country-build/work/yemen/own
export MUSEUM_PRIVATE=/Volumes/LaCie/country-museums/private
export PLAYWRIGHT_SKIP_BROWSER_GC=1
mkdir -p "$MUSEUM_WORK"
```

- `MUSEUM_RAW` is read only. Nothing is ever written, moved or deleted there.
- `MUSEUM_OWN_RAW` holds the 20 files that `ingest/own-manifest.jsonl` names. They are there; order Y-01 checks them.
- `MUSEUM_PRIVATE` is read by the engine's tools alone. Never open, print or copy a file of it.

### Count the harvest

The later line of a path wins. The command prints number, source, kind and licence class, and then the sum.

```sh
timeout 60 python3 -I -c '
import json,glob,os,collections,sys
last={}
for f in sorted(glob.glob(sys.argv[1]+"/manifests/harvest_manifest*.jsonl")):
    if os.path.basename(f).startswith("._"): continue
    for l in open(f,encoding="utf-8"):
        if l.strip():
            d=json.loads(l); last[d.get("local_path")]=d
c=collections.Counter((d.get("source"),d.get("kind"),d.get("license_class")) for d in last.values())
for k,n in sorted(c.items(),key=lambda x:str(x[0])): print(n,*k,sep="\t")
print(len(last),"paths")' /Volumes/LaCie/yemen-museum-raw
```

On 27 December 2026 the sum was 204 paths: 201 of Wikidata of the kind `entities`, 2 of the kind `entities-extra` (all `cc0`), and 1 `map-extract` of OpenStreetMap (`odbl`). The first order that runs, Y-02, writes the table (number, source, kind, licence class)
with the day into its pull request, and the later ones compare with it.

### What stands, and what does not yet

Looked at on 27 December 2026, read only. Paths are below `/Volumes/LaCie/yemen-museum-raw/`:

| What | Path | Number |
|---|---|---|
| The items of Wikidata | `wikidata/entities/`, `wikidata/entities-extra/`, with lines in `manifests/harvest_manifest-wikidata.jsonl` | 203 files |
| The short form of all items | `index/wikidata/compact.jsonl.gz`, with `compact-summary.json` | 100,970 items; 30,146 with a label in English, 90,231 in Arabic; 59,648 with a position |
| Among them | the same file, by `instance_of` | 22 governorates; 338 districts, 336 with a position; 2,281 sub-districts; 18,758 villages, 306 with a position; 18,311 other settlements; 9,604 quarters; 4,619 valleys; 4,060 mountains; 36,779 mosques, of which 79 have an article in Arabic |
| The names of places | `index/gazetteer/yemen-places.jsonl`, with `yemen-summary.json` | 117,556 places from Wikidata and OpenStreetMap: 84,930 with a position, 107,041 with a name in Arabic; none from GeoNames. Its file of divisions is empty |
| The check lists | `index/must-not-miss/`, sizes in `summary.json` | 66 states and dynasties; 910 rows of rulers under 12 states; 1,431 people; 1,000 places, 763 with a position; 800 buildings and sites; 117 events; 46 works |
| The extract of OpenStreetMap | `/Volumes/LaCie/country-museums/osm/extracts/yemen.osm.pbf`, with its line in `manifests/harvest_manifest-osm.jsonl` | 71,268,971 bytes, of the planet file of 21 December 2026 |

**Not there yet:** manifest lines for `index/` (`QUESTIONS.md`, row 1); Pleiades and al-Thurayya; the heights of Copernicus; the land cover; Natural Earth; an outline of the country and its units; the open collections of the holders; the inscriptions; the books and articles;
the pictures of Wikimedia Commons.

**What each order of group A can do now:**

| Order | Now | Waits for |
|---|---|---|
| Y-01 | all of it | nothing |
| Y-02 | the settings of steps 4 to 9 that need the items alone, read in the short form | the lines for `index/`, before any import; the outline for step 3; the heights for step 10; Pleiades and al-Thurayya cost nothing when they are missing and come with Y-80 |
| Y-03 | nothing | Y-02 and its outline |
| Y-04 | all settings of steps 2 to 10 | the lines for `index/`, before the plan |
| Y-05, Y-06 | the settings | the collections; Commons |
| Y-07 | the roads by hand, after Y-02 | a data set of roads costs nothing when it is missing |
| Y-08 | nothing | books, articles, inscriptions |
| Y-09 | nothing | Y-02 to Y-08 |
| Y-09a | all of it, after Y-01 | nothing |

A setting that is written before its source stands is no import: the pull request says so, and the order stays `taken` until it has run whole.

### Read the state first

```sh
grep -n -i yemen /Volumes/LaCie/country-museums/HARVEST-STATUS.md
```

On 27 December 2026 the row still said **NOT STARTED**, though the first part stands: the manifests of the folder decide, not the row. Y-01 needs no harvest. An order of Y-02 to Y-09 runs as far as “What stands, and what does not yet” says.
Write the state, the day and the count of paths at the head of the pull request. When a source that the order names has
no line yet, import what is there, list the source under "Not here yet" in the pull request, and send the request of the
order to `ground-work`. The rest comes with Y-80.

### A book that is not in the harvest

The orders name about 40 works. None was in the harvest on 27 December 2026. A name such as `southernarabia00bentuoft` or `in.ernet.dli.2015.49919` is the item's name at
archive.org, as the articles of the English Wikipedia give it; look at the title page before the first citation, because an item can hold another volume. So:

1. Look first whether the book has come: `grep -l <name> "$MUSEUM_RAW"/manifests/*.jsonl`.
2. If not, **read the single pages that the text needs** at `https://archive.org/details/<name>`, after `https://archive.org/robots.txt`, and cite
   them by their printed page. The page that was opened gets its line in `ingest/own-manifest.jsonl` and its file in `MUSEUM_OWN_RAW`, as
   “Records by hand” says. Never fetch a whole book. A book that may only be borrowed is read and cited by the page that is open, and never copied.
3. A **whole** book, for a table, an index or many pages, is asked of `ground-work` (“Ask the ground work”).
4. **No order waits for one book alone.** A sentence that only that book carries is left out, and the pull request names it.
5. A work that an order names only by its author and year, without an address, was seen in the notes of an article or is known by its name, and was not opened. Find its record first; if it cannot be opened, it is not cited.

### An article of Wikipedia

The items (Q numbers) and revisions in these orders were read on 26 December 2026 in single articles of the English Wikipedia. Articles on towns and governorates of Yemen
often name listed organisations and say who holds a place today. **Cite such an article for old history, position and dates only,** at its `/wiki/` address with the revision
that you read, and quote no sentence of it on the years since 2004.

What an order says that a text “must tell” is a pointer to what belongs there. A year, a number or a name in it is written on a page only when the writer has read it in a
source. If the source says it otherwise, the source decides, and the pull request names the difference.

### Ask the ground work

One message for one order, with everything that it lacks, by the script of the mailbox:

```sh
python3 /Volumes/LaCie/country-museums/messages/mail.py send eight-countries ground-work "Yemen, <id>: <what>" < request.md
```

The message names the exact file, set or item, why the museum needs it, and the order that waits. Nobody waits for the
answer: finish the order without the material, or take the next one. Never start, stop or edit a job of the ground work.

### Run an import

1. `node .engine/bin/museum.ts private:check`. The three lists are in their folder before these orders begin. If the command finds one missing, stop and tell.
2. Write the settings file of the order, and add its step to `ingest/order.json` at the place that the order names.
3. `node .engine/bin/museum.ts ingest --plan --blocked-report "$MUSEUM_WORK/blocked.json"`. Compare the plan with the
   numbers of the order. A plan writes no record.
4. The same command without `--plan`, with `--on <today, as 2027-01-05>`.
5. An import that flags a Rasulid as a member of the Prophet's household is a fault to report, not to commit.
   Read every new file in `ingest/reports/`. No report in the repository holds a caught name; `blocked.json` stays in the
   work folder and is never copied, quoted or committed.
6. Run the same import again. It must change no file (`git status --short` prints the same list).
7. `node .engine/bin/museum.ts flags:lock`, and commit `schema/flags.lock.json`.
8. `node .engine/bin/museum.ts private:check --on <today>`, which writes the mark anew, then `npm run check`; commit `ingest/reports/private-lists.json` (“The mark of the private lists”).
   The report gives **one number** for all private lists together, and never an id or a name.

### The mark of the private lists

Any change in `content/`, `data/`, `schema/`, `ingest/` or `site/` makes the check `private-lists` fail until its mark is new. So every order that changes one of these runs
`node .engine/bin/museum.ts private:check --on <today>` **before** `npm run check`, commits `ingest/reports/private-lists.json`, and runs it again each time after `main` was merged in. It
prints one number and never an id or a name.

### Nobody can read who was left out

The engine leaves out whom it must. No table, question, report, proof, commit message or pull request lists a person without a record, nor says why one is missing, nor describes one. A table
over the lists of `index/must-not-miss/` has only the rows that have a record; all others are **one count, without a reason**. No order lists the items of attacks, of armed groups or of their members by number: the import brings the class, and the engine leaves out what it must. The private lists grow, so before every commit
`python3 -I /private/tmp/claude-501/s/999995619400/scratchpad/strip-held.py --check docs/work-orders/*.md docs/engineering/*.md` says 0; it prints counts only. No order puts a person into `leave_out` or `exclude`
of a settings file. If you think that somebody has a record and should have none, say it to the lead by “Ask the ground work”, with the id of the record, and write nothing into the
repository. Lists of states, places, monuments and works may name what is missing.

### Ids that an importer makes

An id that an importer makes is taken from the first plan or from `data/`, by the item, and never guessed: `grep -h '"wikidata":"Q131694"' data/*/*.jsonl` piped to `cut -c1-90` finds the record of an item. The orders
name some records of the import by the id that is expected. If the item has another id there, **the id of `data/` holds**, in ways out, edges, frames and cards:

| Named in the orders as | Item |
|---|---|
| `place/aden`, `place/sanaa`, `place/sada`, `place/ibb`, `place/jibla`, `place/marib`, `place/shibam`, `place/tarim` | Q131694, Q2471, Q991395, Q99648, Q1010816, Q335478, Q192518, Q1014010 |
| `monument/marib-dam`, `monument/great-mosque-of-sanaa`, `monument/the-grave-of-hud` | Q2303666, Q2548705, Q107018348 |
| `person/queen-of-saba`, `event/the-year-of-the-elephant` | Q159888, Q1265281 |
| `person/abraha` | the king of the inscription of 548 CE: by the name in `data/person/`, and by the inscription in his record |

An id that a hand list makes, and one of “Shared subjects”, stands as the order writes it.

### A repair of a record

A record under `data/` is never changed by hand. A wrong height, era, name or date is repaired where its importer reads it:

| The record comes from | The row stands in |
|---|---|
| `ingest/places` | `keep`, `leave_out` or `contested` of `ingest/places.json`; a wrong height: `units` of `schema/areas.json` |
| `ingest/wikidata` | `keep`, `leave_out` or `contested` of `ingest/wikidata.json` |
| an importer of objects | `places`, `home` or `elsewhere` of `ingest/objects.json` |
| a list by hand (`ingest/selected-…`) | that list in `ingest/selected/` |
| any of them, for one label, name, date or relation that a book or a page proves | `schema/record-fixes.json`, with its evidence (the keys stand in the engine's `tools/ingest/lib/fixes.ts`) |

**One place that belongs to another land than its governorate:** a row in `rels` of `schema/record-fixes.json` with `alone` true and the words of its source. A whole district: its Q number in `units` of
its height in `schema/areas.json`; the nearest unit wins.

**The flag `contested` stays.** A framed page needs its frame and the line of its two readers, never the removal of a flag. No order takes a flag out of `schema/flags.lock.json`.

`prov.by` of the record names its importer. Then run the import as “Run an import” says, and commit the settings and the changed records together: these are the
only lines of `data/` that an order of group B changes. More than ten repairs of one kind are one fault of a setting: write it as one row for `museum` into
`docs/work-orders/QUESTIONS.md` instead.

### Settled names that hold a refused word

The engine refuses in the museum's own voice, and in the label of a record, the words of its `schema/own-voice.json`: genocide, massacre, martyr, terrorist, traitor, liberation, occupation, conquest, uprising, rebellion, revolution, regime, coup, invasion,
pacification, relocation. For every order:

- **a. An official name** of a state, a party, an army, a treaty, a holiday or an institution that holds such a word gets a row in the museum's own `schema/own-voice.json`: `{"names":[{"name":"<letter for letter>","why":"<whose official name it is>"}]}`.
  Y-04 writes the file, with “National Liberation Front” (1963 to 1967); later orders add rows.
- **b. The label of an event** that merely needs the word gets plain words, by a row of `labels` in `schema/record-fixes.json`, `["<Q number>","<label of the item>","<plain words>","<reason>"]`: who did what, where, when.
- **c. A name that one side gives to an event** is no settled name: it stands inside the account of that side.
- **d.** Such a word is not repeated in `left_to_others` of a frame when a settled name on the page holds it.

Names of sources, works and media are not asked. `node .engine/tools/check/own-voice.ts` writes the labels that wait into `reports/own-voice-labels.md`, and `check:launch` fails while one is left.

### Files that several orders write

The engine's README gets a part with this name; it binds. In this museum these files are shared:

| File | Orders | Rule |
|---|---|---|
| `ingest/order.json`, `ingest/stamps.json`, `ingest/state.json`, `schema/flags.lock.json` | Y-02 to Y-09, Y-30a to Y-30c, Y-31, Y-32, Y-50a to Y-55, Y-53, Y-65, Y-80, and an order that repairs a record | the later one merges `main`, keeps every step, and runs the import and `flags:lock` again; the last two files are never merged by hand |
| `docs/work-orders/accounts-found.md` | Y-09a writes it; Y-30a to Y-30c, Y-50a to Y-55 and Y-53 read it | a later order that finds an account adds its row at the end of the first table |
| `schema/closed-sites.json` | Y-09a, and an order that meets a host whose `robots.txt` refuses us | add a row, change no other row |
| `ingest/own-manifest.jsonl` | Y-01, Y-09a, and every order that opens a page outside the harvest: Y-07, Y-10 to Y-27, Y-30a to Y-32, Y-40a to Y-40c, Y-50a to Y-55, Y-62a | add your lines at the end, one for each file; change no other line. Two orders that opened the same page keep one line: the first that was merged |
| `ingest/reports/private-lists.json` | every order that changes `content/`, `data/`, `schema/`, `ingest/` or `site/` | never merged by hand: merge `main`, then `private:check --on <today>` |
| `schema/sources.json`, `data/source/`, with `ingest/stamps.json` and `ingest/state.json` | Y-01, Y-08, and every order that cites a source without a record: Y-07, Y-10 to Y-27, Y-30a to Y-32, Y-40a to Y-40c, Y-50a to Y-55, Y-62a, Y-65 | add rows. After `main` is merged in, `museum.ts ingest base --on <today>` runs again and settles them |
| `ingest/frames.json` | Y-30a to Y-30c, Y-50a to Y-55, Y-53 | add one row for each framed page on a record that an importer made; change no other row |
| `schema/former.json` | Y-01, Y-05, Y-80 | add rows, after the import, because the import writes rows of its own; no row is ever taken out |
| `ingest/selected/communities.json`, `data/group/` | Y-30a, Y-30b, Y-30c | one after the other, in this order |
| `ingest/places.json`, `ingest/wikidata.json`, `schema/record-fixes.json` | Y-02, Y-04, Y-05, Y-09, then any repair | add rows, change no other row |
| `schema/areas.json`, `schema/admin.json` | Y-01, Y-02, then a repair by a height | one after the other |
| `ingest/maps.json`, `schema/geo/` | Y-02 (the outline, `units-1.json`), Y-60 (the other keys, `water.json`) | Y-60 adds, and leaves the outline and `units` as they are |
| `ingest/selected/shared.json` | Y-04 | no other order writes it |
| `schema/own-voice.json` | Y-04 writes it first; then every order that meets a settled name with a refused word | sorted by `name`; merged row by row; change no other row |
| `site/promises.json` | Y-60 (`search`, `atlas`, `about`); Y-06 (`media`, `about`), with the pull request that brings `derived/media/packs.json` | each its own keys; the sentence of `about` is made true again by the later one |
| `schema/first-rank.json`, `schema/picture-links.json` | Y-01, Y-04, Y-06 | one after the other |
| `schema/perspectives.json`, `content/reviews/pages.json` | Y-30a to Y-30c, Y-32, Y-50a to Y-55, Y-53 | add rows, change no other row |
| `site/data/pages.json` | Y-01 makes it; Y-16, Y-32, Y-50a to Y-55, Y-62 | add rows |
| `site/templates/axes.ts` | Y-19, Y-62a (`profile`), Y-63 | one after the other |
| `site/templates/tools.ts` | Y-60 (`mapPage`), Y-62 (`stairPage`), Y-64 (`aboutPages`) | each its own function |
| `site/scripts/map.js` and `site/scripts/map-address.js`, `derived/tiles/tiles.json`, `mapped` and `mapList` in `site/templates/land.ts`, the link to the map in `site/templates/record.ts` | Y-60 | no other order writes them |
| `site/addresses.lock` | every order that makes a page | never merged by hand: merge `main`, build, `addresses:lock` |
| `site/strings/en.json`, `site/check-pages.json` | Y-01, Y-19, Y-60, Y-62, Y-62a (the strings alone), Y-63, Y-64, Y-70 | add lines |
| `docs/work-orders/STATE.md`, `docs/work-orders/QUESTIONS.md` | every order | its own line or row |

### The proofs that no command of the engine gives

`docs/work-orders/proof.py` stands beside this file, and `waiting.mjs`, which lists the pictures that wait for a look. Both read and change nothing. `proof.py` ends with 1 when something is
missing or outside its limits. Run them from the root of the museum:

```sh
python3 -I docs/work-orders/proof.py            # prints the list of its commands
python3 -I docs/work-orders/proof.py words 120-300 content/en/place/zabid.md
node docs/work-orders/waiting.mjs met            # the pictures of one source
```

- **Every length in these orders is counted by `proof.py words`:** without the head, the headings, the lines that begin with `::`, and the
  citations. `wc -w` counts all of these and is not used.
- **A source** in `proof.py cited` is one record of `data/source/`: ten articles of one encyclopedia are one source.
- **A table that “Done when” names** stands in `docs/work-orders/proof/`, in the file that the row names, not in the pull request. Its last column holds the answer, and
  an empty last cell is an open row. Such a table names records by id. It holds no name of a private list and no name that the hard block catches.

### The look at a picture

- One rule decides for each picture: the engine's `tools/safety/pictures/rule.ts`. It passes a picture, refuses it or lets it wait.
- A picture that waits is not shown. It gets a look by a reader **who did not import it**, and by two readers where the
  rule asks for two.
- The look is written into `content/reviews/media.json`: the picture's id, `reader`, `date`, the answer (one of the
  rule's closed list, for example `no-people`, `people-alive-and-free`, `remains-before-1900`, `refuse`), `saw` (the hash
  of the file that was looked at), and in at least 30 letters and five words what the picture shows; then `second`.
- After the looks: import again, `node .engine/tools/media/derive.ts`, `node .engine/tools/media/pack.ts`, `flags:lock`.
- Refused in this museum, always: a figure of a prophet or a Companion in the art of any tradition; a photograph of the
  dead, the wounded, the starving or the detained; a picture of a bombed street or a broken house; weapons and parades; a picture with a slogan, a flag or
  an emblem of an armed organisation, or from the authorities in Sana'a; a photograph of a preserved body from the rock tombs.

### Records by hand

A record that no importer makes is written into a list `ingest/selected/<list>.json` and made by the step
`{ "name": "<list>", "run": "selected", "stage": "<stage>", "list": "<list>" }`. The shape is in the engine's
`contracts/selected.md`; the slice's own list is `ingest/selected/first.json`. Every row of `src` names a manifest line or a
place in a source that the museum has. **Each record says what binds it to this land:** a `tie` with its source in `x.s.tie`, or a year that gives its age, or an
area, or an edge to a place. A person, an object, a monument, an event, a work, a group, a topic or a route that has none of these gets no page, whatever
text is written for it, and no check says so (the engine's `site/lib/floor.ts`). A stop of a route and an edge to a person do not count. So every order looks that
`dist/<class>/<slug>/index.html` is there for each page that it writes. A page that was opened alone gets its line in `ingest/own-manifest.jsonl` and its
file in `MUSEUM_OWN_RAW`; its host's `robots.txt` is read first, and so is where the address leads (`curl -sI` without `-L`): a page that sends you on to a closed host is not opened. The hosts of `schema/closed-sites.json` and the document sites of the United Nations and of UNESCO are closed to us. No identifier is typed: it is read from the file that stands beside it.

**A record by hand is complete:** `id`, `kind`, `label`, `desc`, `src` and what binds it to the land; a framed page also `x.frame` and its row in `frames`. The order gives them in
its tables.

**A new source** is a row in `schema/sources.json`, not in a list of `ingest/selected/`: `id`, `kind`, `label`, `desc`, `lic`, `publisher`, `url`, and `terms`. In this order:

1. The `id` is made from the publisher or the author and the short title, for example `source/aja-year-book-1950`. `kind` is what it is (`book`, `article`, `document`, `web-page`), `label` the title on its title page, `publisher` as
   printed there, `url` the page that was read. `source/wikipedia-en` is one row for all articles and is there: title and revision stand in the citation, with the address `/wiki/…`.
2. `lic` is the class whose words the page itself prints; a book printed before 1931 whose author died more than 70 years ago is `pd`; a text without any word on rights is `read-only`, and nothing of it is copied.
   `terms` holds the page's own words on its licence and must read as that class; where the page has none, the key is left out.
3. `node .engine/bin/museum.ts ingest base --on <today>` makes the record that `cite/verify.py` reads. Then `private:check --on <today>`, and `check schema`: it compares `terms` with `lic`.
4. The second reader of the order, or the fresh reader of its pull request, compares each `lic` with the page.

**A script without a typeface.** A typeface comes only from a file that is there, in `site/fonts/src/`: Alegreya, Alegreya Sans, Markazi Text and one sign of Scheherazade New. For Musnad, Hebrew and Ge'ez there is no file yet: the page gives
the signs in words and in Latin letters, and `ground-work` has the request.

### A text and its citations

- A text stands in `content/en/<class>/<slug>.md` with the head `by`, `written` and, after a correction, `revised`.
  Pattern: `content/en/place/zabid.md` and `content/en/state/rasulids.md`.
- Every statement has `{cite:<source> <place>}`: a printed page, an item number, or an article with its revision.
  `uv run python .engine/tools/cite/verify.py <the text>` writes `<slug>.cites.json` beside it. A sentence without a source is
  not written.
- **Which source comes first:** a study with an open licence that was read; then a scanned book or gazetteer, by its
  printed page; then the holder's record; then Wikidata; then Wikipedia (“An article of Wikipedia”), at its `/wiki/` address with the revision that was
  read. Two of them where a date or a number differs, each named.
- A book of a colonial author gives facts, measures and dates. Its judgments of peoples are not repeated.
- The museum's own voice uses none of the words of the engine's `docs/engineering/08-editorial-method.md`, section 5, and no
  adjective of feeling. Short sentences. A child of ten can follow the first paragraph.
- Dates: BCE and CE; from 622 CE the engine sets the Hijri year. No year is taken from the working table of the concept.
- No quotation over 25 words from a work that is not free. No page is translated by machine and printed as a quotation.


- This museum has no margin notes. A hard word is explained in the sentence in which it stands.

### How the accounts are shared out

`docs/work-orders/accounts.md` is made by Y-09. It has one row for each record of importance 1 and for the half of the
records of importance 2 with the most language editions of Wikipedia (`floors.cornerstone_accounts` 1 and
`floors.major_accounts` 0.5 of `museum.json`), with the one order that writes its account:

| Record | Order |
|---|---|
| a subject of `docs/engineering/05-editorial-frames.md`, section 2 | the frame's order, Y-50a to Y-55 |
| `group` of the kinds people, community and faith | Y-30a to Y-30c; Y-53 for a people that these three do not name |
| `topic` of the kinds language and script | Y-31 |
| `topic` of a trade, a crop or a craft | Y-32 |
| `area`, `place`, `route` | the order of its height, Y-20 to Y-27 |
| every other record | the order of its era, Y-10 to Y-19c |

The table has seven columns, and nothing else in its last one:

| Record | Label | Class | Era | Height | Importance | Order |
|---|---|---|---|---|---|---|
| `place/taizz` | Ta'izz | place | 7 | the highlands | 1 | Y-22 |

An **account** is a text of 120 to 300 words with at least three citations from at least two sources. `proof.py accounts <order>` holds each to this, and to its page in `dist/`.

### An era

Every order Y-10 to Y-19c makes these, for one era. The page is type 2.6 of `docs/engineering/03-information-architecture.md`. The museum has no finished text of an
era: `content/en/period/ayyubids-and-rasulids.md`, from the slice, shows the head and the citations and is far too short.

1. **The years.** Read the row of the era in `schema/periods.json`, as Y-01 wrote it. If the records of the first import
   contradict a limit, change the row with its source, and say so in the pull request.
2. **The text of the era,** 600 to 900 words by `proof.py words` (700 to 1,100 in an era with two columns), at least 10 citations from at least 4 sources (the floors are 300 words
   and 5 citations). In this order: what changed at the beginning; how people lived; who ruled, and where; what was built, written and made,
   and what remains; what is not known; what came next. It names at least one place on each height that has records of the
   era, in the fixed order from the sea to the desert and beyond, and says which heights have no record yet.
3. **The accounts** of this order in `docs/work-orders/accounts.md`, all of them.
4. **The names that the page must hold.** Each name of the order that has a record has a page. A name without a record is **counted and not listed**: the pull request gives one number under
   "Not in the import", without a name, a Q number or a reason, because some names are of persons (“Nobody can read who was left out”). A state, a place, a monument or a work that is
   missing may be named in `docs/work-orders/QUESTIONS.md`. Nobody adds one from memory.
5. **A subject of the frames** has one dated line in the museum's words, and the link once its page is read. The rest belongs to the frame's order.
6. **An era with two columns** (10, 11 and 12) has the headings “The north” and “The south”, with words of like number. Neither is the main one.
7. **The lead picture,** at most one: a picture that passed its look, of a place or an object, never under a frame, never
   a person who is never shown. Without one the page is complete.

### A height

Every order Y-20 to Y-27 makes these, for one height. The pages are types 2.3, 2.4 and 2.10 of
`docs/engineering/03-information-architecture.md`. The address is `/height/<slug>/`; the text stands in `content/en/area/<slug>.md`.

1. **The text of the height,** 500 to 800 words, at least 8 citations, under the headings “The land”, “Water”, “Crops and houses” and what the height needs beside them: how high it
   lies, by the metres of two or three real places; its wadis, rains and wells; what grows and how houses are built; its towns; its
   languages; its eras in order. The eight heights are equals: none is a centre, an edge, a frontier or "remote".
2. **The metres.** Each number of metres has its place and its source. “Highest” and “lowest” stand only with a source.
3. **The languages of the height,** from a cited source with its year. Mehri, Soqotri and Razihi are languages.
4. **The accounts** of this order in `docs/work-orders/accounts.md`, all of them. A town's account goes era by era.
5. **The page of each era on the height,** `/height/<slug>/<era>/`: data only, and only for an era of which the height has a record. Read each one. A record with a
   wrong era or height is repaired as “A repair of a record” says.
6. **The roads** that cross the height: the account of each, when its row in `accounts.md` names this order.
7. **Nothing of today's power.** No sentence says who holds a place, whether a road is open, or whether a journey is safe.

### A framed page

The orders Y-30a to Y-30c, Y-53 and Y-50a to Y-55 make pages of type 2.24 (`docs/engineering/03-information-architecture.md`). The finished example is
`content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md` (kind F), its frame in `schema/perspectives.json`, its card
`content/tensions/origin-of-the-house-of-rasul.json` and its two lines in `content/reviews/pages.json`: two readers passed it.

1. **Write the frame** into `frames` of `schema/perspectives.json`: `frame`; `kind`; `order` only for the kinds A (`modern`) and E (`ancient`); `labels`: only the accounts that the page has, because the check
   asks for each label of the frame, in the order of the row; `Academic consensus` when a cited study says that scholars agree, else `Academic debate`; `left_to_others`, `way_out`. A label that is not yet in `labels` is added, in a form of
   `docs/engineering/05-editorial-frames.md`, section 1, and no other. **The record carries the same `frame`,** or the check `frames` fails: a record by hand has `"x":{"frame":"<frame>"}` in its row; a record that an
   importer makes gets one row in `ingest/frames.json`, `{ "<id>": "<frame>" }`, and the next import puts it on the record. Its flag `contested` stays.
2. **The agreed core:** 300 to 600 words of dated facts and counted figures, each figure with who counted it and when,
   and the range where counts differ. Its last paragraph says how the subject is remembered.
3. **The accounts,** each under `:: view <label>`, 100 to 200 words each. Each has its own `{cite:…}`, from a source **of its holder**: a published statement of that state with its
   date, or a publication of that community (step 17). That no account is more than one and a half times as long as another is an **aim, not a gate**: an account may be shorter when its sources say no more,
   and the page then says so in one sentence. `proof.py views` warns and does not fail.
4. **Which accounts a page cannot do without, and what happens when one has no source.** An account is never filled from another's words. Each framed order has a table “The document of each account”: for each label the exact paper, and **needed** or **wished**.
   - **Needed** are three: the academic view; the official position of the state whose act or claim the page tells; the own account of each people that suffered it. A finding of a court, a commission or a body of the UN is needed when the core has no
     other source. Every other label is **wished**: a third state, a second community, a holder, a neighbour.
   - **An official position rests on a dated paper of that state,** opened and read: its ministry of foreign affairs or its head, a law, a treaty that it signed, a white paper, a speech before its parliament. What another reports of it is none.
   - **Only what was opened is in hand.** A book that is known by its title, a paper that was asked for and an address that nobody opened count as missing. The framed order takes its documents from its own table first, then from `docs/work-orders/accounts-found.md` of Y-09a;
     when both have one for the same account, the open one that speaks most directly on the subject comes first, and both may be cited.
   - **Look first,** as “Where an open source is looked for” says and where Y-09a did not look. Before anything is written, the writer looks for each needed account that is not in hand, the academic one too: the community's own associations, foundations, newspapers and archives; the site of the ministry and the official journal; open books and theses;
     each after its `robots.txt`. The hand-back names where. A text that the engine's screen (`check safety`) stops is left out without a word.
   - **One needed account without a source** may stand under its label with this one sentence: “The museum has found no published text of <holder> on this subject.”, with `{cite:yemen-museum search of <day>}`. The first eight words stand letter by letter: the
     engine and `proof.py` know them. The readers then answer `gap-stated`, and `docs/work-orders/QUESTIONS.md` names the source that is wanted.
   - **A wished account without a source** has no label on the page and in its frame. The closing part says in one sentence whose account the museum has not read. It is no gap, and no page waits for it; the same holds for the paper of a UN body that is closed to us.
   - **The page waits** when two needed accounts lack a source, when fewer than two accounts have one, or when the own account is missing on the page of a community itself (kind D).
   - **A page that waits leaves nothing half done.** Its record keeps the flags `below-floor` and `contested`; no text, no frame row, no `x.frame`, no `x.tensions`, no row in `ingest/frames.json`, no card and no row of a card in `site/data/pages.json` is committed. One row in
     `docs/work-orders/QUESTIONS.md` names its id with the class (`topic/…`), the source that is wanted and where the writer looked: by that id `proof.py` passes over the text. The other pages of the order are merged without it.
   - Where a table asks for the states of a coalition or for “the own accounts of the communities” as one, one text of them is enough, and those without a text are named after `:: end`, in one sentence.
5. **The words that people use:** each word that the row leaves to others, with who uses it and a source.
6. **A doubt that a cited source states** about the page's central fact is told in the core and attributed.
7. **A source is read to its outcome.** A judgment is cited with its appeal, a claim with its answer, a count with its
   correction. The writer notes the last page that was read.
8. "The museum has read", never "the page has read". Wikipedia is cited at its `/wiki/` address with the revision.
9. **The way out:** one line to a calmer page, the one that the order names.
10. **Two fresh readers,** two agents that had no part in the text, when it can be of two different models, read the text that
    `node .engine/tools/check/second-reader.ts <id>` prints, and open its sources. They answer the five questions of the
    engine's `docs/engineering/08-editorial-method.md`, section 9. When both give the same answers, the line goes into
    `content/reviews/pages.json`. A name is a model and a role: the writer is `by: Claude Opus 5.6` in the head of the text; the readers are `Claude Opus 5.6, reader A` and
    `Claude Sonnet 5.6, reader B`, with the model that really read. A change of one word makes the line stale: read again.
11. **The build makes the page only when the line stands** and holds for the present words. Before that `dist/` has no page, and that is right: section 2.24, “When it exists”. A record by hand that waits for its text has the flag
    `below-floor`; it is taken out of the row, with an import, before the readers read, because the engine itself holds back a page without their line. After the line: `npm run build`, then `node .engine/bin/museum.ts addresses:lock`, and commit
    `site/addresses.lock`.
12. A page of the kinds A, B or C is quiet: the text card, and the quiet look of section 2.24: no glass marks, no craft of a land, no band, no movement, no picture as decoration. A page of
    the kinds D to G has the same blocks in the museum's usual frame.

13. **The five tests.** The first framed pages of four museums were stopped at their first reading, each time by one of these. The reader answers all five for each page, one row each in
    `docs/work-orders/proof/<id>-five.md`; the order gives an example of its own.
    - **Test 1:** a scholar is told to the end of the argument, the main reason first and then the others, never only the part that suits the page.
    - **Test 2:** a law, a treaty or a date is tied to the event only by a source that ties them.
    - **Test 3:** every holder and every party that the cited sources name stands on the page or in its list of gaps.
    - **Test 4:** a card, and a sentence, gives the weight that its source gives. Two names against two is a claim about weight.
    - **Test 5:** a scholar or a speaker who is known only through another book is given as such.
    Each test has an example from this land:
    - Test 1: Seifeddin on the schools of Zabid gives the religious motive first, and the others after it: the page does the same.
    - Test 2: the treaty of 1934 is tied to a line on the ground only by its own articles.
    - Test 3: for the bronzes every holder that a cited source names stands on the page or in the list of gaps, the museum in Sana'a first.
    - Test 4: “many scholars hold” is written only when a source says “many”.
    - Test 5: Kuriyama is known by the English summaries alone, and the page says “the summary of Kuriyama's article”.
14. **From the readers of other framed pages:**
    - What a historian reports of a chronicle stands under the academic label. The account of a community stands only on that community's own published words.
    - One historian is no consensus: with one, the label is `Academic debate`, or the sentence names the historian in the core.
    - The person who gave an order, the deed itself, and those who survived are named when a source names them.
    - A day that only a statement of Wikidata without a reference gives is no fact.
    - A card needs a source that shows the disagreement.
15. The finished page shows the form. Its two accounts have about 200 and 500 words, so it is no measure of length: `proof.py views` is.
16. **The public sentence on armed groups** stands on the pages of the kind C, after “The words that people use”: sentence 13 of section 4 of the frames, letter by letter.
17. **What counts as a community's own account:** a text whose author or publisher belongs to it, named and dated in the first sentence of the account; also when a scholar prints it, and then with that scholar named. A colonial officer, a
    traveller or a novelist from outside is never its voice, nor is a census, a report of the UN, a grammar or an article of an encyclopedia. Each order says yes or no for its sources under “Whose own voice”. A source that is found later gets
    the same answer in the pull request before it is used.

### The tension cards

A card is one file, `content/tensions/<slug>.json`. `by`, `written`, `question`, `agreed` and `open` are plain texts; `readings` has two or more, each `{ "label", "says", "sources": ["source/…"] }`, and no other key stands
anywhere. One whole example; what stands in pointed brackets is filled from a source, and `origin-of-the-house-of-rasul.json` is one that is finished:

```json
{
 "by": "Claude Opus 5.6",
 "written": "<day>",
 "question": "When did the dam of Marib break for the last time?",
 "agreed": "Inscriptions on the dam tell of breaks and repairs. One of them tells of a repair under king Abraha, in the year 548 by the count of <study>.",
 "open": "Whether the breaking that the Qur'an tells is the last one, and in which year it fell.",
 "readings": [
  {
   "label": "Academic debate",
   "says": "<Scholar> places the last breaking after <year>, because <main reason>; <scholar> holds <the other year>.",
   "sources": [
    "source/<id of the study>"
   ]
  },
  {
   "label": "As Sunni tradition tells it",
   "says": "The Qur'an, 34:15–19, tells of the flood that came upon Saba. <Commentator>, on these verses, tells <what>.",
   "sources": [
    "source/<id of the edition>"
   ]
  }
 ]
}
```

- **The readings stand in the same order as the accounts on the framed page of the same subject.** Where section 5 of the frames lists them otherwise, the order of the page holds.
- Each reading has a label of the closed list. What section 5 of the frames calls “the inscriptions on the dam”, “the Arabic sources of Yemen”, “the Ethiopian tradition” or “Holder's statement” is no label: it stands in `agreed`, attributed and
  dated. “As Islamic tradition tells it” is `As Sunni tradition tells it`, “as Ethiopian Christian tradition tells it” is `As Christian tradition tells it` with the Ethiopian book named in
  the text. A count stands under the label of who counted.
- A card stands on the pages that `cards` of `site/data/pages.json` names, once both readers have passed it. The checks are `frames` (the shape, the labels, the sources) and `second-reader`; there is no check of the name `tensions`.

### The note about borders

The map draws no border: this is decided for all eight museums. Under every map of the museum stands the string `map.borders`: “This map draws no border yet. It shows no front line and says nothing about
who holds a place.” No other wording stands anywhere, and no page of a place adds one of its own.

### Stop and ask, in every order

Stop the order, write one row into `docs/work-orders/QUESTIONS.md`, and take the next order that does not depend on it, when:

- a subject of the frames fits no kind of `docs/engineering/05-editorial-frames.md`, or a page needs a label that section 1 lacks;
- a class of record, a kind or a predicate is needed that the schema does not have;
- a check fails and seems wrong: write the file, the line and the check's own words, and for the hard block the number of
  the entry, never the name;
- the licence of a source is unclear: "CC BY-IGO" without a version, "public domain" without a reason, or an uploader's mark
  on a book that is not old.

- a sentence on a party to a war of today has no form in section 4 of the frames: leave it out, and ask.

### The proof of a content order

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts private:check --on <today>`, before the next row and again after `main` was merged in | 0; `ingest/reports/private-lists.json` is committed |
| `python3 -I /private/tmp/claude-501/s/999995619400/scratchpad/strip-held.py --check docs/work-orders/*.md docs/engineering/*.md`, before every commit | 0 places |
| `npm run check` | passes |
| `npm run build`, then `npm run check:built` | both pass |
| `npm run check:browser` | passes |
| `node .engine/bin/museum.ts check:launch --list` | names no page, card or account of this order |
| `node .engine/bin/museum.ts check safety` | passes |
| `uv run python .engine/tools/cite/verify.py --check` | exit code 0 |

### Hand back, in every order

The pull request in `amado2k5/yemen-museum` from the branch `wo/<id>-<short-name>`: the state of the harvest and the day;
the numbers of "Done when", each copied from a command; what the second reader found and what was repaired; what is "Not in
the import"; the request that was sent to `ground-work`. In the same pull request, the order's line in
`docs/work-orders/STATE.md`: state (`open`, `taken`, `in review`, `merged` or `blocked`), pull request, and the numbers in one line. A fault that was found in the engine
or in another repository goes into the pull request and into `docs/work-orders/QUESTIONS.md`; no issue is opened elsewhere. No floor of `museum.json` is lowered.
