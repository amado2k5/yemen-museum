# Y-40 · Stories: the first walk, and the choice of the next nineteen

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09; Y-07 for the roads |
| May run beside | every other order of group B; it shares `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus |
| Size | 1 story and a list of 30 candidates; the floor of `museum.json` is 20 stories, so 19 are chosen |
| Second reader | no: no story touches a subject of the frames |

## Goal

The first story, “From Zabid up to Ta'izz”, becomes a full walk from the plain to the mountain. The next nineteen stories are chosen by count from what the museum really holds, so that every era and every height has its stories.

## Read

- `docs/engineering/03-information-architecture.md`, sections 2.18, 2.22 and 2.23; `docs/engineering/02-journeys.md`, section 2.3.
- `docs/engineering/05-editorial-frames.md`, section 2: the subjects that are never in the list.
- “A text and its citations” of this folder's README.

## Inputs

- The slice's story: `content/en/story/from-zabid-up-to-taizz.md`, with `:: place`, `:: period` and `:: see` in each part.
- `docs/work-orders/accounts.md`, and the table of records by era and height of Y-09.
- **The rule:** the 30 candidates are found by the rule of step 3 and the 19 chosen by that of step 5, not by hand.
- Files that this order writes: the story with its `.cites.json`; `docs/work-orders/stories.json`, the 30 candidates, **for example** `{"stories":[{"title","line","kind","stops":[record ids],"sources":[source ids],"taken": 1 to 19 or left out}]}`; `docs/work-orders/proof/Y-40-choose.py`; `docs/work-orders/stories-for-the-founder.md`.

## Steps

1. Branch `wo/Y-40-stories` from `main`.
2. Widen the walk to eight to ten parts, each a real place with a record, climbing from the plain to the mountain: Zabid with its Great Mosque Q124255415, Bayt al-Faqih or Mokha, a stop of the road between, Ta'izz Q466216 with the castle of Cairo Q12233400, the Ashrafiya Q12204203 and Jabal Sabir Q6757154, as far as they have records; the colleges of Zabid stay one dated line with the link to their framed page. The order is one that can be walked: write the distance and the metres between the stops, as `proof.py road` prints the distances from the positions of the records (a straight line: say “about”). 900 to 1,400 words, one citation or more for each part.
3. **Find 30 candidates by count,** five of each kind. For each kind list the heads, the highest count first; of two with the same count the first by the alphabet. Leave out every head and every stop that has the flag `contested`, a frame, or a subject of section 2 of the frames. A head needs five stops with a record. Take the first five heads of each kind; of a head with more than eight stops take the eight with the most sources in `src`.

   | Kind | Head | Its stops | The count that ranks it | Title |
   |---|---|---|---|---|
   | a walk | a `place` | the records of the class `monument` with `located_in` to it | those monuments | A walk through <place> |
   | a road | a `route` | its `stops` that have an `id` | those stops | Along <the road> |
   | a craft | a kind of `object` | the places and monuments of its `found_at` and `made_in` | the objects of that kind | <The kind, plural>, from place to place |
   | a life | a `person` of importance 1 or 2 who died before 1962 | the places, monuments, events, objects and works that the record is tied to | those records | <Person>: a life in places |
   | a climb | a `place` of the kind valley or mountain, or a governorate | the towns, sites and monuments with metres that lie in it, from the lowest to the highest | those records | Up <the valley, the mountain or the governorate> |
   | a book | a `source` of the kind `book` | the places, monuments, objects and persons whose `src` or whose account names the book | those records | What <author> saw, or: What <book> tells |

   If a kind has fewer than five heads, the next heads of the other kinds fill its places in turn, in the order of this table. Then look at the whole: each of the thirteen eras is touched once or more, each of the eight heights twice or more, and no more than ten candidates lie on one height. While an era or a height is short, take the next head down the lists, kind by kind in the order of the table, that touches it, in place of the lowest candidate whose loss makes nothing short. While a height has more than ten, its lowest candidate gives way to the next head that lies elsewhere. A candidate **lies on** the height that holds more than half of its stops, and **touches** every era and every height that a stop has. The one line of each says what is told, without a judgment.
4. A stop counts as **full** when its record exists and has two sources or more in `src`. `proof.py stories` prints for each candidate the height that it lies on and its full stops, and for all together the eras and heights.
5. **Choose nineteen by this rule,** with a small script, `docs/work-orders/proof/Y-40-choose.py`, that reads `stories.json` and writes `taken`. (a) What is still missing: each era that no chosen story touches counts 1; each height counts 2, less the chosen stories that touch it, never below 0. The walk from Zabid to Ta'izz counts as chosen from the start. (b) Take the candidate that fills the most of what is missing. (c) If two fill the same, take the one with more full stops. (d) If they are still equal, take the first by the alphabet of the titles. (e) Skip a candidate that would make more than six of the twenty stories, the walk among them, lie on one height. (f) When nothing is missing, go on with (c), (d) and (e) until there are nineteen.
6. Write `docs/work-orders/stories-for-the-founder.md`: the nineteen, numbered 1 to 19 in the order in which the rule took them, each with its row of step 4, its stops and its sources; then the eleven that were not taken. The list is for the founder's information: name it in the pull request. Nobody waits for an answer. Y-40a, Y-40b and Y-40c write the stories.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- A subject of the frames, section 2, is never in the list, and no stop is a page under a frame: no war since 1962, no airlift, no Queen of Saba, no grave of Hud, no leaves of the Great Mosque.
- The era “One republic” and the two before it are touched by lives, buildings and plants, not by events.
- A candidate without five stops that have a record is no candidate.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- fewer than 30 candidates can be found, or the rule ends with an era or a height still missing: hand over what there is, with the eras and heights that are thin;

## Done when

| Command | Result |
|---|---|
| `grep -c '^:: place' content/en/story/from-zabid-up-to-taizz.md` | 8 to 10 |
| `python3 -I docs/work-orders/proof.py parts content/en/story/from-zabid-up-to-taizz.md` | 900 to 1,400 words; each part a place with a record and a citation |
| `python3 -I docs/work-orders/proof.py stories` | no fault: 30 candidates, 19 of them numbered, no stop without a record; the candidates, and the chosen with the walk, touch each era once or more and each height twice or more; at most 10 of the candidates and 6 of the twenty lie on one height |
| `python3 -I docs/work-orders/proof/Y-40-choose.py`, run twice, then `git diff --stat docs/work-orders/stories.json` | empty: the same nineteen in the same order |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: the nineteen by title and line, for the founder's information.
