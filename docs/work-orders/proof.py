#!/usr/bin/env python3
"""The proofs of "Done when" that no command of the engine gives. Standard library only; it reads and changes nothing.

Run it from the root of the museum:  python3 -I docs/work-orders/proof.py <command> …
  words [600-900] <text> …      words of each text, without its head, headings, citations and directives; with limits: which text is outside
  cited [10/4] <text> …         citations, and the number of different sources; with limits: the least of each
  views [core=300-600] [account=100-200] [page=400-700] <text> …
                                words of the agreed core and of each `:: view`; an account that is short, or 1.5 times as long as another,
                                is a warning and no fault; two accounts that only state a gap are a fault
  parts <story> …               words and citations of each part, and the stops without a record
  road <text or list>           the distance in km between one stop and the next, from the positions of the records
  accounts <order>              the rows of docs/work-orders/accounts.md of that order: no text, outside the form (120 to 300 words, 3 citations,
                                2 sources), or no page in dist/
  accounts all                  the whole table: rows by order, records that stand twice, unknown orders, first ranks without a row
  names <order>                 the Q numbers under "must have a page" in that order: record, and page in dist/; a row of QUESTIONS.md excuses one.
                                In the orders of the eras (Y-10 to Y-19c) names without a record are one number, never a list
  lies <order>                  the pairs "Q… north of Q…" and "Q… east of Q…" of that order, against the records
  table <file> [n]              the rows of the first table of a file; a row whose last cell is empty is open; n is the least number
                                with texts after n: n rows for each text that goes in (a page that waits is not counted)
  columns <text> …              an era with two columns: "The north" and "The south" are there, the longer at most 1.2 times the shorter
  base                          the lists of Y-01: eras, governorates, holders, sources, states.json, caution.json, former.json, the 20 own files
  units                         the 22 rows of schema/admin.json: record, its key x.unit, and its page when dist/ is there
  shared [state | <id> …]       “Shared subjects” of the README against data/ and the engine's registry: each id there, with its label and its `own`
  contested                     the rows "contested" of ingest/places.json and ingest/wikidata.json against the flags in data/
  pictures                      pictures that wait (waiting.mjs and the Commons queue); a row of QUESTIONS.md excuses one; the rows of ingest/alt.json
  lines                         ingest/unit-lines.json: 22 units by 13 eras, each a line with its source, or "none"
  stories                       docs/work-orders/stories.json: 30 candidates, 19 taken; their stops, eras and heights
  sources                       the framed pages, from the tables “The document of each account” of the orders and from accounts-found.md of Y-09a:
                                page by page what is not in hand; the count before and after Y-09a; each account has its row
  sources fifth                 the rows 1, 6, 11 … of accounts-found.md, and whether the reader of Y-09a has answered each
It ends with 1 when something is missing.
"""
import collections
import glob
import hashlib
import json
import math
import os
import re
import subprocess
import sys

CITE = re.compile(r'\{cite:([^\s}]+)[^}]*\}')


def text(path):
    with open(path, encoding='utf-8') as f:
        raw = f.read()
    return re.sub(r'\A---\n.*?\n---\n', '', raw, flags=re.S)


def words(body):
    body = re.sub(r'(?m)^(::|#).*$', '', CITE.sub('', body))
    return len(re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*", body))


def limits(args, form):
    """Takes a first word such as 600-900 or 10/4 from the list of files."""
    m = re.fullmatch(form, args[0]) if args else None
    files = args[1:] if m else args
    if not files:
        sys.exit('no text is named')
    return [int(x) for x in m.groups()] if m else None, files


def asked():
    """What stands in QUESTIONS.md: an id or a number there has its question and is no fault."""
    with open('docs/work-orders/QUESTIONS.md', encoding='utf-8') as f:
        return set(re.findall(r'Q\d+|[a-z]+/[a-z0-9-]+', f.read()))


def records():
    out = {}
    for path in sorted(glob.glob('data/*/*.jsonl')):
        if os.path.basename(path).startswith('._'):
            continue
        with open(path, encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    r = json.loads(line)
                    out[r['id']] = r
    return out


def page(r):
    cls, slug = r['id'].split('/', 1)
    cls = {'period': 'era', 'area': 'height'}.get(cls, cls)
    return os.path.exists(f'dist/{cls}/{slug}/index.html')


def order_file(order):
    found = glob.glob(f'docs/work-orders/{order}-*.md')
    if len(found) != 1:
        sys.exit(f'no order {order}')
    with open(found[0], encoding='utf-8') as f:
        return f.read()


def rows(path):
    """The rows of the first table of a file, as lists of cells."""
    out = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('|'):
                out.append([c.strip() for c in line.strip().strip('|').split('|')] if not line.rstrip().endswith('||')
                           else [c.strip() for c in line.strip()[1:-1].split('|')])
            elif out:
                break
    if len(out) < 2:
        sys.exit(f'no table in {path}')
    return out[2:]


def targets(r, *predicates):
    return [e[1] for e in r.get('rel', []) if e[0] in predicates]


def ages():
    with open('schema/periods.json', encoding='utf-8') as f:
        return json.load(f)['chapters']


def age(r, chapters):
    given = targets(r, 'in_period')
    if given:
        return given[0]
    y = (r.get('start') or r.get('end') or {}).get('y')
    if y is None:
        return None
    here = [c for c in chapters if c['start'] <= y and (c['end'] is None or y < c['end'])]
    return min(here, key=lambda c: (c['end'] or 9999) - c['start'])['id'] if here else None


def land(r, recs, depth=0):
    given = targets(r, 'in_area')
    if given or depth > 3:
        return given[0] if given else None
    for t in targets(r, 'located_in', 'part_of', 'found_at', 'made_in', 'occurred_at', 'buried_in', 'died_in', 'born_in'):
        got = land(recs[t], recs, depth + 1) if t in recs else None
        if got:
            return got
    return None


def km(a, b):
    (p, q), (s, t) = ([math.radians(x) for x in v] for v in (a, b))
    h = math.sin((s - p) / 2) ** 2 + math.cos(p) * math.cos(s) * math.sin((t - q) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def c_words(args):
    least, files = limits(args, r'(\d+)-(\d+)')
    bad = False
    for f in files:
        n = words(text(f))
        wrong = n == 0 or bool(least) and not least[0] <= n <= least[1]
        bad |= wrong
        print(n, f, 'OUTSIDE' if wrong else '', sep='\t')
    return bad


def c_cited(args):
    least, files = limits(args, r'(\d+)/(\d+)')
    least, bad = least or [1, 1], False
    for f in files:
        got = CITE.findall(text(f))
        wrong = len(got) < least[0] or len(set(got)) < least[1]
        bad |= wrong
        print(f'{len(got)} citations', f'{len(set(got))} sources', f, 'TOO FEW' if wrong else '', sep='\t')
    return bad


GAP = 'The museum has found no published text of'


def c_views(args):
    size, files = {'core': (300, 600), 'account': (100, 200), 'page': None}, []
    for a in args:
        m = re.fullmatch(r'(core|account|page)=(\d+)-(\d+)', a)
        if m:
            size[m[1]] = (int(m[2]), int(m[3]))
        else:
            files.append(a)
    if not files:
        sys.exit('no text is named')
    if size['page'] and not any(a.startswith('core=') for a in args):
        size['core'] = None
    bad = False

    def out(n, kind):
        return '' if not size[kind] or size[kind][0] <= n <= size[kind][1] else f'OUTSIDE {size[kind][0]} to {size[kind][1]}'
    for f in files:
        # A view ends at the next `:: view` or at its `:: end`. What stands before the first view is the core.
        core, views, here = [], [], None
        for line in text(f).split('\n'):
            head = re.match(r':: view (.+)$', line)
            if head:
                here = []
                views.append((head[1].strip(), here))
            elif re.match(r':: end\s*$', line):
                here = None
            elif here is not None:
                here.append(line)
            elif not views:
                core.append(line)
        n = words('\n'.join(core))
        say = [(n, 'agreed core', out(n, 'core'))]
        for label, lines in views:
            body = '\n'.join(lines)
            n = words(body)
            if not CITE.search(body):
                wrong = 'NO CITATION'
            elif GAP in body:
                wrong = 'warning: states a gap'
            elif size['account'] and n < size['account'][0]:
                wrong = 'warning: short; the page says why'
            else:
                wrong = out(n, 'account')
            say.append((n, label, wrong))
        whole = words(text(f))
        say.append((whole, 'the whole page', out(whole, 'page')))
        bodies = ['\n'.join(x) for _, x in views]
        gaps = sum(GAP in x for x in bodies)
        sizes = [words(x) for x in bodies if GAP not in x]
        ratio = max(sizes) / max(min(sizes), 1) if sizes else 0
        say.append((f'{ratio:.2f}', 'longest against shortest', 'warning: more than 1.5; an aim' if ratio > 1.5 else ''))
        say.append((gaps, 'gaps stated', 'THE PAGE WAITS' if gaps > 1 else ''))
        say.append((len(views), 'accounts', 'FEWER THAN 2' if len(views) < 2 else ''))
        print(f)
        for row in say:
            print('', *row, sep='\t')
            bad |= bool(row[2]) and not row[2].startswith('warning')
    return bad


def c_parts(files):
    recs, bad = records(), False
    for f in files:
        body = text(f)
        parts = re.split(r'(?m)^## (.+)$', body)
        print(f'{words(body)}\tthe whole\t{f}')
        for title, part in zip(parts[1::2], parts[2::2]):
            ids = re.findall(r'(?m)^:: (?:place|period|see) (\S+)', part)
            lost = [i for i in ids if i not in recs]
            n = len(CITE.findall(part))
            bad |= bool(lost) or n == 0 or ':: place' not in part
            print(f'{words(part)}\t{title}\t{n} citations' + (f'\tno record: {", ".join(lost)}' if lost else ''))
        print(f'{len(parts) // 2}\tparts')
    return bad


def c_road(files):
    recs, bad = records(), False
    for f in files:
        with open(f, encoding='utf-8') as h:
            raw = h.read()
        if f.endswith('.json'):
            lists = {r['id']: r.get('stops', []) for r in json.loads(raw)['records']}
        else:
            lists = {f: re.findall(r'(?m)^:: place (\S+)', raw)}
        for name, stops in lists.items():
            bare = f.endswith('.json') and any(not isinstance(s, dict) or 's' not in s for s in stops)
            bad |= len(stops) < 3 or bare
            print(name, f'{len(stops)} stops', 'a stop without its source (s)' if bare else '', sep='\t')
            last = None
            for s in stops:
                i = s.get('id') if isinstance(s, dict) else s
                geo = recs.get(i, {}).get('geo') or (s.get('geo') if isinstance(s, dict) else None)
                say = i or s.get('t')
                print(f'  {km(last, geo):.1f} km' if last and geo else '  -', say, '' if geo else '(no position)', sep='\t')
                last = geo or last
    return bad


def c_accounts(args):
    if args == ['all']:
        return all_accounts()
    if not args:
        sys.exit('name an order, or "all"')
    recs, bad, mine = records(), 0, []
    for r in rows('docs/work-orders/accounts.md'):
        if r[-1] == args[0]:
            mine.append(r[0].strip('`'))
    for i in mine:
        f = f'content/en/{i}.md'
        if not os.path.exists(f):
            say = 'no text'
        else:
            body = text(f)
            got = CITE.findall(body)
            say = ', '.join(x for x in (
                f'{words(body)} words' if not 120 <= words(body) <= 300 else '',
                f'{len(got)} citations' if len(got) < 3 else '',
                'one source' if len(set(got)) < 2 else '',
                'no record' if i not in recs else '' if page(recs[i]) else 'no page in dist/') if x)
        if say:
            bad += 1
            print(i, say, sep='\t')
    print(f'{len(mine)} accounts of {args[0]}, {bad} missing or outside the form')
    return bad or not mine


def all_accounts():
    listed = [(r[0].strip('`'), r[-1]) for r in rows('docs/work-orders/accounts.md')]
    orders = {os.path.basename(f).split('-')[1] for f in glob.glob('docs/work-orders/Y-*.md')}
    twice = [i for i, n in collections.Counter(i for i, _ in listed).items() if n > 1]
    unknown = [r for r in listed if r[1].removeprefix('Y-') not in orders]
    for o, n in sorted(collections.Counter(o for _, o in listed).items()):
        print(n, o, sep='\t')
    ids = {i for i, _ in listed}
    print('without a row, of the first rank:', *sorted(i for i, r in records().items() if r.get('imp') == 1 and i not in ids))
    print(f'{len(listed)} rows; twice: {twice}; unknown order: {unknown}')
    return twice or unknown or not listed


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def c_columns(files):
    bad = not files
    for f in files:
        parts = dict(zip(*[iter(re.split(r'(?m)^## (.+)$', text(f))[1:])] * 2))
        north, south = (words(parts.get(k, '')) for k in ('The north', 'The south'))
        wrong = not north or not south or max(north, south) > 1.2 * min(north, south)
        bad |= wrong
        print(f'north {north}', f'south {south}', f, 'UNEQUAL OR MISSING' if wrong else '', sep='\t')
    return bad


def c_base(_):
    bad = []
    chapters = ages()
    if [c['n'] for c in chapters] != list(range(1, 14)):
        bad.append(f'{len(chapters)} eras, and 1 to 13 are asked')
    for a, b in zip(chapters, chapters[1:]):
        if a['end'] is None or (b['start'] != a['end'] and (a['n'], b['start']) not in ((2, -110), (9, 1839), (11, 1962))):
            bad.append(f'era {b["n"]} does not follow era {a["n"]}')
    if 'end' not in chapters[-1] or chapters[-1]['end'] is not None:
        bad.append('the last era needs "end": null')
    bad += [f'era {c["n"]} has no line' for c in chapters if not c.get('long')]
    units = load('schema/admin.json')['units']
    if len(units) != 22:
        bad.append(f'{len(units)} units, and 22 are asked')
    bad += [f'{u["unit"]} has no record' for u in units if not str(u.get('record', '')).startswith('place/')]
    bad += [f'{u["unit"]} has no item' for u in units if not re.fullmatch(r'Q[1-9]\d*', str(u.get('item', '')))]
    known = {s['id'] for s in load('schema/sources.json')['sources']}
    holders = load('schema/holders.json')['holders']
    if len(holders) < 14 or len(known) < 25:
        bad.append(f'{len(holders)} holders and {len(known)} sources; at least 14 and 25 are asked')
    for old, new in (('source/met-open-access', 'source/met'), ('period/rasulid-sultans', 'period/ayyubids-and-rasulids')):
        if load('schema/former.json')['former'].get(old) != new:
            bad.append(f'former.json does not lead {old} to {new}')
    bad += [f'{h["id"]}: no source {h["source"]}' for h in holders if h['source'] not in known]
    states, caution = load('schema/states.json'), load('schema/caution.json')
    bad += [f'states.json lacks {k}' for k in ('line', 'dynasties', 'eras', 'others', 'out') if not isinstance(states.get(k), list)]
    bad += [f'caution.json: {k}' for k in ('person_desc', 'person_occupation', 'event_desc') if caution.get(k) != '(?!)']
    own = os.environ.get('MUSEUM_OWN_RAW', '/Volumes/country-build/work/yemen/own')
    good = total = 0
    with open('ingest/own-manifest.jsonl', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                r, total = json.loads(line), total + 1
                path = os.path.join(own, r['local_path'])
                if os.path.exists(path):
                    with open(path, 'rb') as g:
                        good += hashlib.sha256(g.read()).hexdigest() == r['sha256']
    if good != total or total < 20:
        bad.append('own files are missing or differ, or the manifest names fewer than 20')
    print(*bad, sep='\n') if bad else None
    print(f'{len(chapters)} eras, {len(units)} units, {len(holders)} holders, {len(known)} sources, {good} of {total} own files, {len(bad)} faults')
    return bad


def c_units(_):
    recs, bad = records(), []
    units = load('schema/admin.json')['units']
    for u in units:
        r = recs.get(u.get('record'))
        if not r:
            bad.append(f'{u["unit"]}: no record {u.get("record")}')
        elif r.get('x', {}).get('unit') != u['unit']:
            bad.append(f'{r["id"]}: x.unit is {r.get("x", {}).get("unit")}')
        elif os.path.isdir('dist') and not page(r):
            bad.append(f'{r["id"]}: no page in dist/')
    print(*bad, sep='\n') if bad else None
    print(f'{len(units)} units, {len(bad)} faults')
    return bad or len(units) != 22


def c_shared(args):
    """The registry of the engine says which ids are shared; a row of QUESTIONS.md excuses a record that no source allows."""
    recs, bad, n = records(), 0, 0
    excused = asked()
    for s in load('.engine/registry/subjects.json')['subjects']:
        i, home = s['id'], s['home']
        if home != 'yemen' and 'yemen' not in s['also']:
            continue
        if args and i not in args and i.split('/')[0] not in args:
            continue
        n += 1
        r = recs.get(i)
        own = home if home not in ('yemen', None) else None
        if not r:
            why = 'a row in QUESTIONS.md' if i in excused else 'NOT THERE'
        elif r.get('own') != own:
            why = f'own is {r.get("own")}, and {own} is asked'
        elif r.get('label') != s['label']:
            why = f'the label is {r.get("label")}, and {s["label"]} is asked'
        else:
            continue
        bad += why != 'a row in QUESTIONS.md'
        print(i, why, sep='\t')
    print(f'{n} shared subjects, {bad} faults')
    return bad or not n


def c_contested(_):
    want = {}
    for f in ('ingest/places.json', 'ingest/wikidata.json'):
        want.update({r[0]: r[1] for r in load(f)['contested']})
    by = {str(r['ext']['wikidata']): r for r in records().values() if r.get('ext', {}).get('wikidata')}
    bare = [by[q]['id'] for q in want if q in by and 'contested' not in by[q].get('flags', [])]
    # Who has no record is a number, never a list (“Nobody can read who was left out”).
    print(f'{sum(q not in by for q in want)} rows have no record')
    print(f'{len(want)} rows, {len(bare)} records without the flag', *bare)
    return bare


def c_pictures(_):
    got = subprocess.run(['node', 'docs/work-orders/waiting.mjs'], capture_output=True, text=True)
    if got.returncode:
        sys.exit('docs/work-orders/waiting.mjs did not run: ' + next((x for x in got.stderr.splitlines() if 'Error' in x), 'no message'))
    waiting = [line.split('\t')[0] for line in got.stdout.splitlines() if line]
    queue = 'ingest/reports/commons-queue.jsonl'
    if os.path.exists(queue):
        seen = {r['id'] for r in load('content/reviews/media.json')['reviewed']}
        with open(queue, encoding='utf-8') as f:
            waiting += [i for i in (json.loads(line)['id'] for line in f if line.strip()) if i not in seen]
    waiting = list(dict.fromkeys(waiting))
    excused = asked()
    left = [i for i in waiting if i not in excused]
    alt = load('ingest/alt.json')
    alt = alt if isinstance(alt, list) else next(v for v in alt.values() if isinstance(v, list))
    broken = [r for r in alt if len(r) != 3 or not all(str(x).strip() for x in r)]
    first = {r['img'][0] for r in records().values() if r.get('img') and r.get('imp') in (1, 2)}
    none = sorted(first - {r[0] for r in alt})
    print(*('waits: ' + i for i in left), *('no words: ' + i for i in none), sep='\n')
    print(f'{len(waiting)} waiting, {len(left)} of them without a row in QUESTIONS.md; {len(alt)} rows of words, {len(broken)} broken; {len(none)} first pictures without words')
    return left or broken or none


def c_names(args):
    steps = order_file(args[0]).split('\n## Steps')[1].split('\n## Rules')[0]
    want = []
    for line in steps.splitlines():
        if 'must have a page' in line:
            want += re.findall(r'\bQ\d+\b', line.split('must have a page', 1)[1])
    recs, excused = records(), asked()
    by = {str(r['ext']['wikidata']): r for r in recs.values() if r.get('ext', {}).get('wikidata')}
    lost = told = 0
    era = re.match(r'Y-1\d', args[0])
    if era:
        # Some of these names are of persons: who has no record is counted, and never listed (rule “Nobody can read who was left out”).
        print(f'{sum(q not in by for q in set(want))} of {len(set(want))} names have no record')
        want = [q for q in want if q in by]
    for q in dict.fromkeys(want):
        r = by.get(q)
        say = 'no record' if not r else '' if page(r) else 'no page in dist/'
        if say:
            if q in excused:
                told += 1
                say += ', and a row in QUESTIONS.md'
            else:
                lost += 1
            print(q, r['id'] if r else '-', say, sep='\t')
    print(f'{len(set(want))} names, {lost} without a page and without a row in QUESTIONS.md, {told} with a row')
    return lost or not want


def c_lies(args):
    by = {str(r['ext']['wikidata']): r for r in records().values() if r.get('ext', {}).get('wikidata')}
    pairs = re.findall(r'(Q\d+)\W+(north|east) of\W[^|\n]*?(Q\d+)', order_file(args[0]))
    bad = not pairs
    for a, way, b in pairs:
        axis = 0 if way == 'north' else 1
        ra, rb = by.get(a), by.get(b)
        if not (ra and rb and ra.get('geo') and rb.get('geo')):
            say = 'no record or no position'
        else:
            say = 'right' if ra['geo'][axis] > rb['geo'][axis] else 'WRONG'
        bad |= say != 'right'
        print(ra['id'] if ra else a, f'{way} of', rb['id'] if rb else b, say, sep='\t')
    return bad


def c_table(args):
    got = rows(args[0])
    openrows = [r for r in got if not r[-1]]
    for r in openrows:
        print('open:', *r[:3], sep='\t')
    print(f'{len(got)} rows, {len(openrows)} open')
    return bool(openrows) or len(got) < int(args[1] if len(args) > 1 else 0) * max(1, len(args[2:]))


def c_lines(_):
    units = [u['unit'] for u in load('schema/admin.json')['units']]
    chapters = [c['id'] for c in ages()]
    known = {r for r in records() if r.startswith('source/')}
    got = load('ingest/unit-lines.json')['lines']
    bad, told, none = [f'unknown unit {u}' for u in got if u not in units], 0, 0
    for u in units:
        bad += [f'{u}: unknown era {c}' for c in got.get(u, {}) if c not in chapters]
        for c in chapters:
            x = got.get(u, {}).get(c)
            if x == {'none': True}:
                none += 1
            elif not x or not str(x.get('line', '')).strip():
                bad.append(f'{u} {c}: nothing')
            else:
                told += 1
                bad += [f'{u} {c}: {len(x["line"])} signs'] if len(x['line']) > 200 else []
                bad += [f'{u} {c}: no source {x.get("src")}'] if x.get('src') not in known else []
                bad += [f'{u} {c}: no place in the source ("at")'] if not str(x.get('at', '')).strip() else []
    print(*bad, sep='\n') if bad else None
    print(f'{len(units)} units by {len(chapters)} eras: {told} lines, {none} "none", {len(bad)} faults')
    return bad


def c_stories(_):
    with open('docs/work-orders/stories.json', encoding='utf-8') as f:
        listed = json.load(f)['stories']
    recs, chapters, bad = records(), ages(), False
    seen = {True: (collections.Counter(), collections.Counter(), collections.Counter()),
            False: (collections.Counter(), collections.Counter(), collections.Counter())}
    for s in listed:
        lost = [i for i in s['stops'] if i not in recs]
        here = [recs[i] for i in s['stops'] if i in recs]
        lands = [x for x in (land(r, recs) for r in here) if x]
        most = collections.Counter(lands).most_common(1)
        home = most[0][0] if most and most[0][1] * 2 > len(s['stops']) else None
        full = sum(len(r.get('src', [])) > 1 for r in here)
        for chosen in {False, s.get('taken') is not None}:
            a, l, h = seen[chosen]
            a.update({x for x in (age(r, chapters) for r in here) if x})
            l.update(set(lands))
            h.update([home] if home else [])
        if lost or not 5 <= len(s['stops']) <= 8:
            bad = True
            print(s['title'], f'{len(s["stops"])} stops', 'no record: ' + ', '.join(lost) if lost else '', sep='\t')
        else:
            print(s.get('taken', '-'), s['title'], home or 'no one height', f'{full} of {len(here)} full', sep='\t')
    # The walk from Zabid up to Ta'izz is chosen from the start.
    walk = [recs[i] for i in re.findall(r'(?m)^:: place (\S+)', text('content/en/story/from-zabid-up-to-taizz.md')) if i in recs]
    a, l, h = seen[True]
    a.update({x for x in (age(r, chapters) for r in walk) if x})
    lands = [x for x in (land(r, recs) for r in walk) if x]
    l.update(set(lands))
    most = collections.Counter(lands).most_common(1)
    h.update([most[0][0]] if most and most[0][1] * 2 > len(walk) else [])
    taken = sorted(s['taken'] for s in listed if s.get('taken') is not None)
    faults = [] if len(listed) == 30 else [f'{len(listed)} candidates, and 30 are asked']
    if taken != list(range(1, 20)):
        faults.append(f'{len(taken)} are taken, and the numbers 1 to 19 are asked')
    every = [x['id'] for x in load('schema/areas.json')['areas']]
    for chosen, name, most in ((False, 'the candidates', 10), (True, 'the chosen and the walk', 6)):
        a, l, h = seen[chosen]
        faults += [f'{name}: no stop in the era {c["n"]}' for c in chapters if not a[c['id']]]
        faults += [f'{name}: {k} is touched {l[k]} times, and 2 are asked' for k in every if l[k] < 2]
        faults += [f'{name}: {n} lie on {k}, and {most} is the most' for k, n in h.items() if n > most]
        print(f'{name}: eras', *(f'{c["n"]}:{a[c["id"]]}' for c in chapters))
        print(f'{name}: heights touched', *(f'{k.split("/")[1]}:{n}' for k, n in sorted(l.items())))
        print(f'{name}: lie on', *(f'{k.split("/")[1]}:{n}' for k, n in sorted(h.items())))
    print(*faults, sep='\n') if faults else None
    return bad or faults


FOUND, READER = 'docs/work-orders/accounts-found.md', 'docs/work-orders/proof/Y-09a-reader.md'
HEAD = '| Page | Label | Needed or wished |'
CLOSED = re.compile(r'(?<![/\w])https?://([a-z0-9-]+\.)*(un\.org|undocs\.org|unesco\.org|persee\.fr|pca-cpa\.org|casebook\.icrc\.org|bic\.org|asia\.si\.edu)')


# The 27 December browser rule permits sources read in Chrome. Keep the
# closed-host check for all other addresses and future unverified documents.
CHROME_READ = {
    'https://www.bic.org/situation-in-yemen/background',
    'https://www.un.org/depts/los/LEGISLATIONANDTREATIES/PDFFILES/TREATIES/OMN-YEM1992IB.PDF',
}


# These UN records were read through the web reader on 28 December.
# The browser did not show the relevant passages. Only these exact addresses qualify.
WEB_READ = {
    'https://legal.un.org/riaa/cases/vol_XXII/209-332.pdf',
    'https://legal.un.org/riaa/cases/vol_XXII/335-410.pdf',
    'https://digitallibrary.un.org/nanna/record/286467/files/A_54_PV.19-EN.pdf?registerDownload=1&version=1&withMetadata=0&withWatermark=0#page=23',
    'https://documents.un.org/api/symbol/access?l=en&s=S/PV.7999&t=pdf',
}


def same(label):
    """The two academic labels are one account."""
    return 'Academic' if label.startswith('Academic ') else label


def cells(line):
    return [c.strip() for c in line.strip()[1:-1].split('|')]


def framed_pages():
    """page -> its order, its accounts, the needed ones and those in hand, from the tables of the framed orders."""
    out = {}
    for path in sorted(glob.glob('docs/work-orders/Y-*.md')):
        inside = False
        with open(path, encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line.startswith(HEAD + ' Document | State |'):
                    inside = True
                    continue
                if not line.startswith('|'):
                    inside = False
                if not inside or line.startswith('|---'):
                    continue
                pages, label, need, _, where = cells(line)
                pages = re.findall(r'`([^`]+)`', pages)
                labels = [same(x) for x in re.findall(r'`([^`]+)`', label)]
                named = re.findall(r'`([^`]+)`', need)
                for page in pages:
                    p = out.setdefault(page, {'order': os.path.basename(path)[:5].rstrip('-'), 'all': set(), 'need': set(), 'hand': set()})
                    p['all'].update(labels)
                    if need == 'needed' or page in named:
                        p['need'].update(labels)
                    if where.startswith(('harvest', 'opened', 'own/')):
                        p['hand'].update(labels)
    return out


def state(page, p, hand):
    """The needed accounts that are not in hand, and: full, one gap, or waits ("A framed page", step 4)."""
    gaps = sorted(x for x in p['need'] - hand)
    own = p['order'].startswith('Y-30') and any(x.endswith('own account') for x in gaps)
    return gaps, 'waits' if len(gaps) > 1 or len(hand) < 2 or own else 'one gap' if gaps else 'full'


def found_tables():
    """The rows of the two tables of accounts-found.md, with their numbers of cells."""
    out, now = {9: [], 5: []}, None
    if os.path.exists(FOUND):
        with open(FOUND, encoding='utf-8') as f:
            for line in f:
                if line.startswith(HEAD):
                    now = len(cells(line))
                elif not line.startswith('|'):
                    now = None
                elif now in out and not line.startswith('|---'):
                    out[now].append(cells(line))
    return out[9], out[5]


def c_sources(args):
    found, lost = found_tables()
    bad = []
    if args[:1] == ['fifth']:
        read = {r[0]: r for r in rows(READER)} if os.path.exists(READER) else {}
        for n in range(1, len(found) + 1, 5):
            row, answer = found[n - 1], read.get(str(n))
            print(n, row[0], row[1], row[4] if len(row) > 4 else '', answer[-1] if answer else 'not read', sep='\t')
            if not answer or not answer[-1]:
                bad.append(f'row {n} has no answer of the reader')
        if not found:
            bad.append(f'{FOUND} has no row')
        print(*bad or ['no fault'], sep='\n')
        return bad
    pages = framed_pages()
    extra, asked_for = collections.defaultdict(set), collections.defaultdict(set)
    for kind, n, table in (('found', 9, found), ('not found', 5, lost)):
        for i, r in enumerate(table, 1):
            page = r[0].strip('`')
            label = same(r[1].strip('`')) if len(r) > 1 else ''
            if len(r) != n or not all(r):
                bad.append(f'{kind}, row {i}: {len(r)} cells, or an empty one; {n} are asked')
            elif page not in pages or label not in pages[page]['all']:
                bad.append(f'{kind}, row {i}: no such page or label in the orders')
            elif not re.fullmatch(r'\d{4}-\d\d-\d\d', r[-1]) or r[2] not in ('needed', 'wished'):
                bad.append(f'{kind}, row {i}: the day, or needed or wished')
            elif n == 9 and CLOSED.search(r[4]) and r[4] not in CHROME_READ and r[4] not in WEB_READ:
                bad.append(f'{kind}, row {i}: its address is on a closed host')
            else:
                asked_for[page].add(label)
                if n == 9:
                    extra[page].add(label)
    count, todo = {'before': collections.Counter(), 'after': collections.Counter()}, 0
    for page, p in pages.items():
        gaps, was = state(page, p, p['hand'])
        left, now = state(page, p, p['hand'] | extra[page])
        count['before'][was] += 1
        count['after'][now] += 1
        todo += len(gaps) or was == 'waits'
        if left or now == 'waits':
            print(p['order'], page, now, ', '.join(left) or 'only one account in hand', sep='\t')
        bad += [f'{page}: no row for {x}' for x in gaps if x not in asked_for[page]]
        if was == 'waits' and not gaps and not asked_for[page]:
            bad.append(f'{page}: no row for a second account')
    if not os.path.exists(FOUND):
        bad = [f'{FOUND} is not there yet: Y-09a writes it']
    print(*bad, sep='\n') if bad else None
    for when, c in count.items():
        print(f'{when}: {len(pages)} pages; {c["full"]} have every needed account in hand; {c["one gap"]} have one gap; {c["waits"]} would wait')
    print(f'{todo} accounts to look for; {len(found)} rows found, {len(lost)} not found; {len(bad) or "no"} fault{"" if len(bad) == 1 or not bad else "s"}')
    return bad


def goes_in(args):
    """The arguments without the texts of pages that wait: a text that is not there, and whose id has a row in QUESTIONS.md."""
    left = []
    for a in args:
        m = re.fullmatch(r'content/[a-z]{2}/([a-z-]+/[^/]+)\.md', a)
        if m and not os.path.exists(a):
            with open('docs/work-orders/QUESTIONS.md', encoding='utf-8') as f:
                waits = re.search(r'(?<![\w/-])' + re.escape(m[1]) + r'(?![\w-])', f.read())
            if waits:
                print(f'waits, with a row in QUESTIONS.md: {m[1]}')
                continue
        left.append(a)
    if any(a.endswith('.md') and a.startswith('content/') for a in args) and not any(a.startswith('content/') for a in left):
        print('every page of this order waits')
        sys.exit(0)
    return left


COMMANDS = {k[2:]: v for k, v in globals().items() if k.startswith('c_')}
if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(__doc__)
    try:
        failed = COMMANDS[sys.argv[1]](goes_in(sys.argv[2:]))
    except FileNotFoundError as e:
        sys.exit(f'the file {e.filename} is not there')
    except json.JSONDecodeError as e:
        sys.exit(f'a file is no JSON: {e}')
    except KeyError as e:
        sys.exit(f'a list lacks the key {e}: see its shape in the order that writes it')
    except IndexError:
        sys.exit(f'the command "{sys.argv[1]}" needs one more word: run proof.py without words to see its form')
    sys.exit(1 if failed else 0)
