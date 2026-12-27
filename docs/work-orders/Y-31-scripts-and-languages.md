# Y-31 · Scripts and languages

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-08; Y-09 |
| May run beside | every other order of group B; it shares `ingest/order.json`, `ingest/own-manifest.jsonl`, `museum.json` (`scripts` alone) and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus for the texts; Sonnet for the records |
| Size | 9 languages and 5 scripts: 13 texts and 1 short record. Counted from the concept, section 6, the page type of the inscriptions, section 2.7, and the languages whose articles were read on 26 December 2026 |
| Second reader | no; each text in a script is compared with its source letter by letter by a second run of the writer |

## Goal

A visitor finds a page for each language and each script of this land, with real words in its own letters. Mehri and Soqotri stand beside Arabic as languages, and Musnad can be read from its first letter on.

## Read

- `docs/engineering/03-information-architecture.md`, sections 2.7, 2.13, 2.19 and 4.2; `docs/engineering/01-concept.md`, section 6; `docs/engineering/04-design-system.md`, the table of scripts.
- “A text and its citations” and “Records by hand” of this folder's README; `docs/work-orders/books-by-order.md`; `docs/work-orders/inscriptions-by-height.md` of Y-08.

## Inputs

- **Languages:** Sabaic Q1070391, Minaean Q737784, Qatabanian Q384101, Hadramautic Q1032453, Arabic of Yemen (its item is read on the day), Mehri Q13361, Soqotri Q13283, Razihi Q16911222, Judeo-Yemeni Arabic Q56596. Himyaritic Q35604 and Hobyot Q33299 have a page only when a source with words of the language can be read on that day.
- **Scripts:** Musnad Q446074, the cursive of the palm sticks, the Arabic script, the Hebrew script, the Ge'ez script Q257634.
- **Sources:** the grammars and dictionaries that the ground work gathers: a Sabaic dictionary and grammar, a Mehri lexicon, a Soqotri lexicon; the corpora of texts with an open licence; the articles named above, with their revisions; the inscriptions of Y-08. None was in the harvest on 26 December 2026: “A book that is not in the harvest” of this folder's README says how single pages are read.
- Record class: `topic`, kinds `language` and `script`. The slice has no example of these kinds: see `topic/rasulid-sultans-and-the-schools-of-zabid` in `data/topic/selected-first-00.jsonl` for the class, and the engine's `docs/engineering/02-architecture.md`, section 5.
- **Files that this order writes:** `ingest/selected/languages.json` and its step at the end of `ingest/order.json`; `ingest/own-manifest.jsonl`, one line for each page that was opened outside the harvest; `content/en/topic/<slug>.md` with its `.cites.json`; and only when a new typeface is there: `site/fonts/`, `site/fonts/sources.json`, `site/design.json`, `scripts` of `museum.json`; `site/addresses.lock`. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-31-scripts-and-languages` from `main`. Write the records by hand where Y-04 made none: label, names, `written_in`, places with their source, and **`tie`** with its source in `x.s.tie`. For a language: “Mehri is spoken in al-Mahra.” For a script: “An inscription in this script stands at <place>.” Without `tie` or an edge to a place a topic gets no page, and no check says so. The slugs: `sabaic`, `minaean`, `qatabanian`, `hadramautic`, `arabic-of-yemen`, `mehri`, `soqotri`, `razihi`, `judeo-yemeni-arabic`; `musnad` (label “Musnad (Old South Arabian)”), `palm-stick-cursive`, `arabic-script`, `hebrew-script`, `geez-script`. `kind` is `language` or `script`; `desc` is one sentence: where it is or was written or spoken, and since when by its first known text. **`topic/arabic-script`,** label “Arabic script and its hands”, has another home (“Shared subjects” of this folder's README): the row has `own` "im", `kind`, `label`, `desc` “The script of Arabic, written in Yemen since the seventh century”, a `tie` and `src`, and **no text**: its account belongs to islam.museum. The year in `desc` is written as a source gives it.
2. **The text of each language,** 250 to 500 words, five citations: “Where it is spoken” or “Where it was written”, with a number, its counter and its year; “How it is written”; its first known texts; “Its words for the things of this museum”: five to ten words (house, water, terrace, camel, incense, mountain, sea, king), each from a dictionary or an edition with its page, in Latin letters, and in its own script where the museum has a typeface for it (step 5). No origin myth, no rank, no “dialect” as a judgment.
3. **The text of each script but the Arabic one,** four texts of 200 to 400 words: when and where it is attested in this land, its direction, five letters with their sound, one real line with its reading and its translation, from an inscription or a book that the museum has a source for.
4. **The cursive of the palm sticks has no Unicode block.** Its letters are shown only as a part of the picture of a stick whose licence is open, with the reading as text beside it. No sign of it is typed or drawn by the museum.
5. **Typefaces.** A typeface comes only from a file that is there. In `site/fonts/src/` stand `markazi-text/markazi-text-arabic-400-normal.woff2` and `markazi-text-arabic-700-normal.woff2` for the Arabic script. **For Musnad, Hebrew and Ge'ez there was no file on 26 December 2026.** The design names the faces: Noto Sans Old South Arabian, Noto Serif Hebrew, Noto Serif Ethiopic; the request to `ground-work` stands in this folder's README. No builder fetches one. Two cases, for each script by itself:
   - **The file is not there:** the page gives the signs in words and in Latin letters (“a circle: the letter 'ayn, read ʿ”), each line in its reading and its translation, and one sentence: “The museum has no typeface for this script yet.” No sign of the script stands in the text, in a label or in `names`.
   - **The ground work has named a path:** the file and its licence go into `site/fonts/src/<face>/`, with a row in `faces` of `site/fonts/sources.json` (`family`, `file`, `weight`, `style`, `subsets`, `licence`, as the rows there), a role in `site/design.json`, and its row in `scripts` of `museum.json`. Then `node .engine/bin/museum.ts fonts:subset`, and the signs stand as text. A page may load 256,000 bytes of faces: the check `weight` of `check:built` measures it.
6. Compare every string in a script with its source, letter by letter, in a second run after an hour or on another day; write each string into the table of `docs/work-orders/proof/Y-31-strings.md`: page, string, reading, source with page, first comparison, second comparison. Musnad runs from right to left: look at the first letter of each line in the edition and on the page.
7. Build; look at `/inscriptions/`, at a list of a script and at every new page at 390 and 1440 pixels: no letter is cut, no box stands for a letter, a name in Musnad does not turn its neighbour.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No word, letter or translation comes from memory. A word without a dictionary's page is left out.
- Mehri, Soqotri, Hobyot and Razihi are languages in the museum's voice; who calls one a dialect is named. A debate among scholars on Razihi or Himyaritic is told as a debate.
- The number of speakers has its counter and its year; two counts may differ, and both stand.
- A story or poem from an islander or a Mahri has the speaker's name as the recording gives it, and at most 25 words when the work is not free.
- The leaves of the Great Mosque are no specimen of a script here.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a typeface lacks a letter that a source prints;
- an edition and the open corpus give two readings of one line: both stand, or another line is taken;

## Done when

| Command | Result |
|---|---|
| `for s in sabaic minaean qatabanian hadramautic arabic-of-yemen mehri soqotri razihi judeo-yemeni-arabic musnad palm-stick-cursive arabic-script hebrew-script geez-script; do if ! test -f dist/topic/$s/index.html; then echo $s; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md`. Where Y-04 made the record, use its id |
| `python3 -I docs/work-orders/proof.py words 250-500` with `content/en/topic/<slug>.md` for `sabaic`, `minaean`, `qatabanian`, `hadramautic`, `arabic-of-yemen`, `mehri`, `soqotri`, `razihi`, `judeo-yemeni-arabic`; and `words 200-400` for `musnad`, `palm-stick-cursive`, `hebrew-script`, `geez-script` | nothing is outside |
| `node .engine/bin/museum.ts check:built fonts` and `check:built weight`, after the build | both pass |
| `python3 -I docs/work-orders/proof.py shared topic/musnad topic/arabic-script` | both there, the second with `own` "im" |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-31-strings.md 45` | 0 open: each string has its source with a page and both comparisons |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the table of languages and scripts with words, sources, face; what waits for a free text.
