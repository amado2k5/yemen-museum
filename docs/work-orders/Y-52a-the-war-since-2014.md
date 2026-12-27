# Y-52a · The war since 2014, the hunger, the damage, and the old city of Sana'a

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-32 for the way out of one page |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | 4 pages and 1 card; the core of each page 400 to 600 words, each account 100 to 200 words. Counted from sections 2, 5 and 7 of the frames |
| Second reader | yes, two fresh readers for every page and every card, with the sources open: neither the writer nor the corrector |

## Goal

The war of these years can be read in the neutral words that the founder decided, each number with who counted it. Nobody who is listed is named, and nobody who suffered is left out.

## Read

- “A framed page”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, section 2.24.

## Inputs

- **The frames of this order:**

1. **The row “The war since 2014”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: C.
   - The agreed core is taken from: UN Security Council resolutions and the reports of its Panel of Experts; the reports of the Group of Eminent Experts; UN counts of the dead, the hungry and the displaced; UNESCO reports.
   - Perspectives, in this order: Findings of UN bodies; Academic consensus or debate; Official position of Yemen; Official positions of the states that took part, in alphabetical order; the accounts of the communities.
   - The museum's own words: "the war in Yemen since 2014"; "an armed movement from the northern highlands"; "the authorities in Sana'a"; "the internationally recognised government"; "a coalition of states led by Saudi Arabia"; "forces that seek a separate south"; "an armed group" for every other listed group.
   - Left to those who use them: every name of the movement, of its leaders and of its media; "coup"; "aggression"; "legitimacy" as a name for a side; "rebels"; "militia"; "mercenaries"; "proxy"; a school of law or a family descent used as the name of a side.

2. **The row “The blockade, the hunger and the cholera”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: A.
   - The agreed core is taken from: Reports of UN agencies; the counts of the UN's food security classification.
   - Perspectives, in this order: Findings of UN bodies; Official positions of Yemen and of the coalition's states.
   - The museum's own words: "restrictions on the ports and the airport"; starved, fell ill, died, with who counted.
   - Left to those who use them: "siege" and "blockade" stand under the label of the body that uses them; "man-made" unless a UN body says so.

3. **The row “The damage to the old cities, the museums and the sites”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: A and G.
   - The agreed core is taken from: UNESCO reports; academic surveys from satellite pictures.
   - Perspectives, in this order: Finding of UNESCO; Academic consensus; Official position of Yemen.
   - The museum's own words: "an air strike of the coalition", "shelling", "a bomb", "looting", each as the report states it, with the date.
   - Left to those who use them: reasons given by any party.

- **Sources, by whose account they carry:** A document of the United Nations is cited by its symbol, its date and its paragraph. **The war:** Security Council resolutions 2140, 2201, 2216 and the later ones on Yemen; the reports of the Panel of Experts; the reports of the Group of Eminent Experts to the Human Rights Council, 2018 to 2021; the press record SC/13780. **Counts:** the United Nations Development Programme's studies of the impact of the war; the World Health Organization on cholera; the food security classification; the office for humanitarian affairs. **Damage:** UNESCO's decisions and lists as other UN documents give them (its site `whc.unesco.org` is closed to us); open studies from satellite pictures. **States:** dated letters to the Security Council by Yemen, Saudi Arabia, the United Arab Emirates, Iran, the United Kingdom and the United States. No source of this list was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- **Finished example:** `content/en/topic/rasulid-sultans-and-the-schools-of-zabid.md`, its entry in `frames` of `schema/perspectives.json`, its card `content/tensions/origin-of-the-house-of-rasul.json`, its lines in `content/reviews/pages.json`. It is a page of kind F, and two readers passed it. It shows the form and is no measure of length: `proof.py views` is.
- **Files that this order writes:** the texts in `content/en/` with their `.cites.json`; `labels` and `frames` of `schema/perspectives.json`; the cards; `cards` of `site/data/pages.json`; `content/reviews/pages.json`; `site/addresses.lock`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest. A page without a record gets it by “Records by hand”, in `ingest/selected/the-war-since-2014.json` with the step `{ "name": "the-war-since-2014", "run": "selected", "stage": "library", "list": "the-war-since-2014" }` at the end of `ingest/order.json`.

## Steps

1. Branch `wo/Y-52a-the-war-since-2014` from `main`. Open every source of “Inputs” and note, for each, whose account it can carry, and the last page that was read.
2. **Write these pages,** each as “A framed page” says:

   | Record | Kind, `order` | Labels, in this order | Way out |
   |---|---|---|---|
   | `topic/the-old-city-of-sanaa-since-2015`, “The old city of Sana'a since 2015”: the example page of kind C, in the sentences of section 4 | C | `Finding of UNESCO`; `Academic consensus` or `Academic debate`; `Official position of Yemen` | `monument/great-mosque-of-sanaa` |
   | `event/the-war-in-yemen-since-2014`, “The war in Yemen since 2014” | C | `Finding of the UN Security Council`, `Finding of the UN Panel of Experts on Yemen`, `Finding of the UN Group of Eminent Experts`; `Academic consensus` or `Academic debate`; `Official position of Yemen`, then `Official position of Iran`, `Official position of Saudi Arabia`, `Official position of the United Arab Emirates`, `Official position of the United Kingdom`, `Official position of the United States`; the own accounts of communities | `area/escarpment` |
   | `topic/the-hunger-and-the-cholera`, “The hunger and the cholera” | A, `modern` | `Finding of the World Health Organization`, `Finding of the UN Group of Eminent Experts`; `Academic consensus` or `Academic debate`; `Official position of Yemen`, `Official position of Saudi Arabia` | `topic/the-crops-of-the-terraces` (Y-32) |
   | `topic/the-damage-to-the-old-cities`, “The damage to the old cities, the museums and the sites” | A, `modern` | `Finding of UNESCO`; `Academic consensus` or `Academic debate`; `Official position of Yemen` | `place/shibam` |
3. **Write this card** in `content/tensions/`, each with `by`, `written`, `question`, `agreed`, `open` and `readings`, and place it in `cards` of `site/data/pages.json`:

   | Card | Readings, by the row of section 5 | Stands on |
   |---|---|---|
   | `how-many-have-died-since-2014.json`, “How many have died since 2014” | each count under the label of its counter, for example `Finding of the United Nations Development Programme`, with what it counted: the killed alone, or also the dead of hunger and disease | `event/the-war-in-yemen-since-2014` |
4. **What binds each record to this land.** A record without `tie`, a year, an area or an edge to a place gets no page, and no check says so. Look at the record that Y-04 or Y-05 made of the item; its id stands, also where this order names another. Where it is missing, write it by hand; where it has none of these, write the row:

   | Record | Carries |
   |---|---|
   | `topic/the-old-city-of-sanaa-since-2015` | an edge `about` to `place/sanaa` |
   | `event/the-war-in-yemen-since-2014` | `start` 2014 |
   | `topic/the-hunger-and-the-cholera` | `start` 2015 |
   | `topic/the-damage-to-the-old-cities` | an edge `about` to `place/sanaa` |

   A `tie` is a sentence that a source says; `x.s.tie` names the source. If the source says it otherwise, write what the source says.
5. **The sentences.** Sentences 1 to 12 of section 4 of the frames are the only forms for the parties to the war. Copy each letter by letter and fill what stands in brackets from the UN document. A fact that fits none of them is left out, or becomes a question.
6. For every account of a row that has no source of its holder, write the sentence of “A framed page”, step 4, on the page. Ask `ground-work` once for the sources that are missing; a page does not wait for the answer when it has two accounts.
7. Two fresh readers for each page and each card, one after the other. Repair, read again, and write the lines into `content/reviews/pages.json`. Then build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The words of the row are the museum's words. No synonym is chosen for them.
- No organisation that the hard block covers is named, quoted or pointed to, not in a note, a citation, a file name or a commit message. A source whose title or address names one is not cited.
- The movement that took Sana'a, its leaders, its slogan and its media are not named and not hinted at, and no page says that a name is left out for them. Before September 2014: “an armed movement from the northern highlands”. After: “the authorities in Sana'a”.
- No statement, map, broadcast or picture of those authorities is cited. What a UN body reports of them stands under that body's label.
- “rebels”, “militia”, “proxy”, “coup”, “aggression” and “legitimacy” do not stand in the museum's voice. “Zaydi”, “Hashemite” and “the north” are never the name of a side.
- **The public sentence about names** stands after “The words that people use” on the pages of the kinds C: sentence 13 of section 4, letter by letter. Section 2.24 of the information architecture has an older wording: the frames decide.
- An air strike and a shelling have the same form: who, what place, which day, how many dead, by which document. The account does not end with the truce of 2022.
- Each page says to which day it is written. No picture but a map, a document or a building before the damage.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a document of the UN names a listed organisation in the sentence that you need: tell the fact in the museum's words and cite the paragraph;
- two UN bodies give two counts of one thing: both stand;
- the two readers give different answers to one of the five questions, twice in a row;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check second-reader` | passes, and names no page or card of this order as unread |
| `node .engine/bin/museum.ts check frames` and `check own-voice` | both pass |
| `node .engine/bin/museum.ts check hard-block` | no hit |
| `grep -c '"saw"' content/reviews/pages.json`, before and after | more by 4 pages and 1 card, or fewer with the reason for each in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py views core=400-600 account=100-200 content/en/topic/the-old-city-of-sanaa-since-2015.md content/en/event/the-war-in-yemen-since-2014.md content/en/topic/the-hunger-and-the-cholera.md content/en/topic/the-damage-to-the-old-cities.md` | core 400 to 600 words; two accounts or more, each 100 to 200 words with a citation; the longest at most 1.5 times the shortest |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-52a-five.md 20` | 0 open: one row for each page and each of the five tests of “A framed page”, step 13: page, test, the sentence that was looked at, and last the reader's answer. Test 3: all parties for whom the Group of Eminent Experts found acts stand on the page in the museum's words, not one side alone. |
| `for p in topic/the-old-city-of-sanaa-since-2015 event/the-war-in-yemen-since-2014 topic/the-hunger-and-the-cholera topic/the-damage-to-the-old-cities; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. The build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json`: run this after the lines |
| `npm run check:built` | passes; it holds the pages of the kinds A, B and C to the text card and to the quiet look |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also, for each page: its accounts, each with its source; the accounts that are missing and why; the answers of both readers; the last page read of each source that ends in a judgment or a count.
