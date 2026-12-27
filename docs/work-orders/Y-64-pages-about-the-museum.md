# Y-64 · The pages about the museum

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-06; Y-08; Y-09; Y-60 for the credits of the maps |
| May run beside | every other order of group B; no other order writes `aboutPages` in `site/templates/tools.ts`; it shares `site/strings/en.json` |
| Model | Opus; the reader Opus |
| Size | 7 pages, counted from section 2.30 of the information architecture; their texts stand in `site/templates/tools.ts`, function `aboutPages` |
| Second reader | yes: every claim against a count or a file, every credit against its licence |

## Goal

A visitor can see who made this museum, from what, under which licences, what it does not have, and how to report a fault. Every sentence is true on the day it is read.

## Read

- `docs/engineering/03-information-architecture.md`, sections 2.30 and 6; `docs/engineering/05-editorial-frames.md`, section 4, sentence 13, and section 3; `docs/engineering/decisions.md`.
- The engine's `contracts/library.md`, `contracts/maps.md` section 3.2 and `contracts/commons.md`: the credits.

## Inputs

- `site/templates/tools.ts`, `aboutPages`: seven pages, `/about/`, `/about/method/`, `/about/sources/`, `/about/data/`, `/about/cite/`, `/about/accessibility/`, `/about/privacy/`; `site/promises.json`; `schema/gaps.json`; `docs/work-orders/missing.md` of Y-09.
- **Example:** the seven texts of the slice, which are true for the slice.
- `data/source/`, `data/media/`, `schema/sources.json`, `site/fonts/`.
- No record class is changed.

## Steps

1. Branch `wo/Y-64-pages-about-the-museum` from `main`.
2. **“How we know”** keeps its first sentence: “AI agents built this museum under the direction of the founder of islam.museum.” It says how a text is written, who reads it a second time (an AI model with no part in the writing), what a quiet page is, that both columns of an era are told in full, and that the museum gives no travel advice.
3. **The sentence on armed groups is that of section 4, number 13, of the frames, to the letter.** The slice's page has the older wording of the information architecture (“This museum does not name armed groups of the modern period that an official list holds. …”): replace it. No other wording stands anywhere on the site, also not on the pages of kind C. The check `own-voice` allows the full sentence from the engine that has “The points of the first slices”: with an older engine it refuses the word that the sentence holds, and this order waits.
4. **Sources and licences:** one line for each source with its terms as its page prints them; the credits of pictures, maps, typefaces and data sets, word for word; what is read and cited only, and why.
5. **What is missing,** a part of “Open data”: from `docs/work-orders/missing.md` and the frames: the accounts that have no source, the thin heights, whether the north or the south has fewer records in an era, the languages without a text. Plain sentences, counted.
6. **Privacy:** what the site stores and sends, read from the built files and the headers, not from a wish.
7. **Data:** the files by class, their licence, and the parts that stand under another licence (ODbL, CC BY-SA).
8. Every number is counted by the build from the data; none is typed. The second reader checks each sentence against a file, a count or a licence page, one row each in `docs/work-orders/proof/Y-64-reader.md`: page, sentence, the file, count or page, and last the answer. Repair and build.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No praise of the museum. No claim that a check does not hold.
- The page says that lists of people who are left out exist and are private. It gives no number by list and no name.
- It does not say which group is not named, and gives no hint.
- How to report a fault: the address of islam.museum's own page for it; no address of a private person.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a licence asks for a credit that the page's form cannot carry;

## Done when

| Command | Result |
|---|---|
| `for p in about about/method about/sources about/data about/cite about/accessibility about/privacy; do if ! test -f dist/$p/index.html; then echo $p; fi; done`, after the build | prints nothing |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-64-reader.md 1` | every sentence that claims something, 0 open |
| `tr -s ' \n' '  ' < dist/about/method/index.html` piped to `grep -c 'This museum names an armed group of the modern period only if it became a government, an army or a legal party, or signed a published agreement with a state, and no official list of terrorist organisations holds it. For every other group it tells what was done, where, when and to whom.'` | 1 |
| `grep -rl 'does not name armed groups of the modern period' dist --include=index.html` | prints nothing |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the claims that were wrong and what they say now.
