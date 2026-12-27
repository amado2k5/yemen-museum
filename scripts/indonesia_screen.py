"""Hard-block screen for the Indonesia ground work (data-and-maps helper, 26 Dec 2026).

English and Arabic: the lists of res_screen.py, plus the Indonesian spellings of the listed groups that were active in
Indonesia and the region. Ambiguous short forms are not matched alone, the full names are. Two militias of the
Revolution (1944 to 1949) whose name only looks like that of a listed group are kept out of the match. The names stand
in the private file that hard_block_lists.py reads.

  python3 scripts/indonesia_screen.py <file> [...]     # prints, per file, the number of lines that trip the screen
Reports give counts only, never the names.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from res_screen import blocked as _blocked_base

import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import screen   # the names are not in this public file
EN = re.compile(screen("indonesia_screen:EN-1"), re.I)
AR = re.compile(screen("indonesia_screen:AR-1"))
# Militias of the Revolution, 1944 to 1949, whose name only looks like that of a listed group.
NOT_BLOCKED_ID = re.compile(screen("indonesia_screen:NOT_BLOCKED_ID-1"), re.I)


def blocked(*texts):
    t = NOT_BLOCKED_ID.sub(" ", " ".join(str(x) for x in texts if x))
    return _blocked_base(t) or bool(EN.search(t)) or bool(AR.search(t))


if __name__ == "__main__":
    for path in sys.argv[1:]:
        n = 0
        with open(path, encoding="utf8", errors="replace") as f:
            for line in f:
                if blocked(line): n += 1
        print(f"{n}\t{path}")
