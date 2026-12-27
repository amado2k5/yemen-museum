# Y-63 · The landing pages and the profile

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-10, Y-11, Y-12, Y-13, Y-14, Y-15, Y-16, Y-17, Y-18, Y-19, Y-19a, Y-19b, Y-19c; Y-20, Y-21, Y-22, Y-23, Y-24, Y-25, Y-26, Y-27; Y-32; Y-62a for the drawing of the profile |
| May run beside | Y-50a to Y-55, Y-61, Y-62; it shares `site/data/pages.json` and `site/strings/en.json` with them (“Files that several orders write”) |
| Model | Opus for the words; Sonnet for the templates |
| Size | the landing pages of `docs/engineering/03-information-architecture.md`, sections 2.1, 2.2, 2.5, 2.7, 2.8, 2.9, 2.23, 2.26, 2.28 and 2.32: ten; and the pages of a height in one era: at most 104 (8 heights by 13 eras), and one only where the height has a record of that era |
| Second reader | no; a fresh reader comes in Y-71 |

## Goal

The profile and each page behind a header word show the real museum: true numbers, eight heights with their metres, thirteen eras on the ploughed line, and a way on from everywhere.

## Read

- `docs/engineering/03-information-architecture.md`, sections 1.1 to 2.9, 2.23, 2.26, 2.28, 2.32 and 3 to 6; `docs/engineering/04-design-system.md`, the parts on the profile, the crafts and the themes; `docs/engineering/02-journeys.md`, section 1.

## Inputs

- The slice's templates `site/templates/landings.ts`, `site/templates/axes.ts`, `site/templates/lists.ts`, `site/museum.ts`, `site/strings/en.json`.
- **Example:** the slice's own profile and landing pages: `npm run build`, then `dist/index.html`, `dist/height/index.html`, `dist/era/index.html`.
- The records and texts of groups A and B. Record classes: all; none is changed.
- Not to be touched: a text of another order. A fault in one goes to its order as a line in the pull request.

## Steps

1. Branch `wo/Y-63-landing-pages-and-home` from `main`.
2. The profile, section 2.1, with its blocks in the order written there: the eight heights from the sea to the desert and beyond, drawn by Y-62a from the heights of the land: this order changes neither the drawing nor its numbers, and no height is drawn by the number of its places; the ploughed line with thirteen eras; the ways on.
3. Heights, Eras, Inscriptions, Builders, Trade and Peoples, sections 2.2, 2.5, 2.7, 2.8, 2.9 and 2.32, each with its blocks in the order written there. Each number is counted from the data.
4. **Inscriptions:** the one inscription in full at the head is one of `docs/work-orders/inscriptions-by-height.md` with its Musnad text, its reading, its English and its edition: choose the one with the most sources, then the first by the alphabet. **Builders:** a building without a builder in its sources stands under “Builders without a name”.
5. The pages `/height/<height>/<era>/`: each that exists leads on to the next era and the next height that have records. A height without a record of an era has no such page: its row says “no record yet” and is no link. Count both, together 104.
6. The walks, the names from A to Z and the map with real records. The eras of the two columns, 10 to 12, have their form from Y-19: look at all three.
7. Walk from every header word to a record and back without the browser's Back key. Repair in the theme.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No number is typed. No “largest”, “oldest” or “first” without a source.
- The eight heights have the same size, weight and order everywhere, from the sea upwards and down again: the islands and Mahra are no appendix.
- A page that waits for its readers is named without a link.
- No picture stands on the profile that shows a person who is never shown, or a subject of a frame.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a landing page has a block that no record can fill: leave it out as section 2 allows, or ask when section 2 does not say;

## Done when

| Command | Result |
|---|---|
| `npm run check:built` | passes |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-63-blocks.md 10` | one row for each landing page: address, the blocks that its section names, the blocks in the built page in their order, and last “the same” or what was left out by which rule; 0 open |
| `ls -d dist/height/*/*/` piped to `wc -l`, and `grep -o 'no record yet' dist/height/*/index.html` piped to `wc -l` | 104 together |
| `grep -o 'href="/era/[a-z-]*/"' dist/era/index.html` piped to `sort -u` and `wc -l` | 13 |
| `grep -o 'href="/height/[a-z-]*/"' dist/index.html` piped to `sort -u` and `wc -l` | 8 |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:browser` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: pictures of the profile at 390 and 1440 pixels in both themes.
