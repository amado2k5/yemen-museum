# The Terraces: the design system

26 December 2026. This document fixes how the museum of Yemen looks and moves: colour, type, shape, motion, and
each screen. It follows `01-concept.md` (the idea) and `03-information-architecture.md` (the pages). The numbers
are also in `site/design.json`, which the build and the checks read; where this document and that file differ, the
file is wrong and is corrected. The engine's charter (`docs/engineering/07-eight-designs.md` in `museum-engine`)
says what the eight museums share and what each must own.

A land of steps: terraces on the mountain, storeys in the tower house. Blocks step in from the one above, and a line
closes each. Each land carries the building craft of its own land, on its own pages only.

## 1. Colour

- Plaster white is the reading ground in the light theme, dark basalt in the dark theme. The second ground is
  plaster over brick in the light theme and brick in shadow in the dark theme (`ground2`).
- Brick (`accent`) is the block of a page header, with white line work and white text on it.
- Links are the green of the terraces.
- The four colours of a coloured-glass window (`glass…`) are small marks for four kinds of record, always beside
  the kind in words. They stand only on the pages of the highlands and their towns, where such windows are made. On
  every other page the word stands alone.
- The focus ring is blue on plaster and on basalt. On the brick block it is the colour of plaster
  (`focus_on_accent`), because blue is too faint there.

Both themes are complete. The theme follows the visitor's system setting, and a control in the footer changes it; the
choice is kept on the visitor's device and sent nowhere.

| Token | Light | Dark |
|---|---|---|
| `ground` | `#F7E8E0` | `#1C191F` |
| `ground2` | `#F2DFD3` | `#33201A` |
| `ink` | `#2B1E16` | `#F1E9DC` |
| `ink2` | `#5E4C40` | `#C2B5A4` |
| `rule` | `#8A7767` | `#8C7868` |
| `link` | `#32671F` | `#A9D27C` |
| `visited` | `#5A5520` | `#CFC98A` |
| `accent` | `#7B4B33` | `#94593D` |
| `onAccent` | `#FFFFFF` | `#FFFFFF` |
| `focus` | `#1F5FAE` | `#82B5F2` |
| `glassAmber` | `#855408` | `#E8A93C` |
| `glassBlue` | `#1F5FAE` | `#82B5F2` |
| `glassRed` | `#B3261E` | `#F28B81` |
| `glassTeal` | `#17705E` | `#66C9B4` |
| `focus_on_accent` | `#F7E8E0` | `#F1E9DC` |

### 1.1 Contrast

Every colour is measured on the surface it stands on. Text needs 4.5 to 1 and a control or a mark needs 3 to 1
(WCAG 2.2, level AA). The engine's contrast check reads the surfaces from `site/design.json` and fails for a colour
in a style sheet that no surface lists.

| Theme | Surface | Colour | Value | On | Ratio | Needs |
|---|---|---|---|---|---|---|
| light | ground | ink | `#2B1E16` | `#F7E8E0` | 13.52 | 4.5 |
| light | ground | ink2 | `#5E4C40` | `#F7E8E0` | 6.80 | 4.5 |
| light | ground | link | `#32671F` | `#F7E8E0` | 5.68 | 4.5 |
| light | ground | visited | `#5A5520` | `#F7E8E0` | 6.38 | 4.5 |
| light | ground | glassAmber | `#855408` | `#F7E8E0` | 5.38 | 4.5 |
| light | ground | glassBlue | `#1F5FAE` | `#F7E8E0` | 5.32 | 4.5 |
| light | ground | glassRed | `#B3261E` | `#F7E8E0` | 5.47 | 4.5 |
| light | ground | glassTeal | `#17705E` | `#F7E8E0` | 5.00 | 4.5 |
| light | ground | rule | `#8A7767` | `#F7E8E0` | 3.58 | 3 |
| light | ground | focus | `#1F5FAE` | `#F7E8E0` | 5.32 | 3 |
| light | ground | accent | `#7B4B33` | `#F7E8E0` | 6.07 | 3 |
| light | ground2 | ink | `#2B1E16` | `#F2DFD3` | 12.52 | 4.5 |
| light | ground2 | ink2 | `#5E4C40` | `#F2DFD3` | 6.30 | 4.5 |
| light | ground2 | link | `#32671F` | `#F2DFD3` | 5.26 | 4.5 |
| light | ground2 | visited | `#5A5520` | `#F2DFD3` | 5.91 | 4.5 |
| light | ground2 | glassAmber | `#855408` | `#F2DFD3` | 4.98 | 4.5 |
| light | ground2 | glassBlue | `#1F5FAE` | `#F2DFD3` | 4.92 | 4.5 |
| light | ground2 | glassRed | `#B3261E` | `#F2DFD3` | 5.06 | 4.5 |
| light | ground2 | glassTeal | `#17705E` | `#F2DFD3` | 4.63 | 4.5 |
| light | ground2 | focus | `#1F5FAE` | `#F2DFD3` | 4.92 | 3 |
| light | accent | onAccent | `#FFFFFF` | `#7B4B33` | 7.25 | 4.5 |
| light | accent | focus | `#F7E8E0` | `#7B4B33` | 6.07 | 3 |
| dark | ground | ink | `#F1E9DC` | `#1C191F` | 14.43 | 4.5 |
| dark | ground | ink2 | `#C2B5A4` | `#1C191F` | 8.64 | 4.5 |
| dark | ground | link | `#A9D27C` | `#1C191F` | 10.09 | 4.5 |
| dark | ground | visited | `#CFC98A` | `#1C191F` | 10.24 | 4.5 |
| dark | ground | glassAmber | `#E8A93C` | `#1C191F` | 8.42 | 4.5 |
| dark | ground | glassBlue | `#82B5F2` | `#1C191F` | 8.14 | 4.5 |
| dark | ground | glassRed | `#F28B81` | `#1C191F` | 7.27 | 4.5 |
| dark | ground | glassTeal | `#66C9B4` | `#1C191F` | 8.76 | 4.5 |
| dark | ground | rule | `#8C7868` | `#1C191F` | 4.14 | 3 |
| dark | ground | focus | `#82B5F2` | `#1C191F` | 8.14 | 3 |
| dark | ground | accent | `#94593D` | `#1C191F` | 3.11 | 3 |
| dark | ground2 | ink | `#F1E9DC` | `#33201A` | 12.79 | 4.5 |
| dark | ground2 | ink2 | `#C2B5A4` | `#33201A` | 7.66 | 4.5 |
| dark | ground2 | link | `#A9D27C` | `#33201A` | 8.95 | 4.5 |
| dark | ground2 | visited | `#CFC98A` | `#33201A` | 9.08 | 4.5 |
| dark | ground2 | glassAmber | `#E8A93C` | `#33201A` | 7.47 | 4.5 |
| dark | ground2 | glassBlue | `#82B5F2` | `#33201A` | 7.22 | 4.5 |
| dark | ground2 | glassRed | `#F28B81` | `#33201A` | 6.45 | 4.5 |
| dark | ground2 | glassTeal | `#66C9B4` | `#33201A` | 7.77 | 4.5 |
| dark | ground2 | focus | `#82B5F2` | `#33201A` | 7.22 | 3 |
| dark | accent | onAccent | `#FFFFFF` | `#94593D` | 5.59 | 4.5 |
| dark | accent | focus | `#F1E9DC` | `#94593D` | 4.64 | 3 |

## 2. Type

| Role | Face | Use |
|---|---|---|
| Reading | Alegreya | All running text, and every name of a person, a place or a thing, wherever it stands |
| Interface | Alegreya Sans | The museum's own words, labels and figures |
| Arabic script | Markazi Text | As the table of scripts says |
| The sign after the Prophet's name | Scheherazade New 400, served as Terraces Arabic | This one sign, which Markazi Text does not hold. No other sign and no other use |

All faces are under the SIL Open Font License. The measured coverage is in the engine's
`docs/engineering/notes/font-lab.md`. Font files are files of this repository, split by Unicode range and cut to the
characters that the records use. No page fetches a font from another host.

| Step | Size at 19 px base | Use |
|---|---|---|
| -1 | 15 px | notes, captions, the colophon or foot |
| 0 | 19 px | running text |
| 1 | 24 px | lead sentence, headings inside a block |
| 2 | 29.5 px | heading of a block |
| 3 | 37 px | heading of a page on a phone |
| 4 | 46.5 px | heading of a page |
| 5 | 58 px | the name of the museum on the home page |

- Scale 1.25. Line height 1.55 for running text, 1.2 for headings. Measure 64 characters at most.
- Interface text is 15 px at the least. Headings have weight 700; running text 400.
- Sizes are set in `rem`, so a visitor's own text size is kept. Text can be enlarged to 200 % without loss, and the
  page reflows at 320 px width without sideways scrolling.
- Figures in tables and counts have equal width (`font-variant-numeric: tabular-nums`).
- A string in another script is one element with `lang` and `dir`. Inside a line of another direction it is
  isolated (`<bdi>` or `dir` on its own element). Arabic text in parentheses inside a Latin line is wrapped in the
  isolates U+2066 and U+2069 by the engine, so that the parentheses do not turn.
- The first screen preloads two font files at most: the reading face in weight 400 and the interface face, each
  for the basic Latin range. Every other range loads when a page uses it, with `font-display: swap` and a fallback
  of matched width so that lines do not jump.
- The sign after the Prophet's name comes from one file. Its family stands behind Markazi Text in the list for Arabic, so only what
  Markazi Text lacks is set in it, and it is never preloaded. `museum fonts:subset`
  cuts it, under the name Terraces Arabic, because the licence keeps the name Scheherazade for the unchanged font.

### 2.1 Scripts

| Script or language | Face |
|---|---|
| Musnad | Noto Sans Old South Arabian |
| The cursive of the palm-stick letters | no Unicode block: shown as a picture with its reading |
| Arabic | Markazi Text |
| Hebrew and Judaeo-Arabic | Noto Serif Hebrew |
| Ge'ez | Noto Serif Ethiopic |
| Mehri and Soqotri | Alegreya, in the Latin letters their scholars use; Markazi Text where a writer uses Arabic letters |
| Names of Arabia in Latin letters | Alegreya |

These faces are chosen from measured coverage of their character maps; joining and shaping are tested in the thin
slice's browser check. That check uses a real name from the records for each script, and the check `fonts` then
holds the face for every built page. A script that Unicode does not hold is shown as a picture of the object, with
its reading as text. Search finds a name with and without its marks; the folds for this museum are in
`schema/search.json`.

### 2.2 Large screens

Running text (step 0) grows with the width of the screen, and every other size grows with it. The numbers are
`type.steps` in `site/design.json`.

| Step | Up to 1599 px | From 1600 px | From 1920 px | From 2560 px | From 3840 px |
|---|---|---|---|---|---|
| -1 | 15 px | 16.5 px | 17.5 px | 25 px | 35 px |
| 0 | 19 px | 20.5 px | 22 px | 31 px | 44 px |
| 1 | 24 px | 25.5 px | 27.5 px | 39 px | 55 px |
| 2 | 29.5 px | 32 px | 34.5 px | 48.5 px | 69 px |
| 3 | 37 px | 40 px | 43 px | 60.5 px | 86 px |
| 4 | 46.5 px | 50 px | 53.5 px | 75.5 px | 107.5 px |
| 5 | 58 px | 62.5 px | 67 px | 94.5 px | 134.5 px |
| interface, at the least | 15 px | 16 px | 17.5 px | 24.5 px | 34.5 px |

- A projector that shows 1280 × 720 gets the same layout as a laptop, with the body size one step up: 20.5 px, the
  size from 1600 px. The style sheet knows it by a page area of exactly 1280 by 720 px, so a window of exactly that
  size gets it too.
- The columns are set in `rem` and grow with the text, so a line keeps its number of letters.

## 3. Shape and space

- Each block of a page is a terrace. From 1024 px up, each steps in 24 px from the one above, to at most four
  steps.
- On the home page, and on every page that belongs to no single land, a plain line of 2 px in `rule` closes a
  terrace. No craft of one land frames the whole country.
- On the pages of the highlands and their towns a zigzag rule closes a terrace, 6 px high, in plaster white on
  brick or in `rule` on plaster.
- On the pages of Hadramawt it is closed by three courses of mud brick, drawn as lines in `rule`. On the pages of
  the Tihama it is closed by the carved brick and plaster of Zabid, drawn as squares in `accent` on `ground`.
- The pages of Mahra and of the islands have the plain line and no craft. The escarpment, the desert rim and the
  coast of Aden have the plain line until the first import shows a craft of the land.
- The top of a way says "This is the highest step of this way". It never says that a place is the highest of the
  country.
- A picture stands under a half-round top. Controls have a 6 px round top and a square foot.
- A name known in Musnad runs as one band above the heading, as text, with its reading under it.

- Corners: controls 6px 6px 0 0, panels 0 px, figures a half circle on top.
- Space is counted in steps of 4 px: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- Texture: one plain line 2 px high closes a terrace, on the home page and wherever no craft is named below; on
  the pages of the highlands and their towns only: a zigzag rule 6 px high closes a terrace, as the brick bands of a
  tower house, and the marks of coloured glass stand beside records; on the pages of Hadramawt only: a band 24 px
  high of three courses of mud brick, as lines of 1 px in `rule`, closes a terrace; on the pages of the Tihama only:
  the carved brick and plaster of Zabid closes a terrace, as a band 16 px high of squares in `accent` on `ground`;
  on the pages of Mahra and of the islands: the plain line and no craft. Textures are drawn in CSS or SVG by the
  build. No texture is a photograph, and none lies behind text.
- Layout: terraces. Text column 44 rem at most. Margin: none; each section is a terrace, closed by one plain line.

### 3.1 Addresses and words that are this museum's own

- The museum's own structures: `/height/<slug>/`, `/era/<slug>/`.
- A class whose page stands at an own address: `period` at `/era/<slug>/`; `area` at `/height/<slug>/`. The class address redirects to it (engine decision E16).
- Lists by name stand under `/register/`, and the page that ties two records is `/stair/`.
- The header: Heights, Eras, Peoples, Inscriptions, Builders, Trade; and apart from them Volunteer, Shop, Donate. The field in it says "Find a town or a
  village". The move words: Climb, Go down.
- The caption that says where a thing is kept: "In <holder>, <city>". It never has "From here." before it.
- The footer has this museum's own words: "About The Terraces", "Sources and licences", "Open data".
- The pages on helping the museum stand at `/about/volunteer/` and `/about/donate/`.
- The page on how this museum was made has the title "How we know" and stands at `/about/method/`.
- No map draws a border line (decision E30 of the engine). The note stands under the map.

### 3.2 The emblem

Three terraces, one above the other, each shorter than the one below: brown, ochre and green, on a tile of plaster with
one cut corner. The drawing comes from ChatGPT and is never redrawn here.

- Files: `site/static/emblem.svg`, the same drawing as `favicon.svg`; `apple-touch-icon.png`, 180 by 180 px, with the
  tile filled to its corners.
- One drawing serves both themes, because it stands on its own tile. Its colours are its own: the ochre is no mark of
  coloured glass, and no style sheet paints it.
- It stands before the name in the header (36 px; 28 px on a phone, 24 px on a phone on its side), in the footer (44 px), in the browser's tab, and large in the brick
  block of About, Volunteer and Donate (5.5 rem on a phone, 8 rem from 768 px up). It stands on no other page and is
  never a pattern.

## 4. Motion

| Move | Time | Curve | What moves |
|---|---|---|---|
| climb | 280 ms | `steps(4, end)` | the page moves to the next height in four steps |

- These are the only movements of the museum. Nothing moves by itself: no carousel, no parallax, no film that starts
  alone.
- With `prefers-reduced-motion: reduce`, every movement is replaced by an immediate change.
- A movement never carries meaning alone: the page that it leads to has its own address and its own heading.

## 5. Each screen

| Screen | What changes |
|---|---|
| Phone, upright (320 to 430 wide) | No stepping in: terraces are full width, each closed by its line. The six header words may wrap to a second line. Climb and Go down are two buttons at the foot. |
| Phone, on its side (740 × 360, 844 × 390) | The brick header is one line, and every target in it is at least 44 px high. The Musnad band scrolls sideways with the finger if it is longer than the screen, and wraps without scripts. |
| Tablet (768 to 1024) | Terraces step in 16 px. |
| Laptop (1280 to 1440) | Terraces step in 24 px. A scale of heights stands at the right edge. |
| Projector (1280 × 720) | The same layout as the laptop, with the body size one step up: 20.5 px. |
| Wide screen (1600) | As the laptop, base size 20.5 px. |
| Large screen (1920) | As the laptop, base size 22 px. |
| TV and projector (2560, 3840) | Base size 31 px and 44 px. Climb and Go down answer the up and down keys of a remote when the focus is on them. |

- This design is drawn for these sizes, and the thin slice tests it at them: 320 × 568, 360 × 740, 390 × 844,
  430 × 932, 740 × 360, 844 × 390, 768 × 1024, 1024 × 768, 1280 × 720, 1366 × 768, 1440 × 900, 1600 × 900,
  1920 × 1080, 2560 × 1440, 3840 × 2160.
- From 1600 px up the base size grows by the steps of section 2.2, because a large screen is read from further away.
- Nothing depends on a pointer: every control can be reached and used with the keys of a keyboard or a remote,
  in the order of the page.
- A phone on its side has little height. No bar stays fixed.

## 6. Controls and states

- The focus ring is 3 px in the `focus` colour, 2 px away from the control, on every control and link. It is never
  removed. On a block of the `accent` colour it takes `focus_on_accent`. It has 3 to 1 on every ground (section 1.1).
- A control is at least 44 by 44 px. A link in running text is exempt, as WCAG allows.
- A part that a script fills has three designed states: an answer, an empty answer, and the service away. The words
  of each are in `03-information-architecture.md`. In the third state the page gives a plain link that does the
  same work without the service.
- Every page is complete without scripts. A script may add a movement or a filter; it never adds content.
- No state is shown by colour alone: the current place has words ("you are here") or `aria-current`, and a mark.

## 7. A slow connection

- The text of a page is in its HTML. Style sheets, fonts and pictures come after it and never hold it back.
- Every picture has its width and height in the HTML, loads lazily below the first screen, and has a text
  alternative. A page is useful before any picture has arrived.
- The budgets for style sheets and scripts are in `museum.json`, and the built check holds them.
- The browser check loads pages over a slow connection (150 ms for each request, pictures half a second late) and
  fails when the page jumps while it arrives.

## 8. The quiet page

A page about painful history carries `data-tone="quiet"`; a framed page with the usual look carries
`data-look="ordinary"` too, and the rules below do not hold for it. On a quiet page:

- No brick header: the heading stands on the reading ground.
- No glass colours, no craft of a land, no half-round picture, no Musnad band.
- The accounts are terraces without stepping, of equal type.

- It never has a preview card with a picture. It uses the museum's text card.

## 9. The preview card

`/share.jpg`, a JPEG of 1200 by 630 px: A brick block with the name in white Alegreya, closed by a plain white line,
on plaster. A record with a picture that may be shown uses that picture, cut by the engine. A record under a frame,
or with a caution flag, uses `/share.jpg`.

## 10. What this design does not use

- Nothing that Egypt's or Morocco's museum uses as its voice: their faces, their grounds, their header words, their
  motion.
- No ruin at sunset, no war picture as decoration, no pattern taken from a people as wallpaper.
- No picture of a prophet or a Companion, in any tradition's art. Human remains stand behind a notice with a blurred
  preview.

## 11. What the thin slice proves

- Each face of section 2 with real names, in both themes, at 320 px and at 3840 px.
- Each movement of section 4, with and without reduced motion.
- The contrast table against the rendered page, not only against the tokens.

## 12. The land map

Relief comes first: the shading is the strongest of the eight museums, and the terraces are a clear green.

The file `site/map-styles.json` holds these colours for both themes. The engine draws the land with them
(order E-09, `tools/maps/build-basemap.py`), and the moving map takes the colour of its places from it
(`03-information-architecture.md`, section 2.26). The file is final, by decision E30 of the engine; no order changes it.

| What it is | Name in the file | Light | Dark |
|---|---|---|---|
| The ground of the page | `background` | `#F7E8E0` | `#1C191F` |
| Bare land, in shadow | `land.shadow` | `#CBAE9E` | `#130F13` |
| Bare land, flat | `land.flat` | `#EBD7CB` | `#2E2523` |
| Bare land, in the light | `land.light` | `#FCF3EE` | `#5B463C` |
| Farmland, in shadow | `cultivated.shadow` | `#A9BD8C` | `#18240F` |
| Farmland, flat | `cultivated.flat` | `#C3D2A6` | `#2C3E1D` |
| Farmland, in the light | `cultivated.light` | `#D9E3C2` | `#476030` |
| Scrub | `scrub` | `#D8D3B2` | `#33321F` |
| Built land | `built` | `#D2A98F` | `#593828` |
| Wetland | `wetland` | `#AACDBF` | `#1D3D36` |
| Shallow water | `water_shallow` | `#A9CBD9` | `#1F3F55` |
| Deep water | `water_deep` | `#C9DEE5` | `#16293A` |
| Rivers | `river_line` | `#7FAEC4` | `#305F7C` |
| Canals | `canal_line` | `#A9CBD9` | `#1F3F55` |
| The coast | `coast_line` | `#7B4B33` | `#8C7868` |
| A place on the map | `point` | `#7B4B33` | `#A9D27C` |
| Strength of scrub, a share of 1 | `scrub_strength` | 0.5 | 0.5 |
| Strength of built land, a share of 1 | `built_strength` | 0.8 | 0.8 |
| Strength of the coast, a share of 1 | `coast_strength` | 0.6 | 0.6 |
| Strength of the relief on farmland, a share of 1 | `relief_on_cultivated` | 1 | 1 |

- A place has at least 3 to 1 against every layer of the land, the shadows included.
- The picture of the land holds no border and no name.
