"""The lists of names that the screens of this folder use, read from a private file.

The museum names no listed organisation in any public file, so the lists are not in this repository. They stand in
one JSON file on the ground-work drive (or where HARD_BLOCK_LISTS points): a key for each screen, a pattern for each key.
Without that file a script stops: it never runs with an empty screen.
"""
import json, os, sys

PATH = os.environ.get("HARD_BLOCK_LISTS", "/Volumes/LaCie/country-museums/private/hard-block-lists.json")


def screen(key):
    try:
        with open(PATH, encoding="utf8") as f: pattern = json.load(f)[key]
    except (OSError, KeyError) as e:
        sys.exit(f"hard_block_lists: no list {key!r} in {PATH} ({type(e).__name__}); nothing is run without its screen")
    if len(pattern) < 40: sys.exit(f"hard_block_lists: the list {key!r} looks empty")
    return pattern


def tied_ids():
    """Wikidata ids tied to a listed organisation although their own label does not name it (a member, an attack's page).
    Private too; made by the shared tool hard_block_ties.py. Without the file nothing is run."""
    p = os.path.join(os.path.dirname(PATH), "hard-block-ids.json")
    try:
        with open(p, encoding="utf8") as f: ids = set(json.load(f))
    except (OSError, ValueError) as e:
        sys.exit(f"hard_block_lists: no list of ids in {p} ({type(e).__name__}); nothing is run without its screen")
    if len(ids) < 50: sys.exit("hard_block_lists: the list of ids looks empty")
    return ids


def by_office_only(rows):
    """The founder's decision of 26 December 2026 (engine docs/decisions.md, E25): some office holders are named by office only.
    Their ids stand in a private file. A row with an office keeps the office and its dates; a row without one is left out."""
    p = os.path.join(os.path.dirname(PATH), "office-only-ids.json")
    try:
        with open(p, encoding="utf8") as f: ids = set(json.load(f))
    except (OSError, ValueError) as e:
        sys.exit(f"hard_block_lists: no list of ids in {p} ({type(e).__name__}); nothing is run without it")
    out = []
    for r in rows:
        if r.get("id") not in ids: out.append(r)
        elif r.get("position"): out.append({k: r[k] for k in ("position", "position_id", "start", "end") if k in r} | {"en": r["position"], "note": "by office only (E25)"})
    return out
