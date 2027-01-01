# Y-04. The thirteen Rasulid sultans

I compared the selected list with the Yemen extract on 1 January 2027. The names and reigns below come from `ingest/selected/first.json`. I checked the seven candidate identifiers in the original part files and matched each file's SHA-256 to its manifest entry. The paths are relative to `wikidata/` in the harvest. A blank identification means I have yet to establish a match.

| Ruler | Reign | Candidate | Part | Evidence |
|---|---|---|---|---|
| al-Mansur Umar I | 1229–1250 | Q28494464 | `entities-extra/part-gemini-leads.jsonl.gz` | The item calls him Al-Mansur Umar and gives 1250 as the year of death. The Arabic name identifies Umar ibn Rasul. |
| al-Muzaffar Yusuf I | 1250–1295 | Q20394105 | `entities/part-00051.jsonl.gz` | The name matches. Two death statements give 1295, a third gives 1297. The selected list ends his reign in 1295. |
| al-Ashraf Umar II | 1295–1296 | Q16123878 | `entities/part-00017.jsonl.gz` | The name matches. The item names Yusuf I as his father and gives 1296 as the year of death. |
| al-Mu'ayyad Dawud | 1296–1321 | Q22688011 | `entities/part-00095.jsonl.gz` | The item calls him Daud bin Yusuf. It names Yusuf I as his father and gives 1321 as the year of death. |
| al-Mujahid Ali | 1321–1363 | — | — | Unresolved |
| al-Afdal al-Abbas | 1363–1377 | Q4702151 | `entities-extra/part-00000.jsonl.gz` | The name matches. The item gives 1376 as the year of death. The selected list ends his reign in 1377. Check this difference before joining. |
| al-Ashraf Isma'il I | 1377–1400 | Q12183466 | `entities/part-00006.jsonl.gz` | The name matches. The item names al-Afdal al-Abbas as his father and gives 1400 as the year of death. |
| al-Nasir Ahmad | 1400–1424 | Q22684129 | `entities-extra/part-00001.jsonl.gz` | The item calls him Al-Nasir Ahmad ibn Isma'il. It names Isma'il I as his father and gives 1424 as the year of death. |
| al-Mansur Abdallah | 1424–1427 | — | — | Unresolved |
| al-Ashraf Isma'il II | 1427–1428 | — | — | Unresolved |
| al-Zahir Yahya | 1428–1439 | — | — | Unresolved |
| al-Ashraf Isma'il III | 1439–1442 | — | — | Unresolved |
| al-Muzaffar Yusuf II | 1442–1454 | — | — | Unresolved |

The date of death and the end of a reign are separate claims. The importer also checks the spelling against the part file. Before adding identifiers, check the variant names and the two date differences, then rerun the import and compare the records.
