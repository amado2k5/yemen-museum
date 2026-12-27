# Y-65 · The lines of the governorates

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-05; Y-09; the engine command `museum unit-lines` (it was promised with the engine pull request “The points of the first slices”, and the branch did not hold it on 26 December 2026) |
| May run beside | every other order of group B; no other order of this group writes `ingest/unit-lines.json` |
| Model | Opus; the reader Sonnet |
| Size | 22 units (21 governorates and the capital city) by 13 eras: 286 entries, counted from `units` of `schema/admin.json` and `chapters` of `schema/periods.json`. How many are lines and how many say “none” is what the command of step 2 prints |
| Second reader | yes: every line against its source, and every line on the eras since 1839 against the frames |

## Goal

A visitor who opens the page of a governorate sees at each of the thirteen eras one sentence on what this museum holds there, with its source, or the plain sentence that it holds nothing yet. No era of a governorate is silent, and nothing is said that no record carries.

## Read

- The engine's contract of `ingest/unit-lines.json`, as that pull request brings it, and the check `places-complete` in `tools/check/launch.ts`: it asks each unit for a line for every era, and without these lines `check:launch` never passes.
- `docs/engineering/05-editorial-frames.md`, sections 2 to 4; “A text and its citations” and “Run an import” of this folder's README.

## Inputs

- The records of `data/` after Y-09; the accounts that are written already; `schema/admin.json` (the 22 keys `unit` of Y-01, such as `hudaydah`, `taizz`, `hadramawt`); `schema/periods.json`.
- **The file that this order writes,** `ingest/unit-lines.json`: `{"v":1,"lines":{"<unit>":{"<id of the era>":{"line":"…","src":"source/…","at":"<the place in the source>"}}}}`; an era of which the museum holds nothing has `{"none":true}`. Also `docs/work-orders/proof/Y-65-reader.md`, and the records that the import changes.
- **A finished line,** from the texts of the slice:

   ```json
   {"v":1,"lines":{"hudaydah":{
     "period/ayyubids-and-rasulids":{"line":"The first Rasulid sultan built three colleges in Zabid, two for the law and one for the study of hadith.","src":"source/redhouse-pearl-strings-1906","at":"volume 1, printed pages 118 and 119"}
   }}}
   ```

- Record class: `place`, the 22 records of the units; the lines come to them by the import, never by hand.

## Steps

1. Branch `wo/Y-65-the-lines-of-the-governorates` from `main`. Look that `node .engine/bin/museum.ts --help` names `unit-lines`. If it does not, this order waits. Look also that each of the 22 records has `x.unit` with its key (`proof.py units`): without it `check:launch` says “has no record” of that unit.
2. `node .engine/bin/museum.ts unit-lines` prints, for each unit and each era, the records that the museum holds. Keep the list in `$MUSEUM_WORK/unit-lines.txt`.
3. **One line for each unit and era that has a record.** One sentence, at most 200 signs, that says what stood, happened, was made or was found **in this governorate in this era**. Take the record with the lowest number of importance; of two, the one with more sources in `src`; of two again, the first by the alphabet. The sentence rests on one place in one source, which was opened: `src` is the id of the source, `at` the item, the page or the article with its revision.
4. A record under a frame gives no line while another record is there. If it is the only one, the line is a dated sentence of the agreed core of its page, once both readers have passed that page; until then the entry is missing, and the pull request names it.
5. `node .engine/bin/museum.ts unit-lines --fill` writes `{"none":true}` where the museum holds no record. The page then says “This museum holds nothing for this age here yet.” (the engine's sentence). Write that entry nowhere by hand, and never where a record exists.
6. The second reader opens the source of every line, one row each in `docs/work-orders/proof/Y-65-reader.md`: unit, era, line, source with its place, and last the answer. Repair.
7. Run the import as the contract says, `flags:lock`, check, build. Open the pages of all 22 records: thirteen eras, each with its line or that sentence.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The sentence tells the governorate and the era, and not the museum: no “best known”, no “important”, no “only”.
- The 22 units are equals. One with many records gets one line for an era, as one with one record does.
- A governorate is younger than its past: “in what is now Shabwa”, when the source names an older land.
- In the era “One republic” no line says who holds the governorate, and none tells of a battle, a strike or a camp when a building, a plant, a book or a school can be told.
- Lines are written once more when records come: Y-71 and Y-80 run the command again.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the only record of a unit and an era is contested and has no frame;
- the command counts a record to a unit that the record's own source does not name: it is a repair of the record, and not of the line;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts unit-lines` | names no unit and era that has a record and no line |
| `python3 -I docs/work-orders/proof.py lines` | “22 units by 13 eras”, 0 faults: each line has at most 200 signs, a source that the museum has, and its place; the lines and the “none” are 286 together |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-65-reader.md 1` | one row for each line, 0 open |
| `node .engine/bin/museum.ts check:launch --list` piped to `grep -c -e 'has no line for' -e 'has no record'` | 0 |
| `python3 -I docs/work-orders/proof.py units`, after the build | 22 units, each with its record, its key and its page; 0 faults |
| `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: a table of the 22 units by the thirteen eras, with “line” or “none” in each field.
