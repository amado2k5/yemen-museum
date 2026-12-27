# Y-62a · The profile, drawn from the heights of the land

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-02 for the districts of each height; Y-08 for the records of sources; Y-09 |
| May run beside | every other order of group B but Y-19 and Y-63, which write `site/templates/axes.ts` too; it shares `ingest/own-manifest.jsonl`, `schema/sources.json` and `site/strings/en.json` (“Files that several orders write”) |
| Model | Opus for the sources; Sonnet for the drawing; the reader Opus |
| Size | 8 heights, counted from `areas` of `schema/areas.json`; for each a lowest and a highest number of metres, so 16 numbers, each with a source that was opened |
| Second reader | yes: every number against the page of its source |

## Goal

The first thing a visitor sees is the shape of the land: a low coast, a wall that climbs, high country, and the long way down to the desert. Each step is as high as a source says that the land is, and not as high as the places that this museum happens to hold. Where the museum has no place yet, words say so, and the drawing does not change.

## Read

- `docs/engineering/01-concept.md`, the parts on the profile, the heights and “Choose a height”; `docs/engineering/03-information-architecture.md`, sections 2.1, 2.2 and 4 (the table of the numbers); `docs/engineering/04-design-system.md`, sections 3, 5 and 6.
- “How a website is opened”, “A book that is not in the harvest”, “Records by hand”, “A text and its citations” and “Ask the ground work” of this folder's README.
- The engine's `contracts/places.md`, section 3.7: what the height model is, and what it is not used for.

## Inputs

- **What is wrong today.** `levelOf` in `site/templates/land.ts` takes the highest measured place of a height; without one it answers `none`, and `site/styles/base.css` draws a grey stub of 16 px. On 27 December 2026 six of the eight heights are such stubs, and the escarpment stands lower than the coast. A reader who came new took it for a chart that had failed to load.
- `schema/areas.json`: the eight heights with their order, and `units` as Y-02 leaves them. `docs/work-orders/heights-of-the-districts.md` of Y-02: which district lies on which height.
- `schema/sources.json` and the harvest: look there first for a study, a survey or a report on the land that is already in hand.
- **Files that this order writes:** `site/data/heights-of-the-land.json`; the function `profile` in `site/templates/axes.ts`; `levelOf` in `site/templates/land.ts`, which goes out; the rules of `.profile` in `site/styles/base.css`; new lines of `site/strings/en.json`; one test in `tests/design.test.mjs`; the records of new sources; `docs/work-orders/proof/Y-62a-heights.md`.
- **The form of `site/data/heights-of-the-land.json`,** with made-up numbers and a made-up source, to show the shape alone:

   ```json
   {"v":1,"heights":{"area/<slug>":{
     "low":{"m":111,"src":"source/<slug>","at":"page 11, table 1"},
     "high":{"m":222,"src":"source/<slug>","at":"page 12"}
   }}}
   ```

- No record class is changed. Not to be touched: the fact `elevation` of a place, `ingest/heights.json`, and the metres of places on `/height/` and on the pages of places.

## Steps

1. Branch `wo/Y-62a-the-profile-from-the-land` from `main`.
2. **What the two numbers mean.** `low` is the height above the sea at which the step begins, `high` the height up to which the step as a whole reaches: the usual upper level of its land, and never a single summit. For a step that touches the sea `low` is 0 and needs a source that says the land touches the sea. A summit that a source names may stand in the text of the height (Y-20 to Y-27), and not in the drawing.
3. **Find the sources,** in this order of classes. A source counts when it was opened and its page was read; a number from memory, from a search result or from an answer of an AI counts for nothing.

   | Class | Use it for | Look for |
   |---|---|---|
   | Geological survey: a paper, a report or a map sheet with its explanation, of the survey of Yemen or of another state | the escarpment, the highlands, the desert rim, Hadramawt: the foot and the upper edge of the mountains, and the level of the plateau and of the valley | the chapter on landforms or physiography |
   | National report: a report of the government of Yemen to a convention of the United Nations, a national atlas of farming or water, a soil survey | all eight, and first the Tihama and Aden and its coast: such reports divide the land into zones and give each its range of metres | the chapter or the table on the zones of the land |
   | Atlas or gazetteer, with maker, year and sheet | Mahra and the islands, for which the two other classes say least; and as the second source for every height | the sheet, its contour lines and its key; the entry of the gazetteer |

   A geological survey goes before a national report, and a national report before an atlas. An encyclopedia, a page for travellers and a map without a maker are no source here. The height model of Copernicus is no source either: it gives a point, and a step is no point.
4. **Two sources for each height.** Write both into the table of step 6. The first class in the order of step 3 gives the number. Where the two differ by more than 300 metres, read a third; the number is then the one that two of the three support within 300 metres, and the page of the proof says so. Where no two agree, the height has a question in `QUESTIONS.md` and step 7 holds for it.
5. **Does the source mean the same land?** Compare its zone with the districts of the height in `heights-of-the-districts.md`. A zone of a source that covers two heights gives no number to either, unless it states the part. No number is divided, averaged or read off a picture without contour lines.
6. Write `docs/work-orders/proof/Y-62a-heights.md`, a table of at least 32 rows, one for each number and each of its two sources: height, `low` or `high`, metres as the source gives them, unit of the source, metres in the file, source, page, the source's own words for the land (at most 25 words), and last the answer of the second reader. Feet are changed to metres and rounded to 10; metres stay as they are.
7. **A height without a source** has no entry. The drawing then leaves its place open, on the line of the sea, without a bar, and its words are “The museum has no source for this height yet.” It never gets a stub, a grey block or the height of its neighbour. This order is finished only when all eight have an entry, or each missing one has its row in `QUESTIONS.md`.
8. **The drawing.** One scale for all eight, in equal parts from the sea up: 0 stands on the ground line, and the highest `high` of the file fills the height of the drawing (160 px from 740 px of width on). The build writes the height of each bar as a whole number of parts of a hundred into `data-high`, and of its lower end into `data-low`; the style sheet has one rule for each number from 0 to 100, as the policy of the site allows no style in the HTML. A bar is at least 4 px high, so that a coast is seen.
   - A step is a bar from the ground line to `high`, in `--accent`. All eight have the same colour: colour says nothing about what the museum holds.
   - The escarpment is a slope: its upper edge climbs from `low` at the west to `high` at the east. It is the only one that is a slope, and `slope` in the entry says it (`"slope":true`).
   - The islands stand apart: a gap of 24 px and the line of the sea part them from the steps of the mainland, as the concept says.
   - On an upright phone the steps are rows, as today: the bar at the start of each row has the same parts of a hundred, on one scale, so that the rows can be compared with each other.
9. **The words of a step,** in this order: its name, the link to `/height/<slug>/`; “<low> to <high> m above the sea”; “<n> places”, “1 place” or “no place yet”. The last is words alone and changes no bar, no colour and no order. Under the profile stands one line: “The drawing shows how high the land lies. Where the numbers come from”, and its last five words are a link to `/height/#sources`.
10. **The text alternative.** The profile stays an ordered list of links, and the list is the alternative: a visitor who hears it gets the name, the metres and the number of places of each step, from west to east. The bars are drawn by the style sheet and are silent. Before the list stands one sentence for everybody, made from the file by the build: “From the sea in the west the land rises to <high of the highlands> m and falls again to the desert in the east.” It is printed only when the entries of the Tihama, the highlands and the desert rim are there and their numbers say so; the build compares them. Without CSS nothing is lost.
11. `/height/`: each height shows its metres of the land with a note number, and the page ends with its sources under the id `sources`. The metres of real places keep their own line, “Places from <n> to <n> m”, so that the two are never taken for each other.
12. **The museum's documents follow.** In `docs/engineering/03-information-architecture.md`: section 2.1, blocks and “A height without measured places”; section 2.2; the row “<n> to <n> m” of the table of numbers. In `docs/engineering/04-design-system.md`, section 3: the scale. In `docs/engineering/decisions.md`: a new decision, with the reason of “What is wrong today”.
13. **The test,** in `tests/design.test.mjs`: every entry names a height of `schema/areas.json` and a source of `schema/sources.json`, has a place in the source, and `low` is not above `high`; the bar of a height is the same with no place, with one and with a hundred; the escarpment reaches higher than the Tihama. The last is a fact of the numbers: when it fails, a source was read wrongly, and the test stays as it is.
14. The second reader opens every source again and compares all rows of the table. Repair. Then look at the profile at 320, 390, 740 by 360, 768, 1280, 1440 and 1920 pixels, in both themes, with text at 100% and at 200%, and with the style sheets off.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No number of metres stands anywhere without its source and the page. The concept's own round numbers are no source.
- The number of places never decides a height, a width, a colour or the order of the steps.
- “Highest”, “lowest” and “steepest” stand only where a source says so.
- The eight are equals: the islands and Mahra get the same search, the same two sources and the same size of type.
- A map or an atlas that is not free is read and cited. Its drawing is not copied and not traced.
- Two names of neighbouring steps have at least 16 px between them at every width from 740 px on.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the sources divide the land in another way than the eight heights, so that more than two heights have no number;
- a source gives the metres by a line that is a contested border.

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-62a-heights.md 32` | at least 32 rows, 0 open; fewer only by the rows of a height with a question |
| `python3 -I -c "import json;d=json.load(open('site/data/heights-of-the-land.json'))['heights'];print(len(d))"` | 8, or 8 less the heights that have a row in `QUESTIONS.md` |
| `grep -o 'data-high="[0-9]*"' dist/index.html` piped to `wc -l` | the same number |
| `grep -c 'data-level' dist/index.html` | 0 |
| `grep -o 'href="/height/[a-z-]*/"' dist/index.html` piped to `sort -u` and `wc -l` | 8 |
| `npm test` | passes, with the test of step 13 |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built`, `npm run check:browser` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: the table of the eight heights with `low`, `high` and both sources; pictures of the profile at 390 and 1440 pixels in both themes, before and after; the heights for which the sources differed, and by how much.
