# Y-60 · The maps

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-02 for the outline; Y-09, so that every place has its record and its importance; E-09; E-15; the extract of OpenStreetMap and the terrain in the harvest |
| May run beside | every order of group B; it changes no record. It shares `site/templates/tools.ts` with Y-62 and Y-64, each its own function |
| Model | Sonnet; the reader Opus |
| Size | frame `[41.5, 11.5, 55, 19.5]` of `museum.json`, zooms 4 to 12; the number of tiles comes from the plan of the builder. On 26 December 2026 the harvest of Yemen had not begun |
| Second reader | yes: 24 looks at the land, step 11 |

## Goal

The page `/map/` shows the land rising from the sea, strongest in its relief, with the terraces in clear green and every place labelled by its height in metres. A visitor moves it with a hand, a wheel or the keys. Without scripts the page has the still drawing and the list, and nothing is missing. The map draws no border and says so.

## Read

- The engine's `contracts/maps.md`, whole: section 3.2 has the credits, word for word, section 9 the settings.
- The engine's document on maps, which E-09 and E-15 wrote, and the heads of `.engine/site/kit/atlas.ts` and `.engine/site/scripts/atlas.js`: the element, the index, the form of a point.
- `docs/engineering/03-information-architecture.md`, section 2.26; `docs/engineering/04-design-system.md`, the map; `docs/engineering/05-editorial-frames.md`, the row on the borders.
- The engine's `docs/runbook.md`: “The media release is public”, “Media” and “R2 writes are shared”.

## Inputs

- `/Volumes/LaCie/yemen-museum-raw/`: the extract of OpenStreetMap, the Copernicus tiles, ESA WorldCover, Natural Earth, the outline of the governorates. Count first; if one has no line, ask for it and build without that layer.
- `site/map-styles.json`: the colours of this museum's land in both themes, with `background` and `point`. It is there before this order begins and is not changed. If it is missing, stop and tell.
- **The page as the slice has it:** `mapPage` in `site/templates/tools.ts` prints it; `mapped`, `MAP_LIST` and `mapList` in `site/templates/land.ts` choose its places; `site/scripts/map.js` draws degrees and points from `search/map.json`. This order owns all of these.
- The slice has no drawing of the land that could stand as the still map, so `build-locator.py` makes it. `map.known` in `museum.json` holds two pairs, Zabid north of Ta'izz and Ta'izz east of Zabid, that the check `positions` reads. It stays.
- **Example:** the settings of the engine's `contracts/maps.md`, section 9; a row of `pairs`: `{"shape":"<name in the file>","place":"place/al-hudaydah-governorate"}`. A point of the index: `[lat, lon, "place/zabid", "Zabid, <metres> m", "tihama", 1, 80, "زبيد", "ar"]`.
- **Files that this order writes:** `ingest/maps.json` (all keys but `units`); `derived/tiles/tiles.json`, which is in git; `site/static/map-yemen.svg`; `schema/geo/water.json`; the function `mapPage` in `site/templates/tools.ts`; the functions `mapped`, `mapList` and the new `pointFiles` in `site/templates/land.ts`; `site/scripts/map.js`; the rules `.map-` of `site/styles/base.css`; the keys `map.` of `site/strings/en.json`; the rows `map` and `map-status` of `site/check-pages.json`; section 2.26 of `docs/engineering/03-information-architecture.md`, as step 9 says; `ingest/reports/private-lists.json`; `docs/work-orders/proof/Y-60-land.md` and `docs/work-orders/proof/Y-60-looks.md`. The archives (`*.pmtiles`) are not in git.

## Steps

1. Branch `wo/Y-60-maps` from `main`. Count the harvest for the map's sources.
2. Y-02 has written `ingest/maps.json` with its key `units`, and `schema/geo/units-1.json` with its licence at its head: read both, and change neither the outline nor that key. Add the other keys as `contracts/maps.md`, section 9, says: `frame` from `museum.json`; `zooms` [4, 12]; `detail_tiles` 6000; `osm` the extract; `pairs`, one row for each shape of the outline (22: 21 governorates and the capital city; an outline older than 2013 has no Socotra of its own: say so and leave it out), `{ "shape", "place" }`, where `place` is the `record` of `schema/admin.json`; `overlays` []; `notes`: the one sentence of step 3; `no_points` ["doubtful-position"].
3. **The map draws no border:** not of the state, not of a governorate, not in the sea, and no front line. This is decided for all eight museums. The string `map.borders` stays letter by letter: “This map draws no border yet. It shows no front line and says nothing about who holds a place.” It stands under the map as text, never in the picture, and is seen without a click at every size.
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
   node .engine/tools/maps/inputs.ts --work "$MUSEUM_WORK"
   uv run .engine/tools/maps/build-basemap.py --work "$MUSEUM_WORK" --out "$MUSEUM_WORK/tiles"
   uv run .engine/tools/maps/build-geo.py --work "$MUSEUM_WORK"
   uv run .engine/tools/maps/build-locator.py --work "$MUSEUM_WORK" --out site/static/map-yemen.svg
   node .engine/tools/maps/tile-list.mjs --from "$MUSEUM_WORK/tiles" --out derived/tiles/tiles.json
   ```

   The first names the files that may be used and the credits, or stops. The second writes two archives, one for each theme, with the day in the name. The third writes `schema/geo/water.json`; the outline of Y-02 must come out as it was. The fourth writes the still drawing: coast, wadis and frame, no border, at most 40,000 bytes. The fifth writes name, size and hash of both archives. `$MUSEUM_WORK/report.json` then has the tiles and bytes by zoom, the credit line and the Class A operations of an upload.
6. **The points are cut by height.** Write the function `pointFiles` in `site/templates/land.ts`; `mapPage` calls it and writes with `ctx.out.write`:
   - `map/index.json`: `{ "frame", "tiles": { "light", "dark" }, "first": "first.json", "files": [{ "file", "box", "group" }], "groups", "notes", "credits" }`. `tiles` has the two names of `derived/tiles/tiles.json`; `groups` the eight heights in their fixed order with their labels; `notes` the sentence of step 3; `credits` the line of step 8.
   - `map/first.json`: the points of step 1 of all heights. `map/<slug of the height>.json`, eight files: the other points of that height. `box` is west, south, east, north of the points in the file. A file above 100 KB is cut in two at the middle of its points from west to east, `<slug>-1.json` and `<slug>-2.json`, until each is below.
   - A point is `[lat, lon, id, name, group, step, rank, name in its own script or null, its language or null]`. `name` is the string `map.metres` with the label and the metres, “Zabid, <metres> m”; without metres the label alone. `group` is the slug of the height. `step` is 1 for the seats of the governorates and importance 1, 2 for importance 2, 3 for the rest. `rank`, 0 to 99, says whose name is written first: 75 and more for the seats, 50 to 74 for importance 1, 25 to 49 for 2, 0 to 24 for 3, and inside each by the number of sources in `src`.
   - Only a place with a page and a sure position gets a point. `mapped` leaves out the flag `geo-doubt`, which the engine does not have: let it leave out `doubtful-position`, the flag of the engine's list of flags. The place stays in the list.
7. **The page.** `mapPage` keeps the blocks of section 2.26 in their order. In the block `data-fills="map"` stands first the still drawing `map-yemen.svg` with its alt text, and the element that `site/kit/atlas.ts` prints; `site/scripts/atlas.js` of the engine lays the moving map over the drawing only when index, points and tiles are there. `site/scripts/map.js` loses its own drawing and keeps two things: the line `map-status` (“<n> places in view.”), and the function that reads this museum's own addresses `/map/#<slug>` and `/map/#box=<west>,<south>,<east>,<north>`, which other pages and `site/check-pages.json` use, beside the engine's form `#<zoom>/<lat>/<lon>`. `search/map.json` is not written any more.
   - The look comes from tokens: points in `point` with a ring of 2 px in the page's ground; names in the interface face, 12 px or more, with a halo of the ground; controls 44 px or more. The wheel zooms only while the map has the focus.
   - The list under the map stays: it is the way in for a screen reader and holds each height with its best-known places and the link to all.
8. **The credit.** The whole line of `$MUSEUM_WORK/report.json`, `credit`, for the layers that were drawn, stands under the map as text and needs no script and no click. There is no short form.
9. **Section 2.26 says the same as the page,** in the same pull request. Block 2 becomes: “2. The map, `data-fills="map"`. The still drawing of the land stands there first; the moving map is laid over it when it is ready.” The line “Without scripts” becomes: “**Without scripts:** the still drawing stands. The words are: "The moving map needs a script. The drawing shows the land, and the list below holds the places." The list follows.” The last sentence of “The note about borders”, which says what stands once border lines are drawn, goes out. After block 4 comes: “5. The credit of the land, whole.”, and the numbers after it move by one. The string `map.noscript` has the new words.
10. In `site/check-pages.json` the rows `map` and `map-status` keep their pages; `ready` becomes the mark that `site/scripts/atlas.js` sets when it has drawn.
11. **The second reader looks at the land itself,** at zooms 6, 9 and 12 in both themes, at four places: the coast at Aden Q131694; the mountain town of Hajjah Q1770704; the town of Shibam Q192518; Sa'da Q991395, near a border and in a land of hard years. One row for each of the 24 looks in `docs/work-orders/proof/Y-60-land.md`: place, zoom, theme, and last what was seen. Right is: no line of a border, no name in the picture, no seam between two tiles or squares. Where zoom 12 has no tile, the land of the last zoom stands larger, and the row says so.
12. Look at `/map/` and `/map/#zabid`, with the archives there and with one missing, at 390, 768 and 1440 pixels, in both themes, with and without scripts: one row for each of the 48 looks in `docs/work-orders/proof/Y-60-looks.md` (address, archives, width, theme, scripts, the note and the credit are seen, and last what was found). The words of the three states of section 2.26 stand as they are written there.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No map is drawn by hand, from memory or from an image. No layer is used whose licence the engine does not open.
- No checkpoint, camp, base, front, prison or closed place gets a point, and no camp of people who fled.
- Old maps are objects, not layers: `overlays` stays empty. A line that somebody asks for later is a new order.
- OpenStreetMap draws lines in this land that no treaty carries, and names of who holds what: take from it water, coast and built land only.
- Nothing is asked of another host, and no builder uploads anything.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the engine's atlas offers no way to give it a function for this museum's own addresses, or to hear how many places are in view;
- the tiles are above the budget: lower `detail_tiles`, and when that is not enough, ask;
- the page loads more script than the engine allows it (75 KB compressed for this page alone): `budgets` of `museum.json` is not changed.

## Done when

| Command | Result |
|---|---|
| `ls -l site/static/map-yemen.svg` | at most 40,000 bytes |
| `git diff --exit-code main -- schema/geo/units-1.json site/map-styles.json` | prints nothing |
| `python3 -I docs/work-orders/proof.py lies Y-60` | eight pairs, all right |
| `python3 -I -c "import json;d=json.load(open('ingest/maps.json'));print(len(d['pairs']),d['overlays'])"` | 22 `[]`, or 21 `[]` with the reason of step 2 |
| `python3 -I -c "import json;print([a['name'] for a in json.load(open('derived/tiles/tiles.json'))['archives']])"` | two names, one for each theme |
| `git ls-files` piped to `grep -c pmtiles` | 0 |
| `find dist/map -name '*.json' -size +100k`, after the build | prints nothing |
| `python3 -I -c "import json;d=json.load(open('dist/map/index.json'));print(len(d['groups']),d['first'],sorted({f['group'] for f in d['files']}))"` | 8, `first.json`, and the slugs of the heights that have more points |
| the line `credit` of `$MUSEUM_WORK/report.json`, by `grep -cF` in `dist/map/index.html` | 1 or more: the words of `contracts/maps.md`, section 3.2, for the layers that were drawn |
| `grep -c 'shows no front line and says nothing about who holds a place' dist/map/index.html`, and `grep -c map-yemen.svg` in the same file | 1 or more each |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-60-land.md 24` | 0 open; no border, no name, no seam |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-60-looks.md 48` | 0 open: land, points, note and credit in both themes; without scripts the drawing, the note, the credit and the list |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built`, `npm run check:browser` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: tiles and bytes by zoom; the layers that are drawn and those that wait; the Class A operations of the upload. **And one line for the founder:** “Attach the two archives of `<the full path of $MUSEUM_WORK/tiles>`, `<name>` and `<name>`, to the release `media-packs` of `amado2k5/yemen-museum`, publish the release, and start the workflow Media as the runbook says: a plan first, then the run, for `uat` and for `production`.” Until this is done the page stands with its still drawing.
