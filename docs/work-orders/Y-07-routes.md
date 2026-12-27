# Y-07 · Roads and sea roads

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-02; E-12 |
| May run beside | Y-09a, and Y-03 to Y-06; all write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet |
| Size | 10 roads by hand (the table of “Steps”); how many Itiner-e or another data set adds is counted on the day |
| Second reader | no |

## Goal

A visitor can follow a road stop by stop, up and down the heights: the port, the pass, the town of the caravans. Each stop has a source that names it on this road.

## Read

- The engine's `contracts/routes.md`, sections 6 (a route by hand) and 3.4 (stops).
- `docs/engineering/03-information-architecture.md`, sections 2.9 and 2.18; “Records by hand” and “A book that is not in the harvest” of this folder's README.

## Inputs

- Record class: `route`. The slice has no example: see the engine's `docs/engineering/02-architecture.md`, section 5, and `fixture/data/route/test-00.jsonl`: `"stops":[{"id":"place/test-town-alpha","s":0},{"t":"Test Milestone","geo":[5,5.2],"s":0},…]`.
- **Files that this order writes:** `ingest/routes.json`; `ingest/selected/routes.json`; two steps in `ingest/order.json`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `data/route/` by the import; `site/addresses.lock`.
- Not to be touched: places. A stop without a record stays a named point.

## Steps

1. Write `ingest/routes.json` with the defaults of `contracts/routes.md`, section 9, and the list `ingest/selected/routes.json`.
2. Write these ten. The two ids of “Shared subjects” of this folder's README are fixed. `kind` is `caravan-route`, `sea-route`, `pilgrim-route` or `road`, by what the source calls it; `desc` is one sentence: from where, to where, and what was carried. Each has three stops or more, each stop with the source that names it on this road, in the source's order:

   | `id` | The road, and where its stops are read first |
   |---|---|
   | `route/frankincense-route`, label “Incense road”, other name “The incense road” | From the port of Qana (today Bir Ali Q2904319) by Shabwa to Qataban, Saba and Ma'in, and out to the north: Q754999 and its article; Bent 1900, `southernarabia00bentuoft`, for the ground |
   | `route/the-coast-of-the-periplus` | The harbours of this coast in the order of the Periplus of the Erythraean Sea Q664162, by its chapters, in the English of Schoff 1912 |
   | `route/aelius-gallus-in-arabia` | The towns that Strabo names on the march of 26 to 24 BCE, Q380822: Strabo, book 16, in an English edition whose rights are free, by its chapter |
   | `route/turan-shah-in-yemen-1174` | From Zabid, taken in May 1174, to Aden and on: Kay 1892, `yamanitsearlymed00umar`, by its pages; Q1400207 |
   | `route/from-the-coffee-hills-to-mokha` | From the hills by Bayt al-Faqih Q579291 to Mokha Q339258: Niebuhr in the English of Heron, 1792, by its pages |
   | `route/carsten-niebuhr-in-yemen-1763` | From al-Luhayyah Q292439 by Bayt al-Faqih, Mokha and the mountains to Sana'a: the same book; Q57420 |
   | `route/from-al-hudaydah-up-to-sanaa` | The road over the Haraz mountains Q6109849: a handbook or traveller before 1931, by its pages |
   | `route/the-pilgrim-road-of-the-highlands` | Sana'a by Sa'da to the north: al-Hamdani's description of Arabia, in an edition of 1884 to 1891, by its pages |
   | `route/from-al-mukalla-into-wadi-hadramawt` | From al-Mukalla Q310772 or al-Shihr Q286843 to Shibam and Tarim: Bent 1900, by its pages |
   | `route/pilgrim-sea-route-from-the-islands`, label “Sea road of the pilgrims from the islands”, `kind` `sea-route`, `own` "indonesia" | From the islands to the quarantine of Kamaran Q1320260 and on to Jeddah: the article on Kamaran, and an official report before 1931. A short record: stops, `tie` and `desc` alone. The quarantine is told at Kamaran by Y-27, the road by its home |
3. None of these books was in the harvest: “A book that is not in the harvest” of this folder's README says how its pages are read. A road that cannot be written so waits: name it in the pull request.
4. A line on the map is drawn only where a source has the line. Else the stops are points.
5. **Each road carries `tie`,** the sentence that binds it to this land, with its source in `x.s.tie`, for example “The road ran from the harbour of Qana to Shabwa.” A stop alone does not bind it: without `tie`, an area or an edge to a place the road gets no page, and no check says so. One sentence `desc` for each road; the account belongs to the order of the height on which most of its stops lie.
6. Look that the page of each road says “up” and “down” with the metres of the stops, as `docs/engineering/03-information-architecture.md`, section 2.18, asks. A stop without metres gets them from Y-02's sources.
7. Add the steps to `ingest/order.json`: the importer `routes` and the list `routes`, both of the stage `routes`. The engine fixes the order of the stages: base, places, im, wikidata, objects, media, routes, library. So put them behind the last step of an earlier stage that is there, and before `library`. It does not matter whether Y-06 has merged: when its step `media` comes later, it goes in front of `routes`. Import, check, build, `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No name and no distance comes from al-Thurayya.
- A stop outside Yemen is a named point with its country, not a place of this museum.
- No camp, checkpoint or battle line of today is a stop. No road of the war since 2014 is written, and no road of flight.
- The Queen of Saba is no traveller on these roads: her story belongs to Y-54a.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- two sources give two ways for one road: write both as sources, take the way that names more stops, and ask;

## Done when

| Command | Result |
|---|---|
| `wc -l data/route/selected-routes-00.jsonl` | at least 5 and at most 10 records: those of the list of this order |
| `for r in frankincense-route the-coast-of-the-periplus aelius-gallus-in-arabia turan-shah-in-yemen-1174 from-the-coffee-hills-to-mokha carsten-niebuhr-in-yemen-1763 from-al-hudaydah-up-to-sanaa the-pilgrim-road-of-the-highlands from-al-mukalla-into-wadi-hadramawt pilgrim-sea-route-from-the-islands; do if ! test -f dist/route/$r/index.html; then echo $r; fi; done`, after the build | prints only the roads that wait for a book, each named in the pull request |
| `python3 -I docs/work-orders/proof.py road ingest/selected/routes.json` | each road has three stops or more, each stop its `s`, and the distances show no jump back that the source does not tell |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: a table of the roads: stops, stops with a record, sources; the roads that wait and the book that each needs.
