# Y-06 · Pictures

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-05; E-14; the harvest as far as “What stands, and what does not yet” of the README says |
| May run beside | Y-09a, and Y-07 and Y-08; all three write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet for the import; Opus for every look |
| Size | estimated: 500 to 5,000 pictures, from the plan of the ground work for the sister museum of Pakistan (13,745 files at most); the slice has no picture |
| Second reader | yes: an independent reader for a sample of 300 pictures that passed; two readers where the rule asks for two |

## Goal

Pages have pictures with their maker, licence and a description for people who cannot see them. Before anything is uploaded, every picture that could show a prophet, a Companion, the dead or a living private person has been looked at.

## Read

- The engine's `contracts/commons.md`, whole; `contracts/objects.md`, section 7; `docs/runbook.md`, step 3.
- The code of E-14 that reads the files of this order: `tools/media/look.ts` for the looking copies, `ingest/alt.json` for the words of a picture.
- `docs/engineering/03-information-architecture.md`, section 2.0, “Pictures” and “Preview cards”; `docs/engineering/01-concept.md`, section 10.
- “The look at a picture” and “Run an import” of this folder's README.

## Inputs

- On 27 December 2026 neither a collection of a holder nor a file of Wikimedia Commons was in the harvest; 1,464 items of Wikidata name a picture.
- Manifest sources: the holders of Y-05 (`image`), `wikimedia-commons` and `nasa` when they have lines. Count first.
- Record class: `media`. The slice has none: see the engine's `docs/engineering/02-architecture.md`, section 5, and `fixture/data/media/test-00.jsonl`. `content/reviews/media.json` exists and is empty.
- **Examples:** `{"path":"<path of the manifest line>","label":"A map of Yemen, 1771","credit":"<maker>, <year>, Wikimedia Commons"}` for a row of `labels` in `ingest/commons.json`; `["media/met-<number>","<title of the file>","A brass basin with a wide rim. Large Arabic letters run round it in one band."]` for a row of `ingest/alt.json`.
- Work folder: `$MUSEUM_WORK/media`. No picture goes into git.

## Steps

1. Read the state. If Commons has no line yet, do the pictures of the holders and send the request; the sets come with Y-80.
2. Write `ingest/commons.json`: `v` 1; `sources` ["wikimedia-commons","nasa"]; `group_a_sets` []; `leave_out_sets`: every set of the harvest whose files are sounds, films, stamps, flags or emblems, by the names that the harvest gives them; `not_the_country` []; `depicts` empty; `labels` empty but for the maps of step 5.
3. Add the steps `media` after the objects, plan, import.
4. Look at every picture that waits, as “The look at a picture” says. **Two lists, one for each road by which a picture comes:**
   - **The pictures of the holders:** `node docs/work-orders/waiting.mjs met` prints each record of this source that waits after the import, with the reason and the object, by the engine's own rule. Their copies to look at: `node .engine/tools/media/derive.ts --all met`. The same for each other holder.
   - **Wikimedia Commons:** `ingest/reports/commons-queue.jsonl` lists the pictures that have no record yet, and `node .engine/tools/media/look.ts` makes the copies; `node docs/work-orders/waiting.mjs commons` prints those that have a record and wait.
   Whatever the rule lets pass, a reader also looks at every picture of a religious subject with a human figure, at every picture of human remains or of a tomb, at every picture from 1900 or later with people in it, and at every picture of a town in Yemen taken since 2014: these are the first rows of the second reader's table (step 10).
5. Each old map that draws a border gets a row in `labels` of `ingest/commons.json`, `{ "path", "label", "credit" }`: the label has the year, the credit the maker and the year, and the words “Its borders are those of its maker and its year.” Under the picture stands the museum's own note about borders: look that `site/templates/` prints it on a page whose picture is a map, and add it there if it does not. A map without a maker or a year is refused at its look.
6. Write the alt text of each picture that is the first of a record of importance 1 or 2 into `ingest/alt.json`, rows `["media/<id>", "<title of the file>", "<alt text>"]` (never into `data/`; 20 to 160 signs each): what is seen, in one or two sentences, without a judgment. The others take the engine's line from their record.
7. Import again. `node .engine/tools/media/derive.ts`, `node .engine/tools/media/pack.ts`, `node .engine/tools/media/share.ts`, `node .engine/tools/media/pack.ts --family cards`. Then `node .engine/bin/museum.ts flags:lock`; commit `schema/flags.lock.json`. In the pull request that brings `derived/media/packs.json`, `site/promises.json` says so: `"media": false` becomes `"media": ["picture"]`, and `about` no longer says that there is no media. The deploy then asks for a picture of each family, so the founder runs the workflow Media before it.
8. In `schema/picture-links.json` take away each row of the list `none` whose record has a picture now; `npm run check` finds one that is forgotten.
9. **The files that must not be in the bucket.** `node .engine/tools/media/hidden-files.ts` prints them; the output goes to the founder outside the repository, by “Ask the ground work”. `docs/work-orders/pictures-to-delete.md` has the day and the count, and no file, no person and no reason.
10. Second reader: 300 pictures that passed (all of them when there are fewer). No protective flag is taken away in this order. Repair, and run step 7 again.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- A picture that waits is not shown. Nobody shortens the wait by changing the words of a record.
- No upload. The founder starts the media workflow.
- A picture of a bombed street, a broken house or a weapon since 2004 is refused, also when its subject is a monument. A picture from the authorities in Sana'a, or with a slogan or an emblem of an armed organisation in it, is refused and named by its file number alone.
- The bodies from the rock tombs: words, no picture.
- A portrait of an imam of the twentieth century is a picture of a historical person: it passes when its licence is open and nobody else in it can be known.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the rule and your eyes disagree: write the picture's id and what is seen;
- a licence template that no list of the engine knows.

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check depiction` and `check licences` | both pass |
| `python3 -I docs/work-orders/proof.py pictures` | 0 waiting pictures without a row in `docs/work-orders/QUESTIONS.md` (a picture that waits for an answer has its row there, with its id); 0 rows of `ingest/alt.json` without its three parts; 0 first pictures of importance 1 and 2 without a row |
| `grep -c '20[0-9][0-9]-[01][0-9]-[0-3][0-9]' docs/work-orders/pictures-to-delete.md` | 1 or more: the day |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-06-reader.md 300` | 300 rows or more (all pictures that passed when there are fewer); 0 open |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |
| `node .engine/tools/deploy/smoke.mjs --files-only`, after the build | passes, with `"media": ["picture"]` in `site/promises.json` |

## Hand back

“Hand back, in every order” of this folder's README. Also: pictures by source: lines, passed, refused, waiting, by reason as a number; the size of the packs.
