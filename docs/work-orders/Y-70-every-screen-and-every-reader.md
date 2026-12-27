# Y-70 · Every screen and every reader

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | all of group B: Y-10 to Y-19c, Y-20 to Y-27, Y-30a to Y-30c, Y-31, Y-32, Y-40 to Y-40c, Y-50a to Y-55, Y-60 to Y-65 |
| May run beside | nothing: it reads and repairs the whole site |
| Model | Sonnet; Opus for what a screen reader hears |
| Size | six screens by two themes by 30 kinds of pages: 360 looks, and the whole site by `check:browser` |
| Second reader | no |

## Goal

The museum can be read on a small phone in the sun, on a school computer, with a keyboard, by a screen reader, on a slow line, and without scripts, in every script that it shows.

## Read

- `docs/engineering/03-information-architecture.md`, section 5; `docs/engineering/04-design-system.md`; `docs/engineering/02-journeys.md`, sections 3.1 to 3.8.
- The engine's `docs/engineering/01-pitfalls.md`.

## Inputs

- The built site: `npm run build` then `node .engine/bin/museum.ts serve`; `site/check-pages.json`.
- Screens: 390×844, 844×390, 740×360, 768×1024, 1440×900, 1920×1080; themes “Plaster” and “Basalt”.
- **Example** of a row of the table of looks: `| /era/two-republics/ | 740×360 | Basalt | the south column runs beside the screen | repaired in site/styles/ |`.
- Record classes: none is changed. Repairs stand in `site/styles/`, `site/templates/` and `site/strings/en.json`.

## Steps

1. Branch `wo/Y-70-every-screen-and-every-reader` from `main`. Choose 27 page families of `site/check-pages.json`, one real page each, and three more: the longest text, the page with the most names, the page with the longest word. Add them to `also` of `site/check-pages.json`.
2. Look at each at the six screens in both themes, one row for each look in `docs/work-orders/proof/Y-70-looks.md`: nothing is cut, nothing lies on something else, no line runs beside the screen; a line of Musnad, on a page that has one, is whole and runs from right to left; the profile can be read upright and lying; the two columns of an era stand side by side on a wide screen and one under the other on a phone, the north first and the line “Both columns are told in full. Neither is the main one.” under both.
3. With the keyboard alone: skip link, header, field, “Climb” and “Go down”, the ploughed line, the map's list, the theme switch. The focus is always seen.
4. The outline that a screen reader gets: one first heading, headings in order, each foreign string with its language, each mark of window glass with its word, each picture with its text.
5. Without scripts: the eight journeys of `docs/engineering/02-journeys.md`, section 2, can be walked. On a slow line (1.5 megabits, 300 milliseconds): the text stands before the pictures and nothing jumps.
6. With reduced motion, with 200% text, and printed: the page keeps its text and its sources.
7. The quiet pages: no glass, no craft, no band, no movement, no picture as decoration, and the way out is the last line before the footer.
8. Repair in the museum's theme. A fault of the engine is written into the pull request and as a row into `docs/work-orders/QUESTIONS.md`, with the page, the screen and what is seen. No issue is opened in another repository.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- A page that waits for an answer of the founder, or an order that is held by one, does not hold this order: list it in the pull request, and look at it when it comes.
- A check is never weakened, no page is taken out of `site/check-pages.json`, and no text is shortened to fit.
- A repair of a colour keeps the contrast that the design system states.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a repair would change a decision of `docs/engineering/decisions.md`;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-70-looks.md 360` | 360 rows (30 pages, 6 screens, 2 themes): page, screen, theme, what is seen, and last “right” or its repair; 0 open |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-70-journeys.md 8` | the eight journeys without scripts, and last what was repaired; 0 open |
| `npm run check:browser` | passes on all pages of `site/check-pages.json` |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: the faults by kind; the rows for the engine in `docs/work-orders/QUESTIONS.md`.
