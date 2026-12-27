# Y-62 · The graph and the stair

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-09 |
| May run beside | every other order of group B; it shares `site/data/pages.json` (“Files that several orders write”) |
| Model | Haiku; Sonnet for the template of step 4 |
| Size | the number of records after Y-09; limits 170,000 nodes and 340,000 relations (85% is 144,500 and 289,000). The floor `min_nodes` of `museum.json` is 26 on 26 December 2026, the size of the thin slice |
| Second reader | no |

## Goal

The connections of the museum fit into the graph database with room to spare, and “The stair” finds a way between the two names that a visitor picks.

## Read

- The engine's `docs/engineering/05-graph.md`; `docs/engineering/03-information-architecture.md`, section 2.27.
- `schema/graph.json`, `floors` in `museum.json`.

## Inputs

- `data/`; `node .engine/bin/museum.ts graph:plan`; `site/templates/tools.ts` (`stairPage`).
- **Example:** the slice's own plan: run it on `main` first, and note the number. A good pair: “al-Ashraf Umar II” and “The Metropolitan Museum of Art”, joined by the astrolabe.
- Files that this order writes: `schema/graph.json`; `between` of `site/data/pages.json`; `site/templates/tools.ts` and one string; `docs/work-orders/proof/Y-62-pairs.md`.
- Not to be touched: the database. This order writes no node.

## Steps

1. Branch `wo/Y-62-graph` from `main`. `node .engine/bin/museum.ts graph:plan --summary "$MUSEUM_WORK/graph.md"`. Write down nodes, relations and the largest classes.
2. If a number is above 85%: leave out of the projection first the villages without a relation of their own beyond `in_area`, then the works without a page, through `schema/graph.json`. Plan again.
3. Write the planned numbers into `docs/work-orders/STATE.md` beside the floor `floors.min_nodes` of `museum.json`, which is 26, the size of the thin slice. `museum.json` is not changed here: Y-71 raises the floor to 80% to 90% of the real count, and no builder lowers one.
4. **Twelve pairs to begin with.** Choose records that a visitor would think far apart, of different eras and heights, with a way of three to six ties, into `between` of `site/data/pages.json`: `[["<id>","<id>"], …]`. No pair has a page under a frame at an end. Under the button of `/stair/` the page then lists them as links, “Or begin with:”, each `/stair/?from=<id>&to=<id>`: a new line of `site/strings/en.json`, key `stair.begin`. Read each way aloud: every tie is a true sentence with a source. One row for each pair in `docs/work-orders/proof/Y-62-pairs.md`: the two ids, the way as `/stair/` prints it, its ties, and last “true, each tie has a source”.
5. Check, build, look at `/stair/` with and without scripts: the exact words of the three states of section 2.27 stand there.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- The projection leaves records out of the graph, never out of the museum.
- A relation that a frame governs (who conquered, who belongs to whom) is not used as a tie of a chosen pair.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the plan is above the limit after both cuts of step 2;
- the plan has fewer nodes than the records of Y-02 and Y-04 together, or fewer than `floors.min_nodes`: write the number of the plan and the classes that are thin;

## Done when

| Command | Result |
|---|---|
| `node .engine/bin/museum.ts graph:plan` | at most 144,500 nodes and 289,000 relations |
| `grep Y-62 docs/work-orders/STATE.md` | the planned nodes and relations, beside the floor of `museum.json` |
| `python3 -I docs/work-orders/proof.py table docs/work-orders/proof/Y-62-pairs.md 12` | 12 rows, 0 open; each way was read from the built site |
| `grep -o 'href="/stair/?from=' dist/stair/index.html` piped to `wc -l` | 12 |
| `node .engine/bin/museum.ts private:check --on <today>`, then `npm run check`, `npm run build`, `npm run check:built` | all pass |

## Hand back

“Hand back, in every order” of this folder's README. Also: the numbers of the plan before and after; the classes that were cut.
