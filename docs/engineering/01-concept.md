# The Terraces: the concept

26 December 2026. This is the first design document of yemen.islam.museum. It fixes the idea, the parts and the
rules. The charter of the eight museums is `docs/engineering/07-eight-designs.md` in `amado2k5/museum-engine`; this
museum must stay apart from the other seven and from Egypt and Morocco as that charter says.

The harvest for Yemen has not started (`/Volumes/LaCie/country-museums/HARVEST-STATUS.md`). This concept is written
from general knowledge and the founder's decisions. It states no fact for a page. Section 11 names the choices that
wait for the material.

## 1. The idea

Yemen is a country that people built upwards. Farmers cut the mountains into terraces, wall above wall, to hold the
soil and the rain. Builders raised houses of many floors in Sana'a, and a whole town of mud-brick towers at Shibam.
The kings of Saba dammed a valley at Marib. The same land runs from a hot coast up to cold peaks and down again to
the desert, and each height has its own crops, its own houses and much of its own history.

**This museum is entered by height.** Its first page is a profile of the country from west to east, drawn as steps.
A visitor chooses a step and stands on it: the coast, the escarpment, the highlands, the desert rim, the great valley,
the far east, the islands. From there the visitor climbs or goes down. The ages run along a **ploughed line** that
turns at the end of each row, as the earliest inscriptions of Saba were cut: one line to the left, the next to the
right, "as the ox ploughs".

## 2. Who comes, and what the first minute gives them

| Visitor | First minute |
|---|---|
| Someone looking for their own town or village | Types its name. Its page opens with its height in metres, its step, and what is known of it age by age. |
| A child | The profile: its steps, one picture and one sentence on each. |
| A student or a teacher | An age on the ploughed line: who ruled which heights, with sources numbered for citing. |
| A scholar | An inscription with its Musnad text as text, its reading, its edition, its holder and its licence. |
| A traveller in mind, since few can travel there now | A town: its houses, its mosque, its market, described and, where an open picture exists, shown. |
| Families abroad, from Hadramawt to Java, from Aden to Cardiff, and the Jews of Yemen | Their town and their own strand, told with its label and its own sources. |

## 3. The parts

| Part | Address | What it is |
|---|---|---|
| The profile (home) | `/` | The steps from west to east, as a drawing and as a list, with the field "Find a town or a village". Under it, the ploughed line of the ages. |
| A height | `/height/<slug>/` | One step: its land, its water, its crops and houses, its towns, its ages. |
| An age | `/age/<slug>/` | One stretch of the ploughed line: who ruled where. From 1839 to 1990 the north and the south stand as two columns. |
| A place | `/place/<slug>/` | A town, a village, a dam, a temple, a port. |
| An inscription or a book | `/work/<slug>/` | A text: its script as text, its reading, where it stands or is kept. |
| An object | `/object/<slug>/` | The thing, where it was made or found, and where it is kept. |
| A person, a state, a monument, an event, a group | `/<class>/<slug>/` | Record pages. |
| A trade | `/topic/<slug>/` | Frankincense and myrrh, coffee, the caravan road, the sea roads, and the families who travelled them. |

Header words: **Heights**, **Ages**, **Inscriptions**, **Builders**, **Trade**, and the search field. The footer has
this museum's own words: "About The Terraces", "Sources and licences", "Open data".

## 4. Time: the ploughed line

These are working entries for the design. The binding list, with years and sources, is set in `schema/periods.json`
by work order; no page states a date from this table.

| Age | Working span |
|---|---|
| The first people and the first farmers | to about 1200 BCE |
| The caravan kingdoms: Saba, Ma'in, Qataban, Hadramawt, Awsan | about 1000 BCE to 100 CE |
| Himyar | about 110 BCE to 525 CE |
| Rule from Aksum and from Persia | 525 to about 630 |
| The coming of Islam and the governors of the caliphs | about 630 to 820 |
| The local dynasties: Ziyadids, Yu'firids, the first Zaydi imams, Sulayhids and others | about 820 to 1173 |
| Ayyubids and Rasulids | 1173 to 1454 |
| Tahirids, the first Ottoman rule, the Kathiri sultans | 1454 to 1635 |
| The Qasimi imams and the coffee ports | 1635 to about 1850 |
| Two powers: the British at Aden, the Ottomans in the highlands | 1839 to 1918 |
| A kingdom in the north; a colony and protectorates in the south | 1918 to 1967 |
| Two republics | 1962 to 1990 |
| One republic | 1990 to today |

On a wide screen the ages run in rows that turn at each end, with a drawn bend from one row to the next. On a phone
they stand in one column. In both, they are one ordered list.

**North and south are both told in full** (founder's decision). Where their histories differ, an age page has two
columns of equal width, and neither is called the main one.

## 5. The land: the steps

From west to east, with working names: the Tihama, the coast of the Red Sea; the escarpment and its terraces; the
highlands, from Sa'da through Sana'a to Ta'izz; the desert rim, with Marib, al-Jawf and Shabwa; the valley and coast
of Hadramawt; Mahra; Aden and the coast of the Gulf of Aden; and the islands, with Socotra. Then governorates,
districts, towns and villages, read from the data.

- Every place page gives its height in metres and its step. "Climb" and "Go down" lead to the nearest place on the
  step above and on the step below.
- Neighbouring lands appear where the story reaches them: Najran and Asir, Dhofar, Aksum across the sea, and the
  harbours where Hadrami families settled. A subject whose home is a sister museum gets the link there. The Hadrami
  families are told here on their home side and link to Indonesia.
- **Objects held abroad come home to their step.** An object stands on the page of its place and height, with one
  line: "From here. Kept in <holder>, <city>." The provenance is the holder's own statement.

## 6. Many scripts on one page: the inscription band

In Yemen writing ran along walls. A name that is known in Musnad runs as one band above the heading of its page, as
text, with its reading in Latin letters under it. Arabic stands in the text, isolated and marked. The cursive of the
palm-stick letters, Hebrew and Judaeo-Arabic, Ge'ez, and the languages of Mahra and Socotra, which were long unwritten,
each appear only on the pages that concern them. A page never carries a script as ornament.

## 7. Shape, colour, type and motion

- **Shape.** Steps: the blocks of a page are set like terraces, each one stepping in from the one above on a wide
  screen. Rules are zigzag lines of white plaster, as on the house fronts of Sana'a. A picture stands under a
  half-round fanlight: its frame has a round top. Controls have a small round top as well.
- **Colour.** Fired brick and white plaster. Page headers are blocks of brick brown with white line work; the reading
  ground is plaster white in the light theme and dark basalt in the dark theme. Links are the green of the terraces.
  The four colours of a window of coloured glass (red, amber, sea green, blue) are small marks for four kinds of record,
  and are used for nothing else.
- **Type.** One calm reading face that holds the letters of Arabic and Old South Arabian names in Latin letters (ḏ,
  ḥ, ṣ, ṯ, ẓ, ʿ, ʾ, ś). One plain face for the interface. Musnad for the inscription band. The measured choice is in
  `04-design-system.md`.
- **Motion.** One movement: "Climb" and "Go down" move the page one step up or down. It stops for a visitor who asks
  for reduced motion.

## 8. The signature interactions, exactly

1. **Choose a height.** The profile is a list of links, drawn as steps of different height with CSS. It works
   without scripts. Each step shows its name, its range of metres and how many places the museum holds on it.
2. **The ploughed line.** One ordered list. The turns are drawn with CSS on wide screens. A screen reader hears a
   plain list in the order of time.
3. **The inscription band.** Text above the heading, with its reading. The search field has three designed and
   tested states: results, no result, and search not loaded (a link to the list of places A to Z).

## 9. The quiet page

The war since 2014 cannot be told without parties that the hard block may forbid the museum to name. Pages on it, on
the war of 1994, on the wars of the 1960s and on hunger and displacement are quiet pages: no brick header, no glass
colours, no picture as decoration. They give dated facts and counted figures from UN and academic sources, then the
labelled perspectives in equal blocks. A party is named only as far as islam.museum's safety rules allow; otherwise
the page says "an armed group" or "the authorities in <city>". **The exact sentences of this frame go to the founder
once before any such page is written** (`05-editorial-frames.md`).

## 10. What this museum never does

No dagger as ornament. No picture of people chewing qat as a picture of the country. No ruin, no hungry child, no
fighter as decoration. No photograph of the dead, the wounded or the detained. No "Arabia Felix" as a headline. No
picture of a prophet or a Companion: an object that shows one keeps its record and its text, and the picture is never
shown.

## 11. Choices that wait for the material

- The exact steps and their names, and which governorate belongs to which: fixed from the gazetteer.
- The exact ages, above all for the centuries of the local dynasties: fixed from the sources.
- Which trades get a page at the start: decided from the first import.
- The slice below has no harvested picture. The harvest requests for it are sent to the ground-work session.

## 12. The thin slice

Zabid and the Rasulid sultans: the town, its step (the Tihama), the state, one ruler and one work, written from
islam.museum's own records where they exist and from single cited pages, without harvested pictures. The profile with
all steps, the ploughed line, search, the map, the graph, the publisher in plan-only mode and the Worker in the local
runtime.
