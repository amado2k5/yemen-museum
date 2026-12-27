# Y-30a · Peoples: the Muhamasheen, the Tihamis, the Hadramis, the Hadramis abroad

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a |
| May run beside | every other order of group B but Y-30a to Y-30c: these three run one after the other, because all write `ingest/selected/communities.json`; with the others it shares `schema/perspectives.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 4 pages, each of 400 to 700 words and at least 5 citations. Counted from the list of labels in section 1 of the frames (13 communities) |
| Second reader | yes, two fresh readers for every page, with the sources open: neither the writer nor the corrector |

## Goal

Each community of this order has its page under the name that it uses for itself, with its own account first and the academic view beside it at the same size. The Muhamasheen come first, because the frames made their page the example of its kind.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, sections 2.17, 2.24 and 2.32; `docs/engineering/02-journeys.md`, section 2.7.

## Inputs

- **The frame of this order:**

1. **The row “The Muhamasheen”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: D.
   - The agreed core is taken from: the community's own published sources; UN reports.
   - Perspectives, in this order: The community's own account first; Academic consensus.
   - The museum's own words: "the Muhamasheen", the name the community uses.
   - Left to those who use them: the older name that means "servants".

- **A gap of the frames:** section 2 has no row for this order's communities outside the row above, though section 1 has their labels and the information architecture, section 2.32, asks for their pages. They take the form of the row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra” (kind D, own account first). The gap is reported; nobody waits for it.
- **Sources of the communities themselves, and beside them:** The Muhamasheen: statements of organisations that members founded, and interviews that name the speaker; reports of the UN's human rights bodies on the community, when they could be read (“Papers of the United Nations and of UNESCO” of this folder's README; without them the core rests on a study); the article (Q287219), which stands under the older name. The Tihamis: poets, singers and writers of the plain in print; the studies on Zabid. The Hadramis: books and family histories printed in Hadramawt; Bent 1900, `southernarabia00bentuoft`, for dates only. The Hadramis abroad: societies of families in Java, Singapore and East Africa; the article on the Hadharem (Q4120474); open studies on the journeys. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Whose own voice** (“A framed page”, step 17): yes or no for each source of the list above.

   | Source | Own voice of | Yes or no |
   |---|---|---|
   | statements of organisations that members of the Muhamasheen founded; interviews in which a member speaks and is named | the Muhamasheen | yes |
   | reports of the UN's human rights bodies; the article Q287219 | nobody | no: core |
   | poets, singers and writers of the plain, in print and with their names | the Tihamis | yes, when the author says that they are of the plain |
   | the studies on Zabid | nobody | no: academic view |
   | books and family histories by Hadramis, printed in Hadramawt | the Hadramis | yes |
   | Bent 1900 | nobody | no: a traveller, for dates only |
   | publications of societies of Hadrami families in Java, Singapore and East Africa | the Hadramis abroad | yes |
   | the article Q4120474; open studies on the journeys | nobody | no: academic view |

- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `group/muhamasheen` | `The Muhamasheen's own account` | needed | Aisha al-Warraq, “The Muhammasheen: Mobilization Among Yemen's Most Marginalized Community”, Arab Reform Initiative, April 2024, `https://www.arab-reform.net/publication/the-muhammasheen-mobilization-among-yemens-most-marginalized-community/`: two members speak in it with their names, Muhammad al-Qairaei and Ismail al-Najjar. A passage that names a blocked organisation is not cited | opened |
   | `group/muhamasheen` | `Academic consensus` or `Academic debate` | needed | Moorthy-Kloss, *Unfree Lives*, 2024, `10.1163/9789004693784`: look first whether the publisher keeps it open, and what it says of the Muhamasheen. Also, when it can be read: the same author, “Race and the legacy of slavery in Yemen”, 2023, `10.1080/02757206.2023.2164927` | found, not opened |
   | `group/tihamis` | `The Tihamis' own account` | needed | none | none known |
   | `group/tihamis` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a) | none known |
   | `group/hadramis` | `The Hadramis' own account` | needed | Abd al-Qadir al-Sabban, *Visits and Customs: The Visit to the Tomb of the Prophet Hud*, by an author of Hadramawt, in Arabic with an English translation | found, not opened |
   | `group/hadramis`, `topic/hadrami-diaspora` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Ho, *The Graves of Tarim*, `10.1525/9780520938694` | found, not opened |
   | `topic/hadrami-diaspora` | `The Hadramis abroad's own account` | needed | the society Rabithah Alawiyah in Jakarta, `https://rabithahalawiyah.org/`: its first page was opened; the page that tells its history is named by the writer | found, not opened |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `group/muhamasheen` **waits**: the academic account.
   - `group/tihamis` **waits**: `The Tihamis' own account`, the academic account.
   - `group/hadramis` **waits**: `The Hadramis' own account`, the academic account.
   - `topic/hadrami-diaspora` **waits**: the academic account, `The Hadramis abroad's own account`.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is. A page of kind D has the community's own account first.
- Record class: `group`, and `topic` for the Hadrami families abroad, whose id is fixed (“Shared subjects” of this folder's README). The page `group/hadramis` links to it. The slice has no `group`: see the engine's `docs/engineering/02-architecture.md`, section 5, and `fixture/data/group/test-00.jsonl`.
- **Files that this order writes:** `content/en/group/<slug>.md` and `content/en/topic/hadrami-diaspora.md` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; `content/reviews/pages.json`; the records that Y-04 did not make, by “Records by hand”, in `ingest/selected/communities.json`, with the step `{ "name": "communities", "run": "selected", "stage": "library", "list": "communities" }` at the end of `ingest/order.json` (the two orders after this one find it); `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-30a-muhamasheen-tihami-hadrami` from `main`. Look in `data/group/` and `data/topic/` for each community by its item. If Y-04 made a record of the class `group`, its id stands. If not, write it by hand, with the slug below. **Each record carries `tie`,** the sentence of the table, with its source in `x.s.tie`, and where a source names a town or a valley also the edge `["lived_in","place/<id>",{"s":<n>}]`. Without one of them a community gets no page, and no check says so. If the source says it otherwise, write what the source says.
2. **The pages:**

   | Community | Record | Item | `tie`, to be read in a source | Label of its account |
   |---|---|---|---|---|
   | the Muhamasheen | `group/muhamasheen` | Q287219 | “Muhamasheen live in Sana'a, Ta'izz, Aden and the Tihama.” | `The Muhamasheen's own account` |
   | the Tihamis | `group/tihamis` | none was read | “Tihamis live on the plain between the Red Sea and the mountains.” | `The Tihamis' own account` |
   | the Hadramis | `group/hadramis` | Q4120474 | “Hadramis live in Hadramawt.” | `The Hadramis' own account` |
   | the Hadramis abroad | `topic/hadrami-diaspora`, label “Hadrami families abroad”, `kind` `history`, other name “The Hadramis abroad” | none was read | “Their families came from Hadramawt.” | `The Hadramis abroad's own account` |

   The page on the Muhamasheen is the example page of kind D (section 7 of the frames). Write it first, and let both readers finish it before the next page begins.
3. **The record and the frame of each page.** `label` is the community's name as the first column of the table above has it, with a capital letter and without “the”; that of the topic stands in the table above. `kind` of the frame is D; it has no `order`, because the engine asks for one only in the kinds A and E. `labels`: the community's account first, then `Academic consensus` or `Academic debate`. Names that others gave are added to `left_to_others` as the cited sources print them:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | `way_out` |
   |---|---|---|---|---|---|
   | `group/muhamasheen` | `community` | `muhamasheen` | A community of Yemen that lives in its towns and on its plain. | the older name, in each form that a cited source prints | `area/tihama` |
   | `group/tihamis` | `people` | `communities-of-yemen` | The people of the plain between the Red Sea and the mountains. | "sect", "heretic", "dialect" | `place/zabid` |
   | `group/hadramis` | `people` | `communities-of-yemen` | The people of Hadramawt. | "sect", "heretic", "dialect" | `place/tarim` |
   | `topic/hadrami-diaspora` | `history` | `communities-of-yemen` | Families from Hadramawt in the lands around the Indian Ocean. | "foreigners", "true Hadramis" | `area/hadramawt` |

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
- **The name.** The item of the Muhamasheen has the older name as its English label. Y-04 leaves the item out, so that this name never becomes a title or an address. The record here has the item in `ext.wikidata`, and the older name stands once on the page, with who used it and that it means “servants”.
- Where the Muhamasheen came from is told by who says it: the community, a chronicle, a scholar. No sentence speaks of a skin colour.
- The Hadramis abroad are not “foreigners” in one place and “true Hadramis” in another; both words belong to those who use them. The dispute of 1914 and later among them is told with both sides' names for themselves.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the community uses more than one name for itself today: both stand, and the title is the one of its own organisations;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py views page=400-700 account=100-200 content/en/group/muhamasheen.md content/en/group/tihamis.md content/en/group/hadramis.md content/en/topic/hadrami-diaspora.md` | 400 to 700 words on the whole page; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-30a-five.md 5 content/en/group/muhamasheen.md content/en/group/tihamis.md content/en/group/hadramis.md content/en/topic/hadrami-diaspora.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 5: a speaker who is known only through a report of the UN is given as “told to the UN's rapporteur”, with the paragraph. |
| `for p in group/muhamasheen group/tihamis group/hadramis topic/hadrami-diaspora; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines. Where Y-04 made the record, use its id |
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page of this order as unread |
| `node .engine/bin/museum.ts check frames`, `check own-voice` and `check safety` | all pass |
| `/peoples/`, read in the built page | behind each name that the loop above prints stands “Its page is not written yet.”; each other name of this order is a link |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: a table by community: record made by whom, own source, academic source, answers of the readers, or why it waits.
