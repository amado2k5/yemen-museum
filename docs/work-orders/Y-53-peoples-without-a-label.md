# Y-53 · Peoples for whom the museum has no label yet

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09a; Y-30a; Y-30b; Y-30c |
| May run beside | every other order of group B; it shares `schema/perspectives.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; both readers Opus |
| Size | estimated: 5 to 15 peoples as records, and a page for each that has a published source of its own; the list of step 1 gives both numbers |
| Second reader | yes: the list and its sources; and two fresh readers for every page, neither the writer nor the corrector |

## Goal

Somebody whose people the thirteen labels do not name finds it under “Peoples”, by its own name. A people that has spoken in print has its page; for the others the museum says honestly that the page is not written yet.

## Read

- “A framed page”, “Where an open source is looked for”, “A text and its citations” and “The proof of a content order” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, whole; the engine's `docs/engineering/08-editorial-method.md`, sections 2 to 7 and 9.
- `docs/engineering/03-information-architecture.md`, sections 2.17, 2.24 and 2.32.

## Inputs

- **The frame of this order:** the form of the row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra”:

1. **The row “The Baha'is; the Ismailis; the people of Socotra and of al-Mahra”, copied to the letter** from `docs/engineering/05-editorial-frames.md`, section 2.
   - Kind: D.
   - The agreed core is taken from: each community's own published sources; UN reports on arrests and trials.
   - Perspectives, in this order: The community's own account first; Academic consensus; findings of UN bodies stand in the agreed core, dated.
   - The museum's own words: the name the community uses for itself; arrested, tried, expelled, by "the authorities in Sana'a" as a UN body reports.
   - Left to those who use them: names given by others; "sect"; "heretic"; "dialect" for a language.

- The closed list of labels, section 1 of the frames, has 13 communities. The articles read on 26 December 2026 name more: the speakers of Razihi Q16911222, the people of Yafa' Q21047664, the Jews of Habban, the Somali and Indian families of Aden, the Bedouin of the desert, and tribes of the highlands. What the check lists of the harvest add is counted on the day.
- **The rule for a label:** a people with a published source of its own gets one. A tribe is no state and no rank; a tribe that is named in this museum's sources only as a party to a war of today gets no record.
- Record class: `group`; example in the engine's `fixture/data/group/test-00.jsonl`. Files that this order writes: `ingest/selected/peoples.json` and its step; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `content/en/group/<slug>.md`; `labels` and `frames` of `schema/perspectives.json`; `schema/sources.json` with `data/source/` for a new source; `ingest/reports/private-lists.json`; the line of labels in section 1 of `docs/engineering/05-editorial-frames.md`.

## Steps

1. Branch `wo/Y-53-peoples-without-a-label` from `main`. Write the list into `docs/work-orders/proof/Y-53-peoples.md`, one row each: every people that a source of the museum names as living in this land today, with the name that it uses for itself, the source of that name, number and counter where one exists, the page of the source, the slug, and last the answer of step 3 with its proof.
2. Make a `group` record for each by “Records by hand”: label, names, places, language, sources, and **`tie`**, the sentence of its source that says where in this land the people live, with that source in `x.s.tie`. The page `/peoples/` then prints “Its page is not written yet.” behind the name.
3. For each people answer one question, with the page that proves it: **has it a published source of its own?** Look for it really: the associations, newspapers and archives of the people, open books and theses, each after its `robots.txt`; the row names where you looked. That is a book, an article, a site or a recording whose author, or whose named speaker, says that they belong to the people, and which speaks about it. A grammar, a word list or a book by an outsider is none, and neither is a colonial officer, a traveller or a novelist from outside. A text of the people that a scholar prints counts, with that scholar named.
4. The second reader checks the list and each answer. Repair.
5. **For each people with yes:** write the exact text of its own and the study beside it into the row of the people in `docs/work-orders/proof/Y-53-peoples.md`: author, title, year, address. Without a study the page has one gap; without a text of its own there is no page. Then add `<People>'s own account` to `labels` of `schema/perspectives.json`, and the people's name to the line `<Community>'s own account` in section 1 of `docs/engineering/05-editorial-frames.md`, in the same pull request, so that both lists are one. Write the frame (kind D, own account first, then the academic view) and the page, as Y-30a says: 400 to 700 words, five citations. Then `node .engine/bin/museum.ts check frames`: it must pass.
6. Two fresh readers for each page, one after the other; the lines into `content/reviews/pages.json`; build, `addresses:lock`.
7. **For each people with no** the record stays with `"flags":["below-floor"]`, and the sentence stays. Ask `ground-work` once for a source of their own, with the list.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- One line of a record says where the people live and which language they speak. No origin, no rank, no word of a census writer.
- Nobody is put into a people by their name or their place of birth.
- The hard block binds every sentence: section 3 of the frames.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a group says of itself that it is no people but a branch of another: write both statements and ask;
- a tribe's only sources tell of the war since 2014: leave it out, and write the number of such cases, not their names;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-53-peoples.md 5` | 0 open: each has its answer, yes or no, with the page that proves it |
| `grep -c '"id": *"group/' ingest/selected/peoples.json` | the number of rows of that table |
| `node .engine/bin/museum.ts check frames`, `check own-voice` and `check second-reader` | all pass; no page of this order is unread |
| `for s in <the slugs with “yes” of docs/work-orders/proof/Y-53-peoples.md>; do if ! test -f dist/group/$s/index.html; then echo $s; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`; the build makes a framed page only when both readers' line for its present words stands in `content/reviews/pages.json` |
| `python3 -I docs/work-orders/proof.py views page=400-700 account=100-200` with the texts of this order | nothing is outside |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-53-five.md` | 0 open: five rows for each page, one for each test of “A framed page”, step 13. Test 5: a speaker who is known only through a grammar is given as “told to” its author, with the page. |
| `/peoples/`, read in the built page | behind each people with “no” of the table of this order stands “Its page is not written yet.”; each with “yes” is a link |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the table; the labels that were added; the peoples that wait for a source of their own.
