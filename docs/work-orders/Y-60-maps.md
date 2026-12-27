# Y-60 · The maps

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-02; Y-51 for the sources of the borders; E-09; the extract of OpenStreetMap and the terrain in the harvest |
| May run beside | every order of group B; it changes no record |
| Model | Sonnet |
| Size | frame `[41.5, 11.5, 55, 19.5]` of `museum.json`, zooms 4 to 12; the number of tiles comes from the plan of the builder. On 26 December 2026 the harvest of Yemen had not begun |
| Second reader | no |

## Goal

Every place page shows where it lies, and the map shows the land rising from the sea with its towns labelled by their height. The map draws no line that no treaty or award carries, and says so on its face.

## Read

- The engine's `contracts/maps.md`, whole: section 3.2 has the credits, word for word.
- `docs/engineering/03-information-architecture.md`, section 2.26; `docs/engineering/04-design-system.md`, the map; `docs/engineering/05-editorial-frames.md`, the row on the borders.
- The engine's `docs/runbook.md`: the tile budget.

## Inputs

- `/Volumes/LaCie/yemen-museum-raw/`: the extract of OpenStreetMap, the Copernicus tiles, ESA WorldCover, Natural Earth, the outline of the governorates. Count first; if one has no line, ask for it and build without that layer.
- `docs/work-orders/proof/Y-51-lines.md`: the treaties and awards, and whether an open file of each line exists. The README, “Open for the founder”, question 2.
- The slice has no map file. `map.known` in `museum.json` holds two pairs, Zabid north of Ta'izz and Ta'izz east of Zabid, that the check `positions` reads. It stays.
- **Example:** the settings of the engine's `contracts/maps.md`, section 9; a row of `pairs`: `{"shape":"<name in the file>","place":"place/al-hudaydah-governorate"}`.
- **Files that this order writes:** `ingest/maps.json`; `site/static/map-yemen.svg`; `schema/geo/water.json`; `site/strings/en.json`, the key `map.borders`; `docs/work-orders/proof/Y-60-looks.md`; `derived/` (not in git).

## Steps

1. Branch `wo/Y-60-maps` from `main`. Count the harvest for the map's sources.
2. Y-02 has written `ingest/maps.json` with its key `units`, and `schema/geo/units-1.json` with its licence at its head: read both, and change neither the outline nor that key. Add the other keys as `contracts/maps.md` says: `frame` from `museum.json`; `zooms` [4, 12]; `detail_tiles` 6000; `osm` the extract; `pairs`, one row for each shape of the outline (22: 21 governorates and the capital city; an outline older than 2013 has no Socotra of its own: say so and leave it out), `{ "shape", "place" }`, where `place` is the `record` of `schema/admin.json`; `overlays` empty; `notes`: the note of step 3; `no_points` empty.
3. **Borders.** Two cases, and nothing between them:
   - **Question 2 of the README is not answered, or no open file of a line exists:** the map draws the coast, the wadis and the relief, and **no border**. The string `map.borders` stays as the slice has it: “This map draws no border yet. It shows no front line and says nothing about who holds a place.”
   - **It is answered:** draw those stretches that the founder named, each from the open file of `docs/work-orders/proof/Y-51-lines.md`, in one plain weight. `map.borders` becomes, letter by letter: “Borders are drawn as the treaties and the awards named on the page about the borders set them. The map shows no front line and says nothing about who holds a place.” The words “the page about the borders” link to `event/the-border-treaty-of-2000`.
   In both cases no line of governorates is coloured, no front is drawn, and nobody's claim is drawn. The note stands beside every map as text, never in the picture, and is seen without a click at every size.
4. **Every place mark has its metres.** The label of a town on the map is its name and its height in metres, as section 2.26 of the information architecture asks: “Every place with a sure position, labelled with its height.” A place with a doubtful position is in the list and not on the map.
5. Names on the map: from the records, in Latin letters and in Arabic. Neighbours have their plain names. The sea is “Red Sea”, “Gulf of Aden”, “Arabian Sea”.
6. **One known pair for each height.** Before a tile is built, prove that no source has its columns exchanged:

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

7. Build in three steps, and read the output of each before the next: `node .engine/tools/maps/inputs.ts --work "$MUSEUM_WORK"` names the files that may be used and the credits; `uv run .engine/tools/maps/build-basemap.py --work "$MUSEUM_WORK" --out derived/tiles`; `node .engine/tools/maps/tile-list.mjs --from derived/tiles --out derived/tiles.json`. `$MUSEUM_WORK/report.json` then has the tiles and bytes by zoom, the credit line and the Class A operations of an upload: compare them with “R2 writes are shared” of the runbook. The still map `site/static/map-yemen.svg` has at most 40,000 bytes.
8. Set the whole credit line on every map, from the layers that were drawn.
9. Look at `/map/`, a place, a road and a height at 390, 768 and 1440 pixels, in both themes, with and without scripts: one row for each of the 48 looks in `docs/work-orders/proof/Y-60-looks.md` (page, width, theme, scripts, the note is seen, and last what was found). The words of the three states of section 2.26 stand as they are written there.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No map is drawn by hand, from memory or from an image. No layer is used whose licence the engine does not open.
- No checkpoint, camp, base, front, prison or closed place gets a point, and no camp of people who fled.
- Old maps are objects, not layers: `overlays` stays empty until a map has a free licence and the ground work has cleared it.
- OpenStreetMap draws lines in this land that no treaty carries, and names of who holds what: take from it roads, water, coast and places only.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- two sources draw the coast of an island of the Red Sea differently and the note does not cover it;
- the tiles are above the budget: lower `detail_tiles`, and when that is not enough, ask;

## Done when

| Command | Result |
|---|---|
| `ls -l site/static/map-yemen.svg` | at most 40,000 bytes |
| `python3 -I docs/work-orders/proof.py lies Y-60` | eight pairs, all right |
| `python3 -I -c "import json;print(len(json.load(open('ingest/maps.json'))['pairs']))"` | 22, or 21 with the reason of step 2 |
| the line `credit` of `$MUSEUM_WORK/report.json`, by `grep -cF` in `dist/map/index.html` | 1 or more: the words of `contracts/maps.md`, section 3.2, for the layers that were drawn |
| `grep -rl -e map-frame -e map-yemen.svg dist --include=index.html` piped to `xargs grep -L 'shows no front line and says nothing about who holds a place'` | prints nothing |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-60-looks.md 48` | 0 open; the note is seen in each |
| `npm run check`, `npm run build`, `npm run check:built`, `npm run check:browser` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: tiles and bytes by zoom; the layers that are drawn and those that wait; which of the two cases of step 3 holds.
