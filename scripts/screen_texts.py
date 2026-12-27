"""Screen harvested text files with the hard-block pattern of scripts/aco.py (BLOCKED_SY, NOT_BLOCKED_SY) and print
only counts, never names (Syria books helper, 26 Dec 2026). Files that match are listed by path in
logs/screen-texts-hits.txt for the lead to review; nothing is deleted.

  python3 scripts/screen_texts.py texts/wikisource datasets/zenodo
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT
import aco
B, NB = aco.BLOCKED_SY, aco.NOT_BLOCKED_SY
n = hits = 0; out = []
for top in sys.argv[1:]:
    for dp, _, fs in os.walk(os.path.join(ROOT, top)):
        for f in fs:
            if f.startswith("._") or not f.endswith((".wiki", ".csv", ".json", ".txt", ".xml")): continue
            p = os.path.join(dp, f); n += 1
            t = open(p, encoding="utf8", errors="replace").read()
            t = NB.sub(" ", t)
            if B.search(t): hits += 1; out.append(os.path.relpath(p, ROOT))
open(os.path.join(ROOT, "logs", "screen-texts-hits.txt"), "w", encoding="utf8").write("\n".join(out) + ("\n" if out else ""))
print(n, "files screened,", hits, "matched (paths in logs/screen-texts-hits.txt)", flush=True)
