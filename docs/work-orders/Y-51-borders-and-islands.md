# Y-51 · The borders with Saudi Arabia and Oman, and the islands of the Red Sea

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 4 pages; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page, with the sources open: neither the writer nor the corrector |

## Goal

A reader understands how the borders of Yemen were agreed, by which treaty or award, and what each state has said. 

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frame of this order:**

1. **The row “The borders with Saudi Arabia and Oman; the islands of the Red Sea”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: B.
   - The agreed core is taken from: The treaties of 1934 (Ta'if), 1992 (with Oman) and 2000 (Jeddah); the arbitration awards of 1998 and 1999 on the islands of the Red Sea.
   - Perspectives, in this order: Finding of the arbitral tribunal; Academic consensus; Official positions of the states.
   - The museum's own words: "the border agreed in the treaty of <year>".
   - Left to those who use them: "lost provinces"; "occupied".

- **Sources, by whose account they carry:** **The texts:** the treaty of 1934 in the League of Nations or British and Foreign State Papers; the treaty of 1992 with Oman and the treaty of 12 June 2000, as either state published them, or as a study prints them; the United Nations Treaty Series is closed to our programs, and no page waits for it; the awards of 9 October 1998 and 17 December 1999 of the Permanent Court of Arbitration, whose site refuses our programs, as it does for the pleading `http://www.pca-cpa.org/EY%20Phase%20Iba87.PDF`. **Scholars:** the studies that the articles on the war of 1934 (Q1367731), the treaty (Q17071035) and the conflict (Q2503180) name. **States:** dated statements of Yemen, Saudi Arabia and Oman. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `event/the-border-treaty-of-2000` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Al-Enazy, “The International Boundary Treaty (Treaty of Jeddah)”, 2002, `10.2307/2686133`; Rossiter, “The Yemeni–Saudi Border”, 2017, `10.2307/j.ctt1wrpww6.5` | found, not opened |
   | `event/the-border-treaty-of-2000` | `Official position of Yemen` and `Official position of Saudi Arabia` | needed | the treaty of 12 June 2000, which both signed, in an unofficial translation without its preamble, `https://al-bab.com/treaty-jeddah-2000`. Each account tells what that state agreed to | opened |
   | `event/the-war-and-the-treaty-of-1934` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Willis, *Unmaking North and South*, 2013, `10.1093/acprof:oso/9780199327003.001.0001` | found, not opened |
   | `event/the-war-and-the-treaty-of-1934` | `Official position of Yemen` and `Official position of Saudi Arabia` | needed | the treaty of Ta'if, 20 May 1934, signed for both kings, `https://al-bab.com/node/2265` | opened |
   | `event/the-border-agreed-with-oman-in-1992` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: the report “Oman-Yemen”, number 6-21, in *International Maritime Boundaries*, `10.1163/2214-8388_rwimbo_imbo_book_6_38`. It is on the line at sea: look first what it says of the land | found, not opened |
   | `event/the-border-agreed-with-oman-in-1992` | `Official position of Yemen` | needed | none; the text of the agreement stands in the treaty series of the United Nations, which is closed to our programs | none known |
   | `event/the-border-agreed-with-oman-in-1992` | `Official position of Oman` | needed | Royal Decree 75/92 of 31 October 1992, which ratifies the agreement signed at Sana'a on 1 October 1992, `https://decree.om/1992/rd19920075/` | opened |
   | `topic/the-islands-of-the-red-sea-and-the-awards` | `Finding of the arbitral tribunal` | needed | the awards of 9 October 1998 and 17 December 1999, case 81 of the Permanent Court of Arbitration. The site of the Court refuses our programs; the page of the case was read in the Internet Archive, `https://web.archive.org/web/20201203151852/https://pca-cpa.org/en/cases/81/`; the second award is printed in *International Legal Materials*, `10.1017/s0020782900012171` | found, not opened |
   | `topic/the-islands-of-the-red-sea-and-the-awards` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Queneudec, “The Eritrea-Yemen Arbitration”, 2005, `10.1007/978-90-6704-585-8_1`; Treves, “Eritrea-Yemen Arbitration”, `10.1093/law:epil/9780199231690/e126` | found, not opened |
   | `topic/the-islands-of-the-red-sea-and-the-awards` | `Official position of Yemen` | needed | its pleadings, on the closed site of the Court; asked of the ground work | closed to programs |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `event/the-border-treaty-of-2000` goes in with one stated gap: the academic account.
   - `event/the-war-and-the-treaty-of-1934` goes in with one stated gap: the academic account.
   - `event/the-border-agreed-with-oman-in-1992` **waits**: the academic account, `Official position of Yemen`.
   - `topic/the-islands-of-the-red-sea-and-the-awards` **waits**: `Finding of the arbitral tribunal`, the academic account, `Official position of Yemen`.

   If the report on Oman says nothing of the line on land, it is no document for that page.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/borders-and-islands.json` with the step `{ "name": "borders-and-islands", "run": "selected", "stage": "library", "list": "borders-and-islands" }` at the end of `ingest/order.json`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-51-borders-and-islands` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read. **Then look for each needed account that is not “opened”,** first in `docs/work-orders/accounts-found.md` of Y-09a, before anything is written, as “A framed page”, step 4, says; the hand-back names where you looked.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `event/the-border-treaty-of-2000`, “The border treaty of 2000” (Q17071035): the example page of kind B | B | `Academic consensus` or `Academic debate`; `Official position of Yemen`, `Official position of Saudi Arabia` | `area/desert-rim` |
   | `event/the-war-and-the-treaty-of-1934`, “The war and the treaty of 1934” (Q1367731) | B | `Academic consensus` or `Academic debate`; `Official position of Yemen`, `Official position of Saudi Arabia` | `area/highlands` |
   | `event/the-border-agreed-with-oman-in-1992`, “The border agreed with Oman in 1992” | B | `Academic consensus` or `Academic debate`; `Official position of Yemen`, `Official position of Oman` | `area/mahra` |
   | `topic/the-islands-of-the-red-sea-and-the-awards`, “The islands of the Red Sea and the awards of 1998 and 1999” (Q2503180) | B | `Finding of the arbitral tribunal`; `Academic consensus` or `Academic debate`; `Official position of Yemen` | `area/islands` |
3. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row. `label` is the title of the table above. `kind`, `frame`, `desc` and `left_to_others` are given here. `frame` stands in `x.frame` of a record by hand; for a record that an importer made it is a row of `ingest/frames.json`; a word of a text under `left_to_others` stands only inside an account or a citation. If a source says the sentence of `desc` otherwise, write what the source says:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | Carries |
   |---|---|---|---|---|---|
   | `event/the-border-treaty-of-2000` | `treaty` | `borders-and-islands` | The treaty on the border between Yemen and Saudi Arabia of 12 June 2000. | "lost provinces", "occupied" | `start` 2000 |
   | `event/the-war-and-the-treaty-of-1934` | `war` | `borders-and-islands` | The war between Yemen and Saudi Arabia in 1934 and the treaty that ended it. | "lost provinces", "occupied" | `start` 1934 |
   | `event/the-border-agreed-with-oman-in-1992` | `treaty` | `borders-and-islands` | The agreement on the border between Yemen and Oman of 1992. | "lost provinces", "occupied" | `start` 1992 |
   | `topic/the-islands-of-the-red-sea-and-the-awards` | `history` | `borders-and-islands` | The islands between Yemen and Eritrea and the awards of 1998 and 1999. | "lost provinces", "occupied" | an edge `about` to the record of the Hanish islands |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
4. For a needed account without a source, write the one sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing. A page does not wait for the answer when at most one needed account lacks a source and two accounts have one; else it waits, as “A framed page”, step 4, says.
5. Two fresh readers for each page, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- “The border agreed in the treaty of <year>.” “lost provinces” and “occupied” belong to those who use them.
- The label `Finding of the arbitral tribunal` stands in `labels` of `schema/perspectives.json` and in section 1 of the frames. Eritrea has no label in this museum: its position is told in the core as the tribunal records it, and the list of gaps names it.
- The page writes for each treaty: signed when and where, ratified when, which articles draw the line, and what was left open. No line is drawn from a small map.
- Najran, Asir and Jizan are towns and lands of Saudi Arabia today; what they were before 1934 is told with a source.
- The map of the museum draws no border (Y-60). So the page tells in words where each line runs, by the articles of the treaty or the award, with the names of places that stand there.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the text of a treaty cannot be read in any open copy: the page tells its lines by the law that ratified it and by a study, names the gap in its closing part, and the question names the text;
- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check safety` | passes |
| `for p in event/the-border-treaty-of-2000 event/the-war-and-the-treaty-of-1934 event/the-border-agreed-with-oman-in-1992 topic/the-islands-of-the-red-sea-and-the-awards; do if ! grep -q "\"id\": *\"$p\"" content/reviews/pages.json; then echo $p; fi; done` | prints nothing, or only what waits: those are named with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=300-600 account=100-200 content/en/event/the-border-treaty-of-2000.md content/en/event/the-war-and-the-treaty-of-1934.md content/en/event/the-border-agreed-with-oman-in-1992.md content/en/topic/the-islands-of-the-red-sea-and-the-awards.md` | core 300 to 600 words; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-51-five.md 5 content/en/event/the-border-treaty-of-2000.md content/en/event/the-war-and-the-treaty-of-1934.md content/en/event/the-border-agreed-with-oman-in-1992.md content/en/topic/the-islands-of-the-red-sea-and-the-awards.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 1: the award of 1998 is told whole: which islands went to which state, and what it said of the fishermen of both. |
| `for p in event/the-border-treaty-of-2000 event/the-war-and-the-treaty-of-1934 event/the-border-agreed-with-oman-in-1992 topic/the-islands-of-the-red-sea-and-the-awards; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| `npm run check:built` | passes; it holds the pages of the kinds A, B and C to the text card and to the quiet look |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
