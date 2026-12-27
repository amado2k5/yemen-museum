# Y-01 · The base lists

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | the thin slice (merged as pull request 12) |
| May run beside | nothing: every other order of this folder waits for it |
| Model | Sonnet |
| Size | 13 eras, 8 heights, 14 holders, 25 sources, 22 governorates; 20 files of the slice (counted with `wc -l ingest/own-manifest.jsonl`) |
| Second reader | no |

## Goal

The museum has its thirteen eras with their years, its eight heights, its holders, its governorates and its first sources, each row with a source. Every later order files its records under these lists, so a visitor finds the same eras and heights on every page.

## Read

- `docs/engineering/01-concept.md`, sections 4 and 5: the names of the eras and the order of the heights. Its years are working spans; no page takes a year from them.
- `docs/engineering/03-information-architecture.md`, sections 1.1, 2.3 to 2.6 and 4.4; `docs/engineering/decisions.md`, D2: an era stands at `/era/<slug>/`, a height at `/height/<slug>/`.
- `schema/periods.json`, `schema/areas.json`, `schema/admin.json`, `schema/holders.json`, `schema/sources.json`: the slice's rows.
- “The engine”, “Work folders” and “Ask the ground work” of this folder's README.
- The engine's `tools/ingest/lib/chronology.ts` (the shape of `schema/periods.json`), `tools/ingest/base.ts`, `tools/ingest/lib/states.ts` and `tools/ingest/lib/leftout.ts`: the code that reads the files of this order.

## Inputs

- Record classes made by the step `base`: `period`, `area`, `holder`, `source`.
- Example of a period: the slice's row in `schema/periods.json`: `{"n":1,"id":"period/rasulid-sultans","label":"The Rasulid sultans","start":1229,"end":1454,"src":{"start":{"wikidata":"Q2132267","label":"Rasulid dynasty","note":"Wikidata gives 1229 as the year in which it began …"}, …}}`.
- Example of a holder, `schema/holders.json`: `{"id":"holder/metropolitan-museum-of-art","label":"The Metropolitan Museum of Art","short":"Metropolitan Museum of Art","city":"New York","country":"United States","url":"https://www.metmuseum.org/","source":"source/met-open-access"}`. Example of a source: `source/wikidata` in `schema/sources.json`.
- The harvest of Yemen had not begun on 26 December 2026: `/Volumes/LaCie/yemen-museum-raw` was not there. This order needs nothing of it.
- Not to be touched: `data/` by hand (the step `base` writes it).

## Steps

1. Branch `wo/Y-01-base-lists` from `main`. Get the engine as “The engine” of the README says.
2. The 20 files that `ingest/own-manifest.jsonl` names are saved in `/Volumes/country-build/work/yemen/own/`. Check them, and fetch nothing: each `local_path` is there and its `sha256` is that of the manifest. A file that is missing or differs is a question, not a new fetch.
3. **Write the thirteen rows of `chapters`** in `schema/periods.json`, letter by letter as they stand here. The line `long` stands after a year on the page (“275 CE …”), so it never begins with “The era”: the engine reads that as a year with the word “era”. Every year, line and note is final; nothing is added from memory. Each was read on 26 December 2026 in the source that its `note` names. An era without an end has `"end":null`: a missing `end` gives the record an end without a year.

   ```json
   {"n":1,"id":"period/the-first-people-and-the-first-farmers","label":"The first people and the first farmers","long":"In this time people first lived in this land, made tools of stone, and later kept animals and grew grain in the highlands.","start":-1000000,"end":-1000,"deep":true,"shown_start":"the first people","src":{"start":{"wikidata":"Q1015916","label":"Hadibu","note":"The article “Hadibu” of the English Wikipedia (revision 1377370170) says that stone tools found near the town in 2008 suggest that people may have lived on Socotra more than a million years ago."},"end":{"wikidata":"Q216068","label":"Sheba","note":"The article “Sheba” of the English Wikipedia (revision 1390679506) says that Saba began between about 1000 and about 800 BCE. The museum takes the first of the two years."}}},
   {"n":2,"id":"period/the-caravan-kingdoms","label":"The caravan kingdoms: Saba, Ma'in, Qataban, Hadramawt, Awsan","long":"In this time the kingdoms on the edge of the desert led water to their fields, cut their words in stone, and sent incense north by camel.","start":-1000,"end":275,"src":{"start":{"wikidata":"Q216068","label":"Sheba","note":"The article “Sheba” of the English Wikipedia (revision 1390679506) says that Saba began between about 1000 and about 800 BCE. The museum takes the first of the two years."},"end":{"wikidata":"Q216068","label":"Sheba","note":"The article “Sheba” of the English Wikipedia (revision 1390679506) says that the kingdom existed before 275 CE. The article “Shammar Yahri'sh” (revision 1382497691) says that this king of Himyar took Marib."}}},
   {"n":3,"id":"period/himyar","label":"Himyar","long":"In this time the kings of Himyar ruled from Zafar in the highlands and joined the older kingdoms under one rule.","start":-110,"end":525,"src":{"start":{"wikidata":"Q289577","label":"Himyar","note":"The article “Himyar” of the English Wikipedia (revision 1392732161) gives 110 BCE as the year in which it was founded. The era begins before the one before it ends: until about 275 CE Himyar and the older kingdoms stood beside each other."},"end":{"wikidata":"Q289577","label":"Himyar","note":"The article “Himyar” of the English Wikipedia (revision 1392732161) puts the conquest by the army of Aksum between 525 and 530. The museum takes the first of the two years."}}},
   {"n":4,"id":"period/rule-from-aksum-and-from-persia","label":"Rule from Aksum and from Persia","long":"In this time an army from Aksum, across the Red Sea, and then an army from Persia took the rule of this land.","start":525,"end":628,"src":{"start":{"wikidata":"Q289577","label":"Himyar","note":"The article “Himyar” of the English Wikipedia (revision 1392732161) puts the conquest by the army of Aksum between 525 and 530. The museum takes the first of the two years."},"end":{"wikidata":"Q4119142","label":"History of Islam in Yemen","note":"The article “History of Islam in Yemen” of the English Wikipedia (revision 1389929237) says that Badhan, the Persian governor, became a Muslim in the year 6 of the Hijra, 628 CE; it puts the coming of Islam at around 630."}}},
   {"n":5,"id":"period/the-coming-of-islam-and-the-governors-of-the-caliphs","label":"The coming of Islam and the governors of the caliphs","long":"In this time the people of this land became Muslims, and governors ruled it in the name of the caliphs.","start":628,"end":818,"src":{"start":{"wikidata":"Q4119142","label":"History of Islam in Yemen","note":"The article “History of Islam in Yemen” of the English Wikipedia (revision 1389929237) says that Badhan, the Persian governor, became a Muslim in the year 6 of the Hijra, 628 CE; it puts the coming of Islam at around 630."},"end":{"wikidata":"Q207017","label":"Ziyadid dynasty","note":"The article “Ziyadid dynasty” of the English Wikipedia (revision 1389393141) says that Muhammad ibn Ziyad came to Yemen in 818 with an army of the caliph al-Ma'mun, and won the Tihama in the next year."}}},
   {"n":6,"id":"period/the-local-dynasties","label":"The local dynasties: Ziyadids, Yu'firids, the first Zaydi imams, Sulayhids and others","long":"In this time houses of this land ruled beside each other: on the plain, in the highlands, at Sa'da and at Aden.","start":818,"end":1174,"src":{"start":{"wikidata":"Q207017","label":"Ziyadid dynasty","note":"The article “Ziyadid dynasty” of the English Wikipedia (revision 1389393141) says that Muhammad ibn Ziyad came to Yemen in 818 with an army of the caliph al-Ma'mun, and won the Tihama in the next year."},"end":{"wikidata":"Q1400207","label":"Turan-Shah","note":"The article “Turan-Shah” of the English Wikipedia (revision 1387314968) says that Turan-Shah set out in 1174 and took Zabid in May of that year."}}},
   {"n":7,"id":"period/ayyubids-and-rasulids","label":"Ayyubids and Rasulids","long":"In this time the Ayyubid princes, and then the sultans of the house of Rasul, ruled the Tihama and the southern highlands.","start":1174,"end":1454,"src":{"start":{"wikidata":"Q1400207","label":"Turan-Shah","note":"The article “Turan-Shah” of the English Wikipedia (revision 1387314968) says that Turan-Shah set out in 1174 and took Zabid in May of that year."},"end":{"wikidata":"Q2342941","label":"Tahirid Sultanate","note":"The article “Tahirid Sultanate” of the English Wikipedia (revision 1391186153) gives 1454 as its first year. Wikidata gives the same year as the last of the Rasulid dynasty (Q2132267)."}}},
   {"n":8,"id":"period/tahirids-the-first-ottoman-rule-the-kathiri-sultans","label":"Tahirids, the first Ottoman rule, the Kathiri sultans","long":"In this time the Tahirid sultans, and then Ottoman governors, ruled much of the west, and the Kathiri sultans ruled in Hadramawt.","start":1454,"end":1636,"src":{"start":{"wikidata":"Q2342941","label":"Tahirid Sultanate","note":"The article “Tahirid Sultanate” of the English Wikipedia (revision 1391186153) gives 1454 as its first year. Wikidata gives the same year as the last of the Rasulid dynasty (Q2132267)."},"end":{"wikidata":"Q85816686","label":"Qasimid State","note":"The article “Qasimid State” of the English Wikipedia (revision 1378720224) says that the Ottomans were expelled completely by 1636."}}},
   {"n":9,"id":"period/the-qasimi-imams-and-the-coffee-ports","label":"The Qasimi imams and the coffee ports","long":"In this time the imams of the house of al-Qasim ruled from the highlands, and ships came to Mokha for coffee.","start":1636,"end":1849,"src":{"start":{"wikidata":"Q85816686","label":"Qasimid State","note":"The article “Qasimid State” of the English Wikipedia (revision 1378720224) says that the Ottomans were expelled completely by 1636."},"end":{"wikidata":"Q3934843","label":"Yemen Eyalet","note":"The article “Yemen Eyalet” of the English Wikipedia (revision 1392650712) says that the Ottoman province was set up again in 1849; the article “Qasimid State” (revision 1378720224) gives 1849 as the last year of that state."}}},
   {"n":10,"id":"period/two-powers","label":"Two powers: the British at Aden, the Ottomans in the highlands","long":"In this time Britain held Aden, and the Ottoman Empire held the Tihama and then Sana'a.","start":1839,"end":1918,"src":{"start":{"wikidata":"Q4682165","label":"Aden Expedition","note":"The article “Aden Expedition” of the English Wikipedia (revision 1370104254) gives 19 January 1839 as the day on which British forces took Aden. The era begins before the one before it ends: until 1849 the imams still ruled in the highlands."},"end":{"wikidata":"Q580188","label":"Kingdom of Yemen","note":"The article “Kingdom of Yemen” of the English Wikipedia (revision 1388340239) gives 30 October 1918 as the day of its independence from the Ottoman Empire."}}},
   {"n":11,"id":"period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south","label":"A kingdom in the north; a colony and protectorates in the south","long":"In this time the imams Yahya and Ahmad ruled a kingdom in the north, and Britain ruled Aden and held protectorates in the south.","start":1918,"end":1967,"src":{"start":{"wikidata":"Q580188","label":"Kingdom of Yemen","note":"The article “Kingdom of Yemen” of the English Wikipedia (revision 1388340239) gives 30 October 1918 as the day of its independence from the Ottoman Empire."},"end":{"wikidata":"Q199841","label":"South Yemen","note":"The article “South Yemen” of the English Wikipedia (revision 1392675371) gives 30 November 1967 as the day of its independence."}}},
   {"n":12,"id":"period/two-republics","label":"Two republics","long":"In this time the north was a republic from 1962 and the south from 1967, each with its own government.","start":1962,"end":1990,"src":{"start":{"wikidata":"Q267584","label":"Yemen Arab Republic","note":"The article “Yemen Arab Republic” of the English Wikipedia (revision 1390201169) gives 26 September 1962 as the day on which officers overthrew the imam. The era begins before the one before it ends: until 30 November 1967 the south was under British rule."},"end":{"wikidata":"Q1139876","label":"Yemeni unification","note":"The article “Yemeni unification” of the English Wikipedia (revision 1382064900) gives 22 May 1990."}}},
   {"n":13,"id":"period/one-republic","label":"One republic","long":"From 22 May 1990 to the present this land is one state, the Republic of Yemen.","start":1990,"end":null,"src":{"start":{"wikidata":"Q1139876","label":"Yemeni unification","note":"The article “Yemeni unification” of the English Wikipedia (revision 1382064900) gives 22 May 1990."}}}
   ```

4. **The other keys of the file,** also final:
   - `first_sure_year` 818. From this year on the limits of the eras are known to the year. The limits before it print with “c.”: the sources give two years, or a tradition.
   - `first_dated_year` 548. The most detailed inscription of king Abraha is dated to 548 CE (the article “Abraha” of the English Wikipedia, revision 1392354026). A bare year before it prints with “c.”. A year of an older inscription that a study dates to the year is written with that study as its source.
   - `first_days` {"1839":[1,19],"1918":[10,30],"1962":[9,26],"1990":[5,22]}: the days of the notes above.
   - `about`: say in it what these three keys mean here and from which source each comes; that the cut into eras is the museum's own; and that three pairs of eras overlap. A record with a year alone goes to the shorter era (`chapterForYear`): 110 BCE to 275 CE to era 3, 1839 to 1848 to era 10, 1962 to 1967 to era 12. Two kinds of record need more than the year: a thing of Saba, Ma'in, Qataban, Hadramawt or Awsan after 110 BCE goes to era 2 by the word of its kingdom (`words`), and a record of the south between 26 September 1962 and 30 November 1967 goes to era 11, by the repair of Y-09.
   - `words`:

   ```json
   [["pala?eolithic|neolithic|bronze age", "period/the-first-people-and-the-first-farmers"], ["sab(ae|e)an|qataban|minae?an|awsan", "period/the-caravan-kingdoms"], ["himyar", "period/himyar"], ["aksumite|axumite|sasanian yemen", "period/rule-from-aksum-and-from-persia"], ["umayyad", "period/the-coming-of-islam-and-the-governors-of-the-caliphs"], ["ziyadid|najahid|sulayhid|zurayid|yu.?firid", "period/the-local-dynasties"], ["ayyubid|rasulid", "period/ayyubids-and-rasulids"], ["tahirid", "period/tahirids-the-first-ottoman-rule-the-kathiri-sultans"], ["qasimid?", "period/the-qasimi-imams-and-the-coffee-ports"], ["mutawakkilite", "period/a-kingdom-in-the-north-a-colony-and-protectorates-in-the-south"], ["yemen arab republic|democratic republic of yemen", "period/two-republics"], ["south arabian", "period/the-caravan-kingdoms", "period/himyar"], ["abbasid", "period/the-coming-of-islam-and-the-governors-of-the-caliphs", "period/the-local-dynasties"], ["ottoman", "period/tahirids-the-first-ottoman-rule-the-kathiri-sultans", "period/two-powers"]]
   ```

   The last three rows name two eras each, so the date of a thing chooses between them.
5. **The slice's era gets its new name.** The slice called it `period/rasulid-sultans`, the concept calls it “Ayyubids and Rasulids”. Change `period/rasulid-sultans` to `period/ayyubids-and-rasulids` in `content/en/story/from-zabid-up-to-taizz.md` (four lines `:: period`) and in `site/check-pages.json` (the families `height-era` and `era`). Rename `content/en/period/rasulid-sultans.md` and its `.cites.json` to the new slug, and take out its first and last sentence, which say when the era begins and ends: Y-16 writes the full text. The slice's pages of one era on one height, such as `/height/tihama/rasulid-sultans/`, are not published again: they are lists that the build makes, the new ones stand at `/height/tihama/ayyubids-and-rasulids/`, and `schema/former.json` takes records only. When the check `addresses` names one of these old lists, write its address into the pull request; no page is made for it.
6. `schema/areas.json`: the eight rows stay, in their order, with their `climb` and `down`. Write `units` as step 8 says. The key `craft` stays with the Tihama, the highlands and Hadramawt alone: the other five have a plain rule (`docs/engineering/03-information-architecture.md`, section 2.0).
7. **`schema/admin.json`: 22 rows of `units`,** one for each governorate and the capital city. Each has `unit` (a short key), `kind` "governorate", `name` (as in the table) and **`record`**, the id of its place record, for example `{"unit":"hudaydah","kind":"governorate","name":"Al Hudaydah Governorate","item":"Q275755","record":"place/al-hudaydah-governorate"}`. `item` is the Q number of the table; every one of the 22 rows has it. It ties the key to its item in Wikidata; the importer of places reads it. The gate of the engine then writes the key on the place (`x.unit`). A `record` that no import has made yet stands there from the beginning: Y-02 makes the 21 others under exactly these ids.

   | `unit` | `name` | `record` | Item | Its height |
   |---|---|---|---|---|
   | `hudaydah` | Al Hudaydah Governorate | `place/al-hudaydah-governorate` | Q275755 | the Tihama |
   | `hajjah` | Hajjah Governorate | `place/hajjah-governorate` | Q328158 | the escarpment |
   | `mahwit` | Al Mahwit Governorate | `place/al-mahwit-governorate` | Q388280 | the escarpment |
   | `raymah` | Raymah Governorate | `place/raymah-governorate` | Q475033 | the escarpment |
   | `saada` | Sa'da Governorate | `place/sada-governorate` | Q275732 | the highlands |
   | `amran` | 'Amran Governorate | `place/amran-governorate` | Q275720 | the highlands |
   | `sanaa` | Sana'a Governorate | `place/sanaa-governorate` | Q388291 | the highlands |
   | `sanaa-city` | the city of Sana'a | `place/sanaa` | Q2471 | the highlands |
   | `dhamar` | Dhamar Governorate | `place/dhamar-governorate` | Q328193 | the highlands |
   | `ibb` | Ibb Governorate | `place/ibb-governorate` | Q388274 | the highlands |
   | `taizz` | Ta'izz Governorate | `place/taizz-governorate` | Q388330 | the highlands |
   | `bayda` | Al Bayda Governorate | `place/al-bayda-governorate` | Q221212 | the highlands |
   | `dali` | Al Dali' Governorate | `place/al-dali-governorate` | Q328187 | the highlands |
   | `aden` | Aden Governorate | `place/aden-governorate` | Q275729 | Aden and its coast |
   | `lahij` | Lahij Governorate | `place/lahij-governorate` | Q388318 | Aden and its coast |
   | `abyan` | Abyan Governorate | `place/abyan-governorate` | Q241774 | Aden and its coast |
   | `marib` | Marib Governorate | `place/marib-governorate` | Q498465 | the desert rim |
   | `jawf` | Al-Jawf Governorate | `place/al-jawf-governorate` | Q328128 | the desert rim |
   | `shabwa` | Shabwa Governorate | `place/shabwa-governorate` | Q328180 | the desert rim |
   | `hadramawt` | Hadramawt Governorate | `place/hadramawt-governorate` | Q241135 | Hadramawt |
   | `mahra` | Al Mahra Governorate | `place/al-mahra-governorate` | Q275752 | Mahra |
   | `socotra` | Socotra Governorate | `place/socotra-governorate` | Q15728745 | the islands |

   The items were read on 26 December 2026 in the articles of the English Wikipedia on each governorate. The article “Governorates of Yemen” (Q331130, revision 1393419118) counts 21 governorates and one municipality.
8. **The height of a governorate** is the last column. It follows the concept, section 5: “the highlands, from Sa'da through Sana'a to Ta'izz”; “the desert rim, with Marib, al-Jawf and Shabwa”. Where the concept is silent, the article on the governorate says where most of it lies; the choice is the museum's own, and `about` of `schema/areas.json` says so. In `units` of `schema/areas.json` stands what the importer of places compares: the item of each governorate (the engine's `contracts/places.md`, section 3.4: “If the item itself is a unit of an area, that is its area. Stop.”). The city of Sana'a has two items there: Q2471, the city, and Q32130189, the municipality, because the old city names both as its parents. **A governorate that lies on two heights is split by its districts in Y-02,** where the harvest gives their items and their metres. The nearest unit wins, so a district that stands under another height leaves its governorate.
9. `schema/holders.json`: these fourteen rows, and no other. The ids of the first ten are those of the engine's `contracts/objects.md`, section 5: the importer of Y-05 stops when one is missing or differs. `url` was read on 26 December 2026 in the item of Wikidata (P856, “official website”).

   | `id` | `label` | `short` | `city`, `country` | `wikidata` | `url` | `source` |
   |---|---|---|---|---|---|---|
   | `holder/metropolitan-museum-of-art` | The Metropolitan Museum of Art | Metropolitan Museum of Art | New York, United States | Q160236 | `https://www.metmuseum.org/` | `source/met` |
   | `holder/walters-art-museum` | The Walters Art Museum | Walters Art Museum | Baltimore, United States | Q210081 | `https://thewalters.org/` | `source/walters` |
   | `holder/cleveland-museum-of-art` | The Cleveland Museum of Art | Cleveland Museum of Art | Cleveland, United States | Q657415 | `https://www.clevelandart.org/` | `source/cleveland` |
   | `holder/art-institute-of-chicago` | Art Institute of Chicago | Art Institute of Chicago | Chicago, United States | Q239303 | `https://www.artic.edu` | `source/aic` |
   | `holder/minneapolis-institute-of-art` | Minneapolis Institute of Art | Minneapolis Institute of Art | Minneapolis, United States | Q1700481 | `http://www.artsmia.org/` | `source/mia` |
   | `holder/cooper-hewitt` | Cooper Hewitt, Smithsonian Design Museum | Cooper Hewitt | New York, United States | Q1129820 | `https://www.cooperhewitt.org/` | `source/smithsonian` |
   | `holder/smithsonian-american-art-museum` | Smithsonian American Art Museum | Smithsonian American Art Museum | Washington, United States | Q1192305 | `http://americanart.si.edu/` | `source/smithsonian` |
   | `holder/national-museum-of-asian-art` | National Museum of Asian Art | National Museum of Asian Art | Washington, United States | Q105749808 | `https://asia.si.edu/` | `source/smithsonian` |
   | `holder/wellcome-collection` | Wellcome Collection | Wellcome Collection | London, United Kingdom | Q7981191 | `http://www.wellcomecollection.org` | `source/wellcome` |
   | `holder/penn-museum` | Penn Museum | Penn Museum | Philadelphia, United States | Q1285902 | `http://www.penn.museum` | `source/penn-museum` |
   | `holder/national-museum-of-yemen` | National Museum of Yemen | National Museum of Yemen | Sana'a, Yemen | Q1837324 | none: the item gives none, so the key is left out | `source/wikidata` |
   | `holder/british-museum` | The British Museum | British Museum | London, United Kingdom | Q6373 | `https://www.britishmuseum.org/` | `source/wikidata` |
   | `holder/louvre` | Musée du Louvre | Louvre | Paris, France | Q19675 | `https://www.louvre.fr/` | `source/wikidata` |
   | `holder/kunsthistorisches-museum` | Kunsthistorisches Museum | Kunsthistorisches Museum | Vienna, Austria | Q95569 | `https://www.khm.at/` | `source/wikidata` |

   The holders of Yemen's inscriptions in London, Paris and Vienna stand here because Y-55 and the inscriptions name them; their items were read on 26 December 2026. The Rijksmuseum and the coin cabinet of Berlin get a row on the day on which an order switches them on (Y-80).
10. `schema/sources.json`: 25 rows, the slice's eight and the seventeen of the table below. `lic` is the class; `terms` is what the holder's own page says. The licence is decided here. The reader of this order's pull request opens the page of each `url` and compares the class; a page that says something else is a question, and until the answer the row has the narrower class.
   - The slice's eight stay. **`source/met-open-access` becomes `source/met`,** the id of the contract; the museum has one id for one source. Change it in `schema/sources.json`, `schema/holders.json`, five lines of `ingest/own-manifest.jsonl` (`source`), `ingest/selected/first.json`, and the marks `{cite:met-open-access …}` of `content/en/story/from-zabid-up-to-taizz.md`; rename `ingest/ledger/met-open-access.jsonl` to `met.jsonl`; let `uv run python .engine/tools/cite/verify.py content/en/story/from-zabid-up-to-taizz.md` write the `.cites.json` again. `data/` follows by the import.
   - The seventeen new rows. The pages of the Walters Art Museum, the Penn Museum and the Smithsonian refused our program on 26 December 2026: their class is that of the engine's `contracts/objects.md`, and they are cited, not fetched again.

   | `id` | `kind` | `label` | `desc` | `lic` | `publisher` | `url` | `terms` |
   |---|---|---|---|---|---|---|---|
   | `source/walters` | `museum-collection` | The Walters Art Museum: open data | The open collection data of the Walters Art Museum | `cc0` | The Walters Art Museum | `https://art.thewalters.org/` | CC0 1.0 |
   | `source/cleveland` | `museum-collection` | The Cleveland Museum of Art: Open Access | The open collection data of the Cleveland Museum of Art | `cc0` | The Cleveland Museum of Art | `https://www.clevelandart.org/open-access` | CC0 1.0 |
   | `source/aic` | `museum-collection` | Art Institute of Chicago: open access | The open collection data of the Art Institute of Chicago | `cc0` | Art Institute of Chicago | `https://www.artic.edu/open-access` | CC0 1.0 |
   | `source/mia` | `museum-collection` | Minneapolis Institute of Art: collection data | The published descriptions of the artworks of the Minneapolis Institute of Art | `cc0` | Minneapolis Institute of Art | `https://github.com/artsmia/collection` | CC0 for the descriptions; pictures are not covered |
   | `source/smithsonian` | `museum-collection` | Smithsonian Open Access | The open collection data of the museums of the Smithsonian Institution | `cc0` | Smithsonian Institution | `https://www.si.edu/openaccess` | CC0 1.0 |
   | `source/wellcome` | `museum-collection` | Wellcome Collection | The catalogue of Wellcome Collection. Each picture keeps its own open licence | `cc0` | Wellcome Collection | `https://wellcomecollection.org/` | CC0 1.0 for the catalogue data |
   | `source/penn-museum` | `museum-collection` | Penn Museum: collections data | The collections data of the Penn Museum, text only | `cc-by` | University of Pennsylvania Museum of Archaeology and Anthropology | `https://www.penn.museum/collections/data.php` | CC BY for the data; no picture |
   | `source/pleiades` | `gazetteer` | Pleiades | A gazetteer of ancient places | `cc-by` | Institute for the Study of the Ancient World and Ancient World Mapping Center | `https://pleiades.stoa.org/` | CC BY 3.0 |
   | `source/al-thurayya` | `gazetteer` | al-Thurayya | A gazetteer of places of the early Islamic world; the museum reads its positions, never its roads or names | `cc-by` | The al-Thurayya Project | `https://althurayya.github.io/` | CC BY 4.0 |
   | `source/wikimedia-commons` | `media-collection` | Wikimedia Commons | The media library of the Wikimedia projects. Each file keeps its own licence and credit | `cc-by-sa` | Wikimedia Foundation | `https://commons.wikimedia.org/` | none: the key `terms` is left out, as in the museums of Egypt and Morocco, because each file has its own licence |
   | `source/nasa` | `media-collection` | NASA: images | Pictures of the Earth from space | `us-gov` | National Aeronautics and Space Administration | `https://www.nasa.gov/nasa-brand-center/images-and-media/` | Generally not subject to copyright in the United States; a picture by a third party is not used |
   | `source/copernicus-dem` | `dataset` | Copernicus DEM GLO-30 | A height model of the land | `copernicus` | European Union and European Space Agency | `https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM` | The licence of Copernicus DEM; the credits of `contracts/maps.md`, section 3.2, letter by letter |
   | `source/esa-worldcover` | `dataset` | ESA WorldCover 2021 | A map of what covers the land | `cc-by` | European Space Agency (ESA) and the ESA WorldCover consortium | `https://esa-worldcover.org/en/data-access` | CC BY 4.0. © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium |
   | `source/openstreetmap` | `dataset` | OpenStreetMap | The free map of the world, made by its contributors | `odbl` | OpenStreetMap contributors | `https://www.openstreetmap.org/copyright` | ODbL 1.0 |
   | `source/natural-earth` | `dataset` | Natural Earth | Coasts, seas, rivers and land at small scales | `pd` | Tom Patterson, Nathaniel Vaughn Kelso and contributors | `https://www.naturalearthdata.com/` | Public domain |
   | `source/geoboundaries` | `dataset` | geoBoundaries | Outlines of countries and their units | `odbl` | William & Mary geoLab | `https://www.geoboundaries.org/` | The files of Yemen (country and 22 units, 2017) come from OpenStreetMap: ODbL 1.0. The file of the districts (2021) is CC BY 3.0 IGO |
   | `source/hdx` | `dataset` | Humanitarian Data Exchange | Open data on lands and people, gathered by the UN's office for humanitarian affairs | `link-only` | UN Office for the Coordination of Humanitarian Affairs | `https://data.humdata.org/` | Each set has its own licence. Facts and links alone; a set under “CC BY-IGO” without a version is not copied |

   Books, articles and inscriptions get their records from Y-08.
11. **`main` has published two old addresses.** After the import of step 16, not before it, because the import writes rows of its own, open `schema/former.json`. The import has written both keys with the class alone as the value: `"period/rasulid-sultans": "period"` and `"source/met-open-access": "source"`. **Set both to these values,** and add a key that is missing: `{"about":"Former addresses of this museum, and the record that took the place of each.","former":{"period/rasulid-sultans":"period/ayyubids-and-rasulids","source/met-open-access":"source/met"},"gone":{}}`. With the class alone an old address leads to a list and not to its page.
12. **Write the lists that the importers read, in the shape of the code.**
   - `schema/states.json`: `about` and five empty lists, `line`, `dynasties`, `eras`, `others`, `out`. Y-04 fills them.
   - `schema/caution.json`: this file leaves people **out**; it flags nobody. Three patterns are needed, because a missing one matches everybody. This museum leaves nobody out by a word: `{"about":"This museum leaves no person and no event out by the words of a description. “(?!)” matches nothing.","keep":[],"person_desc":"(?!)","person_occupation":"(?!)","event_desc":"(?!)"}`.
   - `schema/first-rank.json`: `about`, and `person`, `event`, `monument` as empty lists; `schema/picture-links.json`: `about`, `not` [], `lead` [], `add` [], `none` []. Y-04 and Y-06 fill them.
13. **One question for the engine.** The note of an area in `data/area/schema-00.jsonl` comes from `tools/ingest/base.ts`. Look whether it calls an area “a natural and historical region, not an administrative one”: here that is right, because a height is a step of the land. Leave it.
14. **Send one message to `ground-work`** with the list “What the orders of Yemen need” of this folder's README, as “Ask the ground work” says. The harvest has not begun, so the list says what to gather and why. Do not name a download address that you did not open.
15. **The place of the tension cards.** On 26 December 2026 a card stands only on a framed page whose record names it in `x.tensions` (`site/templates/record.ts`, functions `tensions` and `recordPage`). A record that an importer makes cannot carry that key, and a page without a frame shows no card. So make `site/data/pages.json`: `{"about":"The choices of single pages that are fixed in the museum's own data: the tension cards that stand on a page, and the pairs of the stair.","cards":{},"between":[]}`. Let `tensions` read `cards[<id of the record>]` beside `x.tensions`, each card once, and let `recordPage` print them also when the record has no frame: the same block, `terrace('tensions', t('frame.tensions'), cardsHtml)`, straight after the text of the page. The condition stays that both readers have passed a card (`openTensions`). The finished page `topic/rasulid-sultans-and-the-schools-of-zabid` looks as before.
16. Run the step `base`: `node .engine/bin/museum.ts ingest --plan`, then `node .engine/bin/museum.ts ingest --on <today>`. Look for the flags of the thirteen sultans: an import that flags a Rasulid as a member of the Prophet's household is a fault to report, not to commit. Now set the two values of step 11. Then `node .engine/bin/museum.ts private:check --on <today>`, `npm run check`, `npm run build`, `node .engine/bin/museum.ts addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No text of an era, here or later, begins with “The era”.
- No year is written without its source in `src`. The step `base` writes “c.” for each limit before `first_sure_year`.
- The label of an era is that of the concept, letter by letter. The slug is the one written here: it has no year in it.
- The text of each era and its records belong to Y-10 to Y-19c. Until then an era page says “no record yet” beside each height.
- The names of the governorates give no opinion on who holds them.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a source that you open states another year than the `note` that names it: write both into the question, and leave the year of this order;
- the engine cannot be fetched (README, “The engine”).

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py base` | 13 eras in order, the last without an end, each touching the next but for the overlaps 2/3, 9/10 and 11/12; 22 governorates, each with its `record`; at least 14 holders and 25 sources, and the `source` of each holder has its row; five lists in `schema/states.json`; three patterns that match nothing; 20 of 20 own files |
| `wc -l data/period/schema-00.jsonl data/area/schema-00.jsonl data/source/schema-00.jsonl` | 13, 8 and 25 lines |
| `grep -rl --exclude-dir=reports -e met-open-access -e period/rasulid-sultans schema ingest content data site/check-pages.json` | `schema/former.json` and nothing else. The reports of an import in `ingest/reports/` name old ids by right |
| `node .engine/bin/museum.ts check addresses` | passes |
| `grep -c 'pages.json' site/templates/record.ts`, and `python3 -I -c "import json;print(sorted(json.load(open('site/data/pages.json'))))"` | 1 or more; `['about', 'between', 'cards']`. With a trial row for `place/zabid` in `cards` the card of the slice stands on `/place/zabid/`; the row is taken out again |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |
| `grep -o 'href="/era/[a-z-]*/"' dist/era/index.html` piped to `sort -u` and `wc -l` | 13 |

## Hand back

“Hand back, in every order” of this folder's README. Also: the text of the message of step 14.
