# Y-54b · The Zaydi imams, the schools, the Ismaili states, the Sufis, and the leaves of the Great Mosque

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 5 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page and every card, with the sources open: neither the writer nor the corrector |

## Goal

The schools and paths of Islam in this land are told with the sources of each, Sunni sources first. The oldest leaves of the Great Mosque of Sana'a are told by the studies that read them, and with respect.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frames of this order:**

1. **The row “The Zaydi imams; Shafi'i and Zaydi; the Ismaili states; the Sufis of Hadramawt”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: F.
   - The agreed core is taken from: dated events from the chronicles.
   - Perspectives, in this order: Sunni sources first; Academic consensus; Zaydi account; Ismaili account.
   - The museum's own words: ruled, taught, built, fought.
   - Left to those who use them: "sect"; "heresy"; "Zaydi" or "Shafi'i" as the name of a party to a modern war.

2. **The row “The early Qur'an leaves found in the Great Mosque of Sana'a”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: F and E.
   - The agreed core is taken from: the published studies of the leaves.
   - Perspectives, in this order: Sunni sources first; Academic consensus or debate.
   - The museum's own words: "leaves of parchment written twice"; no reading of the text is typed.
   - Left to those who use them: "version"; "variant Qur'an"; "original".

- **Sources, by whose account they carry:** **Dated events:** Umara in Kay 1892, `yamanitsearlymed00umar`; Redhouse's *Pearl-Strings*. **Sunni sources:** Umara, who was a Shafi'i; al-Khazraji; Ibn Kathir where he speaks of Yemen. **Zaydi account:** the life of al-Hadi and the biographies of the imams in an edition of the school; al-Shawkani (Q4325822), a scholar who came from it, for the core. **Ismaili account:** Idris Imad al-Din in an edition of an Ismaili institute; the lectures of a chief missionary in translation. **Sufis of Hadramawt:** al-Haddad (Q6003118) in his own books; the article on the Ba 'Alawi (Q4837039). **Leaves:** the studies named in the article (Q2710443), whose authors are Sadeghi with Bergmann and Goudarzi, and Hilali; statements of Sunni scholars on them. **Scholars:** the studies in open access that the ground work gathers. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Whose own voice** (“A framed page”, step 17): yes or no for each source of the list above.

   | Source | Own voice of | Yes or no |
   |---|---|---|
   | the life of al-Hadi and the biographies of the imams in an edition of the school | the Zaydis | yes |
   | al-Shawkani | the Zaydis | no: a scholar who came from the school; he stands in the core |
   | Idris Imad al-Din; the lectures of a chief missionary | the Ismailis | yes |
   | al-Haddad in his own books | the Hadramis | yes |
   | Umara; al-Khazraji; Ibn Kathir; statements of Sunni scholars on the leaves | Sunni tradition | yes |
   | Kay and Redhouse in their own notes; the studies; the articles | nobody | no: academic view |

- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `topic/the-zaydi-imams`, `topic/shafii-and-zaydi` | `As Sunni tradition tells it` | wished | Umara, in Kay 1892, `yamanitsearlymed00umar`; al-Khazraji, in the *Pearl-Strings* of Redhouse | found, not opened |
   | `topic/the-zaydi-imams` | `Academic consensus` or `Academic debate` | needed | Eagle, a thesis of the University of Durham on the life and times of al-Hadi Yahya ibn al-Husayn, in the open repository `https://etheses.durham.ac.uk`; its address is found there. Also, when it can be read: Haider, “How to Make a Zaydi Iman”, 2024, `10.7817/jaos.144.1.2024.a001`; Haykel, *Revival and Reform in Islam*, 2003 | found, not opened |
   | `topic/shafii-and-zaydi` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Haykel 2003; Messick, *The Calligraphic State*, 1993, `10.1525/9780520917828` | found, not opened |
   | `topic/the-zaydi-imams`, `topic/shafii-and-zaydi` | `The Zaydis' own account` | needed | *Sirat al-Hadi ila al-Haqq Yahya ibn al-Husayn*, by Ali ibn Muhammad ibn Ubayd Allah, printed in 1972 and again in 1981, in Arabic | found, not opened |
   | `topic/the-ismaili-states` | `As Sunni tradition tells it` | wished | Umara, in Kay 1892, `yamanitsearlymed00umar` | found, not opened |
   | `topic/the-ismaili-states` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Daftary, *A Short History of the Ismailis*, 1998, `10.3366/edinburgh/9780748609048.001.0001` | found, not opened |
   | `topic/the-ismaili-states` | `The Ismailis' own account` | needed | Idris Imad al-Din, *ʿUyun al-akhbar*, volume 7, as *The Fatimids and their Successors in Yaman*, ed. Ayman Fu'ad Sayyid, 2002, in Arabic with an English summary | found, not opened |
   | `topic/the-sufis-of-hadramawt` | `As Sunni tradition tells it` | wished | none | none known |
   | `topic/the-sufis-of-hadramawt` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Ho, *The Graves of Tarim*, `10.1525/9780520938694`; Knysh 1997, `10.1163/9789004491946_017` | found, not opened |
   | `topic/the-sufis-of-hadramawt` | `The Hadramis' own account` | needed | Abd Allah ibn Alawi al-Haddad, *The Book of Assistance*, 1989, `bookofassistance0000ibna` | found, not opened |
   | `topic/the-early-leaves-of-the-great-mosque` | `As Sunni tradition tells it` | needed | M. M. al-Azami, *The History of the Qur'anic Text*, 2003, which answers on the leaves of Sana'a | found, not opened |
   | `topic/the-early-leaves-of-the-great-mosque` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Sadeghi and Goudarzi, “Ṣan‘ā’ 1 and the Origins of the Qur’ān”, 2012, `10.1515/islam-2011-0025`; Sadeghi and Bergmann, 2010, `10.1163/157005810x504518`; Hilali, 2015, `10.1163/9789004289765_003` | found, not opened |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `topic/the-zaydi-imams` **waits**: the academic account, `The Zaydis' own account`.
   - `topic/shafii-and-zaydi` **waits**: the academic account, `The Zaydis' own account`.
   - `topic/the-ismaili-states` **waits**: the academic account, `The Ismailis' own account`.
   - `topic/the-sufis-of-hadramawt` **waits**: the academic account, `The Hadramis' own account`.
   - `topic/the-early-leaves-of-the-great-mosque` **waits**: `As Sunni tradition tells it`, the academic account.

   Wished and not there: a Sunni account of the Sufis of Hadramawt; its label stays out, and the closing part says so.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; the cards; `cards` of `site/data/pages.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/imams-schools-sufis-and-leaves.json` with the step `{ "name": "imams-schools-sufis-and-leaves", "run": "selected", "stage": "library", "list": "imams-schools-sufis-and-leaves" }` at the end of `ingest/order.json`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-54b-imams-schools-sufis-and-leaves` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read. **Then look for each needed account that is not “opened”,** first in `docs/work-orders/accounts-found.md` of Y-09a, before anything is written, as “A framed page”, step 4, says; the hand-back names where you looked.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `topic/the-zaydi-imams`, “The Zaydi imams, from 897 to 1962” | F | `As Sunni tradition tells it`; `Academic consensus` or `Academic debate`; `The Zaydis' own account` | `place/sada` |
   | `topic/shafii-and-zaydi`, “Shafi'i and Zaydi: two schools of law” | F | `As Sunni tradition tells it`; `Academic consensus` or `Academic debate`; `The Zaydis' own account` | `place/ibb` |
   | `topic/the-ismaili-states`, “The Ismaili states of the eleventh and twelfth centuries” | F | `As Sunni tradition tells it`; `Academic consensus` or `Academic debate`; `The Ismailis' own account` | `place/jibla` |
   | `topic/the-sufis-of-hadramawt`, “The Sufis of Hadramawt” | F | `As Sunni tradition tells it`; `Academic consensus` or `Academic debate`; `The Hadramis' own account` | `place/tarim` |
   | `topic/the-early-leaves-of-the-great-mosque`, “The early Qur'an leaves of the Great Mosque of Sana'a” (Q2710443) | F | `As Sunni tradition tells it`; `Academic consensus` or `Academic debate` | `monument/great-mosque-of-sanaa` |
3. **Write this card** in `content/tensions/`, in the shape of “The tension cards” of this folder's README, and place it in `cards` of `site/data/pages.json`:

   | Card | Readings, in the order of the framed page | Stands on |
   |---|---|---|
   | `what-the-twice-written-leaves-of-sanaa-show.json`, “What the twice-written leaves of Sana'a show” | `As Sunni tradition tells it`; `Academic debate` | `topic/the-early-leaves-of-the-great-mosque` |
4. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row. `label` is the title of the table above. `kind`, `frame`, `desc` and `left_to_others` are given here. `frame` stands in `x.frame` of a record by hand; for a record that an importer made it is a row of `ingest/frames.json`; a word of a text under `left_to_others` stands only inside an account or a citation. If a source says the sentence of `desc` otherwise, write what the source says:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | Carries |
   |---|---|---|---|---|---|
   | `topic/the-zaydi-imams` | `history` | `imams-schools-and-sufis` | The imams of the Zaydi school in Yemen, from 897 to 1962. | "sect", "heresy" | `tie`: “Al-Hadi came to Sa'da in 897.” |
   | `topic/shafii-and-zaydi` | `law` | `imams-schools-and-sufis` | The two schools of law of this land. | "sect", "heresy" | an edge `about` to `place/zabid` or another place that a source names |
   | `topic/the-ismaili-states` | `history` | `imams-schools-and-sufis` | The states of the Sulayhids and of their time in the eleventh and twelfth centuries. | "sect", "heresy" | an edge `about` to `state/sulayhids` |
   | `topic/the-sufis-of-hadramawt` | `religion` | `imams-schools-and-sufis` | The Sufi families and schools of Hadramawt. | "sect", "heresy" | an edge `about` to `place/tarim` |
   | `topic/the-early-leaves-of-the-great-mosque` | `history` | `leaves-of-the-great-mosque` | Leaves of early copies of the Qur'an found in the Great Mosque of Sana'a. | "version", "variant Qur'an", "original" | `tie`: “They were found in the Great Mosque of Sana'a in 1972.” |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
5. For a needed account without a source, write the one sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing. A page does not wait for the answer when at most one needed account lacks a source and two accounts have one; else it waits, as “A framed page”, step 4, says.
6. Two fresh readers for each page and each card, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- “Zaydi” and “Shafi'i” are schools of law and never a party to a modern war. The page on the imams ends in 1962, with one sentence that the school lives on, and says nothing of any movement of today.
- “sect” and “heresy” stand only in the list of the words that people use.
- The leaves: “leaves of parchment written twice”. No reading of the text is typed, no word of the lower writing is given, no leaf is shown larger than the holder shows it. “version”, “variant Qur'an” and “original” are left to those who use them.
- The Sunni account of the leaves is a Sunni scholar's own published words on them, not the museum's guess of what such a scholar would say.
- Imams and scholars of the past have no portrait here.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- an account of the Ismailis comes only from their opponents: it stands as the opponents' and not as theirs;
- a study of the leaves has no open copy: read its abstract, cite it as such, and ask for the article;
- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page or card of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check safety` | passes |
| `for p in topic/the-zaydi-imams topic/shafii-and-zaydi topic/the-ismaili-states topic/the-sufis-of-hadramawt topic/the-early-leaves-of-the-great-mosque tension/what-the-twice-written-leaves-of-sanaa-show; do if ! grep -q "\"id\": *\"$p\"" content/reviews/pages.json; then echo $p; fi; done` | prints nothing, or only what waits: those are named with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=300-600 account=100-200 content/en/topic/the-zaydi-imams.md content/en/topic/shafii-and-zaydi.md content/en/topic/the-ismaili-states.md content/en/topic/the-sufis-of-hadramawt.md content/en/topic/the-early-leaves-of-the-great-mosque.md` | core 300 to 600 words; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-54b-five.md 5 content/en/topic/the-zaydi-imams.md content/en/topic/shafii-and-zaydi.md content/en/topic/the-ismaili-states.md content/en/topic/the-sufis-of-hadramawt.md content/en/topic/the-early-leaves-of-the-great-mosque.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 5: a chief missionary or an imam who is known only through a study is given as “quoted by”, with that study and its page. |
| `for p in topic/the-zaydi-imams topic/shafii-and-zaydi topic/the-ismaili-states topic/the-sufis-of-hadramawt topic/the-early-leaves-of-the-great-mosque; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
