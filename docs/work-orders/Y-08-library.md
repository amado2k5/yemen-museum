# Y-08 · The library: books, articles, inscriptions

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-01; E-10; E-11; the harvest as far as “What stands, and what does not yet” of the README says |
| May run beside | Y-09a, and Y-02 to Y-07; all write `ingest/order.json` (“Files that several orders write”) |
| Model | Sonnet |
| Size | estimated: 50 to 200 books and articles, from the list “What the orders of Yemen need” of this folder's README; inscriptions: Wikipedia counts about 12,000 Ancient South Arabian ones, 6,500 of them Sabaic (“Sheba”, revision 1390679506); how many are open is the harvest's number |
| Second reader | no |

## Goal

Every book, article and inscription that a page cites has its own page: title, author, year, licence, and what rests on it. A visitor can read a real line that was cut in stone, in Musnad, in Latin letters and in English.

## Read

- The engine's `contracts/library.md` and `contracts/inscriptions.md`: settings in their sections 8.
- `docs/engineering/03-information-architecture.md`, sections 2.7, 2.13 and 2.21; `docs/engineering/01-concept.md`, section 6.

## Inputs

- On 27 December 2026 the harvest had no book, no article and no inscription: until they come, single pages are read as “A book that is not in the harvest” of this folder's README says.
- Manifest sources, when they have lines: `archive-org`, `zenodo`, the hosts of articles, and the source of the inscriptions with its licence.
- Record classes: `source`, `work`. Example of a source with a book, `data/source/schema-00.jsonl`: `source/redhouse-pearl-strings-1906`. Example of a work, `data/work/selected-first-00.jsonl`: `work/the-pearl-strings`. The slice has no inscription: see the engine's `contracts/inscriptions.md`.
- Not to be touched: the eight sources of the slice.

## Steps

1. Read the state. Count the lines of books, articles and inscriptions by source and licence.
2. Write `ingest/library.json`: `v` 1; `off` []; `datasets`: the `source_id` prefixes of the Zenodo items that are articles; `works`: {}. Write `ingest/article-titles.jsonl` with one row for each article: title, authors, journal, year, address, licence, each read on the article's own page.
3. Write `ingest/inscriptions.json` with the defaults, and `off` for every collection of another country. **The corpus of Ancient South Arabian inscriptions** (DASI, `https://dasi.cnr.it/`, whose name the articles of Wikipedia give) is a link and a citation until the ground work has read its licence: no text is copied from it before.
4. **An inscription becomes a `work`** when an edition gives its text, its reading and its place: kind `inscription`, the Musnad text with its script `Sarb`, the reading in Latin letters, the translation with its translator, the height, the era, the thing that carries it, the holder, and the number by which scholars cite it, such as RES 3945. Aim for at least 30 that together touch the Tihama, the highlands, the desert rim, Hadramawt and the coast of Aden. Write a table of them, `docs/work-orders/inscriptions-by-height.md`: number, height, era, script, edition with page, licence, and last the record or the reason.
5. The palm sticks in the cursive: a record in words with the edition; their letters are shown as a picture with its reading, never typed.
6. Add the steps `library` and `inscriptions` after the routes. Plan, import.
7. For each book that a content order names, look that its title page and its page index are there. What is missing goes into one request to `ground-work`: the item, and the pages that are cited.
8. Write `docs/work-orders/books-by-order.md`: a part `## Y-…` for each order from Y-10 to Y-55 with the sources that serve it, by `source/…` id. The content orders read this list first.
9. Import again, check, build, `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- A source whose title or address the hard block catches has no record and is not cited.
- Read and cite only, no copy of text or picture: a book whose date makes it free in the United States only, until its author's life and 70 years have passed too; every licence with NC or ND; an Arabic book of 1931 or later, with no quotation over 40 words.
- A transcription by a third party is a citation only. “CC BY-IGO” without a version is a link only.
- The text of the Qur'an is never typed, and no reading of the leaves of Sana'a either.
- No letter of Musnad is typed from a picture or from memory: it comes from the edition's own text, and is compared letter by letter.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a book has no title page in the harvest and another edition would fit;
- two editions of one inscription read it differently on a point that a page tells: both readings stand, with their editors;

## Done when

| Command | Result |
|---|---|
| `cat data/source/*.jsonl data/work/*.jsonl` piped to `grep -o '"by":"ingest/[a-z-]*"'`, `sort` and `uniq -c` | for each importer of this order the number of its plan: one record for each distinct work |
| `grep -c '^## Y-' docs/work-orders/books-by-order.md` | 39: one part for each order from Y-10 to Y-55; a part without a source names the request |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/inscriptions-by-height.md 30` | 30 rows or more, 0 open; or fewer, with the licence question in `docs/work-orders/QUESTIONS.md` |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: sources by licence class; inscriptions by script, height and era; the request to `ground-work`.
