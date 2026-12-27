# Y-19 · Era 10: Two powers: the British at Aden, the Ottomans in the highlands

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 15 to 30 accounts, from the 12 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | yes: whether the two columns have like weight, and each sentence on the taking of Aden |

## Goal

The page “Two powers” tells the north under the Ottomans and the south under the British in two columns of equal weight. The museum gets the page form that the next two eras use too.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- `docs/engineering/05-editorial-frames.md`, sections 1 to 4 and 6.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/two-powers` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** Aitchison, *Treaties*, volume xi, 1931, `in.ernet.dli.2015.49919`, read and cited, for the treaties with the sultans; the *Gazetteer of Arabia*, 1917, in the Qatar Digital Library, by page; Bent 1900, `southernarabia00bentuoft`; the Encyclopaedia Britannica of 1911; the chronology of 1904 to 1970, `https://journals.openedition.org/cy/67`, read and cited; the articles of “Steps”. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/two-powers.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-19-two-powers` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says, in two columns. It must tell, each with a source: in the north: the last Qasimi imams; the Ottomans at al-Hudaydah in 1849 and at Sana'a in 1872; roads, schools and telegraph; the risings and the agreement of Da'an in 1911; the end in 1918; in the south: the taking of Aden on 19 January 1839 in one dated line; the harbour, coal and the canal of 1869; merchants from India, Somalis and Jews in the town; treaties with the sultans; the Qu'aiti and the Kathiri in Hadramawt, and soldiers and merchants who went to Hyderabad and to the islands of the east; what the two shared: pilgrims, coffee, the line that two commissions drew from 1902 to 1905.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): the Yemen Vilayet Q784972, the Aden Protectorate Q1865132, the Qu'aiti Sultanate Q202775, Eduard Glaser Q88099, Yihya Qafih Q8053978, Aden Q131694, Perim Q1160017, al-Mukalla Q310772, Sana'a Q2471, the Sira Fortress Q1527588, the Cisterns of Tawila Q5122310, al-Shihr Q286843. A name without a record is counted and not listed: “An era”, step 4.
4. **The form of an era with two columns.** `docs/engineering/03-information-architecture.md`, sections 2.6 and 5, ask for it, and on 26 December 2026 no template had it. In `site/templates/axes.ts`, where the page of an era prints `v.record.account`, cut the account at the headings “The north” and “The south”: both parts stand side by side in two columns of equal width on a wide screen, and one under the other on an upright phone, the north first. Under them stands a new line of `site/strings/en.json`, key `era.columns.both`: “Both columns are told in full. Neither is the main one.” An era without these two headings stays as it is. Styles use the tokens of the museum only. Add one row for this era to `site/check-pages.json`.
5. **“north”, “south” or “both” beside a record** in the lists of such an era: a new function in the same file reads it from the governorate of the record or of its place (`x.unit`): Al Hudaydah, Hajjah, Al Mahwit, Raymah, Sa'da, 'Amran, Sana'a, the city, Dhamar, Ibb, Ta'izz, Marib and Al-Jawf are “north”; Aden, Lahij, Abyan, Shabwa, Hadramawt, Al Mahra and Socotra are “south”. For Al Dali', Al Bayda, and a record without a place, no word stands. The words are lines of `site/strings/en.json`. They say which of the two states or rules the place belonged to in these eras, and nothing of today: say this in one sentence beside the first list.
6. **The two columns.** In the text stand, after the first paragraph, the headings `## The north` and `## The south`, and between them words of like number; after them `## What the two shared`. The template of Y-19 sets them side by side, with the line “Both columns are told in full. Neither is the main one.”
7. **“Who ruled where”:** open `/era/two-powers/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
8. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
9. **The tension cards:** none of its own.
10. Build, and look at `/era/two-powers/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Then the second reader reads, and what is found is repaired.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- “British rule in Aden” and “Ottoman rule in the highlands” are the museum's words. Neither is a “gift” of roads or schools, and neither is only an army.
- The south is not called “British Yemen”, and the north is not called “Turkish Yemen”.
- The taking of Aden, and the reasons that each side gave, belong to Y-50a.
- A gazetteer of 1917 gives names, roads and numbers; its judgments of tribes are not repeated.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the records of one side are fewer than a third of the other's: say so in the pull request, and ask `ground-work` for that side;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 700-1100 content/en/period/two-powers.md` | 700 to 1,100; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/two-powers.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py columns content/en/period/two-powers.md` | “The north” and “The south” are both there; the longer is at most 1.2 times the shorter |
| `python3 -I docs/work-orders/proof.py accounts Y-19`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-19`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/two-powers/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
