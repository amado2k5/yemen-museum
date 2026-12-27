# Y-71 · Ready to open

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-70, which needs all of group B: Y-10 to Y-19c fill the floors of the eras; these, Y-20 to Y-27, Y-30a to Y-30c, Y-31, Y-32, Y-53 and Y-50a to Y-55 the accounts and the read pages; Y-40 to Y-40c the stories; Y-61 the guides, the people and the typed queries; Y-65 the lines of the governorates |
| May run beside | nothing |
| Model | Sonnet; the reader Opus |
| Size | 8 journeys, 5 workflows, one list of launch checks |
| Second reader | yes: a fresh reader who has seen nothing of this folder walks the eight journeys of `02-journeys.md` and reports where it got lost |

## Goal

The founder gets one message with everything that is needed to open the museum: what is ready, what to start in which order, with which fields, and what to look at afterwards.

## Read

- The engine's `docs/runbook.md`, from “Before anything” to “Roll back”; `docs/engineering/02-journeys.md`, section 2: eight journeys, and section 4.
- `docs/engineering/06-registry.md` of the engine: the head of the page and the registry.

## Inputs

- `museum.json` with its floors; `docs/work-orders/pictures-to-delete.md`; `docs/work-orders/QUESTIONS.md`; `.github/workflows/` of the museum.
- The clean-up script of islam.museum, `scripts/r2-cleanup.mjs` in `amado2k5/islam-museum`: read on GitHub, never edited.
- **Example** of the table of the fields: the engine's `docs/runbook.md`, “The fields of each workflow”, for the names of the fields: the table has no row of Yemen yet, and this order writes the first one into `docs/work-orders/launch.md`.
- Record classes: all, counted. Files that this order writes: `museum.json`, `docs/work-orders/launch.md`.

## Steps

1. Branch `wo/Y-71-ready-to-open` from `main`. **The floors of `museum.json` are never lowered by a builder.** Write the real count beside each of these seven, from `derived/coverage.json` after `check:launch`, `graph:plan` and the build: `min_nodes` 26 (the size of the thin slice, so it is raised here), `min_pages` 60, `chapter_pages` 20 (the thinnest era counts), `stories` 20, `guides` 50, `start_people` 40, `typed_queries` 12. A floor that is far below the real count is raised to 80% to 90% of it, so that a later loss is noticed. A floor that the museum does not reach stays as it is and goes to “Stop and ask”, with the count, the era or the class that is thin, and the source that could fill it. The others stay as they are.
2. **`max_writes` is a ceiling and no floor:** above it a deploy stops. It is 2000 today, for the slice. Take the number of files of the build, `find dist -type f -not -path 'dist/_meta/*' | wc -l`, and set `max_writes` to it, rounded up to the next thousand: a first deploy writes every file once. The pictures and the tiles have their own runs, whose number the founder reads from the plan and types into the field. Compare the sum of all (the pages twice, for UAT and production) with “R2 writes are shared” of the runbook.
3. `node .engine/bin/museum.ts unit-lines` once more: where a governorate has a record of an era now and its entry still says `{"none":true}`, write the line as Y-65 says. The other orders of group B made records after Y-65.
4. `node .engine/bin/museum.ts check:launch`. Repair each finding, or name the order that owes it and stop. What its checks read, and which order writes it:

   | Check | Asks for | Written by |
   |---|---|---|
   | `coverage` | words, citations and record pages of each era; accounts of the records of importance 1 and 2 | Y-10 to Y-19c; every order that `docs/work-orders/accounts.md` names |
   | `places-complete` | the 22 units: page, name in a script of the land, position, a line for each of the thirteen eras | Y-01, Y-02, Y-65 |
   | `ready` | stories; guides, people to start with, typed queries; `derived/media/packs.json`; nodes of the graph; the card of the first page | Y-40 to Y-40c; Y-61; Y-06; Y-62; Y-63 |
   | `second-reader` | the line of each framed page and each card | Y-30a to Y-30c, Y-32, Y-50a to Y-55, Y-53 |
   | `verified`, `own-voice` | no open note of a writer, no word of judgment | the order of the text |
   | the flags and the registry | the lock of the flags; the entry of this museum | Y-09; the lead |
5. The fresh reader walks the eight journeys on the built site, one by one, as the person that each describes, and the journey through painful history of section 4, and writes where it was lost, what it did not understand and what it missed. Repair, and let the reader walk the failed ones again.
6. **One more look at the modern pages.** A second fresh reader opens every page of the kinds A, B and C and the last four eras, with sections 3 and 4 of the frames beside it, and writes one row each in `docs/work-orders/proof/Y-71-modern.md`: page, whether each sentence on a party has a form of section 4, and last the answer. `node .engine/bin/museum.ts check safety` passes, and `npm run check:built` holds the built site to the same block.
7. Look that the folder `yemen` is on the protected list (`SEPARATE`) of islam.museum's clean-up script, `scripts/r2-cleanup.mjs` in `amado2k5/islam-museum`: `gh api repos/amado2k5/islam-museum/contents/scripts/r2-cleanup.mjs -H 'Accept: application/vnd.github.raw' | grep -n yemen`. `check:launch` asks the same. If it is not there, write the line for the founder; do not edit.
8. Write `docs/work-orders/launch.md`: the steps of the runbook with their order for this museum; the table of “The fields of each workflow” with every field that is known, and **“the founder reads it from the plan-only run”** where the runbook asks for one, because plan-only runs are the founder's too; the pictures to delete; the estimate of writes (new files of pages, pictures and tiles, counted from the build) against the budget that the museums share; the secrets **by name only**.
9. The open rows of `docs/work-orders/QUESTIONS.md` with what the site does until each is answered.
10. Write the message to the founder as the first part of `docs/work-orders/launch.md`, under “To the founder”, at most 300 words, and copy it into the pull request. The session that leads this folder reads the pull request and hands the message on. Start nothing.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No workflow, no deploy, no upload and no dry run is started.
- No secret is asked for, read, printed or written down.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the museum does not reach a floor, for example an era with fewer than 20 pages or fewer than 20 stories: the founder decides, and the floor stays until then;
- `check:launch` fails for a reason that no order owns;
- the sum of all writes does not fit into what is left of the month's free million, less the fifth that the runbook keeps for repairs;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts check:launch` | passes |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-71-journeys.md 9` | eight journeys and the one of section 4: who, the way that was walked, where the reader was lost, and last what was repaired; 0 open |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-71-modern.md 20` | 0 open |
| `grep -c 'the founder reads it from the plan-only run' docs/work-orders/launch.md` | 3 or more: `max_writes` of the runs for UAT, production and media, as the runbook's table has them |
| `find dist -type f -not -path 'dist/_meta/*'` piped to `wc -l`, and `grep max_writes museum.json` | the second is the first, rounded up to the next thousand |
| `python3 -I docs/work-orders/proof.py shared` | 29 shared subjects, 0 faults; one that no source allows has its row in `docs/work-orders/QUESTIONS.md` |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built`, `npm run check:browser` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: the message for the founder, as it was sent.
