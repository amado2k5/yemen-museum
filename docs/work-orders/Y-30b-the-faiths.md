# Y-30b · Peoples: the Zaydis, the Shafi'is, the Ismailis, the Jews of Yemen, the Baha'is

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a; Y-30a |
| May run beside | every other order of group B but Y-30a to Y-30c: these three run one after the other, because all write `ingest/selected/communities.json`; with the others it shares `schema/perspectives.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 5 pages, each of 400 to 700 words and at least 5 citations. Counted from the list of labels in section 1 of the frames (13 communities) |
| Second reader | yes, two fresh readers for every page, with the sources open: neither the writer nor the corrector |

## Goal

Five communities of faith of this land have their pages, each with its own voice first. A reader of one of them finds the name, the feasts and the books of the community, and no judgment on it.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, sections 2.17, 2.24 and 2.32; `docs/engineering/02-journeys.md`, section 2.7.

## Inputs

- **The frames of this order:**

1. **The row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: D.
   - The agreed core is taken from: each community's own published sources; UN reports on arrests and trials.
   - Perspectives, in this order: The community's own account first; Academic consensus; findings of UN bodies stand in the agreed core, dated.
   - The museum's own words: the name the community uses for itself; arrested, tried, expelled, by "the authorities in Sana'a" as a UN body reports.
   - Left to those who use them: names given by others; "sect"; "heretic"; "dialect" for a language.

2. **The row “The Jews of Yemen and their leaving”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: A and D.
   - The agreed core is taken from: Official records; counts of the people flown out in 1949 and 1950; the reports on the last families.
   - Perspectives, in this order: On the leaving (A): Academic consensus; Official positions of Israel and Yemen; Jewish account. On the page about the community (D): Jewish account; Academic consensus.
   - The museum's own words: "the airlift of 1949 and 1950", with the name Israel gave it stated as Israel's; left, were flown, stayed.
   - Left to those who use them: "rescue"; "exodus"; "expulsion" unless a cited scholar uses it.

- **A gap of the frames:** section 2 has no row for the Zaydis and the Shafi'is, though section 1 has their labels and the information architecture, section 2.32, asks for their pages. They take the form of the row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra” (kind D, own account first). The gap is reported; nobody waits for it.
- **Sources of the communities themselves, and beside them:** The Zaydis: books of the school's own scholars in print; the article (Q144333). The Shafi'is: the scholars of Zabid, Ta'izz and Tarim in their own books; the article (Q82245). The Ismailis: the public pages of the Sulaymani and the Tayyibi communities; the articles (Q4120303, Q7676642). The Jews of Yemen: Yosef Qafih (Q2911194) and other books by members, a society of heritage with a public page; the article (Q657993). The Baha'is: the statements of the Baha'i International Community; the reports of the UN on arrests and trials (A/HRC/39/43 is open at ohchr.org; the others by “Papers of the United Nations and of UNESCO” of this folder's README, and without them the page tells what the community published); the article (Q64580539). No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Whose own voice** (“A framed page”, step 17): yes or no for each source of the list above.

   | Source | Own voice of | Yes or no |
   |---|---|---|
   | books of scholars of the Zaydi school | the Zaydis | yes, each with its author and year |
   | books of Shafi'i scholars of Zabid, Ta'izz and Tarim | the Shafi'is | yes |
   | public pages of the Sulaymani and of the Tayyibi community | the Ismailis | yes, each for its own branch |
   | Yosef Qafih and other authors from the community; the society of heritage, when members of the community founded it | the Jews of Yemen | yes |
   | statements of the Baha'i International Community | the Baha'is | yes |
   | A/HRC/39/43 and the other reports of the UN | nobody | no: core |
   | the articles Q144333, Q82245, Q4120303, Q7676642, Q657993, Q64580539 | nobody | no: they name studies |

- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `group/jews-of-yemen` | `The Jews of Yemen's own account` | needed | the memoirs that `10.2307/jj.18427141.7` prints or names, each with its author; Yosef Qafih's own books, in an edition that the writer finds | found, not opened |
   | `group/jews-of-yemen` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Tobi 1999, `10.1163/9789004497184`; Parfitt, *The Road to Redemption*, 1996, `10.1163/9789004679191` | found, not opened |
   | `group/zaydis` | `The Zaydis' own account` | needed | *Sirat al-Hadi ila al-Haqq Yahya ibn al-Husayn*, by Ali ibn Muhammad ibn Ubayd Allah, printed in 1972 and again in 1981, in Arabic | found, not opened |
   | `group/zaydis` | `Academic consensus` or `Academic debate` | needed | Eagle's thesis of Durham, as in Y-54b. Also, when it can be read: Haider 2024, `10.7817/jaos.144.1.2024.a001`; Haykel, *Revival and Reform in Islam*, 2003 | found, not opened |
   | `group/shafiis-of-yemen` | `The Shafi'is' own account` | needed | Umara, in Kay 1892, `yamanitsearlymed00umar`: his own words, not Kay's notes | found, not opened |
   | `group/shafiis-of-yemen` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Messick, *The Calligraphic State*, 1993, `10.1525/9780520917828` | found, not opened |
   | `group/ismailis-of-yemen` | `The Ismailis' own account` | needed | Idris Imad al-Din, in *The Fatimids and their Successors in Yaman*, ed. Ayman Fu'ad Sayyid, 2002, for the Tayyibi branch; for the Sulaymani branch none is known, and the page says so | found, not opened |
   | `group/ismailis-of-yemen` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Daftary 1998, `10.3366/edinburgh/9780748609048.001.0001` | found, not opened |
   | `group/bahais-of-yemen` | `The Baha'is' own account` | needed | the statements of the Baha'i International Community on Yemen; its site refuses our programs, so `ground-work` asks the founder | closed to programs |
   | `group/bahais-of-yemen` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a) | none known |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `group/jews-of-yemen` **waits**: `The Jews of Yemen's own account`, the academic account.
   - `group/zaydis` **waits**: `The Zaydis' own account`, the academic account.
   - `group/shafiis-of-yemen` **waits**: `The Shafi'is' own account`, the academic account.
   - `group/ismailis-of-yemen` **waits**: `The Ismailis' own account`, the academic account.
   - `group/bahais-of-yemen` **waits**: `The Baha'is' own account`, the academic account.

   For the Sulaymani branch of the Ismailis no text is known, and the page says so.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is. A page of kind D has the community's own account first.
- Record class: `group`. The slice has none: see the engine's `docs/engineering/02-architecture.md`, section 5, and `fixture/data/group/test-00.jsonl`.
- **Files that this order writes:** `content/en/group/<slug>.md` with its `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; `content/reviews/pages.json`; the records that Y-04 did not make, by “Records by hand”, in `ingest/selected/communities.json` (Y-30a wrote its step); `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-30b-the-faiths` from `main`. Look in `data/group/` and `data/topic/` for each community by its item. If Y-04 made a record of the class `group`, its id stands. If not, write it by hand, with the slug below. **Each record carries `tie`,** the sentence of the table, with its source in `x.s.tie`, and where a source names a town or a valley also the edge `["lived_in","place/<id>",{"s":<n>}]`. Without one of them a community gets no page, and no check says so. If the source says it otherwise, write what the source says.
2. **The pages:**

   | Community | Record | Item | `tie`, to be read in a source | Label of its account |
   |---|---|---|---|---|
   | the Zaydis | `group/zaydis` | Q144333 is the school; the group is made by hand | “Zaydis live in the northern highlands.” | `The Zaydis' own account` |
   | the Shafi'is | `group/shafiis-of-yemen` | Q82245 is the school; the group is made by hand | “Shafi'is live in the Tihama, the southern highlands and Hadramawt.” | `The Shafi'is' own account` |
   | the Ismailis, Sulaymani and Tayyibi | `group/ismailis-of-yemen` | Q4120303 and Q7676642 are the branches; the group is made by hand | “Ismailis live in the Haraz mountains.” | `The Ismailis' own account` |
   | the Jews of Yemen | `group/jews-of-yemen` | Q657993 | “Jews lived in Sana'a, Sa'da, Aden and many villages.” | `The Jews of Yemen's own account` |
   | the Baha'is | `group/bahais-of-yemen` | Q64580539 | “Baha'is live in Yemen.” | `The Baha'is' own account` |

   Write the Jews of Yemen first: it has the most sources.
3. **The record and the frame of each page.** `label` is the community's name as the first column of the table above has it, with a capital letter and without “the”. `kind` of the frame is D; it has no `order`, because the engine asks for one only in the kinds A and E. `labels`: the community's account first, then `Academic consensus` or `Academic debate`. Names that others gave are added to `left_to_others` as the cited sources print them:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | `way_out` |
   |---|---|---|---|---|---|
   | `group/zaydis` | `religious-community` | `communities-of-yemen` | The Muslims of Yemen who follow the Zaydi school. | "sect", "heretic" | `place/sada` |
   | `group/shafiis-of-yemen` | `religious-community` | `communities-of-yemen` | The Muslims of Yemen who follow the Shafi'i school. | "sect", "heretic" | `place/zabid` |
   | `group/ismailis-of-yemen` | `religious-community` | `communities-of-yemen` | The Ismaili Muslims of Yemen, Sulaymani and Tayyibi. | "sect", "heretic" | `place/jibla` |
   | `group/jews-of-yemen` | `religious-community` | `jews-of-yemen` | The Jews of Yemen, in the land and in the places to which they went. | "rescue", "exodus", "expulsion" | `place/sanaa` |
   | `group/bahais-of-yemen` | `religious-community` | `communities-of-yemen` | The Baha'is of Yemen. | "sect", "heretic" | `place/sanaa` |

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
- **The Zaydi page tells a school and its people of a thousand years.** It says nothing of any movement of today, also not that it says nothing. “Hashemite” is a family's descent and not the name of a side.
- The Ismailis have one page. The Sulaymani and the Tayyibi branch each speak in the one account, by name, at like length.
- The Baha'is: “arrested, tried, expelled, by the authorities in Sana'a”, as a UN body reports, with the document and the day, in the agreed core. No living person is named, unless the UN document names them for their own protection and they speak in public.
- The Jews of Yemen: the airlift and Mawza have one dated line each and the link once those pages of Y-50a are read. How many live in Yemen today is told by the last counted number with its day, and never by a name or a place.
- A feast, a rite or a book is described from the community's own text.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a community's public page asks not to be copied or named: respect it, and write the question;
- the only source of a community is a statement of its opponents;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py views page=400-700 account=100-200 content/en/group/zaydis.md content/en/group/shafiis-of-yemen.md content/en/group/ismailis-of-yemen.md content/en/group/jews-of-yemen.md content/en/group/bahais-of-yemen.md` | 400 to 700 words on the whole page; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-30b-five.md 5 content/en/group/zaydis.md content/en/group/shafiis-of-yemen.md content/en/group/ismailis-of-yemen.md content/en/group/jews-of-yemen.md content/en/group/bahais-of-yemen.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 3: both branches of the Ismailis, and for the Baha'is every UN body that is cited, stand on the page. |
| `for p in group/zaydis group/shafiis-of-yemen group/ismailis-of-yemen group/jews-of-yemen group/bahais-of-yemen; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines. Where Y-04 made the record, use its id |
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page of this order as unread |
| `node .engine/bin/museum.ts check frames`, `check own-voice` and `check safety` | all pass |
| `/peoples/`, read in the built page | behind each name that the loop above prints stands “Its page is not written yet.”; each other name of this order is a link |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: a table by community: record made by whom, own source, academic source, answers of the readers, or why it waits.
