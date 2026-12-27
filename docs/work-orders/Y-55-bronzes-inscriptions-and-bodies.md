# Y-55 · Inscriptions and bronzes abroad, looting, and the preserved bodies

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-05; Y-09; Y-09a; Y-31 for the way out of one page |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 4 pages and 1 card; the core of each page 300 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page and every card, with the sources open: neither the writer nor the corrector |

## Goal

A visitor can follow the bronzes, the inscriptions and the grave finds of the highlands from the ground to the place where they are kept, in the words of those who hold them and of those who ask for them.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frame of this order:**

1. **The row “Inscriptions and bronzes abroad; looting since 2011; preserved bodies from the rock tombs”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: G.
   - The agreed core is taken from: each holder's statement; UNESCO and police records of seizures and returns.
   - Perspectives, in this order: Holder's statement, in the agreed core; Academic consensus; Official position of Yemen.
   - The museum's own words: bought, excavated, exported, looted, seized, returned, held in safekeeping.
   - Left to those who use them: "gift"; "rescued"; "saved".

- **Sources, by whose account they carry:** **Holders:** the records of Y-05 with their provenance, by number; the pages of the British Museum, the Louvre, the Kunsthistorisches Museum and the National Museum of Asian Art on their South Arabian things, read and cited; the National Museum of Yemen (Q1837324). **Glaser:** the article on him (Q88099), which says that thousands of inscriptions that he collected are in Vienna, and his own reports. **Seizures and returns:** statements of the United States attorney, of customs and of courts with their dates; the agreement of 2023 by which the Smithsonian keeps pieces for Yemen, by its own statement. **Yemen:** the law of antiquities of 1994 and later; statements of the government that the UN recognises; its letters to UNESCO, by the table below. **Bodies:** the studies of the burials of Shibam al-Ghiras and al-Mahwit; the museum of the university of Sana'a, in the words of the studies. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Papers of the United Nations and of UNESCO,** by “Papers of the United Nations and of UNESCO” of this folder's README. None is waited for:

   | Paper | What it carries | What the page tells without it | An open source that prints it |
   |---|---|---|---|
   | the reports of the Director-General of UNESCO on Yemen and its lists of things at risk | looting of sites and museums, by place and year | the open studies from satellite pictures and the statement of Yemen; the label `Finding of UNESCO` is left out | none was found |
   | S/RES/2199 and S/RES/2347 (2015 and 2017) | the trade in looted things | nothing on trade by a UN document | look at securitycouncilreport.org by the number |
   | the reports of the Panel of Experts, S/2018/68 and later | things sold by a party to the war | no sentence on a sale by a party | look at securitycouncilreport.org by the number |
   | Yemen's letters to UNESCO | requests for return | the government's own published statements | none was found |

   No page waits for a paper; what each page has and lacks stands in the next table.
- **The document of each account** (“A framed page”, steps 3 and 4), as it stood on 27 December 2026. Only “opened” is in hand: its text was read or can be read today. “Found, not opened” is known by its number or title alone and counts as missing, like “none known” and “closed to programs”. `proof.py sources` counts from this table; `docs/work-orders/accounts-found.md` of Y-09a comes after it.

   | Page | Label | Needed or wished | Document | State |
   |---|---|---|---|---|
   | `topic/the-bronzes-of-the-highlands`, `topic/inscriptions-of-yemen-abroad`, `topic/looting-since-2011`, `topic/the-preserved-bodies-of-the-rock-tombs` | `Official position of Yemen` | needed | Request of the Republic of Yemen to the United States under Article 9 of the convention of 1970, public summary, 2019: `https://2012-2025.eca.state.gov/files/bureau/yemen_public_summary_final.pdf`. It asks for the protection of statues, vessels, inscriptions and human remains | opened |
   | `topic/the-bronzes-of-the-highlands` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: *Queen of Sheba: Treasures from Ancient Yemen*, ed. Simpson, 2002 | found, not opened |
   | `topic/inscriptions-of-yemen-abroad` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Renfroe, “South Arabian Inscriptions in the Yale Babylonian Collection”, 1990, `10.2143/mus.103.1.2006110`; Blume on the collection of Eduard Glaser, 1968, `10.5840/philhist196811135` | found, not opened |
   | `topic/looting-since-2011` | `Finding of UNESCO` | wished | none that is open | none known |
   | `topic/looting-since-2011` | `Academic consensus` or `Academic debate` | needed | an open study, still to be found (Y-09a). Also, when it can be read: Khalidi, “The Destruction of Yemen and Its Cultural Heritage”, 2017, `10.1017/S0020743817000691` | found, not opened |
   | `topic/the-preserved-bodies-of-the-rock-tombs` | `Academic consensus` or `Academic debate` | needed | “The Yemeni Mummies: A Brief Report and Comprehensive Bibliography”, 2025, `https://archaeopresspublishing.com/ojs/index.php/PSAS/article/view/2630`: its page was opened, the article not yet. Also, when it can be read: Buckley and others, *Proceedings of the Seminar for Arabian Studies* 37, 2007, 37–41 | found, not opened |

   **What is not in hand today,** by `proof.py sources`; a warning and no decision, because Y-09a and step 1 look first:
   - `topic/the-bronzes-of-the-highlands` **waits**: the academic account.
   - `topic/inscriptions-of-yemen-abroad` **waits**: the academic account.
   - `topic/looting-since-2011` **waits**: the academic account.
   - `topic/the-preserved-bodies-of-the-rock-tombs` **waits**: the academic account.

   Wished and not there: a paper of UNESCO; a statement of the National Museum in Sana'a and of the Smithsonian, whose page refuses our programs: both are told in the core when they come.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; the cards; `cards` of `site/data/pages.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/bronzes-inscriptions-and-bodies.json` with the step `{ "name": "bronzes-inscriptions-and-bodies", "run": "selected", "stage": "library", "list": "bronzes-inscriptions-and-bodies" }` at the end of `ingest/order.json`. Beside these, one row in `ingest/frames.json` for each framed record that an importer made; `schema/sources.json` with `data/source/` for a new source (“Records by hand”); and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-55-bronzes-inscriptions-and-bodies` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read. **Then look for each needed account that is not “opened”,** first in `docs/work-orders/accounts-found.md` of Y-09a, before anything is written, as “A framed page”, step 4, says; the hand-back names where you looked.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `topic/the-bronzes-of-the-highlands`, “The bronzes of the highlands and where they are kept”: the example page of kind G | G | `Academic consensus` or `Academic debate`; `Official position of Yemen` | `period/himyar` |
   | `topic/inscriptions-of-yemen-abroad`, “Inscriptions of Yemen in museums abroad” | G | `Academic consensus` or `Academic debate`; `Official position of Yemen` | `topic/musnad` (Y-31) |
   | `topic/looting-since-2011`, “The looting of sites and museums since 2011” | G | `Finding of UNESCO`; `Academic consensus` or `Academic debate`; `Official position of Yemen` | `area/desert-rim` |
   | `topic/the-preserved-bodies-of-the-rock-tombs`, “The preserved bodies of the rock tombs” | G | `Academic consensus` or `Academic debate`; `Official position of Yemen` | `area/highlands` |
3. **Write this card** in `content/tensions/`, in the shape of “The tension cards” of this folder's README, and place it in `cards` of `site/data/pages.json`:

   | Card | Readings, in the order of the framed page | Stands on |
   |---|---|---|
   | `whose-are-the-bronzes-sold-abroad.json`, “Whose are the bronzes sold abroad” | the holder's statement, in `agreed`; `Academic consensus` or `Academic debate`; `Official position of Yemen` | `topic/the-bronzes-of-the-highlands` |
4. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row. `label` is the title of the table above. `kind`, `frame`, `desc` and `left_to_others` are given here. `frame` stands in `x.frame` of a record by hand; for a record that an importer made it is a row of `ingest/frames.json`; a word of a text under `left_to_others` stands only inside an account or a citation. If a source says the sentence of `desc` otherwise, write what the source says:

   | Record | `kind` | `frame` | `desc` | `left_to_others` | Carries |
   |---|---|---|---|---|---|
   | `topic/the-bronzes-of-the-highlands` | `art-form` | `things-abroad` | Bronzes cast in the ancient kingdoms, and where they are kept. | "gift", "rescued", "saved" | `tie`: “They were cast in the highlands of Yemen.” |
   | `topic/inscriptions-of-yemen-abroad` | `history` | `things-abroad` | Inscriptions of the ancient kingdoms in museums outside Yemen. | "gift", "rescued", "saved" | `tie`: “They were cut in the towns of Saba, Ma'in and Himyar.” |
   | `topic/looting-since-2011` | `history` | `things-abroad` | Things taken from sites and museums of Yemen since 2011. | "gift", "rescued", "saved" | `start` 2011 |
   | `topic/the-preserved-bodies-of-the-rock-tombs` | `custom` | `things-abroad` | Burials with preserved bodies in rock tombs of the highlands. | "gift", "rescued", "saved" | `tie`: “They were found in rock tombs of the highlands.” |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
5. For a needed account without a source, write the one sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing. A page does not wait for the answer when at most one needed account lacks a source and two accounts have one; else it waits, as “A framed page”, step 4, says.
6. Two fresh readers for each page and each card, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- **“Holder's statement”** is the first perspective of the row. It is no label. It stands in the agreed core, attributed and dated: “The museum in <city> states: …”.
- bought, excavated, exported, looted, seized, returned, held in safekeeping: each only when a document says it. “gift”, “rescued” and “saved” belong to those who use them.
- The bodies: words, no photograph, no link to a picture of them, and no exact position of a tomb.
- No page says how or where things are smuggled today beyond what a court has published. A dealer or a collector who may be living is not named, unless a judgment names them.
- Things said to be sold by a party to the war: only as a UN document says it, and with the museum's words for that party.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a holder's page has changed since it was read: cite the page as read, with its day;
- an object of Y-05 has a gap in its provenance after 1970: name the gap in the holder's words, and ask before calling it anything;
- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page or card of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check safety` | passes |
| `for p in topic/the-bronzes-of-the-highlands topic/inscriptions-of-yemen-abroad topic/looting-since-2011 topic/the-preserved-bodies-of-the-rock-tombs tension/whose-are-the-bronzes-sold-abroad; do if ! grep -q "\"id\": *\"$p\"" content/reviews/pages.json; then echo $p; fi; done` | prints nothing, or only what waits: those are named with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=300-600 account=100-200 content/en/topic/the-bronzes-of-the-highlands.md content/en/topic/inscriptions-of-yemen-abroad.md content/en/topic/looting-since-2011.md content/en/topic/the-preserved-bodies-of-the-rock-tombs.md` | core 300 to 600 words; two accounts or more, each 100 to 200 words with a citation. A shorter account, or one more than 1.5 times as long as another, prints a warning and no fault: the page then says in one sentence that its sources say no more |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-55-five.md 5 content/en/topic/the-bronzes-of-the-highlands.md content/en/topic/inscriptions-of-yemen-abroad.md content/en/topic/looting-since-2011.md content/en/topic/the-preserved-bodies-of-the-rock-tombs.md` | 0 open; 5 rows for each page that goes in, one for each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 3: every museum that a cited source names as a holder stands on the page or in its list of gaps, those in Yemen first. |
| `for p in topic/the-bronzes-of-the-highlands topic/inscriptions-of-yemen-abroad topic/looting-since-2011 topic/the-preserved-bodies-of-the-rock-tombs; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
