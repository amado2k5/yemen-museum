# Y-04 · States, rulers, persons, events and works

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-03; E-03; the harvest as far as “What stands, and what does not yet” of the README says; the manifest lines for `index/` |
| May run beside | Y-09a, and Y-08; both write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet |
| Size | estimated: 5,000 to 30,000 records, from `contracts/wikidata.md`, with `max_records` 80000; 33 states and dynasties in `line`, `dynasties` and `others`, counted from the lists of step 2, and 10 states with another home, from step 6 |
| Second reader | yes: the whole join report, the dropped names, and a sample of 200 persons against their items |

## Goal

The museum knows who ruled each part of this land, north and south, who lived here, what happened and what was written, with dates and relations. A visitor can walk from a ruler to a city, a father, a building or a book.

## Read

- The engine's `contracts/wikidata.md`, whole; `docs/engineering/03-data-and-ingest.md`, sections 6a and 7; `tools/ingest/lib/states.ts` and `tools/ingest/lib/leftout.ts`: the shapes of `schema/states.json` and `schema/caution.json`.
- `docs/engineering/05-editorial-frames.md`, sections 2, 3 and 6: which events and persons stand under a frame or have no record.
- “Run an import” and “Records by hand” of this folder's README.

## Inputs

- What stands on 27 December 2026: `index/wikidata/compact.jsonl.gz` with 100,970 items, and `index/must-not-miss/` with 66 states and dynasties, 910 rows of rulers under 12 states, 1,431 people, 117 events and 46 works. The importer waits for the manifest lines of `index/`; every setting of steps 2 to 10 can be written before.
- **The rulers are thin.** Of the 910 rows, 767 stand under Yemen Q805, and most of them are members of parliament and ministers, no rulers: the office decides, as step 7 says. The Rasulids have **one**. So the Rasulid sultans come from the slice, which has 13 of them from al-Khazraji's history in the free translation of Redhouse, *The Pearl-Strings* (`source/redhouse-pearl-strings-1906`), until the data grow; no sultan is added from memory.
- **Some officials since 2015** stand in the extract by office and dates. The engine leaves out whom it must by its private lists. No order, table, question or report names one, or says that one is missing.
- `ingest/selected/shared.json`, `ingest/wikidata.json` and two steps of `ingest/order.json` are written here too.
- Schema files to write: `schema/rulers.json`, `schema/states.json`, `schema/wikidata-types.json`, `schema/values.json`, `schema/names-guard.json`, `schema/living.json`, `schema/first-rank.json`, `schema/own-voice.json`, and rows of `schema/record-fixes.json`.
- Record classes made: `state`, `person`, `event`, `work`, `group`, `monument`, `holder`. Example of a person, `data/person/selected-first-00.jsonl`: `person/al-muzaffar-yusuf-i` with `["ruler_of","state/rasulids",{"from":1250,"to":1295}]`; of a state, `state/rasulids` in `data/state/selected-first-00.jsonl`; of a work, `work/the-pearl-strings` in `data/work/selected-first-00.jsonl`.
- The slice has no example of the classes `event`, `group` and `monument`. See the engine's `docs/engineering/02-architecture.md`, section 5, and its made-up records in `fixture/data/event/test-00.jsonl`, `fixture/data/group/test-00.jsonl` and `fixture/data/monument/test-00.jsonl`.
- Not to be touched: records with `own: "im"`.

## Steps

1. `node .engine/bin/museum.ts private:check`. An import without the lists stops.
2. **`schema/states.json`: every state, dynasty and era of the harvest stands in one of five lists.** `line`, `dynasties` and `eras` have rows `[record id, Q number, label]`; `others` has rows `[record id, Q number, label, what ties it to this land]`; `out` has rows `[Q number, label, reason]`. A label is the label of the item, letter by letter, or the run stops. There are no years in the file: they come from the item. The record id is that of “Shared subjects” of this folder's README for each state that stands there; for the others it is `state/` and the English label in small letters with hyphens. The page of a state of that table has the label of the table: a row of `labels` in `schema/record-fixes.json`, with the item's label kept among its names. The items below were read on 26 December 2026 in the articles of the English Wikipedia.
   - The labels, letter by letter as the extract of 26 December 2026 has them: Q289577 “Himyarite kingdom”, Q60789097 “Sasanian Yemen”, Q2132267 “Rasulid dynasty”, Q3934843 “Yemen eyalet”, Q85816686 “Yemeni Zaidi State”, Q805 “Yemen”; Q207017 “Ziyadid dynasty”, Q614141 “Yufirids”, Q5261548 “Rassid dynasty”, Q1411866 “Najahids”, Q2364248 “Sulayhid dynasty”, Q230385 “Zurayids”, Q1884830 “Mahdids”, Q180114 “Ayyubid dynasty”, Q2342941 “Tahirid Sultanate”, Q1296908 “Kathiri Sultanate”; Q216068 “Sheba”, Q1177379 “Minaeans”, Q748595 “Qataban”, Q369778 “Kingdom of Hadhramaut”, Q777779 “Kingdom of Awsan”, Q404774 “Sultanate of Lahej”, Q202775 “Qu'aiti Sultanate”, Q1885093 “Mahra Sultanate”, Q784972 “Yemen Vilayet”, Q1865132 “Aden Protectorate”, Q49910 “Colony of Aden”, Q834486 “Federation of South Arabia”, Q1517772 “Protectorate of South Arabia”, Q580188 “Kingdom of Yemen”, Q267584 “Yemen Arab Republic”, Q199841 “South Yemen”.
   - `line`, the states that ruled the greater part of the land, in this order: Himyar Q289577; Sasanian Yemen Q60789097; the Rasulid dynasty Q2132267; the Yemen Eyalet Q3934843; the Qasimid State Q85816686; Yemen Q805.
   - `dynasties`: the Ziyadids Q207017, Yu'firids Q614141, the imams of the Rassid line Q5261548, Najahids Q1411866, Sulayhids Q2364248, Zurayids Q230385, Hamdanids of Sana'a Q1573264 (not in the extract: no row until it comes, and one row in `docs/work-orders/QUESTIONS.md`), Mahdids Q1884830, Ayyubids Q180114, Tahirids Q2342941, Kathiri Q1296908.
   - `eras`: empty.
   - `others`, with the tie: Saba Q216068 (Marib was its seat), Ma'in Q1177379 (its towns lie in al-Jawf), Qataban Q748595 (Timna was its seat), Hadramawt Q369778 (Shabwa was its seat), Awsan Q777779 (it lay south of Qataban); the Sultanate of Lahej Q404774, the Qu'aiti Sultanate Q202775, the Mahra Sultanate Q1885093; the Yemen Vilayet Q784972, the Aden Protectorate Q1865132, the Colony of Aden Q49910, the Federation of South Arabia Q834486, the Protectorate of South Arabia Q1517772; the Kingdom of Yemen Q580188, the Yemen Arab Republic Q267584, South Yemen Q199841. Each tie is a sentence that the item or its article states; one that you cannot read there is a question.
   - **The list of 66 states names 40 more.** Into `others`, each with the label of its item, and with a tie that you read: the 22 small states of the south that ended by 1967: Q6415938, Q2485209, Q2121839, Q20804591, Q758709, Q1367119, Q1641428, Q2121850, Q11910203, Q739722, Q1897800, Q13375062, Q751372, Q65051443, Q182279, Q925899, Q1172593, Q1295806, Q1897860, Q2121845, Q3133774, Q11917803; the State of Aden Q2378381; the United Arab States Q856843, which the kingdom joined in 1958. Into `out`: the Jabrids Q4116181 (a dynasty of eastern Arabia), “North Yemen” Q1998401 (a general word, no state), al-Jund Q16125570 (a province), the Sabaeans Q940785 (a people), a family Q4837039, and eleven tribes and alliances of tribes: Q3443999, Q3827597, Q3913315, Q4702204, Q4849435, Q11929792, Q11950414, Q16822366, Q20391324, Q29513482, Q20401934.
   - The two republics, and the kingdom beside the colony, stand in the same list with ties of the same form: neither is the main one.
   - `out`: a tribe (“a tribe, no state”), a family (“a family, no state”), and every item that the plan names and that is none of these, with the reason in words. A tribe with an article of its own may be a `group`.
3. **The flag `contested` comes from two lists,** `contested` of `ingest/places.json` for places and `contested` of `ingest/wikidata.json` for persons, events and all others with rows `["Q…","label as it stands in the data","reason"]`. A row whose item is not in the extract stops the run, so it is left out: today these are Q17071035, Q113016, Q12404940, Q1265281, Q159888 and Q28109130, whose records are made by hand, with the flag, in Y-50a, Y-51 and Y-54a. `schema/caution.json` flags nobody: it stays as Y-01 wrote it. A flagged record has no page until its frame is written and read. The rule: every event, person and state that section 2 of the frames names, and every event of the harvest that lies in the war since 2014, in Sa'da from 2004 to 2010, in 2011, or that is an attack or a strike since 1998. At least these rows, each with the row of the frames as its reason:
   - the war of 1994 Q2461485; January 1986 in the south Q1276892; the union of 1990 Q1139876; the war of 1962 to 1970 Q521199; the war and the treaty of 1934 Q1367731; the treaty of 2000 Q17071035; the Hanish conflict of 1995 Q2503180;
   - the airlift of 1949 and 1950 Q113016; the exile to Mawza Q12404940; slavery in Yemen Q20983979; the taking of Aden in 1839 Q4682165;
   - the Queen of Saba Q159888; the year of the Elephant Q1265281; the People of the Ditch Q28109130; the grave of Hud Q107018348; the leaves of the Great Mosque Q2710443.
   The dam of Marib Q2303666, the Great Mosque of Sana'a Q2548705 and the old city of Sana'a Q1650596 are not flagged: their pages tell the building, and link to the frame. The heads of the two republics keep their pages with their offices and years.
4. **Who has no record.** The engine leaves out whom it must, by its hard block and its private lists. No order adds a person to `leave_out` of `ingest/wikidata.json`, and none writes down that somebody is missing (“Nobody can read who was left out” of this folder's README). **One row stands in `leave_out`, and it is no person:** the item Q287219 has as its English label the older name of the Muhamasheen, which the frames leave to others. It would become a title and an address. Its reason is “made by hand in Y-30a under the community's own name”. A scholar, a poet or a judge keeps a record from their own work (section 6 of the frames).
5. **One person, one record.** The 13 sultans of the slice have no item in `ingest/selected/first.json`, and the importer would make them twice. Before the plan, add `ext.wikidata` with its line to each row whose item the extract holds: al-Muzaffar Yusuf I is Q20394105, al-Ashraf Umar II is Q16123878; the others are found by name, father and years of rule. A sultan without an item stays as he is.
6. **States that have another home.** Write `ingest/selected/shared.json` with the step `{ "name": "shared", "run": "selected", "stage": "library", "list": "shared" }`. Each row has `id`, `kind`, `label`, `desc`, `own`, `ext.wikidata` with its line, `src`, and a `tie` that was read in a source; no year is typed, it comes from the item. Such a record is short: its account belongs to its home, and no order of this folder writes one. If the harvest holds the item, the state stands in `others` too (the Ayyubids in `dynasties`), under the same id, so that both make one record.

   | `id` | `kind` | `label` | Item | `own` | `desc` | `tie`, to be read in a source |
   |---|---|---|---|---|---|---|
   | `state/abbasid-caliphate` | `caliphate` | Abbasid Caliphate | Q12536 | `iraq` | A caliphate with its seat at Baghdad and, for a time, at Samarra | Its caliphs sent governors to Yemen. |
   | `state/ayyubids` | `dynasty` | Ayyubids | Q180114 | `egypt` | A dynasty with its seat at Cairo | An Ayyubid prince took Zabid in 1174. |
   | `state/fatimid-caliphate` | `caliphate` | Fatimid Caliphate | Q160307 | `egypt` | A caliphate with its seat at Cairo | The Sulayhids of Yemen acknowledged its caliphs. |
   | `state/muhammad-ali-dynasty` | `dynasty` | Muhammad 'Ali dynasty | Q142913 | `egypt` | A dynasty that ruled Egypt from Cairo | Its troops held ports of the Tihama in the nineteenth century. |
   | `state/ottoman-empire` | `empire` | Ottoman Empire | Q12560 | `turkey` | An empire with its seat at Bursa, Edirne and then Istanbul | It ruled provinces in Yemen. |
   | `state/parthian-empire` | `empire` | Parthian Empire | Q1986139 | `iraq` | An empire with its winter seat at Ctesiphon | Boats from a harbour of Persia sailed to this coast (the Periplus of the Erythraean Sea, chapter 36). |
   | `state/rashidun-caliphate` | `caliphate` | Rashidun Caliphate | Q12490507 | `im` | The first caliphate, with its seat at Medina | Its caliphs sent governors to Yemen. |
   | `state/sasanian-empire` | `empire` | Sasanian Empire | Q83891 | `iraq` | An empire with its seat at Ctesiphon | An army from Persia took Yemen in the sixth century. |
   | `state/umayyad-caliphate` | `caliphate` | Umayyad Caliphate | Q8575586 | `syria` | A caliphate with its seat at Damascus | Its caliphs sent governors to Yemen. |
   | `state/achaemenid-empire` | `empire` | Achaemenid Empire | Q389688 | no key: the registry gives no home | An empire of kings of Persia | A Minaean inscription at Baraqish speaks of a war between the Medes and Egypt. |

   A tie that no source says in this or another form is left out, and the record with it: a row in `docs/work-orders/QUESTIONS.md` names the state. The second reader checks each tie. `state/rasulids` and the eleven other states of this museum's own home come from step 2, without `own`.
7. **The other schema files.** For each, the rule by which a row comes in, and who checks it. The second reader reads every row.
   - **`schema/rulers.json`,** all keys of the slice's file stay. The office that means rule is that of the head of the state or of the dynasty that stands in `line`, `dynasties` or `others`, and nobody else's: no prime minister, no vizier, no governor of a province, no heir. `offices`, rows `{ "id", "wikidata", "label" }`, `label` as in the item: `topic/president-of-yemen` Q878256; `topic/president-of-yemen-arab-republic` Q865728; `topic/president-of-south-yemen` Q42385516; `topic/king-of-mutawakkilite-kingdom-of-yemen` Q26037668; `topic/imam-of-yemen` Q1042069; `topic/mukarrib` Q661860. `generic_offices`: "king", "sultan", "Emir", "caliph": each counts only where the statement names its state (P1001) and that state stands in `jurisdictions`. `jurisdictions`, rows `{ "id", "wikidata", "label" }`: every state of `line`, `dynasties` and `others`. `ruler_of` and `houses`: the ids of the same states, less those with `own`. `about_dates`: `{"qualifier":"P1480","values":[{"wikidata":"Q5727902","label":"circa"}]}`. `words`: "king", "sultan", "imam", "mukarrib". `consort`: "queen consort". `doubt`, `office_facts`, `reigns`: empty. No row is made of an officer of a state of today who is no head of it. `exclude`: a row with its reason for each statement that names a person **who has a record** and only claimed the office; a source says so. No office was found for the kings of Himyar and Saba and the sultans of the dynasties: they join by `ruler_of` from the item's own statements, or they have no rule: the pull request gives their number.
   - **`schema/values.json`,** the lists `occupation`, `office` and `title`: every value that the plan lists as new goes into `known`, into `as` (another word for it) or into `out`, with the reason. A value that is a charge, a crime or a judgment, and one that names a side in a war of today, goes into `out`.
   - **`schema/names-guard.json`:** `salt` "yemen" stays. A word that the plan holds back is made a hash with `node .engine/tools/ingest/names-guard.ts <word>`, under `insults` or `slurs`; a name that is right goes into `reviewed`, a wrong one into `wrong`. No word stands there in the clear.
   - **`skip` gets the type “family” Q8436** (six items). One of them, Q863493, has an English label that a vandal wrote. **No row anywhere repeats that label:** not in `schema/record-fixes.json`, whose rows of `labels` must repeat it, nor in a report, a question or a message. The skip by its type is enough, and nothing else is written for the item. The house of a dynasty is not touched by this: its type is another.
   - **`schema/wikidata-types.json`:** rows `[Q, label, class, kind]` for each type that the plan names and that the engine's file lacks. A type that is no class of the museum goes into `skip`, a single item into `named`, `out` or `same`, each with its reason.
   - `schema/living.json`: see step 10. `schema/first-rank.json`: step 8.
8. `schema/first-rank.json`: `person`, `event` and `monument` get the slug of every person, event and monument that stands under “Names that must have a page” in Y-10 to Y-19c and whose item has 25 sitelinks or more in `index/wikidata/compact.jsonl.gz` (22 of the 1,431 people of the check list have so many). The engine gives importance 1 to these alone. For each write a row in the list `none` of `schema/picture-links.json`, `{"id":"person/…","why":"No picture is imported yet; order Y-06 brings the pictures."}`, until Y-06 has its picture.
9. Write `ingest/wikidata.json`: `v` 1; `max_records` 80000; `aliases` {"en":8,"other":4}; `imp` [40,10]; `person_needs` ["enwiki","arwiki","office"]; `living_needs` ["must-not-miss","imp-1","imp-2"]; `patterns` true; `keep` empty; `leave_out` as step 4 says; `contested` with the rows of step 3.
10. `schema/living.json`: `born_from` 1916, as the other museums have it: who was born from that year on and has no year of death may be living.
11. Add the step `wikidata` after `im`. Plan, read, import, as “Run an import” says.
12. Read `ingest/reports/joins.md` whole, and the list “the test of must-not-miss” of `ingest/reports/wikidata.md`. Write `docs/work-orders/proof/Y-04-must-not-miss.md`: one row for each entry of the lists **that has a record**, with that record. All others are one count for each list, without a name, a number or a reason; states and works that are missing may be named in `docs/work-orders/QUESTIONS.md`. The sample of the second reader goes into `docs/work-orders/proof/Y-04-reader.md`.
13. **`schema/own-voice.json`, before the plan is run,** by “Settled names that hold a refused word” of this folder's README. This museum surely needs one name, the front that became the government in 1967:

    ```json
    { "names": [
      { "name": "National Liberation Front", "why": "The official name of the front that fought in the south from 1963 and became the government in 1967." }
    ] }
    ```

    Two more come in when the import brings a record with that label, letter by letter as the item has it: “Front for the Liberation of Occupied South Yemen”, the other front of those years, and the official name of the public holiday of 26 September. After the import `node .engine/tools/check/own-voice.ts` writes `reports/own-voice-labels.md`: each label in it becomes a settled name with its reason, or gets plain words by a row of `labels` in `schema/record-fixes.json`. The item Q8046810 becomes “The killing of Imam Yahya and the fight over his succession, 1948”. The file is empty of rows at the end.
14. Second reader, then repair, then the end of “Run an import”.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- An event of the kinds `massacre`, `expulsion`, `famine` or `persecution` has a record and no text until its frame's order writes it.
- The label of an event uses the museum's words from the frames: “the war of 1994 between the forces of the north and of the south”, “the airlift of 1949 and 1950”. A word that a row leaves to others never stands in a label.
- “Zaydi”, “Shafi'i” and the names of families are never the name of a side in a modern war.
- Relations of kin of persons who may be living are dropped.
- An import that flags a Rasulid as a member of the Prophet's household is a fault to report, not to commit.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- two rulers hold one office in the same years and both statements have a source;
- an item is a party that the hard block covers: write the number of the entry that the engine's check prints, not the name and not the item;
- a state of the harvest stands in no list and you cannot read what it is.

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-04-must-not-miss.md 1` | one row for each entry of the lists of `index/must-not-miss/` that has a record: Q number, label, class, and last the record; 0 open. Under the table one line for each list: how many entries it has, and how many have no record |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-04-reader.md 200` | 200 rows, 0 open; every fault is repaired in the settings |
| `python3 -I docs/work-orders/proof.py shared state` | 22 states of “Shared subjects”, each there under its id and with its `own`; a missing one has its row in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py contested` | 0 records of the two lists without the flag |
| `grep -h -o '"label":"al-Muzaffar Yusuf[^"]*"' data/person/*.jsonl` piped to `sort` and `uniq -c` | each of the two sultans of this name once |
| `node .engine/tools/check/own-voice.ts` | writes `reports/own-voice-labels.md` with no label that waits |
| `grep -c Q863493 ingest/wikidata.json schema/*.json ingest/reports/*` | 0 in each file |
| `node .engine/bin/museum.ts private:check` | 0 |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |
| `node .engine/bin/museum.ts graph:plan` | at most 144,500 nodes and 289,000 relations (85% of the limits) |

## Hand back

“Hand back, in every order” of this folder's README. Also: records by class; what the name guard and the odd-facts pass dropped, as numbers and nothing more; the one number of the private lists.
