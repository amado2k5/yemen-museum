# The Terraces: decisions

The decisions of the museum of Yemen, each with what was decided, why, and how to reverse it. The shared engine's
decisions (E1 and following) are in `docs/decisions.md` of `amado2k5/museum-engine`. Phase B adds its own decisions
below these, with the next number.

All decisions below are of 26 December 2026, unless the decision names another day.

## D1 · The idea: The Terraces

**Decided.** A land of steps: terraces on the mountain, storeys in the tower house. Blocks step in from the one
above, and a line closes each. Each land carries the building craft of its own land, on its own pages only. The
header says Heights, Eras, Peoples, Inscriptions, Builders, Trade. The move words are Climb, Go down.

**Why.** Yemen rises from a hot coast to terraced mountains and falls to the desert, and each height has its own
crops, houses and history. The museum is entered by height. Egypt's museum is entered through a timeline and a room,
and Morocco's through its own; a third museum of the same build would be one site in another colour.

**To reverse.** The idea cannot be changed without a new concept, journeys and architecture. Change `01-concept.md`
first.

## D2 · One page for each thing

**Decided.** The classes that stand at this museum's own addresses: `period` at `/era/<slug>/`; `area` at
`/height/<slug>/`. The class address answers with a permanent redirect. Every other class keeps `/<class>/<slug>/`.

**Why.** Engine decision E16. Two pages for one age or one land would drift apart, and links from sister museums use
the class address.

**To reverse.** Remove the class from `standsFor` in `site/museum.ts` and from `site/design.json`; the engine then
writes the redirects the other way.

## D3 · Words and addresses that are this museum's own

**Decided.** Lists by name stand under `/register/`, the page that ties two records is `/stair/`, and the field in
the header says "Find a town or a village". The caption that says where a thing is kept: "In <holder>, <city>".
After the comparison the lists moved from `/names/` to `/register/`, because two sisters chose `/names/`. The page
that ties two records is `/stair/`. After the review the ages became "Eras" at `/era/<slug>/`, because Pakistan has
"Ages" and `/age/`.

**Why.** The eight museums were compared pair by pair (`09-eight-designs-compared.md` in the engine). A word that
two museums share makes them one site.

**To reverse.** Change the word in `03-information-architecture.md` and in `site/design.json`, and add a row to the
redirect table for an address that was published.

## D4 · Typefaces

**Decided.** Reading: Alegreya. Interface: Alegreya Sans. Arabic script: Markazi Text. The reading face sets every
name.

**Why.** Alegreya and Alegreya Sans are one family in two cuts, with a written rhythm. Markazi Text is a reading
face for Arabic. The choice rests on measured coverage (`docs/engineering/notes/font-lab.md` in the engine), and no
sister uses these faces in these roles.

**Added on 26 December 2026.** Markazi Text does not hold the sign after the Prophet's name (U+FDFA). One file with
that sign alone, cut from Scheherazade New 400, stands behind it. Iraq's museum sets its Arabic in that face; here it
sets one sign and no word, so `site/design.json` names it under `faces.sign` and not among the Arabic faces.

**To reverse.** Change the face in `site/design.json`, run the lab's script for it, and let `check fonts` read the
built pages.

## D5 · Colour

**Decided.** Light ground `#F7E8E0`, dark ground `#1C191F`; links `#32671F` and `#A9D27C`. After the comparison the
plaster ground took a warmth of brick dust (`#F7E8E0`) and the dark ground became a violet basalt (`#1C191F`), away
from Syria, Indonesia, Iraq and Algeria. The fourth glass colour is a sea green, because plain green is the link.

**Why.** Each colour is measured on the surface it stands on and meets WCAG 2.2 AA; the table is in
`04-design-system.md`. The colours are those of materials of this land, named in the concept.

**To reverse.** Change the value in `site/design.json`; the contrast check and the comparison with the sisters must
pass again.

## D6 · Motion

**Decided.** The museum has one movement: the page moves to the next height in four steps (280 ms). Nothing else
moves, and with reduced motion nothing moves.

**Why.** A movement here says how the museum is travelled. More movement would be decoration, and would cost
visitors on slow devices.

**To reverse.** Remove the movement from `site/design.json`; every page already works without it.

## D7 · The quiet page

**Decided.** No brick header: the heading stands on the reading ground. No glass colours, no craft of a land, no
half-round picture, no Musnad band. The accounts are terraces without stepping, of equal type. What the sources
agree on comes first, then the accounts in the order of the frames.

**Why.** Painful history is not a place for the museum's ornament. The order with the agreed facts first is the
editorial method's (section 4).

**To reverse.** Not to be reversed without the founder.

## D8 · Names of armed parties

**Decided.** For the war since 2014 the museum says "an armed movement from the northern highlands", "the
authorities in Sana'a", "the internationally recognised government", "a coalition of states led by Saudi Arabia" and
"forces that seek a separate south". The movement is never named and no statement of its own is cited. The founder
saw the sentences on 26 December 2026 and kept these words; the attacks on ships in the Red Sea from November 2023
are told in one neutral sentence with UN sources. The front that became the government of the south in 1967 is
named.

**Why.** islam.museum's hard block, and the naming test of the editorial method (section 6). The founder decided the
open names on 26 December 2026; `05-editorial-frames.md` records each one.

**To reverse.** A decision of the founder; then one line in `05-editorial-frames.md`.

## D9 · Plain words in titles

**Decided.** The frames' row on 2011 is titled "2011 and the transition". The concept no longer gives a count of
steps.

**Why.** The editorial method (section 5) leaves words that carry a judgment to those who use them, also in the
title of an age or of a page.

**To reverse.** Not to be reversed; a title may change to another plain wording.

## D10 · Pictures of human remains

**Decided.** A picture of human remains stands behind a notice with a blurred preview, as the engine provides, and
is never a preview card.

**Why.** The founder's rule for all museums.

**To reverse.** Not to be reversed without the founder.

## D11 · What the review of 26 December 2026 changed

**Decided.** The header has a door "Peoples" for the communities and faiths of the land. Each land carries the
building craft of its own land: the zigzag brick and the coloured glass stand on the pages of the highlands only,
and the home page carries no craft. The focus ring on the brick block has the colour of plaster, because blue had
less than 3 to 1 there. The top of a way is "the highest step of this way".

**Why.** Two readers with no stake read the eight designs, and the lead ruled on each finding. The changes that
touch what two museums shared are in `09-eight-designs-compared.md` in the engine.

**To reverse.** Each point is reversed like the decision it belongs to. A change that parted two museums needs the
comparison to pass again.

## D12 · Grounds that are this museum's own

**Decided.** The plaster ground is `#F7E8E0`; the second ground is plaster over brick in the light theme, `#F2DFD3`,
and brick in shadow in the dark theme, `#33201A`. They were `#F8EDE4`, `#EBE2D3` and `#2B2019`: the plaster stood
near the ground of Morocco's museum. The green of the terraces is a leaf green, `#32671F`; it was `#2B6731`, near
the green of Syria's mosaics.

**Why.** The check of the designs against each other (`fingerprint`) now measures grounds and second grounds of the
eight museums and of Egypt and Morocco with one measure (CIEDE2000), and no two of the same role may stand nearer
than 3.5. The values that stood nearer were moved, each inside its own material. Every colour on them still meets
AA.

**To reverse.** Change `ground2` in `site/design.json`, run the contrast check, and run the fingerprint check in the
engine against the other seven.

## D13 · An emblem, an address for letters, and three ways to take part

**Decided on 27 December 2026.** The museum has an emblem of its own, three terraces one above the other, and it takes
the place of the first icon. It stands in the header, in the footer, in the browser's tab and on About, Volunteer and
Donate. The address for letters is `yemen@islam.museum`. Every page leads to `/about/volunteer/`, to
`https://shop.islam.museum/` and to `/about/donate/`, in the header and in the footer. In the header the three stand in
the first row beside the name, apart from the six words, because they are not parts of the land.

**Why.** The founder asked all museums for it. Volunteer says what is missing as the records show it, and asks for help
from home only, because the country is at war. Donate lists the seven ways to give of islam.museum and says plainly
that the money goes to the whole family and is not aid for people in Yemen.

**To reverse.** Take `PART` out of `site/templates/shell.ts`, the two pages out of `aboutPages` in
`site/templates/tools.ts`, and their addresses out of `site/addresses.lock` with a redirect to `/about/`. For the first
icon, take `favicon.svg` and `apple-touch-icon.png` from the commit before this decision.

## D14 · The base lists (order Y-01)

The thirteen eras with their years stand in `schema/periods.json`, the 22 governorates in `schema/admin.json`, the
items of the governorates of each height in `schema/areas.json`, the holders in `schema/holders.json` and the sources in
`schema/sources.json`. The cut into eras is the museum's own, and so is the height of a governorate where the concept is
silent.

- The era of the slice is now `period/ayyubids-and-rasulids`, and `source/met-open-access` is now `source/met`: the
  museum has one id for one source. `schema/former.json` leads both old addresses to the new ones.
- The row of the capital in `schema/admin.json` has the kind `city`, as its record has; `source/geoboundaries` has the class
  `unknown` while its words name two licences (both stand in `docs/work-orders/QUESTIONS.md`).
- The old lists of one era on one height or among the inscriptions (`…/rasulid-sultans/`) are not published again.
- A card of tension can stand on a page that has no frame: `site/data/pages.json`, key `cards`, by the id of the record.
  The record page prints it after its text, and only when both readers have passed the card.

**To reverse.** The lists are data: change the row and run the import again. A published address keeps its row in
`schema/former.json`.
