# Y-32 · The trades: incense, coffee, the roads, the crops, and the works of hands

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-07; Y-09 |
| May run beside | every other order of group B; it shares `site/data/pages.json`, `content/reviews/pages.json`, `ingest/order.json`, `ingest/own-manifest.jsonl` and `site/addresses.lock` (“Files that several orders write”) |
| Model | Opus; the readers of the card Opus |
| Size | 6 pages of 400 to 700 words, 1 short record and 1 card. Counted from section 2.19 of the information architecture (five trades) and from the ways out of section 2.24 (the crops of the terraces, the works of the Jews of Yemen) |
| Second reader | yes: two fresh readers for the card, and one for the page on the works of the Jews of Yemen |

## Goal

The header word “Trade” opens on real pages: what grew here, who carried it and how far it went. Two calm pages, on the crops of the terraces and on the works of the Jews of Yemen, are there for readers who come from the painful ones.

## Read

- `docs/engineering/03-information-architecture.md`, sections 2.9, 2.18, 2.19 and 2.24; `docs/engineering/05-editorial-frames.md`, section 5; the engine's `docs/engineering/08-editorial-method.md`, sections 4 and 9.
- “A text and its citations”, “Records by hand”, “The readings of a tension card” and “The proof of a content order” of this folder's README.

## Inputs

- **Sources, in the order in which they are opened:** *Incense:* the Periplus in the English of Schoff 1912, by chapter; Bent 1900, `southernarabia00bentuoft`; the articles on frankincense Q173486, myrrh Q203635 and the incense road Q754999; the inscriptions of Y-08. *Coffee:* Ukers 1935, `allabouttea00uker`, read and cited (its item name is the one that the article gives: look at the title page first); Niebuhr 1792 by page; the history of coffee Q2635744; an Arabic treatise on coffee of the sixteenth century in a named translation. *Sea roads:* the Periplus; the letters of the merchants of Aden in a named edition; the *Pearl-Strings*. *Crops:* the study of al-Ashraf Umar's book on farming, `https://journals.openedition.org/cmy/1892`; qat Q207642. *Works of the Jews of Yemen:* the holders' records of Y-05; Shalom Shabazi Q2916129; Yosef Qafih Q2911194.
- Example: `content/en/state/rasulids.md` for the form of a text; `content/tensions/origin-of-the-house-of-rasul.json` for a card.
- Record class: `topic`, kinds `history`, `craft` or `plant`: `plant` for frankincense and myrrh and for the crops, `craft` for the works of the Jews of Yemen, `history` for the others. `label` is the title, `desc` one sentence that a source says. Records of Y-04 stand; the others by hand in `ingest/selected/trades.json` with the step `{ "name": "trades", "run": "selected", "stage": "library", "list": "trades" }` at the end of `ingest/order.json`.
- **Files that this order writes:** the list and its step; six texts in `content/en/topic/` with their `.cites.json`; `content/tensions/where-coffee-was-first-drunk.json`; `cards` of `site/data/pages.json`; `content/reviews/pages.json`; `ingest/own-manifest.jsonl`; `site/addresses.lock`. Beside these, `schema/sources.json` with `data/source/` for a new source (“Records by hand”), and `ingest/reports/private-lists.json`.

## Steps

1. Branch `wo/Y-32-the-trades` from `main`. The six pages, each with the headings “Where it grew or was made”, “How it travelled”, “Who carried it” where the sources allow, 400 to 700 words, eight citations from three sources:

   | Record | Title | Carries |
   |---|---|---|
   | `topic/frankincense-and-myrrh` | Frankincense and myrrh | `tie`: “The resin came through the harbour of Qana and the town of Shabwa.” |
   | `topic/coffee-trade` | Coffee trade (other name “Coffee”) | `tie`: “Coffee grew on the terraces and was shipped from Mokha.” |
   | `topic/the-caravan-road` | The caravan road | an edge `about` to `route/frankincense-route` and to `place/marib` |
   | `topic/the-sea-roads` | The sea roads | an edge `about` to `place/aden` |
   | `topic/the-crops-of-the-terraces` | The crops of the terraces | an edge `in_area` to `area/escarpment` |
   | `topic/the-works-of-the-jews-of-yemen` | The works of the Jews of Yemen: silver, books and songs | `tie`: “Jewish silversmiths worked in Sana'a.” |

   A `tie` is a sentence that a source says; if the source says it otherwise, write what the source says.
2. **Frankincense and myrrh:** which grew where, by a botanist; that much of the frankincense came from Dhofar and the African coast and not only from here; the harbours, the taxes and the temples; what a load cost, only by a source that gives the number.
3. **Coffee:** Sufis of this land in the fifteenth century, as the sources of the history of coffee tell it; the terraces; Bayt al-Faqih and Mokha; the merchants of three seas; how the plant was taken to other lands; coffee today beside qat, with who counted.
4. **The card “Where coffee was first drunk”.** In `agreed`: the plant is native to the highlands of Ethiopia, by a botanist; the Arabic treatises that name Sufis of Yemen; the Ethiopian tale of the herder, as told, with the year of its first print. Its shape is that of “The tension cards” of this folder's README. Readings: two, each under `Academic debate`, with the scholars who hold it. The frames name “the Arabic sources of Yemen” and “the Ethiopian tradition”, for which the museum has no label: they stand in `agreed`, attributed. Place it in `cards` for `topic/coffee-trade`.
5. **Two subjects of “Shared subjects” of this folder's README.** The Hadrami families who travelled have their page from Y-30a, `topic/hadrami-diaspora`: no second one is written; `/trade/` lists it, and the page on the sea roads links to it once its readers have passed it. The spice trade has another home: one row in `ingest/selected/trades.json`, `id` `topic/spice-trade`, `kind` `history`, `label` “Spice trade of the islands”, `desc` “The trade in cloves, nutmeg and mace from the islands of the east”, `own` "indonesia", a `tie` such as “Spices from the islands were sold at Aden.”, read in a source, and `src`. It gets no text here.
6. **The works of the Jews of Yemen:** silver, manuscripts, weaving, songs and the poems of Shabazi, each by a thing that can be seen or a text that can be read. It is a page on work and art; the leaving belongs to Y-50a and gets one dated line. A fresh reader reads it.
7. Two fresh readers for the card; the line into `content/reviews/pages.json`. Build, look at `/trade/`: six pages of this order, the roads, and the page of Y-30a, each with its sentence; a trade without a page is not listed. `addresses:lock`.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- No price, weight or number of camels without its source and its year.
- “The incense road” is a modern name: say so once.
- Enslaved people were carried on the same ships: one sentence with a source, and the link to Y-50a's page once it is read.
- The Queen of Saba is not in these texts.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- the scholars on coffee split in a way that two readings cannot hold: three may stand;

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py words 400-700 content/en/topic/frankincense-and-myrrh.md content/en/topic/coffee-trade.md content/en/topic/the-caravan-road.md content/en/topic/the-sea-roads.md content/en/topic/the-crops-of-the-terraces.md content/en/topic/the-works-of-the-jews-of-yemen.md` | each 400 to 700 |
| `python3 -I docs/work-orders/proof.py cited 8/3` with the same six files | 8 citations or more, 3 sources or more in each |
| `for p in frankincense-and-myrrh coffee-trade the-caravan-road the-sea-roads the-crops-of-the-terraces the-works-of-the-jews-of-yemen; do if ! test -f dist/topic/$p/index.html; then echo $p; fi; done`, after the build | prints nothing, or only pages with a row in `docs/work-orders/QUESTIONS.md` |
| `python3 -I docs/work-orders/proof.py shared topic/coffee-trade topic/spice-trade` | both there, the second with `own` "indonesia" |
| `node .engine/bin/museum.ts check second-reader` | passes, and does not name the card as unread |
| `grep -c 't-where-coffee-was-first-drunk' dist/topic/coffee-trade/index.html`, after the line of the readers | 1 |
| “The proof of a content order” of this folder's README | all rows |

## Hand back

“Hand back, in every order” of this folder's README. Also: words, citations and sources of each page; the answers of both readers on the card.
