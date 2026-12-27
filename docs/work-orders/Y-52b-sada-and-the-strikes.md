# Y-52b · The six rounds of war in Sa'da, the strikes, and the attacks

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-09a; Y-52a for the form of the pages of kind C |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 3 pages; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page, with the sources open: neither the writer nor the corrector |

## Goal

Three subjects on which little may be said are told exactly: when, where, what and to whom. What the museum may not say, it does not hint at.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frames of this order:**

1. **The row “The six rounds of war in Sa'da, 2004 to 2010”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: C.
   - The agreed core is taken from: Academic studies; UN reports.
   - Perspectives, in this order: Academic consensus; Official position of Yemen at the time.
   - The museum's own words: "six rounds of war between the army and an armed movement of the northern highlands".
   - Left to those who use them: the movement's name; its slogan; "rebellion".

2. **The row “Strikes by unmanned aircraft since 2002; attacks by armed groups on ships, hotels and embassies”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: C.
   - The agreed core is taken from: Official statements; UN reports; court judgments.
   - Perspectives, in this order: Findings of UN bodies and courts; Official positions of the United States and Yemen.
   - The museum's own words: "a strike by an unmanned United States aircraft killed <number> people at <place>"; "militants attacked".
   - Left to those who use them: the names of the groups; "terrorist" in the museum's voice.

- **Sources, by whose account they carry:** A document of the United Nations is cited by its symbol, its date and its paragraph. **Sa'da:** academic studies in open access whose title names no listed organisation; the papers of the table below. **Strikes:** statements of the United States with their dates; an academic study; judgments of courts, each with its appeal. **Attacks:** judgments of courts in Yemen and the United States; an academic study; the papers of the table below. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Papers of the United Nations and of UNESCO,** by “Papers of the United Nations and of UNESCO” of this folder's README. None is waited for:

   | Paper | What it carries | What the page tells without it | An open source that prints it |
   |---|---|---|---|
   | the reports of the UN's humanitarian office on Sa'da, 2007 to 2010 | people who fled, by round | the counts that an academic study prints, both named | none was found |
   | A/68/389 (2013), the report of the Special Rapporteur on human rights while countering terrorism, and A/68/382 (2013), that of the Special Rapporteur on extrajudicial, summary or arbitrary executions | strikes by unmanned aircraft and the law. Each is told in the core, under the office of its author, and never as a finding of the UN human rights office | the statements of the United States with their dates, the judgments of courts, and an academic study | look at ohchr.org by the number |
   | SC/13780 and other press statements of the Security Council on attacks in Yemen | day, place and dead of an attack | the judgment of a court or an academic study for each attack; an attack without either is not told | look at securitycouncilreport.org by the number |
   | the reports of the Panel of Experts, S/2016/73 and later | the towns that armed groups held | the towns that an academic study names, with its years | look at securitycouncilreport.org by the number |

   No page has the label of a UN body today. **Judgments of courts are told in the core,** each with its outcome: the Supreme Court of the United States, *Republic of Sudan v. Harrison*, No. 16-1094, 26 March 2019, `https://www.law.cornell.edu/supremecourt/text/16-1094`, opened, which reversed a judgment against Sudan over the attack on a ship in Aden on 12 October 2000, because of the way the papers were served; the Federal Constitutional Court of Germany, 2 BvR 508/21, 15 July 2025, `https://www.bundesverfassungsgericht.de/SharedDocs/Entscheidungen/EN/2025/07/rs20250715_2bvr050821en.html`, found and not opened, on strikes in Yemen: read it to its outcome before a word is written.
- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `event/six-rounds-of-war-in-sada` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Boucek, “War in Saada”, in *Yemen on the Brink*, 2010, `10.2307/j.ctt6wpjfk.7` | found, not opened |
   | `event/six-rounds-of-war-in-sada` | `Official position of Yemen` | needed | none | none known |
   | `topic/strikes-by-unmanned-aircraft-since-2002` | `Official position of the United States` | needed | President Obama at the National Defense University, 23 May 2013, `https://obamawhitehouse.archives.gov/the-press-office/2013/05/23/remarks-president-national-defense-university`; its names of groups are told in the words of the museum | opened |
   | `topic/strikes-by-unmanned-aircraft-since-2002` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Regan, “Civilian Casualties from US Targeted Strikes”, 2022, `10.1007/978-3-030-91119-5_9`. Look first what it says of Yemen | found, not opened |
   | `topic/strikes-by-unmanned-aircraft-since-2002` | `Official position of Yemen` | needed | none; a speech of President Hadi in Washington of 28 September 2012 is known only by a report of its hosts, `https://www.atlanticcouncil.org/commentary/event-recap/yemens-transition-the-way-forward/`, which the core may cite as that | none known |
   | `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies` | `Finding of the UN Security Council` | wished | none that is open | none known |
   | `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a) | none known |
   | `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies` | `Official position of the United States` and `Official position of Yemen` | needed | none | none known |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `event/six-rounds-of-war-in-sada` **waits**: the academic account, `Official position of Yemen`.
   - `topic/strikes-by-unmanned-aircraft-since-2002` **waits**: the academic account, `Official position of Yemen`.
   - `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies` **waits**: the academic account, `Official position of the United States`, `Official position of Yemen`.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/sada-and-the-strikes.json` with the step `{ "name": "sada-and-the-strikes", "run": "selected", "stage": "library", "list": "sada-and-the-strikes" }` at the end of `ingest/order.json`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-52b-sada-and-the-strikes` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read. **Then look for each needed account that is not “opened”,** first in `docs/work-orders/accounts-found.md` of Y-09a, before anything is written, as “A framed page”, step 4, says; the hand-back names where you looked.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `event/six-rounds-of-war-in-sada`, “Six rounds of war in Sa'da, 2004 to 2010” | C | `Academic consensus` or `Academic debate`; `Official position of Yemen` | `place/sada` |
   | `topic/strikes-by-unmanned-aircraft-since-2002`, “Strikes by unmanned aircraft since 2002” | C | `Academic consensus` or `Academic debate`; `Official position of the United States`, `Official position of Yemen` | `area/desert-rim` |
   | `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies`, “Attacks by armed groups on ships, hotels and embassies” | C | `Finding of the UN Security Council`; `Academic consensus` or `Academic debate`; `Official position of the United States`, `Official position of Yemen` | `area/aden-and-its-coast` |
3. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row. `label` is the title of the table above. `kind`, `frame`, `desc` and `left_to_others` are given here. `frame` stands in `x.frame` of a record by hand; for a record that an importer made it is a row of `ingest/frames.json`; a word of a text under `left_to_others` stands only inside an account or a citation. If a source says the sentence of `desc` otherwise, write what the source says:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | Carries |
   |---|---|---|---|---|---|
   | `event/six-rounds-of-war-in-sada` | `war` | `six-rounds-of-war-in-sada` | Six rounds of war in Sa'da between 2004 and 2010. | "rebellion", "rebels" | `start` 2004 |
   | `topic/strikes-by-unmanned-aircraft-since-2002` | `history` | `strikes-and-attacks` | Strikes by unmanned aircraft in Yemen since 2002. | "terrorist", "terrorists" | `start` 2002 |
   | `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies` | `history` | `strikes-and-attacks` | Attacks by armed groups on ships, hotels and embassies in Yemen. | "terrorist", "terrorists" | `start` 1992, if the first attack that a UN document names is of that year; else its year |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
4. For a needed account without a source, write the one sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing. A page does not wait for the answer when at most one needed account lacks a source and two accounts have one; else it waits, as “A framed page”, step 4, says.
5. Two fresh readers for each page, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- The row of the frames names no academic view for the strikes and the attacks; “A framed page”, step 4, needs one on every page, so it stands there, before the states.
- An attack is not looked up by its number here: the import brings the class, and the engine leaves out what it must.
- “Six rounds of war between the army and an armed movement of the northern highlands.” The movement's name, its slogan and “rebellion” stand nowhere.
- “Militants attacked”; “an armed group held al-Mukalla from <date> to <date>”. The names of the groups stand nowhere, and neither does “terrorist” in the museum's voice.
- Who claimed an attack is not told by a name: “a group claimed it” is enough when a UN document, a court or a study says so.
- The person killed in a strike is named only when a court or a UN report names them; the number of the others stands beside them, with who counted.
- Sentence 13 of section 4 of the frames stands on each of the three pages, letter by letter.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check safety` | passes |
| `for p in event/six-rounds-of-war-in-sada topic/strikes-by-unmanned-aircraft-since-2002 topic/attacks-by-armed-groups-on-ships-hotels-and-embassies; do if ! grep -q "\"id\": *\"$p\"" content/reviews/pages.json; then echo $p; fi; done` | prints nothing, or only what waits: those are named with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=300-600 account=100-200 content/en/event/six-rounds-of-war-in-sada.md content/en/topic/strikes-by-unmanned-aircraft-since-2002.md content/en/topic/attacks-by-armed-groups-on-ships-hotels-and-embassies.md` | core 300 to 600 words; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-52b-five.md 5 content/en/event/six-rounds-of-war-in-sada.md content/en/topic/strikes-by-unmanned-aircraft-since-2002.md content/en/topic/attacks-by-armed-groups-on-ships-hotels-and-embassies.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 2: a strike is tied to a law or an order only by a document that ties them. |
| `for p in event/six-rounds-of-war-in-sada topic/strikes-by-unmanned-aircraft-since-2002 topic/attacks-by-armed-groups-on-ships-hotels-and-embassies; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| `npm run check:built` | passes; it holds the pages of the kinds A, B and C to the text card and to the quiet look |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
