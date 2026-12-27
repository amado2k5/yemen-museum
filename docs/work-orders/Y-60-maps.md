# Y-60 · The maps

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-02 for the outline; Y-09, so that every place has its record and its importance; E-09; E-15; the extract of OpenStreetMap and the terrain in the harvest |
| May run beside | every order of group B; it changes no record. It shares `site/templates/tools.ts` with Y-62 and Y-64, each its own function |
| Model | Sonnet; the reader Opus |
| Size | frame `[41.5, 11.5, 55, 19.5]` of `museum.json`, zooms 4 to 12; the number of tiles comes from the plan of the builder. On 27 December 2026 the extract of OpenStreetMap stands, and no other source of the map |
| Second reader | yes: 24 looks at the land, step 11; the page by keyboard alone, with a screen reader, with two fingers, without scripts and without the archives, step 12 |

## Goal

The page `/map/` shows the land rising from the sea, strongest in its relief, with the terraces in clear green and its places height by height; the list beside it gives the metres of each. A visitor moves it with a mouse, two fingers, a wheel, the keys or seven buttons. Without scripts the page has the still drawing and the list, and nothing is missing. The map draws no border and says so.

## Read

- The engine's `contracts/maps.md`, whole: section 3.2 has the credits, word for word, section 4.1 the colours, 6 the list of the archives, **6a the moving map**, **6b how the archives reach the visitor**, section 9 the settings. This order does not repeat them, and where they differ from it the contract holds.
- The engine's order `E-15`, and the head of `.engine/site/kit/atlas.ts`, which it built: `mapPart`, `MapOptions`, `MapCut`.
- `docs/engineering/03-information-architecture.md`, section 2.26; `docs/engineering/04-design-system.md`, section 12; `docs/engineering/05-editorial-frames.md`, the row on the borders.
- The engine's `docs/runbook.md`: “The media release is public”, “Media” and “R2 writes are shared”.

## Inputs

- The extract of OpenStreetMap: `/Volumes/LaCie/country-museums/osm/extracts/yemen.osm.pbf`, 71,268,971 bytes, of the planet file of 21 December 2026; its hash stands in `manifests/harvest_manifest-osm.jsonl`. It is copied to the Mac's own disk, and `osm` of `ingest/maps.json` names the copy, the hash and the day `2026-12-21`.
- `/Volumes/LaCie/yemen-museum-raw/`: the Copernicus tiles, ESA WorldCover, Natural Earth, the outline of the governorates; none stood there on 27 December 2026. Count first; if one has no line, ask for it and build without that layer.
- `site/map-styles.json`: the colours of this museum's land in both themes. It stands on `main`, is final (section 12 of the design system), and no value is changed; the check `map-styles` reads it.
- **The page as the slice has it:** `mapPage` in `site/templates/tools.ts` prints it; `mapped`, `MAP_LIST` and `mapList` in `site/templates/land.ts` choose its places; `site/scripts/map.js` draws degrees and points from `search/map.json`. This order owns all of these.
- The slice has no drawing of the land that could stand as the still map, so `build-locator.py` makes it. `map.known` in `museum.json` holds two pairs, Zabid north of Ta'izz and Ta'izz east of Zabid, that the check `positions` reads. It stays.
- **Example:** the settings of the engine's `contracts/maps.md`, section 9; a row of `pairs`: `{"shape":"<name in the file>","place":"place/al-hudaydah-governorate"}`. What `cut` answers for Zabid: `{ file: "tihama", group: "tihama", step: 1, rank: 74 }`. The address of a view: `/map/#10/14.1951/43.3152`; there is no `?` in it.
- **Files that this order writes:** `ingest/maps.json` (all keys but `units`); `derived/tiles/tiles.json`, this path and no other, which is in git; `site/static/map-yemen.svg`; `schema/geo/water.json`; the function `mapPage` in `site/templates/tools.ts`; `mapped` and `mapList` in `site/templates/land.ts`; the one link to the map in `site/templates/record.ts`; `site/scripts/map-address.js`, new, and `site/scripts/map.js`, taken out; the rules `.map-` of `site/styles/base.css`; the keys `map.` of `site/strings/en.json`; the rows `map` and `map-status` of `site/check-pages.json`; **`site/promises.json`** (`search`, `atlas`, `about`); section 2.26 of `docs/engineering/03-information-architecture.md`, as step 9 says; `ingest/reports/private-lists.json`; `docs/work-orders/proof/Y-60-land.md` and `docs/work-orders/proof/Y-60-looks.md`. The archives (`*.pmtiles`) are not in git.

## Steps

1. Branch `wo/Y-60-maps` from `main`. Count the harvest for the map's sources.
2. Y-02 has written `ingest/maps.json` with its key `units`, and `schema/geo/units-1.json` with its licence at its head: read both, and change neither the outline nor that key. Add the other keys as `contracts/maps.md`, section 9, says: `frame` from `museum.json`; `zooms` [4, 12]; `detail_tiles` 6000; `osm` the extract; `pairs`, one row for each shape of the outline (22: 21 governorates and the capital city; an outline older than 2013 has no Socotra of its own: say so and leave it out), `{ "shape", "place" }`, where `place` is the `record` of `schema/admin.json`; `overlays` []; `notes`: the one sentence of step 3; `no_points` `["flag:doubtful-position"]`: a row is `kind:<kind>` or `flag:<flag>`. An unknown key stops the tools.
3. **The map draws no border:** not of the state, not of a governorate, not in the sea, and no front line. This is decided for all eight museums. The string `map.borders` stays letter by letter: “This map draws no border. It shows no front line and says nothing about who holds a place.” It is the first of `notes` in `ingest/maps.json`; the kit prints it under the map as text, never in the picture, and it is seen without a click at every size. `overlays` is empty, so no shape is drawn at all, and none of OpenStreetMap's lines above all. Should an overlay ever be allowed here: `frame` has one exact form, and the tools stop at any other: `05-editorial-frames.md, section 2`, and behind it, when one row is meant, a comma and the first cell of that row, letter for letter.

3a. **The notes on printed maps,** `schema/map-notes.json` (contract, section 7b). A scan of a printed map that shows land with a disputed border, or whose date is doubtful, waits in the import until this file has a note for it. The note then stands before the credit of the map on every page. An engine without `schema/disputed-borders.json` does not know the file: stop and tell. The file is `{ "notes": [ … ] }`, and its rows are:

   - **a disputed land,** `{ "land": "<id>", "note": "…" }`: one or two sentences in the words of its row in section 2 of `docs/engineering/05-editorial-frames.md`, without a verdict and without a word that the row does not carry:

     | `land` | The row of the frames | Scans that show it |
     |---|---|---|
     | `yemen-saudi-border` | “The borders with Saudi Arabia and Oman; the islands of the Red Sea” | 0 |

   - **a doubtful date,** `{ "map": "<local_path of its line>", "note": "…" }`, for each such map that a page or a list of the museum uses: the date that is printed on the map itself, or the one in the record of its holder, and the note says which of the two. Open the map or the record; nobody guesses a year. When both are silent, the note says that. A row for a map takes the place of the notes on lands: when the map also shows a land of the table, the note says both.

   On 27 December 2026 the harvest has no such scan; the note stands ready for the maps that come later. A map without its note stays out, and the hand-back says how many. The import reads the file by itself.

4. **One known pair for each height.** Before a tile is built, prove that no source has its columns exchanged:

   | Height | The pair |
   |---|---|
   | the Tihama | al-Luhayyah Q292439 north of Zabid Q138986 |
   | the escarpment | Hajjah Q1770704 north of al-Mahwit Q310622 |
   | the highlands | Sa'da Q991395 north of Ta'izz Q466216 |
   | Aden and its coast | Zinjibar Q204391 east of Aden Q131694 |
   | the desert rim | Ataq Q1276081 east of Marib Q335478 |
   | Hadramawt | Tarim Q1014010 east of Shibam Q192518 |
   | Mahra | al-Ghaydah Q310626 north of Qishn Q280123 |
   | the islands | Hadibu Q1015916 east of Abd al Kuri Q307268 |

5. **Build the land, five commands in this order.** Read the output of each before the next. If a tool names a flag otherwise, its `--help` decides:

   ```sh
   export TILES=/Volumes/country-build/work/maps/yemen/tiles; mkdir -p "$TILES"
   node .engine/tools/maps/inputs.ts --work "$MUSEUM_WORK"
   uv run .engine/tools/maps/build-basemap.py --work "$MUSEUM_WORK" --out "$TILES"
   uv run .engine/tools/maps/build-geo.py --work "$MUSEUM_WORK"
   uv run .engine/tools/maps/build-locator.py --work "$MUSEUM_WORK" --out site/static/map-yemen.svg
   node .engine/tools/maps/tile-list.mjs --from "$TILES" --out derived/tiles/tiles.json
   ```

   The first names the files that may be used and the credits, or stops. The second writes two archives, one for each theme, with the day in the name. The third writes `schema/geo/water.json`; the outline of Y-02 must come out as it was. The fourth writes the still drawing: coast, wadis and frame, no border, at most 40,000 bytes. The fifth writes name, size and hash of both archives and their credit: one that begins with `light-` and one with `dark-`. `$MUSEUM_WORK/report.json` then has the tiles and bytes by zoom, the credit line and the Class A operations of an upload.
6. **The points are cut by height.** `mapPage` calls `mapPart(ctx, { still, lists, groups, cut, address })`; the kit writes the index, the points and the scripts itself.
   - `still`: the drawing `map-yemen.svg` as an `<img>` with its alt text.
   - `lists`: the heights in their fixed order, from `mapList`: each with its best-known places as links, each place with its metres by the string `map.metres` where they are known, then the link to the page of the height and to `/register/place/`, which holds all. A place whose position is only roughly known stands here, with the words of its record on it, and gets no point: no ring and no other mark on the moving map.
   - `groups`: the eight heights, `{ id, label }`, `id` the slug of the area and `label` its label in `schema/areas.json`.
   - `cut(r)`: `null` for a unit of `schema/admin.json` and for a record without a height; else `group` and `file` the slug of its height. `step` is 1 for the seats of the governorates and importance 1, 2 for importance 2, 3 for the rest. `rank`, 0 to 99: 75 and more for the seats, 50 to 74 for importance 1, 25 to 49 for 2, 0 to 24 for 3, and inside each by the number of sources in `src`. The kit stops at a file above 100,000 bytes: then that height gets two files, `<slug>-west` and `<slug>-east`, cut at the middle of its points; for `first`, fewer places get step 1.
   - The kit itself lets a point through only when `geop` is `exact` and none of the flags `rough-position`, `doubtful-position` and `snapped` stands there. So `mapped` loses its test of `geo-doubt`, a flag that the engine does not have, and serves the lists alone.
   - **The moving map gives no metres:** it writes the label of a place alone. The page of the place and the stair tell the height. Nothing is asked of the engine for it.
   - `address`: `map-address.js`, the file of the next step.
7. **The page.** `mapPage` keeps the blocks of section 2.26 in their order: `part` in `<main>`, `scripts` at the end of `<body>`, `styles` in the head. Without `derived/tiles/tiles.json` the same call prints the still drawing, the lists and the notes, and the template needs no second way.
   - **Addresses.** `site/scripts/map-address.js` exports one pure function, `readAddress(hash, index)`: when `index.groups` has the id `hash`, it answers `{ group: hash }`, so `/map/#tihama` shows one height; else `null`. The engine reads `#<zoom>/<lat>/<lon>` itself. The link of a place in `site/templates/record.ts`, today `/map/#<slug>`, becomes `/map/#10/<lat>/<lon>` with four decimals. The form `#box=` goes. No address has a `?`.
   - `site/scripts/map.js` and `search/map.json` are not written any more: the script goes out of the repository, and its line out of `mapPage`.
   - **The words:** `site/strings/en.json` says the twenty strings of the contract, section 6a, in this museum's own way, from `map.label` to `map.whole`; `map.none` is “No place of the museum in view. Move the map, or use the list below.”, `map.off` “The map did not load. Use the list below.”, `map.sentence` “The places of this museum with a sure position, height by height.” A key `map.` that nothing reads any more goes out; `map.borders`, `map.metres` (for the lists), `map.noscript` and `map.title` stay.
   - **The look:** the sheet gives `.map-part` the four properties `--map-text`, `--map-face`, `--map-size` (12 px or more) and `--map-room`; the rules `.map-box` go. The colours of points and ring come from `site/map-styles.json` by the kit.
   - **`site/promises.json`,** in the same pull request as `derived/tiles/tiles.json`: `search` becomes `["/search/index.json", "/search/guides.json"]`; `"atlas": false` becomes `"atlas": {"page": "/map/", "index": "/map/index.json"}`; in `about` the sentence “It has no atlas of tiles (its map is drawn from one small file of the build) and no media yet.” becomes “It has an atlas of tiles on the page /map/, and no media yet.”, or without its last words when Y-06 has brought the pictures. A deploy then stops while an archive is not in the bucket.
8. **The credit.** The whole line `credit` of `derived/tiles/tiles.json`, for the layers that were drawn, stands under the map as text: the kit prints it, and it needs no script and no click. There is no short form.
9. **Section 2.26 says the same as the page,** in the same pull request. Much of it stands there since 27 December 2026: the moving map, its files, its credit, and that no map draws a border line. Five things are still to be changed. The address becomes “`/map/`, `/map/#<height>` for one height, `/map/#<zoom>/<lat>/<lon>` for a view”, and in “Its address” `#<slug>` becomes `#<height>`. Block 1 has the new sentence. Block 2 becomes: “2. The map, `data-fills="map"`. The still drawing of the land stands there first; the moving map is laid over it when it is ready.” Block 3 is the status line inside it, and the row `map-status` goes out of the table of states, whose row `map` has the new words. After block 4 comes: “5. The credit of the land, whole.”, and the numbers after it move by one. “Without scripts” stays as it is, and so do its words, the string `map.noscript`: the template prints them in a `<noscript>` above the list.
10. In `site/check-pages.json` the family `map` stays `/map/`; the row `map-status` goes out, and the row `map` becomes `{ "fills": "map", "page": "/map/#8/14.2/43.8", "service": "map", "ready": "#map-part[data-answered]", "region": "#map-part", "empty": "/map/#10/12.6/49.5" }`: the second address is a view of the open sea.
11. **The second reader looks at the land itself,** at zooms 6, 9 and 12 in both themes, at four places: the coast at Aden Q131694; the mountain town of Hajjah Q1770704; the town of Shibam Q192518; Sa'da Q991395, near a border and in a land of hard years. One row for each of the 24 looks in `docs/work-orders/proof/Y-60-land.md`: place, zoom, theme, and last what was seen. Right is: no line of a border, no name in the picture, no seam between two tiles or squares. Where zoom 12 has no tile, the land of the last zoom stands larger, and the row says so.
12. Look at `/map/` and `/map/#tihama`, with the archives (`node .engine/bin/museum.ts serve --tiles "$TILES"`) and without them, at 390, 768 and 1440 pixels, in both themes, with and without scripts: one row for each of the 48 looks in `docs/work-orders/proof/Y-60-looks.md` (address, archives, width, theme, scripts, the note and the credit are seen, and last what was found). **The second reader** then adds six rows, for what they did and heard: the page by keyboard alone; with a screen reader, from the heading to a place in the list and to its page; with two fingers on a phone or its simulator, while one finger scrolls the page; without scripts; without the archives; with less movement asked for by the device.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No map is drawn by hand, from memory or from an image. No layer is used whose licence the engine does not open.
- No checkpoint, camp, base, front, prison or closed place gets a point, and no camp of people who fled.
- Old maps are objects, not layers: `overlays` stays empty. A line that somebody asks for later is a new order.
- OpenStreetMap draws lines in this land that no treaty carries, and names of who holds what: take from it water, coast and built land only.
- Nothing is asked of another host. **No builder uploads the archives, attaches them to a release or starts a workflow:** a file that is attached to a public release is public at once, and only the founder does that (contract, section 6b).

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- `mapPart` lacks one of the options of step 6, or the check `map` of the engine fails for a reason that this order does not name;
- the tiles are above the budget: lower `detail_tiles`, and when that is not enough, ask;
- the page loads more script than the engine allows it (75 KB compressed for this page alone): `budgets` of `museum.json` is not changed.

## Done when

| Command | Result |
|---|---|
| `ls -l site/static/map-yemen.svg` | at most 40,000 bytes |
| `git diff --exit-code main -- schema/geo/units-1.json site/map-styles.json` | prints nothing |
| `python3 -I docs/work-orders/proof.py lies Y-60` | eight pairs, all right |
| `node -e 'import("./.engine/tools/ingest/lib/map-notes.ts").then((m) => console.log(m.mapRules().notes.length))'` | 1 or more: the notes on printed maps are read, and no row has a fault |
| `python3 -I -c "import json;d=json.load(open('ingest/maps.json'));print(len(d['pairs']),d['overlays'])"` | 22 `[]`, or 21 `[]` with the reason of step 2 |
| `python3 -I -c "import json;print([a['name'] for a in json.load(open('derived/tiles/tiles.json'))['archives']])"` | two names, one for each theme |
| `git ls-files` piped to `grep -c pmtiles` | 0 |
| `find dist/map -name '*.json' -size +100k`, after the build | prints nothing |
| `python3 -I -c "import json;d=json.load(open('dist/map/index.json'));print(len(d['groups']),d['first'],sorted({f['group'] for f in d['files']}))"` | 8, `/map/first.json`, and the slugs of the heights that have more points |
| the line `credit` of `derived/tiles/tiles.json`, by `grep -cF` in `dist/map/index.html` | 1 or more: the words of `contracts/maps.md`, section 3.2, for the layers that were drawn |
| `grep -c 'shows no front line and says nothing about who holds a place' dist/map/index.html`, and `grep -c map-yemen.svg` in the same file | 1 or more each |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-60-land.md 24` | 0 open; no border, no name, no seam |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-60-looks.md 54` | 0 open: land, points, note and credit in both themes; without scripts the drawing, the note, the credit and the list |
| `python3 -I -c "import json;d=json.load(open('site/promises.json'));print(d['search'],d['atlas'])"` | the two files of the search, and the page and the index of the map |
| `node .engine/tools/deploy/smoke.mjs --files-only`, after the build | passes |
| `node .engine/bin/museum.ts check:built map`, after the build | passes: the promise, the note, the credit, the files of points and the weight of the scripts |
| `node .engine/tools/maps/release-tiles.mjs --from "$TILES"` | both archives are as the list says; the commands for the founder are printed, and nothing is uploaded |
| `grep -rn 'search/map.json' site`, and `test -e site/scripts/map.js` | nothing, and it is not there |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built`, `npm run check:browser` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: tiles and bytes by zoom; the layers that are drawn and those that wait; the Class A operations of the upload. **And the hand-over, by section 6b of the contract:** the output of `release-tiles.mjs --from "$TILES"`, whole, with one line for the founder: “Attach the two archives to the release `media-packs` of `amado2k5/yemen-museum` with the commands above, publish the release when it is a draft (`docs/runbook.md`, step 4), start the workflow Media (step 5), then the deploy.” `release-tiles.mjs --check` tells later whether the release holds them. A deploy between the merge and that upload stops, and that is right: the live site stays as it was. Without the archives the page of a build stands with its still drawing.
