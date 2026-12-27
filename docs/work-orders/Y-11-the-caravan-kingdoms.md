# Y-11 · Era 2: The caravan kingdoms: Saba, Ma'in, Qataban, Hadramawt, Awsan

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `schema/record-fixes.json` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | estimated: 20 to 40 accounts, from the 19 items (Q numbers) of “Steps”. The exact number of accounts is the row count of this order in `docs/work-orders/accounts.md` |
| Second reader | no |

## Goal

The page “The caravan kingdoms” tells of five kingdoms that led water to their fields and sent incense north, in their own words where a stone has them. Saba is one of five here, and not the only one.

## Read

- “An era”, “A text and its citations”, “How the accounts are shared out” and “The proof of a content order” of this folder's README: they give the shape of everything that this order makes.
- `docs/engineering/03-information-architecture.md`, sections 2.0, 2.6 and 4.3.
- This order's part of `docs/work-orders/accounts.md` and of `docs/work-orders/books-by-order.md`.

## Inputs

- The record `period/the-caravan-kingdoms` of `schema/periods.json`; every record whose era it is, in the classes `state`, `person`, `event`, `monument`, `object`, `work`.
- **Sources, in the order in which they are opened:** the inscriptions of Y-08 by their numbers; “Sheba” (revision 1390679506); Karib'il Watar Q1250005; the articles on Ma'in, Qataban, Hadramawt and Awsan; the Periplus Q664162 in the English of Schoff 1912; Strabo, book 16, in a free English edition; Avanzini, *By Land and by Sea*, 2016, when the ground work has its licence; Bent 1900, `southernarabia00bentuoft`, for the ground. A book that is named by its number at archive.org was not in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how its pages are read.
- **Example:** `content/en/state/rasulids.md` and `content/en/place/zabid.md` for an account; `content/en/period/ayyubids-and-rasulids.md` for the head of a text of an era (short: the slice wrote it, and Y-16 writes it anew).
- **Files that this order writes:** `content/en/period/the-caravan-kingdoms.md` with its `.cites.json`; the accounts; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `site/addresses.lock`. Nothing under `data/` by hand: a record is repaired as “A repair of a record” of this folder's README says. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-11-the-caravan-kingdoms` from `main`. List the records of the era by class and height with their importance, from `docs/work-orders/accounts.md` and `data/`. An era with fewer than 20 record pages (`floors.chapter_pages`) is a question before a word is written.
2. **The text of the era,** as “An era”, step 2, says. It must tell, each with a source: how the floods of the wadis were led to the fields, and the dam of Marib; the five kingdoms with their seats: Marib, Qarnawu, Timna, Shabwa, and the land of Awsan; what the two long inscriptions of Karib'il Watar at Sirwah say that he did; the gods, by their names in the inscriptions; frankincense and myrrh, and who carried them; the march of Aelius Gallus, as Strabo tells it; the harbours of the Periplus; how long the kingdoms stood beside each other; that the age of the first inscriptions is debated, with who holds what.
3. **Names that must have a page** (each item was read on 26 December 2026 in its article of the English Wikipedia): Saba Q216068, Ma'in Q1177379, Qataban Q748595, Hadramawt Q369778, Awsan Q777779, Karib'il Watar Q1250005, Qarnawu Q1517913, Timna Q1533048, Shabwa Q2005211, Baraqish Q807269, Sirwah Q130254, Marib Q335478, the Marib Dam Q2303666, the temple of Awwam Q791823, the temple of Bar'an Q16120623, Bir Ali, the old Qana Q2904319, Aelius Gallus Q380822, the Periplus Q664162, Almaqah Q599103. A name without a record is counted and not listed: “An era”, step 4.
4. **“Who ruled where”:** open `/era/the-caravan-kingdoms/`. Beside each height stand the states of this era on that height, by the edges `reached` and `under_state` of the states. A state without its edge gets it by a row of `rels` in `schema/record-fixes.json`, with the source that names the place or the height. A height without a source says “no record of a ruler yet” in the page's own words.
5. **The accounts** of this order, all rows of `docs/work-orders/accounts.md`: 120 to 300 words, three citations, two sources.
6. **The tension cards:** the cards on the dam and on the Queen of Saba belong to Y-54a and stand on its pages. This text links to them once they are read.
7. Build, and look at `/era/the-caravan-kingdoms/`: the heights stand in their fixed order with their numbers, and the eras before and after are linked. Read the page aloud once against its sources.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The five kingdoms stand in the text with like weight. Saba is not called the mother of the others.
- The Queen of Saba is not a ruler of this list: no inscription that the museum has read names her. One line leads to her page once it is read.
- What an inscription says is told as its own word: “the inscription says that he burned the towns”.
- The word “Arabia Felix” is a name that the Romans gave, with who used it.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the long and the short dating of the early kings lead to two years for one event: write both, and who holds each;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 600-900 content/en/period/the-caravan-kingdoms.md` | 600 to 900; the head, the headings and the citations are not counted |
| `python3 -I docs/work-orders/proof.py cited 10/4 content/en/period/the-caravan-kingdoms.md` | 10 citations or more, 4 sources or more |
| `python3 -I docs/work-orders/proof.py accounts Y-11`, after the build | 0 missing, outside the form (120 to 300 words) or without a page |
| `python3 -I docs/work-orders/proof.py names Y-11`, after the build | each name that has a record has its page. Names without a record are printed as one number: it goes into the pull request |
| `test -f dist/era/the-caravan-kingdoms/index.html && echo there` | there |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the number of words and citations of the page; accounts written; the number of names that are not in the import.
