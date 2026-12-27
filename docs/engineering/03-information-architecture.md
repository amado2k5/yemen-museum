# The Terraces: the information architecture

26 December 2026. This document lists every page type, every address and the navigation of yemen.islam.museum. It
follows from the concept (`01-concept.md`), the editorial frames (`05-editorial-frames.md`) and the journeys
(`02-journeys.md`). A builder can make each page from it without a further decision. Words in angle brackets are
filled from the data. `<n>` stands for a number that the build reads from the data.

## 1. The tree of addresses

```text
/                                  the profile: the home page
/height/                           Heights: all steps, from west to east
/height/<slug>/                    a height (class area)
/height/<slug>/<era>/              one height in one era
/era/                              Eras: the ploughed line in full
/era/<slug>/                       an era (class period)
/peoples/                          Peoples: the communities and faiths of the land
/inscriptions/                     Inscriptions: the way into texts
/inscriptions/script/<script>/     the texts in one script, height by height
/inscriptions/height/<height>/     the texts from one height, script by script
/inscriptions/era/<era>/           the texts of one era
/builders/                         Builders: states, people and what they built
/trade/                            Trade: what travelled, and who
/walks/                            the walks: all stories
/story/<slug>/                     a walk (class story)

/place/<slug>/                     a town, a village, a port
/monument/<slug>/                  a dam, a temple, a mosque, a tower house
/object/<slug>/                    an object
/work/<slug>/                      an inscription or a book
/person/<slug>/                    a person
/state/<slug>/                     a state or a dynasty
/event/<slug>/                     an event
/group/<slug>/                     a people, a community, an institution
/route/<slug>/                     a road or a sea road
/topic/<slug>/                     a trade or a subject
/holder/<slug>/                    a museum or library, and what it holds from this land
/source/<slug>/                    a source
/<class>/<slug>/<connection>/      the full list of one connection of a record (/2/, /3/ for more pages)

/search/                           the results of the field "Find a town or a village"
/map/                              the map
/stair/                            the stair: how two records are joined
/register/                            Names, A to Z: the lists of every class
/register/<class>/                    one class: its letters and its kinds
/register/<class>/<letter>/           one letter (/2/, /3/ for more pages)
/register/<class>/kind/<kind>/        one kind (/2/, /3/ for more pages)

/about/                            About The Terraces, with the colophon
/about/method/                     How we know
/about/sources/                    Sources and licences
/about/data/                       Open data
/about/api/                        Open API, with MCP for AI
/about/cite/                       Citing a page
/about/accessibility/              Access for everyone
/about/privacy/                    Your privacy
/about/volunteer/                  Volunteer
/about/donate/                     Donate

/404.html   /sitemap.xml   /robots.txt   /llms.txt
```

The class `media` has no page. A picture stands on the pages of the records that it shows.

### 1.1 One page per thing

| Class | This museum's own structure | Where the page is | What the class address does |
|---|---|---|---|
| `period` | an era | `/era/<slug>/` | `/period/<slug>/` redirects permanently |
| `area` | a height | `/height/<slug>/` | `/area/<slug>/` redirects permanently |
| `story` | a walk | `/story/<slug>/` | it is the page |
| the 12 other classes with pages | none | `/<class>/<slug>/` | it is the page |

- Links inside the museum always use the final address. The canonical address and the sitemap use it too.
- `/period/` and `/area/` without a slug redirect to `/era/` and `/height/`.
- `classIndex` of `site/museum.ts` is `/era/` for `period`, `/height/` for `area`, `/walks/` for `story`, and
  `/register/<class>/` for every other class.

### 1.2 The museum's own words for the classes

| Class | Word for one | Word for many |
|---|---|---|
| `period` | era | eras |
| `area` | height | heights |
| `place` | place | places |
| `monument` | building or site | buildings and sites |
| `work` | inscription or book | inscriptions and books |
| `topic` | trade or subject | trades and subjects |
| `route` | road or sea road | roads and sea roads |
| `story` | walk | walks |

The other classes keep the words of `schema/classes.json`.

## 2. The page types

| No. | Page type | Address | Family |
|---|---|---|---|
| 1 | The profile (home) | `/` | `home` |
| 2 | Heights | `/height/` | `heights` |
| 3 | A height | `/height/<slug>/` | `height` |
| 4 | A height in one era | `/height/<slug>/<era>/` | `height-era` |
| 5 | Eras | `/era/` | `eras` |
| 6 | An era | `/era/<slug>/` | `era` |
| 7 | Inscriptions | `/inscriptions/` | `inscriptions` |
| 8 | Builders | `/builders/` | `builders` |
| 9 | Trade | `/trade/` | `trade` |
| 10 | A place | `/place/<slug>/` | `place` |
| 11 | A building or site | `/monument/<slug>/` | `monument` |
| 12 | An object | `/object/<slug>/` | `object` |
| 13 | An inscription or a book | `/work/<slug>/` | `work` |
| 14 | A person | `/person/<slug>/` | `person` |
| 15 | A state | `/state/<slug>/` | `state` |
| 16 | An event | `/event/<slug>/` | `event` |
| 17 | A people or an institution | `/group/<slug>/` | `group` |
| 18 | A road or sea road | `/route/<slug>/` | `route` |
| 19 | A trade or a subject | `/topic/<slug>/` | `topic` |
| 20 | A holder | `/holder/<slug>/` | `holder` |
| 21 | A source | `/source/<slug>/` | `source` |
| 22 | A walk | `/story/<slug>/` | `walk` |
| 23 | The walks | `/walks/` | `walks` |
| 24 | A quiet page | the address of its record | `quiet` |
| 25 | Results of the field | `/search/` | `search` |
| 26 | The map | `/map/` | `map` |
| 27 | The stair | `/stair/` | `stair` |
| 28 | Names, A to Z | `/register/`, `/register/<class>/` | `names` |
| 29 | A long list | a letter, a kind, one connection of a record, or one list of Inscriptions | `list` |
| 30 | A page about the museum | `/about/`, `/about/<page>/` | `about` |
| 31 | The 404 page | `/404.html` | none: `ctx.notFound` |
| 32 | Peoples | `/peoples/` | `peoples` |

There are 32 page types.

`site/check-pages.json` names one address of each family.

### 2.0 What the page types share

**The frame of every page,** top to bottom: the skip link; the header (section 3.1); `<main>`; the footer
(section 3.2). `head` from `site/kit/head.ts` writes the head. It adds " · The Terraces" to every title except the
home page's.

**The named blocks.** The page types below list these blocks by name. Each is one terrace of the page, closed by a
rule (see "The craft of each land" below). A block without content is left out, together with its heading, unless
this table gives words.

| Block | What it holds | Where its data comes from |
|---|---|---|
| Standing line | height · metres · units, widest first | `area`, `within`, fact `elevation` |
| Inscription band | the Musnad name, its reading under it | `names`, drawn with `name()` |
| Heading | the name in English, as `<h1>` | `title` |
| Name line | the Arabic name, then the others that concern the page | `forms`, drawn with `name()` |
| Years | the dates in words | `when`; `hijri()` for a full date |
| Opening line | one sentence | `desc` |
| Tie | why a record from elsewhere stands here | `tie` |
| Home of the subject | the notice of section 3.6 | `home` |
| Lead picture | one picture in a half-round frame | `pictures.lead`, drawn with `figure()` |
| Account | the text, with its numbers | `account`, `cites()`, `honorific()` |
| At a glance | dates, facts, position | `dates`, `facts`, `position` |
| Names | every form, its language, its source | `names` |
| What it is joined to | groups of related records | `groups`, from `connections` |
| Near here | the nearest places, with the distance | `near`, from `nearOf` |
| More pictures | the other pictures | `pictures.more`, drawn with `figure()` |
| In old books | pages of open books that print the name | `books` |
| Elsewhere | identifiers, each a link | `ids` |
| Credits | lines that a source asks for | `credits`, `remarks` |
| Sources | the numbered list | `sources`, drawn with `sourceLine()` |
| Citing this page | one line of text to copy | `citeName`, the address |
| The next step | the way on (section 3.4) | section 3.4 |

The fields in the third column are fields of `RecordView`, the answer of `recordView`, unless a function is named.

**The order of a record page.** It is the order of the table above, from the standing line to the next step. This is
**the common order**. A page type below says only what it adds and where.

**The craft of each land.** A terrace is closed by a rule. The rule is drawn with the tokens of the design, and it
follows the land that the page belongs to:

| Pages of | What closes a terrace |
|---|---|
| the highlands and their towns | the zigzag of brick and plaster |
| Hadramawt | courses of mud brick |
| the Tihama | the carved brick and plaster of Zabid |
| Mahra and the islands | a plain rule, no craft |
| the escarpment, the desert rim, Aden and its coast | a plain rule, until the first import shows a craft of the land |
| no land: the home page, lists, eras, the pages about the museum | a plain rule, no craft |

**Four marks of window glass.** They stand only on the pages of the highlands and their towns. There a small mark
stands beside a record in a list, always with its word. On every other page the word stands alone. Teal is a place
or a building. Amber is an object. Blue is an inscription or a book. Red is a person, a people or a state. Events,
roads, trades, holders and sources have no mark. The colours are used for nothing else.

**Pictures.** `figure()` decides what is shown. No page draws a picture in another way.

- A picture of a prophet or a Companion is never shown. The notice stands in its place and the record keeps its text.
- No page has a photograph of the dead, the wounded or the detained.
- Human remains are told in words. A picture stands only after a review, behind the notice and the blurred preview.
  The link "Show the picture" opens the picture at its own address. No script is needed.
- `thumb()` gives the small pictures of lists. It gives none for a hidden or a guarded picture.

**Preview cards.** A record page has a card with its lead picture, if `card` is given. These have the museum's own
text card (`/share.jpg`: the museum's name in words, no picture of a record) instead:

- every record under a frame, whatever its look (section 2.24);
- every record with a flag `human-remains`, `prophet-depiction`, `no-depiction`, `image-withheld` or `contested`;
- every page that is not a record page.

**Without scripts.** Every page is complete, except the four parts in the table below. Those have a list or a link
behind them. The theme switch is hidden without scripts.

**The parts that a script fills.** There are four. Each element carries `data-fills`.

| `data-fills` | Page | What it fills |
|---|---|---|
| `find-results` | `/search/` | the results of the field |
| `map` | `/map/` | the drawn map |
| `map-status` | `/map/` | the line of words under the map |
| `stair` | `/stair/` | the ties between two records |

No other page type has a part that a script fills. The subsections below say "Scripts: none" for them.

### 2.1 The profile (home page)

- **Address:** `/`. **Family:** `home`.
- **For:** choosing a height, or finding a town.
- **Blocks, in order:**
  1. Heading "The Terraces" and the line "The history of Yemen, entered by height."
  2. The field "Find a town or a village", the button "Find" and the hint "It also finds people, inscriptions,
     buildings and objects."
  3. The profile: an ordered list of links, one for each height, from west to east. Each gives its name, "<n> to
     <n> m" and "<n> places". CSS draws the steps. No building craft of one land stands on this page.
  4. The ploughed line: an ordered list of links, one for each era, with its years. CSS draws the rows and bends.
  5. "Walks": up to three walks, each with its title and one sentence, and the link "All walks".
  6. "What the museum holds": "<n> records from <n> sources", with links to "Names, A to Z" and "The map".
- **Data:** `store.areas` with `areaView`; `store.chapters` with `chapterYears`; `rowOf` for the walks.
- **Fields:** of an area: `order`, `label`. Of a place: `elevation`.
- **A height without measured places:** the range is left out. The step keeps its name and its number of places.
- **Scripts:** none. The field is a plain form that opens `/search/`.
- **Title:** "The Terraces". **Description:** the line under the heading, from `museum.json` (`tagline`).
- **Card:** the text card.
- **Never here:** a quiet page, a picture of war, a date of the build.

### 2.2 Heights

- **Address:** `/height/`. **Family:** `heights`.
- **For:** the header word "Heights". It explains the steps in words.
- **Blocks, in order:**
  1. Heading "Heights" and the sentence "The land from west to east, step by step."
  2. One terrace for each height, in the order of the data: its name, its range of metres, its opening line, one
     picture, "<n> places", and the governorates that belong to it.
  3. "Lands across the border and the sea": the neighbouring lands that the story reaches, each a link to its
     record.
  4. The next step: "Start at the coast: <first height>".
- **Data:** `areaView` for each area (`record`, `units`, `total`); `thumb()`.
- **Fields:** `desc`, `img`, `order`, `units`.
- **Scripts:** none.
- **Title:** "Heights". **Description:** the sentence under the heading. **Card:** the text card.

### 2.3 A height

- **Address:** `/height/<slug>/`. **Family:** `height`.
- **For:** standing on one step: its land, its water, its crops and houses, its towns, its eras.
- **Blocks, in order:**
  1. Standing line: "<n> to <n> m · <n> places".
  2. Heading and name line.
  3. Opening line and lead picture.
  4. Climb and Go down: the same two links as in the next step, so that a visitor can move at once.
  5. The account, with the headings "The land", "Water", "Crops and houses".
  6. "Towns on this step": the governorates and districts, then the best-known towns.
  7. "The eras on this step": the ploughed line with a number for each era. An era with records is a link to page
     type 4. An era without records is plain text with "no record yet".
  8. "What stands and what was found here": buildings, inscriptions and objects, each group with its number.
  9. "From here, kept elsewhere": objects held abroad, each with the line "In <holder>, <city>."
  10. People, peoples, events, roads and trades.
  11. Names, elsewhere, credits, sources, citing this page.
  12. The next step: Climb, Go down.
- **Data:** `areaView` (`record`, `groups`, `chapters`, `units`); `keptBy` through `rowOf` for the objects.
- **Fields:** `desc`, `names`, `img`; `elevation` of its places; `climb` and `down` (section 3.4).
- **Scripts:** none.
- **Title:** "<height>". **Description:** `record.description`. **Card:** its picture, if `card` is given.

### 2.4 A height in one era

- **Address:** `/height/<slug>/<era>/`. **Family:** `height-era`.
- **For:** the full answer to "what do we hold of this step in this era?"
- **Blocks, in order:**
  1. Standing line: "<height> · <era>", each a link.
  2. Heading "<height>: <era>", and the years of the era.
  3. The records by class, each group with its number.
  4. The next step: Climb and Go down **within the same era**, then "Further along the line" and "Back along the
     line" **on the same height**.
- **Data:** `crossingView`; `listView` where a group is longer than one page.
- **Fields:** the area and the period of each record.
- **An empty page is not written.** Where a move would lead to an empty page, it leads to the page of the height or
  of the era instead.
- **Scripts:** none.
- **Title:** "<height>: <era>". **Description:** "What the museum holds of <height> in the era <era>."
- **Card:** the text card.

### 2.5 Eras

- **Address:** `/era/`. **Family:** `eras`.
- **For:** the header word "Eras". It shows the ploughed line in full.
- **Blocks, in order:**
  1. Heading "Eras" and the sentence "One line, from the first farmers onwards. It turns at the end of each row, as
     the ox ploughs."
  2. The ploughed line: one ordered list. Each era gives its name, its years and its opening line. From 1839 to 1990
     an entry says "north and south".
  3. "Events along the line": under each era, its best-known events.
  4. The next step: "Start of the line: <first era>".
- **Data:** `timelineView` with the class `event`; `chapterYears`.
- **Fields:** `label`, `start`, `end`, `desc` of a period; `ty` of an event.
- **Scripts:** none. A screen reader hears a plain list in the order of time.
- **Title:** "Eras". **Description:** the sentence under the heading. **Card:** the text card.

### 2.6 An era

- **Address:** `/era/<slug>/`. **Family:** `era`.
- **For:** who ruled where, in one stretch of the line.
- **Blocks, in order:**
  1. Standing line: "On the line: <n> of <n>", a link to `/era/`.
  2. Heading with the title that `schema/periods.json` gives, and the years.
  3. Opening line and lead picture.
  4. "Who ruled where": the heights from west to east. Beside each stand the states of this era on that height.
  5. The account. In an era between 1839 and 1990 it stands in two columns of equal width, "The north" and "The
     south". A line under them says: "Both columns are told in full. Neither is the main one."
  6. "What the era left, height by height": a number for each height, each a link to page type 4.
  7. States, people, buildings, inscriptions, objects, events. In a two-column era each list says "north", "south"
     or "both" beside a record, if the record states it.
  8. Sources and citing this page.
  9. The next step: "Further along the line: <next era>" and "Back along the line: <era before>".
- **Data:** `chapterView` (`record`, `areas`, `groups`, `earlier`, `later`); `reached` or `under_state` of a state for
  block 4.
- **Fields:** `start`, `end`, `desc`; the edges `under_state` and `ruler_of`; the side of a record (section 8).
- **An era that holds a framed subject** gives one line for it in the list of events, with the title of that page.
- **An era whose own subject is framed** (the years since 1990, for example) keeps its account to what the frame
  allows, and is read by a second reader.
- **Scripts:** none.
- **Title:** "<era>". **Description:** `record.description`. **Card:** its picture, if `card` is given.

### 2.7 Inscriptions

- **Address:** `/inscriptions/`. **Family:** `inscriptions`.
- **For:** the header word "Inscriptions": the way into everything written.
- **Blocks, in order:**
  1. Heading "Inscriptions" and the sentence "What was cut in stone, cast in bronze and written on palm sticks,
     parchment and paper."
  2. One inscription in full: its Musnad text as a band, its reading and its English, with the link to its page.
  3. "By script": Musnad, the cursive of the palm sticks, Arabic, Hebrew and Judaeo-Arabic, Ge'ez. Each shows its
     number and leads to `/inscriptions/script/<script>/`. That list stands height by height, with a link to each
     height at its top.
  4. "By height" and "By era": two lists, each entry with its number. They lead to `/inscriptions/height/<height>/`
     and `/inscriptions/era/<era>/`. The list of a height stands script by script.
  5. "Books and letters": the works that are not inscriptions, by kind.
  6. The next step: "All inscriptions and books, A to Z".
- **Data:** `store.byClass.get('work')`, grouped by script, `area`, `chapter` and `kind`; `rowOf`; `name()`.
- **Fields:** `kind`, `names`, the script of the text, `area`, `chapter`.
- **A script without a record** is left out of the list.
- **Scripts:** none.
- **Title:** "Inscriptions". **Description:** the sentence under the heading. **Card:** the text card.

### 2.8 Builders

- **Address:** `/builders/`. **Family:** `builders`.
- **For:** the header word "Builders": who built the terraces, the dams, the temples, the mosques and the towers.
- **Blocks, in order:**
  1. Heading "Builders" and the sentence "Who built this country upwards, and what they built."
  2. "What was built": terraces, dams, temples, mosques, tower houses, ports. Each kind shows its number.
  3. "Who built it, era by era": under each era, its states, its rulers and its master builders, each with up to
     three buildings.
  4. "Builders without a name": buildings whose sources name no builder.
  5. The next step: "All states" and "All people, A to Z".
- **Data:** `store.byClass` for `monument`, `state` and `person`; the edges `built`, `commissioned`,
  `commissioned_by`, `designed_by`, `patron_of`, `founder_of`, `founded_by`; `rowOf`.
- **Fields:** `kind`, `chapter`, `rel`.
- **Scripts:** none.
- **Title:** "Builders". **Description:** the sentence under the heading. **Card:** the text card.

### 2.9 Trade

- **Address:** `/trade/`. **Family:** `trade`.
- **For:** the header word "Trade": what travelled, on which road, and who went with it.
- **Blocks, in order:**
  1. Heading "Trade" and the sentence "What left this land, what came to it, and the families who travelled."
  2. "What travelled": the trades, such as frankincense and myrrh, and coffee. Each has one sentence.
  3. "The roads": the caravan road and the sea roads, with their stops in order.
  4. "The ports": places of that kind, by height.
  5. "The families": the Hadrami families abroad and others, with links to live sister museums only.
  6. "Walks on trade".
  7. The next step: the first trade in the list.
- **Data:** `store.byClass` for `topic`, `route` and `place`; `rowOf`; `recordView` for the stops of a road.
- **Fields:** `kind`, `desc`, `stops`.
- **A trade without a page yet** is not listed.
- **Scripts:** none.
- **Title:** "Trade". **Description:** the sentence under the heading. **Card:** the text card.

### 2.10 A place

- **Address:** `/place/<slug>/`. **Family:** `place`. This is the page that most visitors see first.
- **For:** one town, village or port: how high it stands and what is known of it, era by era.
- **Blocks, in order:** the common order, with these changes:
  1. The standing line gives the metres: "The Tihama · <n> m · <governorate> · <district>".
  2. After the opening line: **Era by era**. The eras stand in the order of time. Under each stand up to three
     records that are joined to this place, and one sentence where the account gives one. An era without a record is
     left out.
  3. After "Era by era": **From here, kept elsewhere**, the objects found or made here and held abroad, each with
     the line "In <holder>, <city>."
  4. "What it is joined to" comes after "At a glance". Its groups are buildings, objects, people, events and the
     smaller places inside a unit.
  5. The position has the link "On the map", to `/map/#<slug>`.
- **Data:** `recordView` with `near`; `connections`; `within`. Era by era groups the records of `groups` by their
  `chapter`. It does not use `through`, because `through` counts the whole height and not the place.
- **Fields:** `elevation`, `geo`, `within`, `area`, `names`, `kind`.
- **Words for what is missing:**
  - no height: "The museum has no measured height for this place."
  - no dated record: "The museum holds no dated record of this place yet."
  - a doubtful point: the engine's own remark. "Near here" is then left out.
- **A place with a framed event** has one line in the era where it belongs: "What happened here has a page of its
  own: <title>."
- **Scripts:** none.
- **Title:** `fullTitle`. **Description:** `description`. **Card:** its picture, if `card` is given.

### 2.11 A building or site

- **Address:** `/monument/<slug>/`. **Family:** `monument`.
- **For:** a dam, a temple, a mosque, a tower house, a field of terraces.
- **Blocks, in order:** the common order. The standing line ends with the place. "At a glance" gives first who
  built it, then its material and its state of repair with the date of the source.
- **Data:** `recordView`, `connections`, `nearOf`.
- **Fields:** `kind`, `geo`, `elevation`, the edges `built`, `commissioned_by`, `founded_by`, `located_in`.
- **A damaged building** says so in one sentence, with the words of its frame, and links to the quiet page.
- **Scripts:** none. **Title, description, card:** as for a place.

### 2.12 An object

- **Address:** `/object/<slug>/`. **Family:** `object`.
- **For:** the thing, where it was made or found, and where it is kept.
- **Blocks, in order:** the common order, with these changes:
  1. The standing line gives the height and the place where it was found or made. If only the country is known, it
     says "Yemen; the place is not known".
  2. Under the opening line: "In <holder>, <city>." Then the number that the holder gave it.
  3. After the account: **How it left**, the provenance as the holder states it, with the holder's date. If the
     holder states none: "The holder states no provenance."
- **Data:** `recordView` (`kept`, `facts`, `groups`); `figure()`.
- **Fields:** the edges `held_by`, `found_at`, `made_in`; the facts for number, material, size and provenance.
- **Pictures:** an object that shows a prophet or a Companion has the notice and no picture. A preserved body is
  told in words.
- **Under frame 19** (section 2.24) the accounts of the frame follow "How it left".
- **Scripts:** none. **Title:** `fullTitle`, with holder and number where two objects share a name.
- **Description:** `description`. **Card:** its picture, if no flag and no frame forbids it.

### 2.13 An inscription or a book

- **Address:** `/work/<slug>/`. **Family:** `work`.
- **For:** a text: its script as text, its reading, and where it stands or is kept.
- **Blocks, in order:** the common order, with these changes:
  1. The inscription band holds the **first line of the text** in Musnad, or the name if no text is held.
  2. After the opening line: **The text**, line by line: the script, the reading in Latin letters, the English. The
     lines are numbered as in the edition. A line that ran from left to right on the stone is marked in words.
  3. After the text: **The edition**: who read it, where it was published, its number.
  4. "At a glance" gives the script, the language, the material, where it stands, who keeps it, and the licence.
- **A book** has no band. "The text" is left out unless the museum holds an open text. Its author and its copies
  come first in "What it is joined to".
- **The leaves found in the Great Mosque of Sana'a:** no reading of their text is typed. The page follows frame 18.
- **Data:** `recordView`; the text of the work from its record; `name()` for each line.
- **Fields:** `names`, the text with its lines, the edition as a source, `held_by`, `located_in`, `written_by`.
- **No text held:** "The museum holds no open copy of this text. The edition is named below."
- **Scripts:** none. **Title, description, card:** as for a place.

### 2.14 A person

- **Address:** `/person/<slug>/`. **Family:** `person`.
- **For:** a ruler, a scholar, a poet, a builder, a merchant.
- **Blocks, in order:** the common order. The standing line gives the place where the person mainly worked, and its
  height. "At a glance" gives the offices with their dates. "What it is joined to" has the heading "Joined to".
- **Data:** `recordView` (`dates`, `facts`, `groups`, `earlier`, `later`); `honorific()`.
- **Fields:** `start`, `end`, `names`, `held_office`, `ruler_of`, `student_of`, `teacher_of`, `author_of`.
- **Who has a page:** a living person only where a published source names them in a public role. A person known only
  as a member or a leader of a listed organisation has no record.
- **Pictures:** a prophet, a Companion and a member of the Prophet's household has no picture at all.
- **Scripts:** none. **Title, description, card:** as for a place.

### 2.15 A state

- **Address:** `/state/<slug>/`. **Family:** `state`.
- **For:** a kingdom or a dynasty: where it sat and which heights it held. Example: the Rasulid sultans.
- **Blocks, in order:** the common order, with these changes:
  1. The standing line gives the seat of the state and its height.
  2. After the opening line: **The heights it held**: the profile as a list, with the heights it held in bold type
     and the word "held".
  3. After the account: **The rulers**, one ordered list with years.
- **Data:** `recordView`, `connections`.
- **Fields:** `start`, `end`, the edges `seat_at`, `capital_of`, `ruler_of`, `successor_of`, `reached`.
- **A state whose home is a sister** has the short form of section 3.6.
- **Scripts:** none. **Title, description, card:** as for a place.

### 2.16 An event

- **Address:** `/event/<slug>/`. **Family:** `event`, or `quiet` under a frame.
- **For:** what happened, where and when.
- **Blocks, in order:** the common order. "Years" gives the full date, with the Hijri date beside it from 622 CE.
  "At a glance" gives the place and the parties, named as the frames allow.
- **Data:** `recordView`, `hijri()`. **Fields:** `start`, `end`, `occurred_at`, `had_participant`, `party_to`.
- **Scripts:** none. **Title, description:** as for a place. **Card:** as for a place; under a frame, the text card.

### 2.17 A people or an institution

- **Address:** `/group/<slug>/`. **Family:** `group`.
- **For:** a people, a community, a family of scholars, a school.
- **Blocks, in order:** the common order. The heading is the name that the group uses for itself. The name line gives
  the name in the group's own language. "Where they live and lived" stands before "What it is joined to" and lists
  places by height.
- **A community under a frame** (12, 13 and others) has the blocks of section 2.24. Its own account is the first of
  the accounts.
- **Data:** `recordView`, `connections`. **Fields:** `names`, `of_people`, `located_in`, `founded_by`.
- **Not written:** a page for an armed organisation of the modern period.
- **Scripts:** none. **Title, description:** as for a place. **Card:** as for a place; under a frame, the text card.

### 2.18 A road or sea road

- **Address:** `/route/<slug>/`. **Family:** `route`.
- **Blocks, in order:** the common order. After the opening line stands **The stops**: one ordered list. Each stop
  gives its place, its height and its metres, and says "up" or "down" from the stop before, where both are measured.
- **For:** a caravan road or a sea road, stop by stop.
- **Data:** `recordView` (`stops`). **Fields:** `stops`, `elevation` of each stop.
- **Scripts:** none. **Title, description, card:** as for a place.

### 2.19 A trade or a subject

- **Address:** `/topic/<slug>/`. **Family:** `topic`.
- **For:** frankincense and myrrh, coffee, the caravan road, the sea roads, the families who travelled them.
- **Blocks, in order:** the common order. The account has the headings "Where it grew or was made", "How it
  travelled" and "Who carried it", where the sources allow. The groups list places by height, then roads, people and
  objects.
- **Data:** `recordView`, `connections`. **Fields:** `about`, `example_of`, `related_to`, `area`.
- **Scripts:** none. **Title, description, card:** as for a place.

### 2.20 A holder

- **Address:** `/holder/<slug>/`. **Family:** `holder`.
- **For:** a museum or a library, in the country or abroad, and what it holds from this land.
- **Blocks, in order:**
  1. Standing line: the height and the place, for a holder in Yemen; the city and the country, for one abroad.
  2. Heading, name line, opening line.
  3. **What it holds from this land:** "<n> records", then the objects and texts grouped by the height they came
     from. Each row gives the number that the holder uses. The last group is "Place not known".
  4. **What the holder says of how they came there:** its own statement, dated. If there is none: "The holder has
     published no statement that this museum knows of."
  5. At a glance, elsewhere, credits, sources, citing this page.
  6. The next step: the height from which most of its objects come.
- **Data:** `recordView`; `connections` with `held_by`; `rowOf` with `from` set to the holder; `listView`.
- **Fields:** `held_by`, `found_at`, `made_in`, the country and city of the holder.
- **Scripts:** none. **Title:** "<holder>: what it holds from Yemen". **Description:** `description`.
- **Card:** the text card.

### 2.21 A source

- **Address:** `/source/<slug>/`. **Family:** `source`.
- **For:** saying what a source is, who made it, under which licence, and what the museum took from it.
- **Blocks, in order:** heading; opening line; at a glance (author, year, publisher, licence, the day it was read);
  the link to the source itself; "What the museum took from it", the records by class with their numbers; citing this
  page; the next step: "All sources, A to Z".
- **Data:** `recordView`; `licenceOf` through `facts`; the records whose `src` names this source, with `listView`.
- **Fields:** `kind`, `facts` (author, year, licence), `page`.
- **A source whose title or address names a listed organisation** is not in the museum.
- **Scripts:** none. **Title:** `fullTitle`. **Description:** `description`. **Card:** the text card.

### 2.22 A walk

- **Address:** `/story/<slug>/`. **Family:** `walk`.
- **For:** one story that goes from height to height.
- **Blocks, in order:**
  1. Heading, and one sentence that says what the walk is about.
  2. "The way": a list of the parts, each with its height. Each is a link to its part.
  3. The opening text.
  4. The parts. Each has a heading; a line "<height> · <place> · <era>"; one picture; its text; "Look closer", with
     links to records; and a link to the next part.
  5. Who wrote it, and when.
  6. Sources and citing this page.
  7. The next step: the height of the last part, with its Climb and Go down.
- **The link to the next part** says "Climb to <next part>" if the next part stands higher, "Go down to <next part>"
  if it stands lower, and "Next: <next part>" if the height is the same or not known.
- **Data:** `store.stories`; `figure()`; `sourceRows`; the area of the place of each part.
- **Fields of a story:** `title`, `line`, `intro`, `parts` (`title`, `period`, `place`, `picture`, `text`, `see`).
- **A walk that touches a framed subject** is a quiet page. It uses the order of section 2.24 in that part.
- **Scripts:** none. A walk is one page and needs no slides.
- **Title:** the title of the walk. **Description:** its `line`. **Card:** its picture, if `card` is given.

### 2.23 The walks

- **Address:** `/walks/`. **Family:** `walks`.
- **Blocks, in order:** heading "Walks"; the sentence "Stories that go from height to height."; the list, each walk
  with its title, its sentence and the heights that it passes; the next step: the profile.
- **For:** choosing a story. **Data:** `store.byClass.get('story')`, `rowOf`. **Fields:** `title`, `line`, `parts`.
- **No walk yet:** "No walk is ready yet. The heights are open." The last sentence is a link to `/height/`.
- **Scripts:** none. **Title:** "Walks". **Description:** the sentence. **Card:** the text card.

### 2.24 A quiet page

- **Address:** the address of its record. **Family:** `quiet`.
- **For:** a subject that the frames cover. The page carries `data-tone="quiet"`.
- **The look:** no brick block at the top, no glass marks, no craft of a land, no inscription band, no half-round
  frame, no picture as decoration, no movement. Plaster white or basalt, text, and plain rules.
- **Blocks, in order:**
  1. The standing line, if the subject has one place. No Climb and no Go down.
  2. Heading, in the museum's own words from the frame. Name line and years.
  3. **What the sources agree on:** dated facts and counted figures. Each figure stands with who counted it, when,
     and the range where counts differ.
  4. The sentence: "The order of these accounts is fixed and says nothing about their weight."
  5. **The accounts,** in the order that the frame gives, in equal blocks. Each has its label from
     `schema/perspectives.json`, its text, and its own sources directly under it.
  6. **Read in two ways:** the tension cards. Each has a question, what is agreed, what is open, and at least two
     readings with label and source.
  7. **The words that people use:** each word that the frame leaves to others, with the label of who uses it. A name
     that the hard block forbids is not listed and not hinted at.
  8. How it is remembered, for kind A, if the sources tell it.
  9. The numbered sources and citing this page.
  10. **The way out:** one line with one link to a calmer page. Nothing stands after it but the footer.
- **Data:** `recordView`; `tensionView` for block 6; `sourceLine()` under each account; `views` of the page's text.
- **Fields:** the frame of the record, its accounts with labels, its tension cards, its `way_out`, its review.
- **Pictures:** a map, a document, a memorial, a building or a published list of names. Never the dead, the wounded,
  the starving or the detained.
- **Maps:** the note of section 2.26 stands under every map.
- **Scripts:** none. **Title:** the heading. **Description:** the first sentence of block 3, never a figure alone.
- **Card:** the text card, always.
- **The people of the north and the people of the south.** On the war of 1994 and on the union of 1990, the account of
  the people of the north and the account of the people of the south both stand, each under its own label.
- **The treaties.** The page on the borders gives the treaties of 1934 (Ta'if), 1992 (with Oman) and 2000 (Jeddah),
  and the arbitration awards of 1998 and 1999 on the islands of the Red Sea.
- **Aden since 2015** is told in the form of the frames, section 4: "In the south, forces that sought a separate south
  held Aden from <year> to <year, or 'today'> (<UN document>)."
- **When it exists:** only after a second reader has read it (its line in `content/reviews/pages.json`). The reader is
  an AI model with no part in writing the page, and the page says so. The founder decided section 4 of the frames on
  26 December 2026, so a frame of kind C waits for nothing more.

**The public sentence about names.** On the pages of frames 1, 4 and 15, and on "How we know", this stands after
block 7, word for word:

> "This museum names an armed group of the modern period only if it became a government, an army or a legal party, or signed a published agreement with a state, and no official list of terrorist organisations holds it. For every other group it tells what was done, where, when and to whom."

**Two looks, one order.** Every page under a frame has the blocks above in this order, a second reader and the text
card. The quiet look is for painful history. A framed page on belief, a school of law, a community or a collection
keeps the ordinary look of its class, unless its own page tells of killing, enslavement, flight or human remains. Such
a page carries `data-look="ordinary"` beside `data-tone="quiet"`.

| No. | The page's subject | Kind | Look | The way out leads to |
|---|---|---|---|---|
| 1 | The war in Yemen since 2014 | C | quiet | the height of the escarpment and its terraces |
| 2 | The hunger and the cholera | A | quiet | the page on the crops of the terraces |
| 3 | The damage to the old cities, museums and sites | A, G | quiet | `/place/<Shibam>/` |
| 4 | Six rounds of war in Sa'da, 2004 to 2010 | C | quiet | `/place/<Sa'da>/` |
| 5 | 2011 and the transition | A | quiet | `/place/<Sana'a>/` |
| 6 | The war of 1994 | A | quiet | the height of Aden |
| 7 | The union of 1990, and the two republics | A | quiet | the era of the two republics |
| 8 | The end of the imamate, and the war to 1970 | A, F | quiet | the height of the highlands |
| 9 | Aden and the protectorates, 1839 to 1967 | A | quiet | `/place/<Aden>/` |
| 10 | The borders, and the islands of the Red Sea | B | quiet | the height of the islands |
| 11 | The Jews of Yemen and their leaving | A, D | quiet | the works of the Jews of Yemen |
| 12 | The Muhamasheen | D | ordinary | a place where the community lives |
| 13 | Baha'is, Ismailis, the people of Socotra and Mahra | D | ordinary | the height or place of each |
| 14 | Slavery and its end | A, D | quiet | the height of the Tihama |
| 15 | Unmanned strikes; attacks by armed groups | C | quiet | the height of the place concerned |
| 16 | The Zaydi imams, the schools, the Sufis | F | ordinary | the state or the place concerned |
| 17 | The Queen of Saba, the dam, the grave of Hud | E | ordinary | `/monument/<the dam of Marib>/` |
| 18 | The early leaves of the Great Mosque of Sana'a | F, E | ordinary | `/monument/<the Great Mosque>/` |
| 19 | Inscriptions and bronzes abroad; looting | G | ordinary | `/inscriptions/` |

One row of the frames may give several pages. Row 13 gives one page for each community. The titles above are working
titles in the museum's own voice.

### 2.25 The results of the field

- **Address:** `/search/`. The words come as `#q=<words>`, which never reaches a server. **Family:** `search`.
- **For:** finding a record by name.
- **Blocks, in order:**
  1. Heading "Find a town or a village". The field, filled with the visitor's words. The button "Find".
  2. The hint: "It also finds people, inscriptions, buildings and objects."
  3. The status line (`role="status"`) and the results, in one element with `data-fills="find-results"`.
  4. "By name, from A to Z": the lists of every class. This block is always there.
- **A result** gives the name, the Arabic name, the kind, the height with its metres, and the district.
- **Data:** the files under `/search/` that the build writes; `search-keys.js` and `search-text.js` of the engine.
- **Without scripts:** "The look-up needs a script, and scripts are off in this browser. The lists below hold every
  record." The lists follow.
- **The three states:**

| State | The exact words |
|---|---|
| An answer | "<n> found for “<words>”" (one: "1 found for “<words>”"), then the list |
| An empty answer | "Nothing found for “<words>”. Try another spelling, or open the places from A to Z." |
| The service away | "The index did not load. The list of places from A to Z holds every town and village." |

- In the last two states, "the places from A to Z" and "The list of places from A to Z" are links to
  `/register/place/`.
- **One letter only:** "Type two letters or more." **Like spellings:** a second list, "Similar spellings".
- **Before the visitor types:** the element is empty and hidden.
- **Spellings that count as one.** This list is the content of `schema/search.json`:
  - Arabic with and without vowel marks; the forms of hamza and alif; ta marbuta and ha; alif maqsura and ya;
  - a name with and without its article, in Arabic letters and as "al-", "el-" or joined;
  - Latin letters with and without dots, macrons, ʿ and ʾ (ḏ, ḥ, ṣ, ṯ, ẓ, ś);
  - the common English spellings of one name, such as "Sana'a", "Sanaa" and "Sanʿāʾ", or "Hadramawt", "Hadhramaut"
    and "Hadramout".

  The list grows from the names in the data. The thin slice proves it with a list of questions, each with the record
  that must answer it.
- **Title:** "Find a town or a village". **Description:** the hint. **Card:** the text card.

### 2.26 The map

- **Address:** `/map/`, and `/map/#<slug>` for one place. **Family:** `map`.
- **For:** seeing where the places lie, with the heights.
- **Blocks, in order:**
  1. Heading "The map" and the sentence "Every place with a sure position, labelled with its height."
  2. The map, `data-fills="map"`. Its space is kept before it loads.
  3. The status line, `data-fills="map-status"`.
  4. The note about borders.
  5. "The same places as a list": every height with its best-known places and the link to the rest.
  6. The next step: the profile.
- **The note about borders,** under every map of the museum: "This map draws no border. It shows no front line and
  says nothing about who holds a place." No map draws a border line (decision E30 of the engine).
- **Data:** the `geo` of places and monuments, written by the build as a file; `areaView` for the list.
- **The moving map** is the engine's part of order E-15: `site/kit/atlas.ts` prints its element, and
  `site/scripts/atlas.js` fills it, with the colours of `site/map-styles.json` (`04-design-system.md`, section 12).
  The still map and the lists stand first, and the page is complete with them. The script lays the moving map over the
  still one only when the tiles, the index and the points are there. Nothing is asked of another host.
- **Its files.** The index is `/map/index.json`: `{ "frame", "tiles": { "light", "dark" }, "first", "files": [{
  "file", "box", "group" }], "groups", "notes", "credits" }`. A point is `[lat, lon, id, name, group, step 1 to 3,
  rank 0 to 99, name in its own script or null, its language or null]`. The order of the map says how the points are
  cut into files. No file is above 100 KB. The files hold only records with a sure position, and none that `no_points`
  of `ingest/maps.json` names.
- **Its address** is `#<zoom>/<lat>/<lon>`. A function of the museum reads its own form, `#<slug>`.
- **Lines and credit.** The picture of the land holds no border. Overlays are off at first, each with its source and
  date. The museum's sentence on borders and the full credit stand under the map and are always visible.
- **Fields:** `geo`, `geop`, `area`, `elevation`. A place with a doubtful position is in the list and not on the map.
- **Without scripts:** the still map stands in the map's space. The words are: "The map needs a script. The list below
  holds the same places." The list follows.
- **The three states:**

| `data-fills` | An answer | An empty answer | The service away |
|---|---|---|---|
| `map` | the drawn map | the drawn map without marks | "The map did not load." |
| `map-status` | "<n> places in view." | "No place of the museum in view." | "Use the list below." |

- In the empty state the status line goes on: "Move the map, or use the list below."
- **Title:** "The map". **Description:** the sentence under the heading. **Card:** the text card.

### 2.27 The stair

- **Address:** `/stair/`, with `?from=<id>&to=<id>`. **Family:** `stair`.
- **For:** showing how two records are joined, tie by tie, as a stair joins the floors of a tower house.
- **Blocks, in order:**
  1. Heading "The stair" and the sentence "Choose two names. The stair shows how the museum's records join them."
  2. Two fields, "From" and "To", and the button "Show the stair".
  3. The answer, `data-fills="stair"`.
  4. "The graph holds <n> of <n> records."
  5. The next step: "Names, A to Z".
- **Data:** the graph service of the engine (`/api/graph/path`); the files under `/search/` for the two fields.
- **Without scripts:** "The stair needs a script. Every record's own page lists what it is joined to." A link to
  `/register/` follows.
- **The three states:**

| State | The exact words |
|---|---|
| An answer | "<from> and <to> are joined by <n> ties.", then an ordered list, one tie in each row |
| An empty answer | "These two are not tied in this museum's records." |
| The service away | "The connections service is resting. Everything on this page is complete without it." |

- After the last two sentences stand the links to the two records: "Open <from>" and "Open <to>".
- **On a record page,** the link "The stair from here" stands at the end of "What it is joined to". A quiet page does
  not have it.
- **Title:** "The stair". **Description:** the sentence under the heading. **Card:** the text card.

### 2.28 Names, A to Z

- **Address:** `/register/` and `/register/<class>/`. **Family:** `names`.
- **For:** finding any record without a script.
- **Blocks of `/register/`:** heading "Names, A to Z"; the classes, each with its number, places first; the next step:
  the profile.
- **Blocks of `/register/<class>/`:** heading "<class>, A to Z"; the letters, each with its number; "Start with
  these", the best known; the kinds, each with its number; the next step: `/register/`.
- **Data:** `azView`. **Fields:** `sort`, `imp`, `kind`.
- **An empty class:** "The museum has no record of this kind yet." A link to `/register/` follows.
- **Scripts:** none. **Title:** "Names, A to Z" or "<class>, A to Z".
- **Description:** "Every <class> of the museum by name." **Card:** the text card.

### 2.29 A long list

- **Address:** `/register/<class>/<letter>/`, `/register/<class>/kind/<kind>/`, `/<class>/<slug>/<connection>/`,
  `/inscriptions/script/<script>/`, `/inscriptions/height/<height>/` and `/inscriptions/era/<era>/`. Further pages
  add `/2/`, `/3/`. **Family:** `list`.
- **For:** every row of a list that is longer than one page shows.
- **Blocks, in order:** heading; "<n> records"; the letters, for a list by letter; the rows; the numbered pages; the
  next step: the page that the list belongs to.
- **A row** gives the name, the Arabic name, the kind, the height, the years and one sentence.
- **Data:** `listView`, `rowOf`, `thumb()`. **Fields:** `names`, `kind`, `within`, `area`, `start`, `end`, `desc`.
- **A record below the floor** is a row without a link.
- **Scripts:** none. **Title:** "<list>", and ", page <n>" from the second page on.
- **Description:** "<list> in The Terraces." **Card:** the text card.

### 2.30 The pages about the museum

- **Family:** `about`. **Scripts:** none. **Card:** the text card. **Description:** the first sentence of each page.
- **Blocks of each page, in order:** heading, text, the list of the other pages about the museum, the next step: the
  profile.

| Address | Title | What it says |
|---|---|---|
| `/about/` | About The Terraces | the idea, north and south both in full, who made it; how to write to the museum; the three ways to take part; the emblem and the typefaces |
| `/about/method/` | How we know | who built the museum, sources, second readers, frames, the names not given, the graph |
| `/about/sources/` | Sources and licences | every collection of data and its licence; texts; pictures |
| `/about/data/` | Open data | the files, their form, their licence |
| `/about/api/` | Open API | the records as JSON, the MCP server for AI, the questions to the graph, the terms. The engine writes the words (`site/kit/api-page.ts`); each part is a terrace, and its heading keeps the id of the engine, because the footer leads to `#mcp` |
| `/about/cite/` | Citing a page | the form of a citation; addresses do not change |
| `/about/accessibility/` | Access for everyone | what works, what is known to fail, how to report |
| `/about/privacy/` | Your privacy | no cookies, no accounts, the theme kept on the device; what happens with a letter, and when a visitor leaves for the shop or for a way to give |
| `/about/volunteer/` | Volunteer | what is missing today, read from the records; what one can do from home; safety; how to begin |
| `/about/donate/` | Donate | the seven ways to give, where the money goes, other ways to help |

- **The three pages with the emblem** are About, Volunteer and Donate. The emblem stands large in the brick block, with
  the first sentence of the page beside it, and each part of the text is a terrace of its own.
- **The address for letters** is `yemen@islam.museum`. It stands on About, Volunteer, Donate, "Access for everyone" and
  "Your privacy". No other address is given.
- **Volunteer** asks nobody to travel, to go into danger or to take photographs where it is dangerous or forbidden. It
  asks for no news of who holds a place. A gap that the records have closed leaves the page by itself.
- **Donate** names the ways to give of islam.museum (`site/templates/support.ts`; the test `tests/take-part.test.mjs`
  holds their addresses). It says that the money goes to the whole family, that no access is sold, and that a gift is
  not aid for people in Yemen.

- "How we know" is the page on how this museum was made. It begins: "AI agents built this museum under the direction
  of the founder of islam.museum." It also says that the second reader of a page is an AI model.
- "How we know" gives the public sentence of section 2.24 word for word. It writes no other sentence about names of
  armed groups. It also says that the museum gives no travel advice.
- **Data:** `store.byClass.get('source')`; the licence of each source; `derived/graph-plan.json`; `repositoryUrl`.
- **Fields:** `kind`, `facts` and the licence of each source.

### 2.31 The 404 page

- **Address:** `/404.html`. **Family:** none, because `ctx.notFound` writes it.
- **For:** a wrong address.
- **Blocks, in order:** heading "No step here"; "This address leads to no page of the museum."; the field; the profile
  as a plain list; the next step: "Names, A to Z".
- **Data:** `store.areas`. **Fields:** `label`. **Scripts:** none.
- **Title:** "No step here". `head` gets `index: false`. **Card:** the text card.

### 2.32 Peoples

- **Address:** `/peoples/`. **Family:** `peoples`.
- **For:** the header word "Peoples": the communities and faiths of the land, each with a full strand.
- **Blocks, in order:**
  1. Heading "Peoples" and the sentence "The communities and faiths of this land, each under its own name."
  2. The communities in the order of the alphabet, all with the same form and the same space: Baha'i, Hadrami, Ismaili
     (Sulaymani and Tayyibi), Jewish, Mahri, the Muhamasheen, Shafi'i, Soqotri, Tihami, Zaydi, and the others that the
     labels of the frames name. Each has the name that it uses for itself and one sentence.
  3. "Peoples, height by height": under each height, the communities that live or lived there.
  4. The next step: "All peoples and institutions, A to Z".
- **Each leads to** `/group/<slug>/`, a page of its own, where the community's own account is the first of the accounts
  (section 2.17).
- **No community is a side in a war.** Zaydi and Shafi'i are schools of law with a history of their own.
- **A community whose page no second reader has read** stands without a link, with "Its page is not written yet."
- **Data:** `store.byClass` for `group`; `rowOf`; `name()`. **Fields:** `kind`, `names`, `desc`, `located_in`.
- **Pictures:** none. One person does not stand for a people.
- **Scripts:** none.
- **Title:** "Peoples". **Description:** the sentence under the heading. **Card:** the text card.

## 3. Navigation

### 3.1 The header

| Order | Word | Address |
|---|---|---|
| 1 | The Terraces (the museum's name) | `/` |
| 2 | Heights | `/height/` |
| 3 | Eras | `/era/` |
| 4 | Peoples | `/peoples/` |
| 5 | Inscriptions | `/inscriptions/` |
| 6 | Builders | `/builders/` |
| 7 | Trade | `/trade/` |
| 8 | Volunteer | `/about/volunteer/` |
| 9 | Shop | `https://shop.islam.museum/` |
| 10 | Donate | `/about/donate/` |
| 11 | Find a town or a village (field), Find (button) | `/search/` |

- **The emblem** stands before the museum's name and belongs to the same link. It has no words of its own.
- **Volunteer, Shop, Donate** are a list of their own, "Take part", in smaller type at the end of the first row, after
  the name. In the order of the page they come before the six words.
- **On a phone, upright:** the name; the three ways to take part; the six words; the field. The three ways stand beside
  the name where the width allows it, and under it on a small phone. The words may wrap to a second line.
  There is no menu button, so nothing is hidden and no script is needed.
- **From a laptop up** (1024 px): two rows. The name with the three ways; the six words with the field.
- **On a phone, on its side:** one row. The field becomes the link "Find" to `/search/`. The header
  scrolls away with the page.
- The word of the current part has `aria-current`. On a place it is "Heights"; on a people or a faith "Peoples"; on
  a state, a person or a building "Builders"; on a work "Inscriptions"; on a trade or a road "Trade"; on an event
  "Eras". Other pages mark none.
- `/search/` has its own field, so the header's field is left out there. The same holds for the home page.

### 3.2 The footer

First the emblem with the museum's name, a link to `/`. Then the list "Take part": Volunteer, Shop, Donate. Then:

| Order | Word | Address |
|---|---|---|
| 1 | About The Terraces | `/about/` |
| 2 | Sources and licences | `/about/sources/` |
| 3 | Open data | `/about/data/` |
| 4 | Open API, put in by the engine | `/about/api/` |
| 5 | MCP for AI, put in by the engine | `/about/api/#mcp` |
| 6 | How we know | `/about/method/` |
| 7 | Citing a page | `/about/cite/` |
| 8 | Access for everyone | `/about/accessibility/` |
| 9 | Your privacy | `/about/privacy/` |
| 10 | Names, A to Z | `/register/` |
| 11 | The map | `/map/` |
| 12 | Walks | `/walks/` |
| 13 | The stair | `/stair/` |

Then the theme switch (section 3.5). Then a second list, "Other museums": islam.museum and every sister that is
live. Then one line with the licences of the texts and the data.

### 3.3 The standing line: where the visitor is

The museum has no trail of links from the home page. It has the **standing line**, one line above the heading. It says
where the thing stands on the land: the height, the metres, then the units from the widest to the smallest. Each name
is a link. A page that has no place gives its era, or its class as a link to its list. A page about the museum has
none. In the markup it is a `<nav>` with the label "Where this stands".

### 3.4 The move words

| Word | Where | What it does |
|---|---|---|
| Climb | a height | opens the next height up |
| Climb | a height in one era | opens the next height up, in the same era |
| Climb | a place, a building | opens the nearest place on the next height up |
| Climb | a walk | goes to the next part, if it stands higher |
| Go down | the same pages | the same, downwards |

- **Which height is next.** Each height in `schema/areas.json` has a field `climb` (one height, or none) and a field
  `down` (a list of none, one or two heights). They are set from the gazetteer. The highlands have a step down on two
  sides, so two links "Go down" stand there: one to the west and one to the east.
- **Which place is nearest.** The build measures with `distance` of `site/kit/views.ts`, among the places of the next
  height that have a page and a sure position. For a place with two heights below, the nearer place of the two wins.
- **The link says where it leads:** "Climb to <place>, <n> m". Without a sure position, it leads to the height.
- **No height above:** "This is the highest step of this way." It does not say that the step is the highest of the
  country: an island has no step above it either. **No height below:** "No step lies below this one."

**The next step** is the block that ends every page.

| Page | What it offers, at most three links |
|---|---|
| a height, a place, a building | Climb, Go down, its era if it has one |
| a height in one era | Climb, Go down, along the line |
| an era | Further along the line, Back along the line |
| an object, an inscription | the place it comes from, its era, the next of its list |
| a person, a state, an event, a people | its place, its era, the next in time |
| a road, a trade | its first place, its era, the next of its list |
| a quiet page | the way out, alone |
| a list or a page about the museum | the page it belongs to, or the profile |

A record without a place and without an era takes `way` of `recordView`: the next name in its list.

### 3.5 The skip link, the theme switch, the language

- **The skip link** is the first element of the page: "Go to the text". It leads to `#main`.
- **The theme switch** stands in the footer of every page. It says the theme that it gives: "Dark theme" or "Light
  theme". The page follows the device until the visitor chooses. The script `site.js` shows the switch.
- **The language switch** will stand in the header, after the field. The museum is in English only now, so
  nothing stands there and no space is kept.

### 3.6 Sister museums

- Links to sisters stand in the footer and on shared subjects, nowhere else.
- **A subject whose home is a sister** has a short record here: its name, its years and one paragraph on what it did
  on this land. The block "Home of the subject" says: "The full page on this subject is kept by the museum of
  <country>." and gives the link `https://<home>.islam.museum/<class>/<slug>/`.
- **The link shows only if the registry says that the sister is live.** Otherwise the whole block is absent.
- **A record that islam.museum owns** has the same block with "islam.museum" as the home.
- Subjects whose home is here, such as Saba, Himyar, the Rasulids, Musnad, the incense road, the coffee trade and the
  Hadrami families abroad, have the full page here.

## 4. Names and titles

### 4.1 The order of names

1. **The inscription band,** above the heading: the name in Musnad as text, and under it the reading in Latin letters.
   It stands only where a source gives the name in Musnad.
2. **The heading:** the English name in Latin letters.
3. **The name line:** the Arabic name first. Then Hebrew, Ge'ez, or a name in the languages of Mahra or Socotra, each
   only on a page that it concerns.
4. **The table "Names":** every form, its language, its kind (old, variant, romanised) and its source.

For a community, the heading and the first name of the name line are the ones that the community uses.

### 4.2 Which face sets them

- The reading face, Alegreya, sets every name in Latin letters, also in the header, in lists and on the map.
- Markazi Text sets Arabic. The open face for Old South Arabian sets Musnad. Hebrew and Ge'ez have their own faces.
- The cursive of the palm sticks has no Unicode block. It is shown as a picture with its reading as text.
- The interface face, Alegreya Sans, sets only the museum's own words and its figures.
- Every name in another script is marked with its language and isolated, through `name()`. No script is an ornament.

### 4.3 Dates

- **Before the Islamic era:** "BCE" and "CE" after the year. "about" stands before a year that is a convention.
- **From 622 CE:** the CE date first, the Hijri year beside it through `hijri()`. The page says that it is computed.
- **A regnal year, or a year counted from another beginning,** stands beside the CE date in the source's own words.
- **A doubt of the source** is printed with the date.
- **No date depends on the day of the build.** The last era ends with "to the present".

### 4.4 Slugs

- A slug is the English name in small letters a to z, digits and hyphens. `slugify` of the engine makes it.
- Marks above and below letters, ʿ and ʾ are dropped. The article stays: `al-<name>`.
- Two records with one name: the district is added for a place, the holder and number for an object, the year of
  death for a person.
- The slug of an era or a height has no year and no metres in it.
- A slug never changes. If a record must move, the old address redirects.

## 5. Each screen

| Screen | Home page | Record page | A height |
|---|---|---|---|
| Phone upright, 360 to 430 wide | steps as rows; a bar shows height | one column | one column; moves first |
| Phone on its side, 740 × 360, 844 × 390 | steps side by side | heading in first screen | picture beside text |
| Tablet | steps side by side; rows turn | one column, picture beside text | two columns of towns |
| Laptop | profile across the page | terraces step in; margins free | terraces step in |
| Large TV, 1920 × 1080, three metres | larger type; same width in letters | same | large Climb and Go down |
| Projector, 1280 × 720, weak contrast | as a laptop, text one step larger; light theme; underlines | same | words beside every mark |

- **The ploughed line** is one column on an upright phone, and rows that turn on every wider screen.
- **The two columns of an era** stand one under the other on an upright phone: "The north", then "The south". The line
  "Both columns are told in full. Neither is the main one." stays. On wider screens they stand side by side.
- **The accounts of a quiet page** always stand one under the other at full width. All have the same type and frame.
- **No part of a page is fixed** over the text on any screen.
- **Wide tables** scroll inside their own frame. The page itself never scrolls sideways.
- **Touch targets** are at least 44 pixels high. The focus ring uses the token `focus` in both themes.

## 6. Figures that the museum states about itself

No number is typed. Each stands in an element with `data-claim`.

| Figure | Where | Read from |
|---|---|---|
| "<n> places" on a height | home, Heights, a height | `store.inArea`, the class `place` |
| "<n> to <n> m" of a height | home, Heights, a height | lowest and highest `elevation` of its places |
| "<n> m" of a place | place, lists, results | the fact `elevation`, with its source |
| records of a height in an era | a height, an era | `areaView().chapters`, `chapterView().areas` |
| "On the line: <n> of <n>" | an era | `store.chapters` |
| "<n> records from <n> sources" | home; the records alone on About The Terraces | `store.byClass`, without `media` |
| "<n> places so far" | Volunteer | `store.byClass`, the class `place` |
| records of a class, letter or kind | Names, long lists | `azView`, `listView` |
| inscriptions of a script | Inscriptions | the script of each `work` |
| buildings of a kind | Builders | the `kind` of each `monument` |
| "<n> records" of a holder | a holder | the edges `held_by` |
| "<n> objects held abroad" | About The Terraces | `held_by`, and the country of the holder |
| "The graph holds <n> of <n> records" | The stair, How we know | `derived/graph-plan.json` |
| "<n> found", "<n> places in view", "<n> ties" | results, map, stair | counted by the script |

The number of heights and the number of eras are never written in a sentence. Each list shows them.

## 7. What waits for the material

| Open choice of the concept | Page types that it changes |
|---|---|
| The exact steps, their names, and which governorate belongs to which | 1, 2, 3, 4, 10, 26 |
| The exact eras, above all for the local dynasties | 1, 4, 5, 6 |
| Which trades get a page at the start | 9, 19 |
| Which craft the escarpment, the desert rim and the coast of Aden carry | 3, 4, 10, 11 |
| Which scripts have inscriptions to show | 7, 13, 29 |
| Pictures: the thin slice has no harvested picture | 1, 2, 3, 10 to 22; they are built without pictures first |

The thin slice needs page types 1 to 10, 13, 14, 15, 21, 23 and 25 to 32, because the header and the footer lead to
them. Its content is Zabid, the Tihama, the Rasulid sultans, one ruler and one work. The page on the Rasulid
sultans and the schools of Zabid is under frame 16, so it has the order of section 2.24 and the ordinary look.

## 8. Choices made in this document

**Choices**

- The home page's line is "The history of Yemen, entered by height."
- The lists from A to Z stand under `/register/`. The page of the graph is "The stair", at `/stair/`.
- Stories are called walks. The address stays `/story/<slug>/`, and their list is `/walks/`.
- The landing pages of four header words are `/peoples/`, `/inscriptions/`, `/builders/` and `/trade/`.
- The lists of inscriptions by script, by height and by era have addresses under `/inscriptions/`.
- One height in one era has a page of its own, `/height/<slug>/<era>/`, so that every number on a height leads on.
- The results page has the heading "Find a town or a village". The hint says that the field finds more.
- The way along the eras says "Further along the line" and "Back along the line".
- `climb` and `down` are set for each height in the data, because the highlands go down on two sides.
- The glass marks, on highland pages only: teal for places and buildings, amber for objects, blue for texts, red for
  people and states.
- "Sources and licences" is one page, at `/about/sources/`. There is no `/about/licences/`.
- Every framed page has the quiet page's order. The quiet look is only for painful history (section 2.24).
- The ways out in section 2.24 are chosen here, because the frames do not name them.
- The accounts of a quiet page stand one under the other, so that none is narrower than another.
- In an era with two columns, the north stands first on a phone, because the list goes from north to south.
- A picture of human remains opens at its own address, so no script fills that part.

**Contradictions between the inputs, and the side taken**

- The concept's colours are red, amber, green and blue. `design.json` has teal and not green, because green is the
  link colour. This document follows `design.json`.
- The frames name the front that became the government of the south in 1967. The naming test of the method
  (section 6) allows it, because the front became a state's government. Pages follow the frames.
- The frames put the official position of Yemen before those of the other states. The method puts all states in
  alphabetical order. The frames' order is followed, as the brief says.
- For a community, the method and the frames put its own account first. The brief puts the agreed facts first on every
  framed page. The agreed facts come first, and the community's account is the first of the accounts.

**Known gaps of the engine that these pages need closed**

- Overlapping eras: a record states its era itself, because a year in two eras goes to the shorter one.
- `cardOf` gives a `contested` record a card with a picture.

**Data that the engine does not have yet**

- The side of a record between 1839 and 1990 (north, south or both). The museum's `derive` reads it from the edge
  `under_state`. A record without it is listed without a side.
- The country of a holder, for the objects held abroad.
- The names of the figures in section 6, for the check `claims`.
