# Yemen: decisions of the ground work (27 December 2026)

Made by Claude Code (Opus 5.6) under `country-museums/SOURCE-RULES.md` and the founder's earlier decisions. The founder can change any of them.

## Scope and safety

1. **Scope.** Today's Yemen with Socotra, in every era. The frame for land data is 41.5 to 55 E, 11.5 to 19.5 N.
2. **Listed organisations are named nowhere.** People with a part in one are left out of the check lists (85 rows of all kinds are left out). Victims, opponents, journalists, lawyers, officials and neutral battle titles stay. All 83 rows with a hit in the opening of their article were read on 27 December 2026.
3. **Former detainees who were never shown to have belonged to a group stay in the list.** Their accounts must say what was claimed, that it was not proven or was dropped, and name no organisation. If that cannot be told fairly, leave the person out.
4. **A battle or an attack whose subject is a listed organisation keeps its neutral title.** The account says "an armed group" and gives the source. Read `desc` before use: it was neutral in every row on this day.
5. **The raw Wikidata files hold items that the lists leave out.** Import from the lists, or screen again.
6. **Q9143904 is a real town whose Arabic name is a common word.** The safety check stops at it. It is not an organisation. Only the founder adds an exception to that check. Until then the row is left out of the public list and stands on the drive only.
   The same holds for two open articles, on King Kaleb of Aksum and on Byzantium, Aksum and Himyar: the address of their journal stops the check.
7. **No picture of the war.** `scripts/commons.py` turns away war pictures from 2014 on, ruins of the war, the dead, the wounded, refugees and human remains. It turns away by title, description and category, so look at each picture before it is shown.

## Places

8. **Five places have wrong coordinates in Wikidata:** Q5667075, Q5704405, Q5709620, Q5710624, Q16045278. Do not put them on a map from that source.
9. **9,783 places have no name.** Do not show them.
10. **Names from OpenStreetMap are ODbL:** credit its contributors, and keep a database made from it under the same licence.
11. **The ruler list holds errors of its source.** Wikidata mixes the office "Imam of Yemen" with imams of mosques. Check each ruler in a book before the reign is shown. Three Rasulid sultans (Isma'il II, Isma'il III, Yusuf II) were not found on Wikidata.

## Sources

12. **DASI, the corpus of South Arabian inscriptions: link only for now.** Since 2026 its texts are CC BY 4.0, its images are not. Its terms ask for no scraping, give the API on request, and discourage reuse beside interpretation made by AI. Nothing was taken. The founder may decide otherwise.
13. **The Louvre data set on Zenodo (23493628) has no texts:** about 149 inscriptions as descriptions only.
14. **Inscriptions with text** come from the open articles on Zenodo (about 19 to 22, in Arabic with readings) and from the old corpora on the book list. The request asked for at least 30: not met until the books are read.
15. **Museum records without pictures** (Smithsonian, Rijksmuseum, Wellcome, Penn): usable as facts, no image was saved.
16. **The National Museum of Asian Art gives no Yemen record in its open data.** 4,719 records were scanned; the zero was checked.
17. **Moberg's *Book of the Himyarites* (1924) is left out:** the scan is a lending copy.
18. **Articles under NC or ND, or with no licence on the page: link only.** Sites whose robots file bars programs were not fetched. The reasons are in the log of `scripts/article_pdfs.py`.
19. **`whc.unesco.org` and the United Nations' sites are closed to programs.** Their papers are on the list the founder saves by hand.
20. **Manuscripts:** the metadata of vHMML holds 811 records for Yemen (CC BY 4.0, pictures not free). It lies at `/Volumes/LaCie/religion-museums/datasets/manuscripts/vhmml/`. Link each to its page, copy no picture.
21. **Gemini's leads are advice, never a source** (`gemini-leads-2026-12-27.md`).

## Events that the first lists missed (27 December 2026)

- **Found:** the script knew only some kinds of event. The unification of 1990, the British capture of Aden in 1839, the events of January 1986, the referendums and the earthquakes were left out, although most entries had been downloaded. `scripts/event_gaps.py` shows what a list leaves out.
- **Repaired:** more kinds in `must_not_miss.py`, and Yemen's own in `event_types` of `countries/yemen.json`. 17 topics that were named but never downloaded as entries were fetched.
- **Left out by hand (`drop`):** three actions against pirates at sea, a referendum of the Libyan federation that Wikidata gives to Yemen, and an early raid whose name only sounds like Yemen.
- **To check before use:** the constitutional referendum "2013" (Q14509522): look whether it was ever held. Two entries tell of the same earthquake of 1991 (Q5938789, Q126178533).
- **Safety check:** the screen of names was widened. Nine more texts were flagged and read: all are events with neutral titles, and they stay.

## Laws, agreements and old texts (added on 27 December 2026)

- **From where:** the PA-X database (University of Edinburgh), the Constitute Project, the Digithèque MJP (University of Perpignan), and Wikisource in Arabic, English and French.
- **Rights:** the first three are read and cited only. Wikisource's copy is CC BY-SA 4.0; the text itself follows its own page.
- **Three pages of Wikisource are only covers of scans:** al-Khazraji's *al-Uqud al-lu'lu'iyya*, al-Ahdal's *Nathr al-durr al-maknun*, Zabara's *Nayl al-watar*. Al-Khazraji is on the book list (Redhouse's edition, five volumes); the other two are still missing.
- ***Al-Tijan*** is legend about the kings of Himyar as it was told in the first Islamic centuries. Show it as a source for the story, not for the facts.
- **Agreements name the parties of the wars.** Some parties are organisations that the museum never names. The files stay on the drive; screen every sentence that is taken from them.
