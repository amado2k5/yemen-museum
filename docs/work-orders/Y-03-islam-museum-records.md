# Y-03 · islam.museum's records of this land

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-02; E-02; the harvest as far as “What stands, and what does not yet” of the README says |
| May run beside | Y-09a, and Y-08; both write `ingest/order.json` (“Files that several orders write”) |
| Model | Haiku |
| Size | estimated: 100 to 1,100 records, from the four counts of `contracts/im.md`, section 8 (472, 1,085, 709 and 98). Yemen was not counted: the plan of step 3 gives the number |
| Second reader | no |

## Goal

The records of islam.museum that belong to this land stand in this museum too, unchanged, with their flags and a link home. The two museums never contradict each other on a person, a mosque or a battle.

## Read

- The engine's `contracts/im.md`, whole: it decides which records are copied, and how.
- “Run an import” of this folder's README; the engine's `docs/engineering/03-data-and-ingest.md`, section 6a.

## Inputs

- islam.museum at the commit `dd36d8908e15967c3c6641aad2968990a322bd81`, from a clone of your own: `git clone https://github.com/amado2k5/islam-museum.git /Volumes/country-build/work/y-03/islam-museum`, and `export IM_REPO` to it.
- An outline of the country in `schema/geo/` (asked by Y-01, step 14). Without it the step stops: then this order waits, and Y-04 goes on without it only after this is written into `docs/work-orders/QUESTIONS.md`.
- Record classes: `person`, `place`, `monument`, `event`, `state`, `work`, `topic`, `source`, all with `own: "im"`. The slice has no example of a copied record: see the engine's `contracts/im.md`, section 7.
- Not to be touched: `/Users/ahmedabdelaal/islam-museum`; the repository `amado2k5/islam-museum`.

## Steps

1. Read the state of the harvest. Run `node .engine/bin/museum.ts private:check`. An import without the lists stops, and that is right.
2. Write `ingest/im.json`: `v` 1; `commit` as above; `review` ["published"]; `lived_in` true; `max_records` 5000; `keep` and `leave_out` empty; `expect` {"records": the number of the first plan, "within": 0.15}.
3. Add the step `im` after `places` in `ingest/order.json`. Plan. Read the counts by class and by the relation that brought each record in. Then import.
4. Read the list of flags in `ingest/reports/im.md`. A Companion, a prophet or a member of the Prophet's household keeps `no-depiction`. An import that flags a Rasulid as a member of that household is a fault to report, not to commit. Look at the prophet Hud, at the Companions who were sent to Yemen, and at Zayd ibn Ali.
5. Compare ten copied records, chosen as every tenth of the report, with their page on islam.museum: label, years, relations, flags.
6. What looks wrong in a copied record goes into `ingest/reports/im-suggestions.md`, by its id. A copied record is never corrected here.
7. Finish “Run an import” from step 5 on.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- Nothing of `content/` and no picture is copied from islam.museum.
- The report gives one number for the private lists, never an id or a name.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a copied record stands under a frame of this museum: write its id, the frame and the height, and leave the record as it is;
- a report of this step would have to name a removed biography.

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts private:check` | 0 numbers of a private list stand in the repository |
| `grep -c dd36d8908e15967c3c6641aad2968990a322bd81 ingest/reports/im.md` | 1 or more; the number of records stands beside it and is within 15% of `expect.records`, else the import stops by itself |
| `git -C "$IM_REPO" status --short` | empty |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: records by class; flags by kind; the one number of the private lists.
