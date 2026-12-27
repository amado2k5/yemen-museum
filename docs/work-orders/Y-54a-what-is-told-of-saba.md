# Y-54a · The Queen of Saba, the dam, the People of the Ditch, the Elephant, and the grave of Hud

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 5 pages and 2 cards; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page and every card, with the sources open: neither the writer nor the corrector |

## Goal

Five subjects of belief can be read with the inscriptions and the places on one side and each tradition in its own words on the other. No reader is told that the tradition of the grandparents is wrong.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frame of this order:**

1. **The row “The Queen of Saba; the breaking of the dam of Marib; the People of the Ditch; the year of the Elephant; the grave of Hud”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: E.
   - The agreed core is taken from: the inscriptions; what stands at the place.
   - Perspectives, in this order: Academic consensus on the inscriptions and the sites; As each tradition tells it.
   - The museum's own words: "is told", "the inscription says", "pilgrims visit".
   - Left to those who use them: "myth", "really", "proved".

- **Sources, by whose account they carry:** **The inscriptions and sites:** the inscriptions of Y-08 by their numbers, above all that of Abraha of 548 CE; the studies that the articles on the dam (Q2303666), the People of the Ditch (Q28109130), the year of the Elephant (Q1265281) and the queen (Q159888) name. **Sunni tradition:** the Qur'an by chapter and verse, in a named translation, 27:20–44, 34:15–19, 85:4–8 and 105; the commentaries of al-Tabari and Ibn Kathir by the verse. **Jewish tradition:** 1 Kings 10 and the Targum Sheni to Esther in a free translation. **Christian tradition of Ethiopia:** Budge 1922, `queenofshebahero00budgrich`, the Kebra Nagast, by chapter; the letters on Najran in a named translation. **Hud:** the article (Q107018348) and a source of the people who make the visit. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Whose own voice** (“A framed page”, step 17): yes or no for each source of the list above.

   | Source | Own voice of | Yes or no |
   |---|---|---|
   | the Qur'an, al-Tabari, Ibn Kathir | Sunni tradition | yes |
   | 1 Kings 10; the Targum Sheni | Jewish tradition | yes |
   | the Kebra Nagast in the English of Budge; the letters on Najran | Christian tradition | yes: the text, with Budge or the editor named as translator; the translator's own words are none |
   | a text on the visit to the grave of Hud by an author of Hadramawt | the Hadramis | yes: al-Sabban, in the table of documents |
   | the inscriptions; the studies; the articles | nobody | no: core and academic view |

- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `person/queen-of-saba` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: *Queen of Sheba: Treasures from Ancient Yemen*, ed. Simpson, 2002; Lassner, *Demonizing the Queen of Sheba*, 1993 | found, not opened |
   | `person/queen-of-saba` | `As Christian tradition tells it` | needed | Budge 1922, `queenofshebahero00budgrich`, by chapter | found, not opened |
   | `person/queen-of-saba` | `As Jewish tradition tells it` | needed | 1 Kings 10:1–13, in the translation of the Jewish Publication Society, `https://www.sefaria.org/I_Kings.10`; the text came at `https://www.sefaria.org/api/texts/I_Kings.10?context=0`. Also, when it can be read: the Targum Sheni to Esther, chapter 1, on the same site, where the writer finds the place on the queen | opened |
   | `person/queen-of-saba` | `As Sunni tradition tells it` | needed | the Qur'an, 27:20–44. The commentary of Ibn Kathir, a Sunni scholar, in English, abridged; read and cited, no copy: `https://quran.com/an-naml/22/tafsirs/en-tafisr-ibn-kathir` | opened |
   | `event/the-breaking-of-the-dam-of-marib` | `As Sunni tradition tells it` | needed | the Qur'an, 34:15–19. The same commentary: `https://quran.com/saba/15/tafsirs/en-tafisr-ibn-kathir` | opened |
   | `event/the-breaking-of-the-dam-of-marib` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: the inscription of Abraha of 548 in the edition of Y-08; Ganchikov and Munavvarov, “The Marib dam (History and the present time)”, 1991, `10.1007/bf01423644` | found, not opened |
   | `topic/the-people-of-the-ditch` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Beaucamp, Briquel-Chatonnet and Robin, 1999, `10.2143/aram.11.1.504451`; Robin, *Najrān en Arabie*, 2025, `10.1163/9789004706316` | found, not opened |
   | `topic/the-people-of-the-ditch` | `As Christian tradition tells it` | needed | Shahid, *The Martyrs of Najran: New Documents*, 1971, `martyrsofnajrann0000shah`, for the letters; Moberg, *The Book of the Himyarites*, 1924 | found, not opened |
   | `topic/the-people-of-the-ditch` | `As Sunni tradition tells it` | needed | the Qur'an, 85:4–8. The commentary of Ibn Kathir: `https://quran.com/al-buruj/4/tafsirs/en-tafisr-ibn-kathir` | opened |
   | `event/the-year-of-the-elephant` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Sayed, “The Murayghan Inscription Ascribed to Abraha”, 1990, `10.4197/art.3-1.4`; al-Bariqi and Robin, 2025, `10.1484/j.sec.5.152651` | found, not opened |
   | `event/the-year-of-the-elephant` | `As Sunni tradition tells it` | needed | the Qur'an, 105. The commentary of Ibn Kathir: `https://quran.com/al-fil/1/tafsirs/en-tafisr-ibn-kathir` | opened |
   | `monument/the-grave-of-hud` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Knysh, “The Cult of Saints and Religious Reformism in Hadhramaut”, 1997, `10.1163/9789004491946_017` | found, not opened |
   | `monument/the-grave-of-hud` | `As Sunni tradition tells it` | wished | the Qur'an, 7:65–72 and 11:50–60. The commentary of Ibn Kathir: `https://quran.com/hud/50/tafsirs/en-tafisr-ibn-kathir`: on Hud and his people; look whether it says where they lived | opened |
   | `monument/the-grave-of-hud` | `The Hadramis' own account` | needed | Abd al-Qadir al-Sabban, *Visits and Customs: The Visit to the Tomb of the Prophet Hud*, by an author of Hadramawt, in Arabic with an English translation | found, not opened |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `person/queen-of-saba` **waits**: the academic account, `As Christian tradition tells it`.
   - `event/the-breaking-of-the-dam-of-marib` **waits**: the academic account.
   - `topic/the-people-of-the-ditch` **waits**: the academic account, `As Christian tradition tells it`.
   - `event/the-year-of-the-elephant` **waits**: the academic account.
   - `monument/the-grave-of-hud` **waits**: the academic account, `The Hadramis' own account`.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; the cards; `cards` of `site/data/pages.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/what-is-told-of-saba.json` with the step `{ "name": "what-is-told-of-saba", "run": "selected", "stage": "library", "list": "what-is-told-of-saba" }` at the end of `ingest/order.json`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-54a-what-is-told-of-saba` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read. **Then look for each needed account that is not “opened”,** first in `docs/work-orders/accounts-found.md` of Y-09a, before anything is written, as “A framed page”, step 4, says; the hand-back names where you looked.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `person/queen-of-saba`, “The Queen of Saba” (Q159888): the example page of kind E | E, `ancient` | `Academic consensus` or `Academic debate`; `As Christian tradition tells it`, `As Jewish tradition tells it`, `As Sunni tradition tells it` | `monument/marib-dam` |
   | `event/the-breaking-of-the-dam-of-marib`, “The breaking of the dam of Marib” | E, `ancient` | `Academic consensus` or `Academic debate`; `As Sunni tradition tells it` | `monument/marib-dam` |
   | `topic/the-people-of-the-ditch`, “The People of the Ditch” (Q28109130) | E, `ancient` | `Academic consensus` or `Academic debate`; `As Christian tradition tells it`, `As Sunni tradition tells it` | `state/himyar` |
   | `event/the-year-of-the-elephant`, “The year of the Elephant” (Q1265281) | E, `ancient` | `Academic consensus` or `Academic debate`; `As Sunni tradition tells it` | `person/abraha` |
   | `monument/the-grave-of-hud`, “The grave of Hud” (Q107018348) | E, `ancient` | `Academic consensus` or `Academic debate`; `As Sunni tradition tells it`; `The Hadramis' own account` | `place/tarim` |
3. **Write these cards** in `content/tensions/`, in the shape of “The tension cards” of this folder's README, and place them in `cards` of `site/data/pages.json`:

   | Card | Readings, in the order of the framed page | Stands on |
   |---|---|---|
   | `who-was-the-queen-of-saba.json`, “Who was the Queen of Saba” | `Academic consensus` or `Academic debate` on the inscriptions; `As Christian tradition tells it`, for the Ethiopian book; `As Jewish tradition tells it`; `As Sunni tradition tells it` | `person/queen-of-saba` |
   | `when-the-dam-of-marib-broke.json`, “When the dam of Marib broke” | the inscriptions on the dam, in `agreed`; `Academic consensus` or `Academic debate`; `As Sunni tradition tells it` | `event/the-breaking-of-the-dam-of-marib` |
4. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row. `label` is the title of the table above. `kind`, `frame`, `desc` and `left_to_others` are given here. `frame` stands in `x.frame` of a record by hand; for a record that an importer made it is a row of `ingest/frames.json`; a word of a text under `left_to_others` stands only inside an account or a citation. If a source says the sentence of `desc` otherwise, write what the source says:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | Carries |
   |---|---|---|---|---|---|
   | `person/queen-of-saba` | the kind that Y-04 gave | `saba-and-the-old-stories` | The queen of Saba in the holy books and in the stories of three traditions. | "myth", "really", "proved" | `tie`: “Saba had its seat at Marib.” |
   | `event/the-breaking-of-the-dam-of-marib` | `flood` | `saba-and-the-old-stories` | The last breaking of the great dam of Marib. | "myth", "really", "proved" | an edge to `monument/marib-dam` |
   | `topic/the-people-of-the-ditch` | `religion` | `saba-and-the-old-stories` | The People of the Ditch, whom the Qur'an names, and the Christians of Najran. | "myth", "really", "proved" | `tie`: “Many commentators tie the verses to a king of Himyar.” |
   | `event/the-year-of-the-elephant` | `expedition` | `saba-and-the-old-stories` | The march on Mecca that Islamic tradition ties to king Abraha. | "myth", "really", "proved" | an edge to `person/abraha` |
   | `monument/the-grave-of-hud` | the kind that Y-04 gave | `saba-and-the-old-stories` | A place of visits in Hadramawt that tradition names as the grave of Hud. | "myth", "really", "proved" | an edge to a place of Hadramawt |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
5. For a needed account without a source, write the one sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing. A page does not wait for the answer when at most one needed account lacks a source and two accounts have one; else it waits, as “A framed page”, step 4, says.
6. Two fresh readers for each page and each card, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- “is told”, “the inscription says”, “pilgrims visit”. Not “myth”, “really”, “proved”.
- The text of the Qur'an is not typed: chapter and verse, and a translation by its translator, at most 25 words.
- Hud is a prophet: no picture, and the honorific by the engine's mark. The queen's faith and her name Bilqis stand where a source gives them.
- Traditions of like form stand in the order of the alphabet. The Ethiopian book is told whole, with the son of the queen and Solomon, as that tradition tells it.
- That no inscription yet read names the queen is said once, in the core, with who says it.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a study says that a tradition is late: say of which century its first text is, by that study, and no more;
- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page or card of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check safety` | passes |
| `for p in person/queen-of-saba event/the-breaking-of-the-dam-of-marib topic/the-people-of-the-ditch event/the-year-of-the-elephant monument/the-grave-of-hud tension/who-was-the-queen-of-saba tension/when-the-dam-of-marib-broke; do if ! grep -q "\"id\": *\"$p\"" content/reviews/pages.json; then echo $p; fi; done` | prints nothing, or only what waits: those are named with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=300-600 account=100-200 content/en/person/queen-of-saba.md content/en/event/the-breaking-of-the-dam-of-marib.md content/en/topic/the-people-of-the-ditch.md content/en/event/the-year-of-the-elephant.md content/en/monument/the-grave-of-hud.md` | core 300 to 600 words; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-54a-five.md 5 content/en/person/queen-of-saba.md content/en/event/the-breaking-of-the-dam-of-marib.md content/en/topic/the-people-of-the-ditch.md content/en/event/the-year-of-the-elephant.md content/en/monument/the-grave-of-hud.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 1: the study of the inscription of Abraha is told to its end, with what it says and does not say about the march on Mecca. |
| `for p in person/queen-of-saba event/the-breaking-of-the-dam-of-marib topic/the-people-of-the-ditch event/the-year-of-the-elephant monument/the-grave-of-hud; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
