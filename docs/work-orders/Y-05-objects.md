# Y-05 · Objects from the open collections

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-04; E-13; the harvest as far as “What stands, and what does not yet” of the README says |
| May run beside | Y-09a, and Y-08; both write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet |
| Size | estimated: 150 to 1,000 records, from the numbers of the sister museum of Pakistan (500 to 1,000). The slice has four objects of the Metropolitan Museum; step 1 counts the rest |
| Second reader | yes: 100 objects chosen as every n-th, each against its holder's page; every sentence about where an object came from |

## Goal

The things of this land that stand in open collections abroad come home to their height, filed under the place that they come from. Each page says who keeps the thing, “In <holder>, <city>.”, and how it came there, in the holder's words.

## Read

- The engine's `contracts/objects.md`, whole: sections 4 (where an object comes from), 8 (what is left out) and 11 (settings).
- `docs/engineering/03-information-architecture.md`, sections 2.3, 2.12 and 2.20; `docs/engineering/01-concept.md`, section 5, “Objects held abroad come home to their step”; `docs/engineering/05-editorial-frames.md`, the row “Inscriptions and bronzes abroad”.

## Inputs

- On 27 December 2026 no collection of a holder was in the harvest, so no count stands here. Step 1 counts with “Count the harvest” of this folder's README, by `source` and `kind`.
- Manifest sources that the importer reads: `met`, `walters`, `cleveland`, `aic`, `mia`, `smithsonian`, `penn-museum`, `wellcome`.
- Record classes: `object`, `media`, `holder`. Example, `data/object/selected-first-00.jsonl`: `object/astrolabe-of-umar-ibn-yusuf`, held by `holder/metropolitan-museum-of-art`. The slice has no example of `media`: see the engine's `fixture/data/media/test-00.jsonl`.
- Not to be touched: the four objects of the slice, but for the step “One thing, one record”.

## Steps

1. Read the state and count the lines by source.
2. Write `ingest/objects.json`: `v` 1; `holders` ["met","walters","cleveland","aic","mia","smithsonian","wellcome","penn-museum"], less those without a line; `units` ["chndm","saam","fsg"]; `nmnhanthro` stays off. The Penn Museum is on, because its rows name excavated places of the ancient kingdoms; its rows that name a grave follow section 8 of the contract.
3. `home`: "yemen*", "southwestern arabia", "south arabia*", "southern arabia", "arabia felix", "marib", "ma'rib", "shabwa", "timna", "hajar bin humeid", "baraqish", "sirwah", "zafar", "zabid", "aden", "sana'a", "sanaa", "san'a", "ta'izz", "taiz", "mocha", "mokha", "hadramaut", "hadhramaut", "hadramawt", "socotra". `elsewhere`: "saudi arabia", "najran", "oman*", "dhofar", "ethiopia*", "eritrea*", "somali*", "egypt*", "syria*", "iraq*", "iran*", "turkey", "india*". `cultures`: "sabaean", "minaean", "qatabanian", "himyarite", "hadramite", "south arabian", "rasulid". `not_the_country`: ["mocha ware", "mocha cream"].
4. **“South Arabia” alone** is a region, of which most lies in today's Yemen and parts lie in today's Saudi Arabia and Oman. Such an object gets its era and the tie “from ancient South Arabia, most of which lies in today's Yemen”, no `found_at` and no height. **“Rasulid” alone** says for whom a thing was made and not where: many vessels for the sultans were made in Cairo or Damascus. The holder's own words about the place of making stand in the record.
5. `places`: rows `{ "word", "name", "id", "line" }`; `line` is the path of the file in which the item stands, and `name` its label there. An item is found by its title, because the number alone also stands in every item that names it: `zgrep -l '"title": "Q335478"' "$MUSEUM_RAW"/wikidata/entities/*.gz`, with the space after the colon. If that finds nothing for a place that you see in the file, look at one line of the file for its real form first. These rows: Marib Q335478, Shabwa Q2005211, Timna Q1533048, Baraqish Q807269, Sirwah Q130254, Zafar Q140131, Zabid Q138986, Aden Q131694, Sana'a Q2471, Ta'izz Q466216, Mokha Q339258, Socotra Q82859. A further word that the plan lists more than five times is added in the same way, with its item. **The country itself has a row too:** `{ "word": "yemen", "name": "Yemen", "id": "Q805", "line": "wikidata/entities/part-00000.jsonl.gz" }` (read there on 27 December 2026). Without it a thing of which the holder says only “Yemen” has no edge to a place.
6. **One thing, one record.** The importer makes `object/met-444408` of the slice's astrolabe of Umar ibn Yusuf. **It makes no object of the other three**, because the Met does not say that they come from Yemen (read in the harvest on 27 December 2026): the brazier of al-Muzaffar Yusuf (444540, “Probably made in Egypt”), the basin of al-Mujahid Ali (444589, “Attributed to Egypt or Syria”) and the tray of al-Mu'ayyad Dawud (444605, “Attributed to Egypt, Cairo”). These three stay in `ingest/selected/first.json` as they are; look in the plan whether it makes a picture record of one of them, and name that in the pull request. In the run that brings the astrolabe: take it out of `ingest/selected/first.json`, keep its edge `related_to` to the sultan by a row of `rels` in `schema/record-fixes.json`, name the new id in the walk (`:: see`) and in `site/check-pages.json` (`object`). After the import look at `former` of `schema/former.json`: the import writes `"object/astrolabe-of-umar-ibn-yusuf": "object/met-444408"` by holder and accession number. Write it by hand only if it is missing: `main` has published the old address, and the check `addresses` asks where it leads.
7. **One step for all holders**, after `wikidata` in `ingest/order.json`: `{"name": "objects", "run": "objects", "stage": "objects"}`. It runs them in the order of `holders`; a step for each holder does not exist. Then follow the eleven steps of the engine's `contracts/objects.md`, section 12.1, in their order: plan, compare with the counts, import, the looks at the pictures, and the import again until it ends with exit 0. If the pinned engine has no section 12.1, its version is too old: stop and ask.
8. Read the list “things from graves” and the flags. Human remains, and the wrappings of preserved bodies, are records in words, without a picture.
9. Read the ten objects with the longest provenance. The museum repeats the holder's words: “excavated”, “purchased”, “gift of”. It never calls a thing a gift or a find of its own accord. Where the holder says nothing, the page prints the sentence that the slice has (`object.left.credit` in `site/strings/en.json`).
10. Second reader, repair, then the end of “Run an import”. The pictures wait for Y-06.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No picture is copied from the Rijksmuseum or the Smithsonian; the British Museum and the Victoria and Albert Museum are links only.
- The inscription on an object is a `work` of Y-08 only when a published edition gives its text; no letter is read from a picture.
- Jewish manuscripts and ritual things from Yemen are objects like all others: the holder's words, and the place that the holder names.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a holder's record calls a thing human remains and shows it;
- a holder states that a thing was asked back, seized or returned: note it for Y-55.

## Done when

| Command | Result |
|---|---|
| `cat data/object/*.jsonl` piped to `grep -o '"by":"ingest/[a-z-]*"'`, `sort` and `uniq -c` | the number of the plan for each importer of this order |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-05-reader.md 100` | 100 rows, or all objects when there are fewer (give their number in place of 100); 0 open: object, sentence on its provenance, the holder's words, and last the answer |
| `cat data/object/*.jsonl` piped to `grep -vc held_by` | 0 |
| `cat data/object/*.jsonl` piped to `grep -c -e object/met-444408 -e astrolabe-of-umar` | 1: one record of the astrolabe |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: a table by holder: lines, records, `home`, `both`, `elsewhere`, `neither`, with a place, without a place.
