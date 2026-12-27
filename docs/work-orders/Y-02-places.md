# Y-02 · Places: the gazetteer, and the metres of every height

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-01; E-01 with its step for heights; E-09 for the outline; the harvest as far as “What stands, and what does not yet” of the README says; the manifest lines for `index/` |
| May run beside | Y-09a, and Y-08; both write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet |
| Size | estimated: 4,000 to 12,000 records, from the four countries of the engine's `contracts/places.md`, section 8. Wikipedia counts 333 districts in 21 governorates and one municipality (“Governorates of Yemen”, revision 1393419118) |
| Second reader | no |

## Goal

The museum has the towns, villages, valleys, mountains, islands and ancient sites of Yemen, each with its position, its metres above the sea, its governorate, its height and its names. A visitor who types the name of a home village finds it, and climbs or goes down from there.

## Read

- The engine's `contracts/places.md`, whole: rules, settings (section 8), report (section 9); section 3.4 for the chain that gives a place its height.
- `docs/engineering/03-information-architecture.md`, sections 2.2 to 2.4, 2.10, 4.1 and 4.4; `docs/engineering/01-concept.md`, section 5.
- “Read the state first”, “Run an import”, “Count the harvest” and “The note about borders” of this folder's README.

## Inputs

- What stands on 27 December 2026 (“What stands, and what does not yet” of this folder's README): `index/wikidata/compact.jsonl.gz`, with 22 governorates, 338 districts, 2,281 sub-districts, 18,758 villages, 18,311 other settlements, 9,604 quarters, 4,619 valleys and 4,060 mountains; all items that this order names are in it. Few villages have a position (306), so most stay below the floor. `index/must-not-miss/places-top-1000.json` has 1,000 places, 763 with a position.
- `index/gazetteer/yemen-places.jsonl`: 117,556 places, 84,930 with a position; it mixes Wikidata with OpenStreetMap, and a position from OpenStreetMap never goes into a record (`contracts/places.md` of the engine).
- Not there yet: the manifest lines for `index/`; Pleiades and al-Thurayya; the heights of Copernicus; the outline of the units. Y-01 has asked for them.
- Record class made: `place`. Example, `data/place/selected-first-00.jsonl`: `place/zabid`, kind `town`, with `["located_in","place/al-hudaydah-governorate"]`, `["in_area","area/tihama"]`, its position and its fact `elevation` (114 metres, from Wikidata).
- **Files that this order writes:** `ingest/maps.json` (the key `units`), `schema/geo/units-1.json`, `ingest/places.json`, `schema/wikidata-types.json` (rows of units), `schema/areas.json` and `schema/admin.json` (units), `docs/work-orders/heights-of-the-districts.md`, `ingest/reports/places-by-hand.md`, a step in `ingest/order.json`.
- Not to be touched: `ingest/selected/first.json`; the ids `place/zabid`, `place/taizz` and `place/al-hudaydah-governorate`, which the importer must join and not make twice.

## Steps

1. Read the state of the harvest. If no manifest has a line for `index/`, write the settings of steps 4 to 9, ask `ground-work`, and stop before the first import: the importer needs the lines. Write the count into the pull request.
2. Get the engine as “The engine” of this folder's README says.
3. **The outline of the country and its 22 units,** before the first import: Pleiades (this order) and islam.museum (Y-03) join by it, and no later order makes it. Write `ingest/maps.json` with one key, `units`, the outline file of the harvest; the other keys come with Y-60. Then `node .engine/tools/maps/inputs.ts --work "$MUSEUM_WORK"`, which names the file as usable or stops, and `uv run .engine/tools/maps/build-geo.py --work "$MUSEUM_WORK"`. It writes `schema/geo/units-1.json` with `source`, `licence`, `credit` and `year` at its head. The outline that geoBoundaries offers for Yemen is OpenStreetMap's of 2017, under the ODbL 1.0, with 22 units: the file stands by itself with that licence and is joined with no other. Look that Socotra is a unit of its own and that a point in Sana'a (Q2471) lies inside. No line of it is drawn on a map here.
4. Write `ingest/places.json`: `v` 1; `floor` "A"; `max_records` 20000; `expect` {"records": the number of the first plan, "within": 0.15}; `nature_wikipedias` 5; `pleiades_only` true once Pleiades has a line, else false, as today; `join_km` {"pleiades":25,"thurayya":10,"same_name":3}; `units` null; `name_languages` as in step 5; `hold_types`, `keep`, `leave_out` empty; `contested` [].
5. `name_languages`: `en` Latn; `ar` Arab; `xsa` Sarb (the Sabaic names in Musnad); `gez` Ethi; `he` Hebr; `gdq` Arab and Latn (Mehri); `sqt` Arab and Latn (Soqotri). These are the languages of names of `docs/engineering/03-information-architecture.md`, section 4.1. A language that the harvest does not have costs nothing.
6. Write the museum's rows of `schema/wikidata-types.json`, in the shape of the engine's file (`[Q, label, class, kind]`): the item “governorate of Yemen” Q331130 as `["Q331130","governorate of Yemen","place","governorate"]`; and, with the numbers that the extract itself uses in P31 of the districts and sub-districts, a row for each as `district` and `subdistrict`. In the extract “district of Yemen” is Q6617100 (338 items), “uzlah” Q12225020 (2,281), “village of Yemen” Q28371991: read them there again; none is typed from memory. Wikipedia counts 333 districts: name the items that are too many in the pull request.
7. **The governorates.** Each of the 22 rows of `units` in `schema/admin.json` names its place record in `record`. Make the 21 governorates and the city under exactly these ids: the importer's own slug is changed where it differs, by changing `record` in `schema/admin.json` before the first merge. A row of `keep` in `ingest/places.json` is `[Q, label, reason]` and cannot set a slug. `place/al-hudaydah-governorate` and `place/taizz` are published and stay: the importer joins them. After the import `x.unit` stands on each of the 22 records. The slice wrote it by hand on `place/al-hudaydah-governorate`: that row stays.
8. **The districts that lie on another height than their governorate.** Write `docs/work-orders/heights-of-the-districts.md`, one row for each district of Al Hudaydah, Hajjah, Al Mahwit, Raymah, Ta'izz, Lahij, Abyan, Al Dali', Al Bayda, Marib, Al-Jawf and Shabwa: district, item, governorate, metres of its seat with the source, the lowest and highest metres of its places, whether it touches the sea, and last its height. The rule is the museum's own, and `about` of `schema/areas.json` states it:
   - a district west of the mountains whose seat lies below 500 metres: the Tihama;
   - a district of Al Hudaydah, Hajjah, Al Mahwit, Raymah or Ta'izz whose seat lies from 500 to 1,800 metres and whose valleys run to the Red Sea: the escarpment;
   - a district of any of the twelve whose seat lies above 1,800 metres: the highlands;
   - a district of Lahij, Abyan or Ta'izz whose seat lies below 1,800 metres and whose valleys run to the Gulf of Aden, and every district of Shabwa that touches the sea: Aden and its coast;
   - every other district keeps the height of its governorate.
   A district whose seat has no metres in any source keeps the height of its governorate, and the row says so. Then put the item of each district that leaves its governorate into `units` of its new height in `schema/areas.json`. The importer takes the nearest unit, so the district wins over the governorate.
9. **The islands** are units of their own height by their own items: Socotra Governorate Q15728745, Kamaran Q1320260, Zuqar Q230265, the Hanish islands Q1417843, Perim Q1160017 (each read on 26 December 2026 in its article). Add them to `units` of `area/islands`.
10. **Metres.** Each town, village, pass, mountain and site gets the fact `elevation` with its source. Two ways, and no third: the number of Wikidata, when that statement has a source; else the step for heights of E-01, which reads the Copernicus tiles of `MUSEUM_RAW` at the position of the place, rounds to 10 metres and writes “from the height model”. The command and its output stand in the engine's `contracts/places.md`. Where both exist and differ by more than 100 metres, list the place in the table of step 12.
11. Add the step `{ "name": "places", "run": "places", "stage": "places" }` to `ingest/order.json`, after `base` and before `first-records`. Plan, read the plan, then import.
12. Check the first 100 rows of `index/must-not-miss/places-top-1000.json` by hand, one row each in the table of `ingest/reports/places-by-hand.md`: Q number, governorate, height, metres, position, name in Arabic, and last the record or the reason. Repair by a row in `keep`, `leave_out` or `contested`, never in `data/`.
13. Look at the lowest and highest metres of each height on `/height/`. A height whose lowest place is a mountain top, or whose highest is a harbour, has a wrong district or a wrong number: repair it.
14. Run the import a second time, then the checks, the build and `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- A place in Najran, Asir, Dhofar or on the African coast becomes no place of Yemen. It may be a neighbour with `own` or a point of a road.
- Hajjah and Al Hudaydah are governorates like the others: no word says who holds them today.
- No name is written from memory, in any script. The Arabic name comes from the item.
- A number of Wikidata is never rounded in the data. A number of the height model is rounded by the engine alone, and its page says where it comes from.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the plan is more than 15% away from the number that you set in `expect.records` after the first plan;
- a district would lie on two heights by two sources that both state its metres;
- Yemen has a new governorate by a law that a source states: write the law and the day.

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/heights-of-the-districts.md 60` | at least 60 rows, 0 open |
| `python3 -I docs/work-orders/proof.py units` | 22 governorates, each with its record and its key `x.unit`; 0 faults |
| `python3 -I docs/work-orders/proof.py table ingest/reports/places-by-hand.md 100` | 100 rows or more, 0 open |
| `cat data/place/*.jsonl` piped to `grep '"by":"ingest/places"'`, and that to `grep -vc '"in_area"'` and to `wc -l` | the first is at most 2% of the second; each such place is listed in `ingest/reports/places.md` |
| `cat data/place/*.jsonl` piped to `grep '"by":"ingest/places"'`, and that to `grep -c elevation` | at least 80% of the places of this importer that have a position |
| `node .engine/bin/museum.ts ingest --on <today>` a second time, then `git status --short` | no new change |
| `python3 -I -c "import json;d=json.load(open('schema/geo/units-1.json'));print(d['licence'],d['year'])"` | the licence and the year of the outline |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: records by kind and by height beside the count of step 1; the districts that left their governorate, by height.
