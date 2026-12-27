# The Terraces: the journeys

26 December 2026. This document says how each kind of visitor moves through yemen.islam.museum: where they arrive,
which page comes next, which control they use, and what they leave with. It follows from the concept
(`01-concept.md`) and the editorial frames (`05-editorial-frames.md`). The pages themselves are described in
`03-information-architecture.md`. Words in angle brackets, such as `<a village>`, are filled from the data.

**The words used here.** The header words are **Heights**, **Eras**, **Peoples**, **Inscriptions**, **Builders** and
**Trade**, with the field **Find a town or a village**. The move words are **Climb** and **Go down**. The block that
ends a page is called **The next step**. A story in this museum is a **walk**. The page that shows how two records
are joined is **the stair**. The lists from A to Z stand under **Names**.

## 1. Where visitors arrive

### 1.1 The home page, `/`

The first screen gives three things, in this order:

1. The name "The Terraces" and one line: "The history of Yemen, entered by height."
2. The field "Find a town or a village" with the button "Find".
3. The profile: the heights from west to east, drawn as steps. Each step is one link with its name, its range of
   metres and "<n> places".

On a phone the first steps of the profile show and the rest follow in the same list. The ploughed line of the eras
stands under the profile.

### 1.2 A record page, reached from a search engine

Most visitors land here. They have not seen the home page, so the record page explains itself. The first screen of
`/place/zabid/` gives:

1. The header with the museum's name and the six header words.
2. The standing line: "The Tihama · <n> m · <governorate>". Each name is a link.
3. The inscription band, only if a source gives the name in Musnad.
4. The heading "Zabid", with the Arabic name under it.
5. One sentence that says what the thing is.
6. The start of what is known of it, era by era.

A visitor who reads no more than this knows where the place lies, how high it stands and what it was.

### 1.3 A link that someone shared

- **In the chat,** the link shows a title, one sentence and a card. A record with an open picture shows that
  picture. A record under a frame, or with a caution flag, shows the museum's own text card and no picture.
- **On the page,** the first screen is the one of section 1.2. A shared link to a part of a page (`#h-eras`) opens at
  that part, and the skip link still leads to the top of the content.
- **An old or wrong address** opens the 404 page. It says "No step here" and gives the field, the profile as a list
  and the link "Names, A to Z".

## 2. Eight journeys

### 2.1 A child of about ten

**Who.** A child who has heard that people in Yemen built tall houses of mud, and wants to see them. **Arrives at**
the home page.

1. `/` The child sees the steps and presses the one named **the valley and coast of Hadramawt**.
2. `/height/<slug>/` One picture and one sentence open the page. The child reads the block "Crops and houses".
3. The child presses **Shibam** in the block "Towns on this step".
4. `/place/<slug>/` The page says how high the town stands and what its houses are made of.
5. The child presses **Climb** in "The next step". The page of a place on a higher step opens.
6. The child presses **Go down** and comes to a lower step again.
7. The child presses the museum's name in the header and is back at the profile.

**Leaves with** one idea: people built differently at each height.

| What could stop them | What prevents it |
|---|---|
| Long texts and hard names | One picture and one sentence stand first on each height. |
| Getting lost | The standing line names the height on every page of a place. The museum's name leads home. |
| A frightening picture | No picture of the dead exists here. Climb and Go down never lead to a painful page. |

### 2.2 A school student with homework

**Who.** A student who must write one page on the Rasulid sultans and name the sources. **Arrives at** `/state/<the
Rasulids>/` from a search engine.

1. `/state/<slug>/` The student reads the opening sentence, the years and the seat of the state.
2. The student presses the era in the standing line.
3. `/era/<Ayyubids and Rasulids>/` The student reads who ruled which heights.
4. The student presses **Zabid** in the block "Who ruled where".
5. `/place/zabid/` The student opens the group of buildings and reads one of them.
6. The student presses the small number behind a sentence. The page moves to that row in "Sources".
7. The student copies the line under "Citing this page".

**Leaves with** facts, each with a numbered source, and a finished citation.

| What could stop them | What prevents it |
|---|---|
| Not knowing which sentence has a source | Every statement carries its number. |
| A citation without an address | "Citing this page" holds the title, the museum and the address, as text. |
| Two spellings of one name | The table "Names" lists each form with its language and its source. |

### 2.3 A teacher with a class and a projector

**Who.** A teacher who has one lesson on trade, a weak projector and a class that reads from the back row.
**Arrives at** the home page.

1. `/` The teacher presses **Trade** in the header.
2. `/trade/` The teacher chooses the walk listed under the trade that the lesson is about.
3. `/story/<slug>/` The walk opens. Each part stands at one height and names its place and its era.
4. The teacher reads a part with the class and presses **Climb to <next part>** or **Go down to <next part>**.
5. The teacher presses the place named in a part, to show its page.
6. The teacher uses the browser's own Back control and is at the same part again.
7. At the end the teacher presses **Eras** and shows on the ploughed line where the walk belongs.

**Leaves with** a lesson that follows the land, and an address that the class can open at home.

| What could stop them | What prevents it |
|---|---|
| Weak contrast on the wall | The light theme has dark text on plaster white. No meaning is carried by colour alone. |
| Text too small for the back row | The page grows with the browser's zoom. Nothing is cut at twice the size. |
| No network in the classroom | A walk is one page. Once it is open, all its text is there. |

### 2.4 A scholar

**Who.** An epigrapher who wants one inscription, its reading, its edition and its holder. **Arrives at**
`/inscriptions/` from a colleague's link.

1. `/inscriptions/` The scholar chooses a script under "By script".
2. `/inscriptions/script/<script>/` The list stands height by height. The scholar chooses a height, and then a title.
3. `/work/<slug>/` The inscription band gives the Musnad text as text, with its reading in Latin letters under it.
4. The scholar selects the text and copies it. It is text, not a picture.
5. The scholar reads the edition, the number, the holder and the licence in "At a glance".
6. The scholar presses the holder's name.
7. `/holder/<slug>/` The page lists what this holder keeps from this land, with the holder's own provenance.
8. The scholar presses **Open data** in the footer and takes the records as files.

**Leaves with** a text that can be quoted, an edition that can be checked and a stable address.

| What could stop them | What prevents it |
|---|---|
| A reading without its editor | The reading stands only with the edition it comes from. |
| A letter that the font does not hold | The reading face holds these letters, and a check reads the built pages. |
| An uncertain date shown as certain | The page prints the source's own doubt beside the date. |

### 2.5 A traveller

**Who.** A person who hopes to go one day, or who is there now with a weak signal. Few can travel there now, so the
museum gives no travel advice. **Arrives at** `/place/<slug>/` from a search engine, on a phone.

1. `/place/<slug>/` The traveller reads the height in metres and the opening sentence.
2. The traveller reads the houses, the mosque and the market, each a link in the groups of the page.
3. `/monument/<slug>/` The traveller reads what stands there and when the source saw it.
4. The traveller goes back and presses a place under "Near here". Each row gives the distance.
5. The traveller presses **On the map**.
6. `/map/` The map opens at that place. The list under it gives the same places in words.
7. The traveller presses **Climb** on the next place page and reads on upwards.

**Leaves with** a picture in words of the town, and the names of the places around it.

| What could stop them | What prevents it |
|---|---|
| A weak signal | The text comes first and is complete without pictures and without the map. |
| Old information read as new | A statement about what stands there carries the date of its source. |
| Taking the museum for a guide to safety | "How we know" says that the museum gives no travel advice. |

### 2.6 A person whose family left the country

**Who.** A person in Java whose family came from Hadramawt, or a person in Cardiff whose family came from Aden.
**Arrives at** the home page.

1. `/` The person types the name of the family's town in **Find a town or a village** and presses "Find".
2. `/search/` The list of results shows the town with its height and its governorate. The person presses it.
3. `/place/<slug>/` The person reads the town era by era.
4. The person presses **Trade** in the header.
5. `/trade/` The person presses the page of the families who travelled the sea roads.
6. `/topic/<slug>/` The page tells where families went from this land, with the sources of each statement.
7. If the museum of Indonesia is live, the person presses the link to it. If not, the page shows no link.

**Leaves with** the town, its place on the land and the road that the family may have taken.

| What could stop them | What prevents it |
|---|---|
| A spelling handed down in the family | The results give similar spellings under a heading of their own. |
| The wrong one of two villages with one name | Each result shows its height, its governorate and its district. |
| Hope for a family tree | The hint under the field says what it finds. Private persons are not listed. |

### 2.7 A member of a community who looks for their own people's strand

**Who.** A person of the Muhamasheen who wants to know how the museum speaks of them. **Arrives at** the home page
on a phone.

1. `/` The person presses **Peoples** in the header.
2. `/peoples/` The communities and faiths stand in the order of the alphabet, each with the same space. The person
   presses "The Muhamasheen".
3. `/group/<slug>/` The heading is the name that the community uses.
4. The person reads what the sources agree on, each statement with its number.
5. The person reads the community's own account. It is the first of the accounts and carries its label.
6. The person reads the academic account, and under each account its sources.
7. The person presses a place where the community lives, and reads that place's page.

The Zaydis, the Shafi'is, the Ismailis, the Jews of Yemen, the Baha'is and the peoples of Hadramawt, Mahra, Socotra
and the Tihama have the same journey.

**Leaves with** their own people's history under their own name, with a label that says who is speaking.

| What could stop them | What prevents it |
|---|---|
| A name given by others | The heading is the community's own name. The museum's own voice uses no other. |
| Being told only as victims | The page links to the community's places, people and works too. |
| An account that nobody stands behind | An account without published sources of the community is not written. |

### 2.8 A person who looks for their own town or village

**Who.** A person who wants to see whether the museum knows `<a village>`. **Arrives at** the home page, or at any
page, since the field stands in the header.

1. The person types the name in **Find a town or a village**, in Latin or in Arabic letters, and presses "Find".
2. `/search/` The person sees every place with that name, each with its height and its district.
3. The person presses the right one.
4. `/place/<slug>/` The page opens with the height in metres and the step.
5. If the museum knows little, the page says so: "The museum holds no dated record of this place yet."
6. The person presses the height in the standing line and reads the history of the land around the village.
7. The person presses **Climb** or **Go down** and visits the nearest place on the next step.

**Leaves with** proof that the village is on the list, and the history of its height.

| What could stop them | What prevents it |
|---|---|
| The name is not found | The words of the empty answer offer another spelling and the lists of places by name. |
| The place has no measured height | It says "The museum has no measured height for this place." |
| A page with almost nothing on it | The page of its height is one press away and tells more. |

## 3. The same journeys under hard conditions

### 3.1 With no scripts

- **Stays:** the profile, the ploughed line, every record, every list, Climb and Go down, the sources, the walks.
  All are links and text in the page.
- **The field** stays and opens `/search/`. That page says that the look-up needs a script, and gives the names from
  A to Z.
- **The map** is replaced by its list: every height with its places.
- **The stair** says that it needs a script. The ties of a record stand on the record's own page.
- **Absent:** the theme switch. The page takes the theme of the device.

### 3.2 On a slow phone connection, with late pictures

- **Stays:** the text of the page comes first and can be read at once. The space of each picture is kept, with its
  half-round frame, so no line moves when the picture comes.
- Each picture has its caption and its credit as text before the file arrives.
- Only the first picture of a page is asked for early. The others wait until the visitor comes near them.
- **Absent:** nothing. If a picture never comes, its alt text stands in the frame.

### 3.3 On a low, wide phone screen (740 × 360 and 844 × 390)

- **Stays:** everything. The header is one row and scrolls away with the page, so it takes no height from the text.
- The standing line, the heading and the first sentence fit under the header at 360 pixels of height.
- The profile keeps its drawing. The steps stand side by side and the visitor can also read them as a list below.
- **Absent:** no part of a page stays fixed over the text.

### 3.4 On a classroom projector

- **Stays:** the light theme with dark text, the rules between the terraces, the numbers of the sources. The layout
  is that of a laptop, with the running text one step larger.
- On the pages of the highland towns the four window-glass marks always stand beside a word, so a washed-out colour
  loses nothing.
- Links are underlined in running text. A class can see what is a link when the green is weak.
- **Absent:** there is no separate show mode. A walk is read part by part on its own page.

### 3.5 On a large TV from three metres, with a remote control

- **Stays:** the same page with larger type. The column of text does not become wider in letters.
- The arrow keys move through the links in the order of the page. The focus ring is thick and has its own colour.
- Climb and Go down are large links at the end of the page, so a walk through the heights needs few presses.
- **Absent:** nothing needs a pointer that hovers, a drag or a second finger. The map has the list under it.

### 3.6 With a screen reader

- **Stays:** everything. The profile is one list, read from west to east. The ploughed line is one list, read in the
  order of time. The turns are drawing only and are not read.
- A name in another script is marked with its language, and its reading in Latin letters follows it.
- The two columns of an era are two sections with the headings "The north" and "The south".
- When the results of the field arrive, a status line says how many there are.
- **Absent:** the rules and crafts of the lands, the half-round frames and the steps of the layout are not announced.

### 3.7 With the keyboard only

- **Stays:** everything. The first press of Tab shows the skip link "Go to the text".
- The order of focus is the order of reading. No control traps the focus.
- The map can be left with Tab, and the list under it does all that the map does.
- **Absent:** there are no single-key shortcuts, so none can clash with a screen reader.

### 3.8 With reduced motion

- **Stays:** Climb and Go down. The next page simply opens.
- **Absent:** the movement in steps. Nothing else in the museum moves.

## 4. A journey through painful history

### 4.1 How a visitor comes to a quiet page

A quiet page is never a surprise. No move by Climb or Go down, no picture and no line on the home page leads there.
There are three ways in, and each is a plain link that names the subject:

1. From an era page, in the list of events.
2. From the page of a place, by one line: "What happened here has a page of its own: <title>."
3. From the results of the field, or from the names from A to Z.

Example: a visitor stands on `/place/<Sana'a>/` and reads its towers and its mosque. In "Era by era", under the last
era, one line leads to the page on the old city since 2015. The visitor chooses whether to press it.

### 4.2 What the visitor sees, in order

The header is the same, but the page has no brick block, no glass colours and no movement. Then:

1. **The heading,** in the words that the frame allows, for example "The war in Yemen since 2014".
2. **What the sources agree on:** dated facts and counted figures. Each figure stands with who counted it and when.
3. **The sentence** "The order of these accounts is fixed and says nothing about their weight."
4. **The accounts,** in equal blocks, in the order that the frame gives. For this subject: findings of UN bodies;
   academic consensus or debate; the official position of Yemen; the official positions of the states that took part,
   in alphabetical order; the accounts of the communities. The sources of each account stand directly under it.
5. **The tension cards:** a question that is read in two ways or more, such as how many have died since 2014. No
   reading is marked as right.
6. **The words that people use,** each with the label of those who use it.
7. **The way out.**

The museum's own voice says "the war in Yemen since 2014", "an armed movement from the northern highlands", "the
authorities in Sana'a", "the internationally recognised government", "a coalition of states led by Saudi Arabia",
"forces that seek a separate south" and "an armed group". It uses no school of law and no family as the name of a
side. Where a visitor may ask why a name is missing, the page gives this statement:

> "This museum names an armed group of the modern period only if it became a government, an army or a legal party, or signed a published agreement with a state, and no official list of terrorist organisations holds it. For every other group it tells what was done, where, when and to whom."

### 4.3 What the visitor does not see

- No photograph of the dead, the wounded, the starving or the detained. No bombed street as decoration.
- No statement, map or picture from the authorities in Sana'a. What they did is told as a UN body reports it.
- No verdict by the museum. Where a court or a UN body found something, the page reports whose finding it is.

### 4.4 How the visitor leaves

The last line is the way out. It names one calmer page, for example: "From here you can go to the terraces of the
escarpment." It is one link. The page offers no second painful page at its end.

A page under a frame exists only after a second reader has read it. The founder decided the sentences in section 4 of
the frames on 26 December 2026; the pages on the war since 2014 use them.

## 5. Journeys between museums

A shared subject has one home museum. The registry of the museum family says which one.

### 5.1 Out: to the home of a subject

1. A visitor reads `/era/<Tahirids, the first Ottoman rule, the Kathiri sultans>/`.
2. The visitor presses "Ottoman Empire".
3. `/state/ottoman-empire/` This museum has a short record: the name, the years and one paragraph on what the empire
   did on this land.
4. The page says: "The full page on this subject is kept by the museum of Turkey."
5. If that museum is live, the visitor presses the link and arrives at the same class and name there.
6. If it is not live, the sentence and the link are both absent. The short record stands alone.

### 5.2 In: from a sister

1. A visitor of the museum of Indonesia reads there about Hadrami families in its harbours.
2. The visitor presses the link to the subject's home. This museum is the home of the Hadrami families abroad.
3. `/topic/<slug>/` The visitor arrives at a record page. The first screen explains itself (section 1.2).
4. The visitor presses **the valley and coast of Hadramawt** and stands on the step that the families left.
5. "The next step" offers **Climb** or **Go down**, so the visitor can go on in this museum.
6. The page also links back to the part of the story that Indonesia tells, if that museum is live.

## 6. What the museum never asks of a visitor

- **No account.** There is nothing to sign up for.
- **No cookie banner,** because the museum sets no cookies. The choice of the theme stays on the device.
- **No tracking.** The museum's own pages hold no tracker and no advertising.
- **No AI at run time.** Every text was written before the visit, names who wrote it and names its sources.
  "How we know" says that AI agents built the museum under the direction of the founder of islam.museum.
- **No guess.** A missing height, date or picture is said to be missing.
- **No dead end.** Every page ends with "The next step": Climb, Go down, or the era. A quiet page ends with its way
  out. An empty list, an empty answer and the 404 page each give a link that leads on.

## 7. Choices made in this document

- The one line under the name on the home page is "The history of Yemen, entered by height."
- The block that ends a page is called "The next step".
- A story is called a "walk", because it goes from height to height. Its parts use Climb and Go down.
- There is no show mode for classrooms. The walk page is the lesson.
- The journey of a community uses the Muhamasheen, because the frames name them as an example page.
- Climb and Go down never lead to a quiet page.
- The skip link says "Go to the text".
- The names of the heights are the concept's working names. The build prints the names from the data.
