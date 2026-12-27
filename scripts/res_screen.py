"""Hard-block screen for the source resolver's harvesters (Iraq, 26 Dec 2026): the English pattern of openmuseum.py
(AGENTS.md list, groups active in Iraq after 2003, the conservative extras) plus Arabic names of the same groups.
Non-matches kept as in openmuseum.py. Ambiguous Arabic words (حماس "zeal", حزب الله in the Qur'anic sense) are matched
only as organisation phrases."""
import re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from openmuseum import blocked as _blocked_en

import os as _os, sys as _sys; _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from hard_block_lists import screen   # the names are not in this public file
AR = re.compile(
    screen("res_screen:AR-1"))


def blocked(*texts):
    t = " ".join(x for x in texts if x)
    return _blocked_en(t) or bool(AR.search(t))
