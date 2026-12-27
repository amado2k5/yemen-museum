# Y-04 · States, rulers, persons, events and works

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-03; E-03; the engine command `museum private:check` (an engine pull request that was not merged on 26 December 2026); the country's state is GROWING or FINAL; the manifest lines for `index/` |
| May run beside | Y-08; both write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet |
| Size | estimated: 5,000 to 30,000 records, from `contracts/wikidata.md`, with `max_records` 80000; 41 states and dynasties, counted from the table of step 2 |
| Second reader | yes: the whole join report, the dropped names, and a sample of 200 persons against their items |

## Goal

The museum knows who ruled each part of this land, north and south, who lived here, what happened and what was written, with dates and relations. A visitor can walk from a ruler to a city, a father, a building or a book.

## Read

- The engine's `contracts/wikidata.md`, whole; `docs/engineering/03-data-and-ingest.md`, sections 6a and 7; `tools/ingest/lib/states.ts` and `tools/ingest/lib/leftout.ts`: the shapes of `schema/states.json` and `schema/caution.json`.
- `docs/engineering/05-editorial-frames.md`, sections 2, 3 and 6: which events and persons stand under a frame or have no record.
- “Run an import” and “Records by hand” of this folder's README.

## Inputs

- No path of the harvest of Yemen existed on 26 December 2026, so no count stands here. Step 1 counts with “Count the harvest” of this folder's README; the sizes of the check lists stand in `index/must-not-miss/summary.json`.
- Schema files to write: `schema/rulers.json`, `schema/states.json`, `schema/wikidata-types.json`, `schema/values.json`, `schema/names-guard.json`, `schema/living.json`, `schema/first-rank.json`.
- Record classes made: `state`, `person`, `event`, `work`, `group`, `monument`, `holder`. Example of a person, `data/person/selected-first-00.jsonl`: `person/al-muzaffar-yusuf-i` with `["ruler_of","state/rasulids",{"from":1250,"to":1295}]`; of a state, `state/rasulids` in `data/state/selected-first-00.jsonl`; of a work, `work/the-pearl-strings` in `data/work/selected-first-00.jsonl`.
- The slice has no example of the classes `event`, `group` and `monument`. See the engine's `docs/engineering/02-architecture.md`, section 5, and its made-up records in `fixture/data/event/test-00.jsonl`, `fixture/data/group/test-00.jsonl` and `fixture/data/monument/test-00.jsonl`.
- Not to be touched: records with `own: "im"`.

## Steps

1. `node .engine/bin/museum.ts private:check`. An import without the lists stops.
2. **`schema/states.json`: every state, dynasty and era of the harvest stands in one of five lists.** `line`, `dynasties` and `eras` have rows `[record id, Q number, label]`; `others` has rows `[record id, Q number, label, what ties it to this land]`; `out` has rows `[Q number, label, reason]`. A label is the label of the item, letter by letter, or the run stops. There are no years in the file: they come from the item. The record id is `state/` and the English label in small letters with hyphens; the slice's `state/rasulids` stays. The items below were read on 26 December 2026 in the articles of the English Wikipedia.
   - `line`, the states that ruled the greater part of the land, in this order: Himyar Q289577; Sasanian Yemen Q60789097; the Rasulid dynasty Q2132267; the Yemen Eyalet Q3934843; the Qasimid State Q85816686; Yemen Q805.
   - `dynasties`: the Ziyadids Q207017, Yu'firids Q614141, the imams of the Rassid line Q5261548, Najahids Q1411866, Sulayhids Q2364248, Zurayids Q230385, Hamdanids of Sana'a Q1573264, Mahdids Q1884830, Ayyubids Q180114, Tahirids Q2342941, Kathiri Q1296908.
   - `eras`: empty.
   - `others`, with the tie: Saba Q216068 (Marib was its seat), Ma'in Q1177379 (its towns lie in al-Jawf), Qataban Q748595 (Timna was its seat), Hadramawt Q369778 (Shabwa was its seat), Awsan Q777779 (it lay south of Qataban); the Sultanate of Lahej Q404774, the Qu'aiti Sultanate Q202775, the Mahra Sultanate Q1885093; the Yemen Vilayet Q784972, the Aden Protectorate Q1865132, the Colony of Aden Q49910, the Federation of South Arabia Q834486, the Protectorate of South Arabia Q1517772; the Kingdom of Yemen Q580188, the Yemen Arab Republic Q267584, South Yemen Q199841. Each tie is a sentence that the item or its article states; one that you cannot read there is a question.
   - The two republics, and the kingdom beside the colony, stand in the same list with ties of the same form: neither is the main one.
   - `out`: a tribe (“a tribe, no state”), a family (“a family, no state”), and every item that the plan names and that is none of these, with the reason in words. A tribe with an article of its own may be a `group`.
3. **The flag `contested` comes from two lists,** `contested` of `ingest/places.json` for places and `contested` of `ingest/wikidata.json` for persons, events and all others (it comes with E-03), with rows `["Q…","label as it stands in the data","reason"]`. `schema/caution.json` flags nobody: it stays as Y-01 wrote it. A flagged record has no page until its frame is written and read. The rule: every event, person and state that section 2 of the frames names, and every event of the harvest that lies in the war since 2014, in Sa'da from 2004 to 2010, in 2011, or that is an attack or a strike since 1998. At least these rows, each with the row of the frames as its reason:
   - the war of 1994 Q2461485; January 1986 in the south Q1276892; the union of 1990 Q1139876; the war of 1962 to 1970 Q521199; the war and the treaty of 1934 Q1367731; the treaty of 2000 Q17071035; the Hanish conflict of 1995 Q2503180;
   - the airlift of 1949 and 1950 Q113016; the exile to Mawza Q12404940; slavery in Yemen Q20983979; the taking of Aden in 1839 Q4682165;
   - the Queen of Saba Q159888; the year of the Elephant Q1265281; the People of the Ditch Q28109130; the grave of Hud Q107018348; the leaves of the Great Mosque Q2710443.
   The dam of Marib Q2303666, the Great Mosque of Sana'a Q2548705 and the old city of Sana'a Q1650596 are not flagged: their pages tell the building, and link to the frame. The heads of the two republics keep their pages with their offices and years.
4. **Persons of the present time.** A person known only as a member or leader of an organisation that the hard block covers has no record: `leave_out` of `ingest/wikidata.json` gets a row with the Q number and the reason “see the hard block”, and no name of the organisation. **One row more:** the item Q287219 has as its English label the older name of the Muhamasheen, which the frames leave to others. It would become a title and an address. Leave it out, with the reason “made by hand in Y-30a under the community's own name”. A scholar, a poet or a judge from the same families keeps a record from their own work (section 6 of the frames).
5. **One person, one record.** The 13 sultans of the slice have no item in `ingest/selected/first.json`, and the importer would make them twice. Before the plan, add `ext.wikidata` with its line to each row whose item the extract holds: al-Muzaffar Yusuf I is Q20394105, al-Ashraf Umar II is Q16123878; the others are found by name, father and years of rule. A sultan without an item stays as he is.
6. `schema/first-rank.json`: `person`, `event` and `monument` get the slug of every person, event and monument that stands under “Names that must have a page” in Y-10 to Y-19c and whose item has 25 sitelinks or more in `index/wikidata/compact.jsonl.gz`. The engine gives importance 1 to these alone. For each write the entry under `none` of `schema/picture-links.json`, `why` “No picture is imported yet; order Y-06 brings the pictures.”, until Y-06 has its picture.
7. Write `ingest/wikidata.json`: `v` 1; `max_records` 80000; `aliases` {"en":8,"other":4}; `imp` [40,10]; `person_needs` ["enwiki","arwiki","office"]; `living_needs` ["must-not-miss","imp-1","imp-2"]; `patterns` true; `keep` empty; `leave_out` as step 4 says; `contested` with the rows of step 3.
8. `schema/living.json`: `born_from` 1916, as the other museums have it: who was born from that year on and has no year of death may be living.
9. Add the step `wikidata` after `im`. Plan, read, import, as “Run an import” says.
10. Read `ingest/reports/joins.md` whole, and the list “the test of must-not-miss” of `ingest/reports/wikidata.md`. Write `docs/work-orders/proof/Y-04-must-not-miss.md`: each state, person, event and work of the lists with its record, or the reason why it has none. The sample of the second reader goes into `docs/work-orders/proof/Y-04-reader.md`.
11. Second reader, then repair, then the end of “Run an import”.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- An event of the kinds `massacre`, `expulsion`, `famine` or `persecution` has a record and no text until its frame's order writes it.
- The label of an event uses the museum's words from the frames: “the war of 1994 between the forces of the north and of the south”, “the airlift of 1949 and 1950”. A word that a row leaves to others never stands in a label.
- “Zaydi”, “Shafi'i” and the names of families are never the name of a side in a modern war.
- Relations of kin of persons who may be living are dropped.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- two rulers hold one office in the same years and both statements have a source;
- an item is a party that the hard block covers: write its number, not its name;
- a state of the harvest stands in no list and you cannot read what it is.

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-04-must-not-miss.md 500` | one row for each state, person, event and work of the lists of `index/must-not-miss/`: Q number, label, class, and last the record or the reason; 0 open |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-04-reader.md 200` | 200 rows, 0 open; every fault is repaired in the settings |
| `python3 -I docs/work-orders/proof.py contested` | 0 records of the two lists without the flag; each row without a record is named in the pull request |
| `grep -h -o '"label":"al-Muzaffar Yusuf[^"]*"' data/person/*.jsonl` piped to `sort` and `uniq -c` | each of the two sultans of this name once |
| `node .engine/bin/museum.ts private:check` | 0 |
| `npm run check`, `npm run build`, `npm run check:built` | all pass |
| `node .engine/bin/museum.ts graph:plan` | at most 144,500 nodes and 289,000 relations (85% of the limits) |

## Hand back

“Hand back, in every order” of this folder's README. Also: records by class; what the name guard and the odd-facts pass dropped, as numbers; the one number of the private lists.
