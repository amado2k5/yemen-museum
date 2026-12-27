# Y-09a · Open sources for the framed pages

| | |
|---|---|
| Museum | The Terraces, the museum of Yemen (`amado2k5/yemen-museum`) |
| Needs | Y-01 |
| May run beside | every other order of group A: it reads the harvest and the web, and changes no record. It shares `ingest/own-manifest.jsonl` (“Files that several orders write”) |
| Model | Opus |
| Size | 45 pages with 75 needed accounts that are not in hand; at most 20 minutes a page, so 15 hours at the most. Counted from the tables of the orders by `proof.py sources` |
| Second reader | yes: a fresh Sonnet opens every fifth row |

## Goal

Every page under a frame gets its accounts from texts that anyone can open. Whoever writes such a page finds a list that says which text speaks for whom, where it stands, and what it says; and what nobody could find is known before the writing begins.

## Read

- “Where an open source is looked for”, “A framed page” (steps 1, 3 and 4), “A text and its citations”, “Papers of the United Nations and of UNESCO”, “Records by hand” and “Work folders” of this folder's README.
- `docs/engineering/05-editorial-frames.md`, sections 1, 2 and 4.
- The table “The document of each account” in Y-30a, Y-30b, Y-30c, Y-50a, Y-50b, Y-51, Y-52a, Y-52b, Y-54a, Y-54b and Y-55. Nothing else of these orders is needed.

## Inputs

- The harvest, by its manifests, and `MUSEUM_OWN_RAW` with `ingest/own-manifest.jsonl` of Y-01.
- **The count today:** 47 pages; 2 have every needed account in hand, 5 have one gap, 40 would wait. `python3 -I docs/work-orders/proof.py sources` prints it page by page.
- **Files that this order writes:** `docs/work-orders/accounts-found.md` (new), `docs/work-orders/proof/Y-09a-reader.md` (new), files in `MUSEUM_OWN_RAW`, lines in `ingest/own-manifest.jsonl`, rows in `schema/closed-sites.json` for a host whose `robots.txt` refuses us, one row in `docs/work-orders/QUESTIONS.md`, `ingest/reports/private-lists.json`.
- **Not to be touched:** `data/`, `content/`, `schema/perspectives.json`, the harvest, and the orders themselves. No page is written here.
- **Example of a row of the first table,** which Y-54a has already and which is not copied:

  ```
  | `topic/the-people-of-the-ditch` | `As Sunni tradition tells it` | needed | Ibn Kathir (died 1373), commentary on the Qur'an, 85:4, in an abridged English translation | https://quran.com/al-buruj/4/tafsirs/en-tafisr-ibn-kathir | no licence printed: read and cited, no copy | yes: Ibn Kathir was a Sunni scholar of Damascus | on verse 85:4: after Ibn Ishaq, the people of Najran had taken the faith of a boy, and Dhu Nuwas made them choose between his own faith and death | 2026-12-27 |
  ```

## Steps

1. Branch `wo/Y-09a-open-sources` from `main`. Run `python3 -I docs/work-orders/proof.py sources` and keep its last three lines: they are “before”.
2. Write `docs/work-orders/accounts-found.md` with its title, one sentence on what it is, and two tables under the headings `## Found` and `## Searched for and not found`. The heads, letter by letter, because `proof.py` and twelve orders read them:

   ```
   | Page | Label | Needed or wished | Document | Address | Licence | Whose account, and why | What it says on the subject | Day |
   |---|---|---|---|---|---|---|---|---|

   | Page | Label | Needed or wished | Where it was looked for | Day |
   |---|---|---|---|---|
   ```

   - **Page:** the id between backticks, as step 3 prints it. **Label:** one label between backticks, letter by letter as in the order's table; two labels are two rows. An academic row has `Academic consensus`; which of the two academic labels the page gets, its own order says.
   - **Document:** author, title, year; for an article also its journal and number; for a text that another prints, both.
   - **Address:** the page that was opened, or `local_path` for a file of the harvest or of `own/`.
   - **Licence:** as the page itself prints it. Without a word on it: “no licence printed: read and cited, no copy”.
   - **Whose account, and why:** for an own account “yes” and the page that proves that author or publisher belongs to the community; for a state the office that speaks; for a scholar the place where they teach or published.
   - **What it says on the subject:** the page or paragraph, then one plain sentence in your own words, 40 words at the most. No quotation, and none of the words that section 2 of the frames leaves to those who use them.
   - **Day:** the day on which you opened it, as `2026-12-27`.
   - No cell holds the sign `|`.
3. **Search, page by page,** in this order of the table and for the accounts of its third column. A clock stands beside you: 20 minutes a page, and then the next one, also when nothing was found. The way and its rules are “Where an open source is looked for” of the README; the last column says where to look besides. It names places to look and proves nothing.

   | Page | Order | Needed, and not in hand | Look also at |
   |---|---|---|---|
   | `event/the-airlift-of-1949-and-1950` | Y-50a | `Academic consensus`, `Official position of Israel`, `The Jews of Yemen's own account` | for scholars open journals of Jewish studies and theses; for Israel the debates of its parliament and the statements of its government of 1949 and 1950; for the Jews of Yemen their associations and synagogues, and memoirs by authors who say that they left by this airlift |
   | `event/the-exile-to-mawza` | Y-50a | `Academic consensus`, `The Jews of Yemen's own account` | theses on the Jews of Yemen under the Qasimi imams; the poems of Shalom Shabazi in an edition out of copyright; the associations of the Jews of Yemen |
   | `topic/aden-and-the-protectorates` | Y-50a | `Academic consensus`, `The people of the south's own account` | theses on Aden and the federation; statements and memoirs of 1959 to 1967 by people of the south |
   | `event/the-end-of-the-imamate-and-the-war-to-1970` | Y-50a | `Academic consensus`, `The Zaydis' own account` | Orkaby's thesis first, then other theses; a statement of the royal side of 1962 to 1970, printed in the volumes of *Foreign Relations of the United States*, or a memoir by a Zaydi author |
   | `topic/slavery-and-its-end` | Y-50a | `Academic consensus` | Moorthy-Kloss 2024 at the publisher and in OAPEN; theses on slavery in Arabia |
   | `event/january-1986-in-aden` | Y-50b | `Official position of the People's Democratic Republic of Yemen`, `The people of the south's own account` | statements of the government in Aden of January to March 1986, as its own news agency gave them; memoirs and associations of people of the south |
   | `event/the-war-of-1994` | Y-50b | `Official position of Yemen` | the state news agency Saba and the site of the president for the summer of 1994; laws and decrees of that summer |
   | `event/2011-and-the-transition` | Y-50b | `Academic consensus` | journals and institutes on the agreement of November 2011 and on the conference of 2013 and 2014; theses |
   | `event/the-border-treaty-of-2000` | Y-51 | `Academic consensus` | theses and open law journals on the border |
   | `event/the-war-and-the-treaty-of-1934` | Y-51 | `Academic consensus` | theses on Imam Yahya and on Asir; texts of the 1930s that are out of copyright |
   | `event/the-border-agreed-with-oman-in-1992` | Y-51 | `Academic consensus`, `Official position of Yemen` | for scholars theses and law journals on the borders of Oman; for Yemen its law of ratification, the official journal, and the state news agency |
   | `topic/the-islands-of-the-red-sea-and-the-awards` | Y-51 | `Finding of the arbitral tribunal`, `Academic consensus`, `Official position of Yemen` | law journals and yearbooks that print or summarise the two awards; statements of Yemen's foreign ministry of 1995 to 1999; the Internet Archive for a page of the Court that it has kept |
   | `topic/the-old-city-of-sanaa-since-2015` | Y-52a | `Academic consensus` | open journals of heritage and archaeology; studies by satellite pictures |
   | `topic/the-damage-to-the-old-cities` | Y-52a | `Academic consensus` | open journals of heritage and archaeology; studies by satellite pictures |
   | `topic/the-hunger-and-the-cholera` | Y-52a | `Official position of Yemen` | the ministries of health and of planning, and the government's speeches on food and ports; never a statement of the authorities in Sana'a |
   | `event/six-rounds-of-war-in-sada` | Y-52b | `Academic consensus`, `Official position of Yemen` | journals and theses on the years 2004 to 2010; for the government the state news agency Saba and the president's speeches of those years |
   | `topic/strikes-by-unmanned-aircraft-since-2002` | Y-52b | `Academic consensus`, `Official position of Yemen` | law and health journals; for Yemen the president's speeches of 2012 and 2013 and the acts of its parliament of December 2013 |
   | `topic/attacks-by-armed-groups-on-ships-hotels-and-embassies` | Y-52b | `Academic consensus`, `Official position of the United States`, `Official position of Yemen` | for scholars journals on the safety of the sea; for the United States its State Department's archive of 2000 to 2009; for Yemen the state news agency. No title and no address that the hard block stops |
   | `person/queen-of-saba` | Y-54a | `Academic consensus`, `As Christian tradition tells it` | for scholars open journals on ancient South Arabia and museum essays; for the Christian account the Ethiopian book in Budge's English of 1922, by chapter, `queenofshebahero00budgrich` |
   | `event/the-breaking-of-the-dam-of-marib` | Y-54a | `Academic consensus` | the open issues of the Seminar for Arabian Studies; reports of the diggers at Marib |
   | `topic/the-people-of-the-ditch` | Y-54a | `Academic consensus`, `As Christian tradition tells it` | for scholars theses on Himyar and Najran; for the Christian account the letter of Simeon of Beth Arsham and the Book of the Himyarites in a translation out of copyright |
   | `event/the-year-of-the-elephant` | Y-54a | `Academic consensus` | open journals on the inscriptions of Abraha; theses |
   | `monument/the-grave-of-hud` | Y-54a | `Academic consensus`, `The Hadramis' own account` | theses on the visits to tombs in Hadramawt; for the Hadramis the families and societies of the valley and of Indonesia that print on this visit |
   | `topic/the-zaydi-imams` | Y-54b | `Academic consensus`, `The Zaydis' own account` | Eagle's thesis at Durham first, which also may print long passages of the old life of al-Hadi; for the Zaydis the text itself in an open edition |
   | `topic/shafii-and-zaydi` | Y-54b | `Academic consensus`, `The Zaydis' own account` | theses on law in Yemen; for the Zaydis a text of theirs on the two schools |
   | `topic/the-ismaili-states` | Y-54b | `Academic consensus`, `The Ismailis' own account` | the Institute of Ismaili Studies for articles by scholars; for the Ismailis the bodies of the two branches themselves |
   | `topic/the-sufis-of-hadramawt` | Y-54b | `Academic consensus`, `The Hadramis' own account` | theses on Tarim; for the Hadramis the sites of the houses of learning at Tarim |
   | `topic/the-early-leaves-of-the-great-mosque` | Y-54b | `As Sunni tradition tells it`, `Academic consensus` | theses and open journals on the early leaves; for the Sunni account a Sunni scholar or council on these leaves |
   | `topic/the-bronzes-of-the-highlands` | Y-55 | `Academic consensus` | the online catalogues of the museums that hold them, and open journals on bronze casting |
   | `topic/inscriptions-of-yemen-abroad` | Y-55 | `Academic consensus` | the corpus DASI, and open journals on inscriptions |
   | `topic/looting-since-2011` | Y-55 | `Academic consensus` | open journals of heritage and of law; theses on the trade |
   | `topic/the-preserved-bodies-of-the-rock-tombs` | Y-55 | `Academic consensus` | the article of 2025 at its journal, then other studies of the bodies |
   | `group/muhamasheen` | Y-30a | `Academic consensus` | Moorthy-Kloss 2024 at the publisher and in OAPEN; theses |
   | `group/tihamis` | Y-30a | `The Tihamis' own account`, `Academic consensus` | associations and newspapers of al-Hudaydah and Zabid; authors who say that they are of the Tihama; for scholars theses on the coast |
   | `group/hadramis` | Y-30a | `The Hadramis' own account`, `Academic consensus` | societies and houses of learning of Hadramawt; for scholars theses on the valley |
   | `topic/hadrami-diaspora` | Y-30a | `Academic consensus`, `The Hadramis abroad's own account` | the pages of the society in Jakarta that tell its history; for scholars open journals on Indonesia and the Indian Ocean |
   | `group/jews-of-yemen` | Y-30b | `The Jews of Yemen's own account`, `Academic consensus` | the associations and synagogues of the Jews of Yemen, their magazines and memoirs; for scholars open journals of Jewish studies |
   | `group/zaydis` | Y-30b | `The Zaydis' own account`, `Academic consensus` | Zaydi authors and foundations on their own school, none that took part in the fighting; for scholars Eagle's thesis |
   | `group/shafiis-of-yemen` | Y-30b | `The Shafi'is' own account`, `Academic consensus` | Umara in Kay's print of 1892, `yamanitsearlymed00umar`, his own words, by page; for scholars theses on law in Yemen |
   | `group/ismailis-of-yemen` | Y-30b | `The Ismailis' own account`, `Academic consensus` | the bodies of the Sulaymani and of the Tayyibi branch; for scholars the Institute of Ismaili Studies |
   | `group/bahais-of-yemen` | Y-30b | `The Baha'is' own account`, `Academic consensus` | Baha'i communities by their own national sites, and their news service, when its `robots.txt` allows; for scholars journals on religion and law |
   | `group/mahris` | Y-30c | `The Mahris' own account` | the poems in Liebhaber's article when its site lets us in; associations of al-Mahra; recordings with the speaker's name |
   | `group/soqotris` | Y-30c | `The Soqotris' own account` | associations of Socotra; tales and poems with the teller's name, in open archives of recordings |
   | `group/people-of-the-north` | Y-30c | `The people of the north's own account`, `Academic consensus` | authors and associations of the highlands who speak as people of the north; for scholars theses on the Yemen Arab Republic |
   | `group/people-of-the-south` | Y-30c | `The people of the south's own account` | associations and authors of Aden and the south who speak for themselves; none that took part in the fighting |

   **Begin with the leads:** `/Volumes/country-build/work/design/leads/yemen-chatgpt.md`, `/Volumes/country-build/work/design/leads/yemen-gemini.md`. ChatGPT and Gemini named them on 27 December 2026; nobody has opened them. A lead is no source: titles, authors and addresses can be wrong, and a row marked `closed` is a link at most. Each one passes the same test as every other text.

   **Then the rows that already count as in hand,** in every framed order of this folder, files of the harvest included: open each one, and write into `## Found` with page or paragraph what it says on the subject. A document that does not speak of its subject, that nobody can read, or that speaks for somebody else counts as missing from then on, and is looked for like the others. An official position never rests on a text that is silent on the matter. One study alone is no consensus.

4. **A text counts as found** when all four are true. Otherwise go on searching, and name it in the second table with what it lacks.
   - You opened it and stand at the place that speaks on the subject of the page. A text that says one sentence on it is too little: an account has 100 words or more.
   - Its holder is the holder of the label: a scholar for the academic account; the state itself or its own news agency, with a day, for an official position; a member or a body of the community for an own account; for a tradition a text that this tradition itself holds. A translation of the Qur'an by a member of another community is no Sunni document. A text of a community that a scholar prints word for word counts, and the row names both; what a historian or a newspaper reports of them does not.
   - Anyone can open it, without a login and without paying.
   - Neither its title nor its address is one that the hard block stops, and for the years since 2004 its author did not speak for a force that took part in the fighting.

   Two texts for one account are two rows; more than three are not written down. For the academic account look for three scholars, because fewer make the label `Academic debate`. A wished account gets a row when you meet its text on the way; nobody searches for one.
5. **When the 20 minutes are over and an account is not found,** write its row into the second table: the places by name, in the order in which you went, the words that you searched for and in which languages, and what came nearest. This row is the ground for the sentence “The museum has found no published text of <holder> on this subject.” An account that was found has no row there.
6. **Keep what may be kept,** as “Where an open source is looked for” says: a file in `MUSEUM_OWN_RAW` and its line in the manifest, in the shape of the lines that stand there. The name of the file is the slug of the page, a hyphen, and a short word for the text.
7. **The second reader,** a fresh Sonnet that has not seen the search, gets `accounts-found.md` alone and opens the rows 1, 6, 11 and so on of the first table: `python3 -I docs/work-orders/proof.py sources fifth` prints them. For each it writes one row into `docs/work-orders/proof/Y-09a-reader.md`: number, page, label, address, what the text says at that place in the reader's own words, and last “right” or what is wrong. It asks four things: does the address open; are author, title, year and licence as printed there; is the text the voice of its holder; does it say what the row says. **One wrong row:** repair it, and the reader opens the four rows after it too. **Three wrong rows or more:** the writer goes through the whole table again, and another fresh reader reads every fifth row, from row 2 on.
8. Run `python3 -I docs/work-orders/proof.py sources` again: its last three lines are now “after”. Write both, before and after, under the title of `accounts-found.md`. Ask `ground-work` once for what is missing (“Ask the ground work”): one row in `docs/work-orders/QUESTIONS.md` that points to the second table and names no page, because `proof.py` takes a page that is named there as one that waits, and only the order of the page may say that.

## Rules of this order

The rules of `docs/work-orders/README.md` of the engine apply. Only what is special stands here.

- Nobody writes a sentence of a page here, and nobody decides that a page waits: the order of the page does, after its own look.
- A blocked organisation is never written down, not as an author, not as a place where you looked, and not to say that it is blocked: “a source that the hard block stops” is enough, without its address.
- The authorities in Sana'a have no label: no statement of theirs is looked for, and none is a statement of Yemen.
- Where the engine gives an office without a name, the row has the office and the date. A living private person who is no author and no speaker of a body is not named.
- No book is asked for or bought, nobody writes to an author, and no account is made at any site.
- The same text may serve several pages: each page has its own row, with the place that speaks on its own subject.

**Stop and ask**, with the cases of “Stop and ask, in every order” of this folder's README (a subject of the frames that fits no kind; a class of record that the schema lacks; a check that fails and seems wrong; a source with an unclear licence), when:

- a text seems right and its author or publisher took part in the fighting since 2004, or you cannot tell;
- two bodies of one community each say that they alone speak for it: write both rows, and ask;
- a state's statement stands only on a host that is closed to us: write the link into the second table, and ask `ground-work` for a print.

## Done when

| Command | Result |
|---|---|
| `python3 -I docs/work-orders/proof.py sources` | “no fault”: every needed account that is not in hand by the tables of the orders (75 on 45 pages today) has a row in one of the two tables, every row has all its cells, a known page, a label of its order, a day, and no address on a closed host. It prints pages, in hand and waiting, before and after |
| `python3 -I docs/work-orders/proof.py sources fifth` | “no fault”: the reader's table has a row for each fifth row, and each ends with its answer |
| `node .engine/bin/museum.ts private:check --on <today>`, and then `npm run check` | both pass; `ingest/reports/private-lists.json` is committed |

## Hand back

“Hand back, in every order” of this folder's README. Also: the three lines before and after; the accounts found and not found, by label; the hosts that refused us.
