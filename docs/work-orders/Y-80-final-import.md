# Y-80 · The final import

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-65; `HARVEST-STATUS.md` gives Yemen as FINAL. Its last step, `check:launch`, needs the orders that fill the floors: Y-02, Y-06, Y-10 to Y-19c, Y-20 to Y-27, Y-30a to Y-30c, Y-31, Y-32, Y-40 to Y-40c, Y-50a to Y-55, Y-61 to Y-63 |
| May run beside | Y-70 to Y-72 wait for it when it starts first; else nothing |
| Model | Sonnet; Opus for the looks and the reader |
| Size | the difference between the count of that day and the counts in the pull requests of Y-02 to Y-08. On 27 December 2026 the harvest had 204 paths |
| Second reader | yes: every new picture that waits or lost a flag |

## Goal

The museum holds what the ground work has gathered in the end, and nothing that a source has withdrawn.

## Read

- “Read the state first”, “Run an import” and “The look at a picture” of this folder's README.
- The orders Y-02 to Y-09: this order runs them again and changes none of their rules.

## Inputs

- `/Volumes/LaCie/country-museums/HARVEST-STATUS.md`; every manifest; the ledgers in `ingest/ledger/`; the settings files of Y-02 to Y-08.
- The list “What the orders of Yemen need” of this folder's README: each line has come, or is asked once more, or is named as missing.
- **Example:** the pull requests of Y-02 to Y-08: the plan, the numbers and the reports stand there in the form that is wanted here.
- Record classes: all of them. File that this order writes beside the imports: `docs/work-orders/proof/Y-80-reader.md`.

## Steps

1. `node .engine/bin/museum.ts private:check`. An import without the lists stops.
2. Count the harvest, and put the table beside that of Y-02's pull request: new sources, new paths, withdrawn paths.
3. For each source that is new, look into the order that names it (Y-05 holders, Y-06 sets, Y-08 books and inscriptions) and switch it on in its settings file as that order says. A holder or a source that Y-01 left out gets its row first, with the id of `contracts/objects.md`, section 5: `holder/rijksmuseum` with `source/rijksmuseum`, `holder/muenzkabinett-berlin` with `source/berlin-muenzkabinett` (at most 12 coins for each mint and period).
4. Plan the whole import. Read the list of records that would be removed; it stays on the machine, and the repository gets one number (“Nobody can read who was left out” of this folder's README). A record that has an account, a story stop or a framed page is not removed in silence: find why its source went, then repair or take the text out with it.
5. Import. Picture looks as in Y-06, flags and gaps as in Y-09, with `flags:lock`. Renew `docs/work-orders/pictures-to-delete.md`, `docs/work-orders/missing.md`, `docs/work-orders/heights-of-the-districts.md` and `docs/work-orders/accounts.md`.
6. The accounts that are new in `docs/work-orders/accounts.md`: list them by order. If there are more than 30, the session that leads this folder writes follow-up orders; else write them here.
7. The pages that said “the museum has read no source of its own for …”: look whether the source is there now. If it is, the page's order is opened again, with two fresh readers.
8. **The lines of the governorates:** `node .engine/bin/museum.ts unit-lines`. For each unit and era that has its first record now, write the line as Y-65 says; for each that has lost its last one, take the line out; then `node .engine/bin/museum.ts unit-lines --fill`.
9. Second reader, checks, build, `addresses:lock`. An address that was public and is gone gets its row in `former` or `gone` of `schema/former.json`: `node .engine/tools/ingest/former.ts` writes those whose heir it finds. Every row of `gone` has the same reason, letter by letter: “This record is no longer in the museum.”
10. **`check:launch` runs only when all the orders are merged that fill the floors:** the eras Y-10 to Y-19c, the heights Y-20 to Y-27, the peoples Y-30a to Y-30c and Y-53, the languages Y-31, the trades Y-32, the stories Y-40 to Y-40c, the framed pages Y-50a to Y-55, the search Y-61, the graph Y-62, the profile Y-63, and Y-65. If one of them is open, run `node .engine/bin/museum.ts check:launch --list` instead, copy its points into the pull request, and compare: none may come from this import. Y-71 then runs `check:launch` itself.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The report gives one number for all private lists.
- A picture that must go is named for the founder by file, outside the repository (Y-06, step 9), and deleted by the founder.
- A new source on the war since 2014 passes the hard block and its frame before it is cited: no import writes a sentence.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- more than 2% of the records would be removed;
- a withdrawn source is the only one under a framed page;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts private:check` | 0 |
| `node .engine/bin/museum.ts ingest --on <today>` a second time, then `git status --short` | no new change |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-80-reader.md` | one row for each new picture that waited, and last the answer; 0 open. Records that went are one number in the pull request, without a name or a reason. When there is no such picture, the table has its head and no row, and the line under it says so |
| `python3 -I docs/work-orders/proof.py base` and `python3 -I docs/work-orders/proof.py units` | 0 faults |
| `python3 -I docs/work-orders/proof.py pictures` and `python3 -I docs/work-orders/proof.py accounts all` | 0 waiting without a row in `docs/work-orders/QUESTIONS.md`; no record twice |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |
| `python3 -I docs/work-orders/proof.py lines` | 0 faults |
| `node .engine/bin/museum.ts check:launch`, when every order of step 10 is merged; else `check:launch --list` | passes; else the list stands in the pull request, and no point of it comes from this import |

## Hand back

“Hand back, in every order” of this folder's README. Also: the two tables of counts; records added, changed and removed by class.
