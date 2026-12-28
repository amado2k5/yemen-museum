// The page of one record, in the common order of docs/engineering/03-information-architecture.md, section 2: the standing
// line, the heading, the name line, the years, the opening line, the account, at a glance, the names, what it is joined
// to, near here, elsewhere, the credits, the sources, the next step. Each class adds its own blocks.
import { readFileSync } from 'node:fs';
import { join as path } from 'node:path';
import { country } from '#engine/tools/lib/config.mjs';
import { ROOT } from '#engine/tools/lib/paths.ts';
import { tensionView, type FrameView } from '#engine/site/kit/frames.ts';
import type { Ctx } from '#engine/site/kit/museum.ts';
import { cites, figure, honorific, name } from '#engine/site/kit/parts.ts';
import { recordView, sourceRows, type Part, type RecordView } from '#engine/site/kit/views.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import { frameOf, openTensions } from '#engine/site/lib/frames.ts';
import { h, join, num, raw, type Raw } from '#engine/site/lib/html.ts';
import { capital, museumNumber } from '#engine/site/lib/labels.ts';
import { Notes } from '#engine/site/lib/prose.ts';
import type { R, Store } from '#engine/site/lib/store.ts';
import { t } from '#engine/site/lib/strings.ts';
import { areaOf, craftOf, eraUrl, heightUrl, inText, keptIn, mapList, metres, metresOf, movesOfPlace, rowsOf } from './land.ts';
import { counted, frame, link, nameLine, nextStep, pageHead, sourcesTerrace, terrace, UNDER, type Standing, type Step } from './shell.ts';
import { writeList } from './lists.ts';

/** The classes whose records have a page under their own class. */
export const RECORD_CLASSES = ['place', 'monument', 'object', 'work', 'person', 'state', 'event', 'group', 'route', 'topic', 'holder', 'source'] as const;
export const CLASS_INDEX: Readonly<Record<string, string>> = { ...Object.fromEntries(RECORD_CLASSES.map((c) => [c, `/register/${c}/`])), period: '/era/', area: '/height/', story: '/walks/' };

const linked = (store: Store, r: R): Raw => (hasPage(store, r) ? link(r) : h`${r.label}`);
const part = (p: Part): Raw => h`${p.href ? h`<a href="${p.href}"${p.external ? raw(' rel="external"') : ''}>${p.text}</a>` : honorific(p.text)}${cites(p.note)}`;
const first = (r: R, predicate: string): string | undefined => r.rel?.find((e) => e[0] === predicate)?.[1];
const classWord = (store: Store, cls: string): string => capital(store.schema.classes[cls]!.plural);

/** Where the record stands on the land: the height, the metres, then the units from the widest to the smallest. */
function standingOf(store: Store, v: RecordView): Standing {
  const { r } = v;
  const height = (id: string | undefined): Standing => { const a = areaOf(store, id); return a ? [[a.label, heightUrl(a)]] : []; };
  const placed = (p: R | undefined): Standing => (p ? [...height(p.area), [p.label, hasPage(store, p) ? p.url : undefined]] : []);
  const era: Standing = v.chapter ? [[v.chapter.label, eraUrl(v.chapter.id)]] : [];
  const list: Standing = [[classWord(store, r.cls), CLASS_INDEX[r.cls]]];
  const or = (...ways: Standing[]): Standing => ways.find((w) => w.length) ?? [];
  switch (r.cls) {
    case 'place': { const m = metresOf(r); return [...height(r.area), ...(m === undefined ? [] : [[metres(m)] as const]), ...v.within.map((x) => [x.label, hasPage(store, x) ? x.url : undefined] as const)]; }
    case 'monument': return or(placed(store.byId.get(first(r, 'located_in') ?? '')), era, list);
    case 'object': {
      const at = store.byId.get(first(r, 'found_at') ?? first(r, 'made_in') ?? '');
      const made = r.facts?.find((f) => f.k === 'made in')?.v;
      return or(placed(at), made === country().name ? [[t('standing.country', country().name)]] : [], era, list);
    }
    case 'person': return or(placed(store.byId.get(first(r, 'lived_in') ?? first(r, 'worked_in') ?? '')), era, list);
    case 'state': return or(placed(store.byId.get(first(r, 'seat_at') ?? first(r, 'capital_of') ?? '')), era, list);
    case 'holder': { const f = (k: string) => r.facts?.find((x) => x.k === k)?.v; return or(placed(store.byId.get(first(r, 'located_in') ?? '')), [f('city'), f('country')].filter((x): x is string => typeof x === 'string').map((x) => [x] as const), list); }
    case 'topic': { const places = (r.rel ?? []).filter((e) => e[0] === 'about').map((e) => store.byId.get(e[1])).filter((x): x is R => x?.cls === 'place'); return or(places.length === 1 ? placed(places[0]) : [], era, list); }
    default: return or(height(r.area), era, list);
  }
}

const facts = (v: RecordView, mapLink = ''): Raw | '' => {
  const line = (label: string, value: Raw | string) => h`<div><dt>${label}</dt><dd>${value}</dd></div>`;
  const list = [
    ...v.dates.map((d) => line(d.label, h`${d.text}${d.hijri ? h` <span class="m-derived">${t('rec.hijri', d.hijri)}</span>` : ''}${d.calendar ? h` (${d.calendar})` : ''}${d.remark ? h` <span class="m-derived">${d.remark}</span>` : ''}${cites(d.note)}`)),
    ...v.facts.map((f) => line(capital(f.label), join(f.parts.map(part), '; '))),
    ...(v.position ? [line(t('rec.coords'), h`${v.position.text}${v.position.doubt ? h` <span class="m-derived">${v.position.doubt}</span>` : ''}${cites(v.position.note)}${mapLink ? h` <a href="${mapLink}">${t('place.onMap')}</a>` : ''}`)] : []),
  ];
  return list.length ? h`<dl class="facts">${list}</dl>` : '';
};
function names(v: RecordView): Raw | '' {
  if (!v.names.length) return '';
  // The column of who uses a name stands only where a name says it.
  const by = v.names.some((n) => n.by);
  return h`<div class="m-table wide" tabindex="0" role="region" aria-labelledby="h-names"><table><thead><tr><th scope="col">${t('rec.names.form')}</th><th scope="col">${t('rec.names.lang')}</th>${by ? h`<th scope="col">${t('rec.names.by')}</th>` : ''}</tr></thead><tbody>${
    v.names.map((n) => h`<tr><td>${name(n.text, n.lang)}${n.latin ? h` ${name(n.latin, n.latinLang)}` : ''}${cites(n.note)}</td><td>${n.langName}${n.typeName ? `, ${n.typeName}` : ''}</td>${by ? h`<td>${n.by ?? ''}</td>` : ''}</tr>`)}</tbody></table></div>`;
}

/** "What it is joined to": the groups of related records, and the way to the stair. */
function joined(ctx: Ctx, v: RecordView): Raw | '' {
  const { store } = ctx;
  if (!v.groups.length) return '';
  return h`${v.groups.map((g) => h`<h3>${g.title} ${counted(g.list.length)}</h3>${rowsOf(store, g.shown, { from: v.r.id, cert: g.cert })}${g.rest ? h`<p><a href="${g.url}">${t('rec.seeAll', num(g.list.length))}</a></p>` : ''}`)}<p><a href="/stair/?from=${v.r.id}">${t('stair.fromHere')}</a></p>`;
}

/** A place, era by era: under each era up to three records that are joined to the place. */
function eraByEra(store: Store, v: RecordView): Raw {
  const all = [...new Set(v.groups.flatMap((g) => g.list))];
  const eras = store.chapters.map((c) => ({ c, list: all.filter((x) => x.chapter === c.id).slice(0, 3) })).filter((x) => x.list.length);
  if (!eras.length) return h`<p>${t('place.noDated')}</p>`;
  return h`${eras.map(({ c, list }) => h`<h3><a href="${eraUrl(c.id)}">${c.label}</a></h3>${rowsOf(store, list, { from: v.r.id })}`)}`;
}

/** A state: the profile as a list, with the heights that it held. */
function heightsHeld(store: Store, r: R): Raw {
  const held = new Set((r.rel ?? []).filter((e) => e[0] === 'reached').map((e) => e[1]));
  return h`<ol class="rows">${store.areas.map((a) => h`<li>${held.has(a.id) ? h`<a href="${heightUrl(a)}"><strong>${a.label}</strong></a> <span class="held">${t('state.held')}</span>` : h`<a href="${heightUrl(a)}">${a.label}</a>`}</li>`)}</ol>`;
}
function rulers(store: Store, r: R): Raw | '' {
  const list = r.inb.filter((e) => e[0] === 'ruler_of').map((e) => ({ p: store.byId.get(e[1]), from: e[2]?.from, to: e[2]?.to })).filter((x): x is { p: R; from: unknown; to: unknown } => Boolean(x.p))
    .sort((a, b) => (Number(a.from) || 99999) - (Number(b.from) || 99999));
  return list.length ? h`<ol class="rows">${list.map((x) => h`<li>${linked(store, x.p)}${typeof x.from === 'number' && typeof x.to === 'number' ? h` <span class="meta years">${t('date.to', String(x.from), String(x.to))}</span>` : ''}</li>`)}</ol>` : '';
}

/** A holder: what it holds from this land, by the height that each thing came from. */
function holdings(store: Store, r: R): Raw {
  const all = r.inb.filter((e) => e[0] === 'held_by').map((e) => store.byId.get(e[1])).filter((x): x is R => Boolean(x));
  const number = (x: R) => { const n = museumNumber(x); return n ? t('holder.number', n) : ''; };
  const groups = [...store.areas.map((a) => ({ title: a.label, list: all.filter((x) => x.area === a.id) })), { title: t('holder.unplaced'), list: all.filter((x) => !x.area) }].filter((g) => g.list.length);
  return h`${groups.map((g) => h`<h3>${g.title} ${counted(g.list.length)}</h3>${rowsOf(store, g.list, { from: r.id }, number)}`)}`;
}

/** A source: the records that name it, by class. */
function taken(store: Store, r: R): Raw | '' {
  const groups = RECORD_CLASSES.filter((c) => c !== 'source').map((cls) => ({ cls, list: (store.byClass.get(cls) ?? []).filter((x) => x.src?.some((s) => s.id === r.id)) })).filter((g) => g.list.length);
  return groups.length ? h`${groups.map((g) => h`<h3>${classWord(store, g.cls)} ${counted(g.list.length)}</h3>${rowsOf(store, g.list.slice(0, 12))}`)}` : '';
}

/** The accounts of a framed page: each under its label, with its own sources directly under it. */
function accounts(v: FrameView, order: string, list: RecordView['sources']): Raw {
  const byN = new Map(list.map((s) => [s.n, s]));
  return h`<section class="terrace accounts" aria-labelledby="h-views"><h2 id="h-views">${v.accounts.title}</h2><p class="m-derived">${order}</p>${v.accounts.list.map((a, i) => h`<section class="account" aria-labelledby="h-view-${i + 1}"><h3 id="h-view-${i + 1}">${a.label}</h3>${a.text}${a.notes.length ? h`<p class="hint">${t('frame.accountSources')}</p><ul class="hint">${a.notes.map((n) => byN.get(n)).filter((s) => s !== undefined).map((s) => h`<li><a href="#src-${s.n}">${s.label}</a>${s.loc ? h`, ${s.loc}` : ''}</li>`)}</ul>` : ''}</section>`)}</section>${v.after ? h`<section class="terrace">${v.after}</section>` : ''}`;
}

/** The cards that the museum's own data put on a page, by the id of its record. */
const CARDS = (JSON.parse(readFileSync(path(ROOT, 'site', 'data', 'pages.json'), 'utf8')) as { cards: Record<string, string[]> }).cards;

/** The tension cards of a page (those that its record names in `x.tensions`, and those of site/data/pages.json), once their second reader has read them. */
function tensions(r: R, notes: Notes): Raw | '' {
  const named = Array.isArray(r.x?.tensions) ? (r.x.tensions as string[]) : [];
  const slugs = [...new Set([...named, ...(CARDS[r.id] ?? [])])];
  const cards = slugs.filter((s) => openTensions().has(s)).flatMap((s) => tensionView(s, notes) ?? []);
  return cards.length ? h`${cards.map((c) => h`<section id="t-${c.slug}"><h3>${c.question}</h3><p><strong>${c.agreed.title}:</strong> ${c.agreed.text}</p><p><strong>${c.open.title}:</strong> ${c.open.text}</p><h4>${c.readings.title}</h4><ul>${c.readings.list.map((x) => h`<li><strong>${x.label}.</strong> ${x.says}${cites(...x.notes)}</li>`)}</ul></section>`)}<p class="m-derived">${cards[0]!.verdict}</p>` : '';
}

export function recordPage(ctx: Ctx, r: R): void {
  const { store } = ctx;
  const v = recordView(store, r, { classIndex: CLASS_INDEX, near: { km: 60, most: 6 } });
  const f = frameOf(r.id);
  const area = areaOf(store, r.area);
  const seen = (x: R | undefined): R | undefined => (x && hasPage(store, x) ? x : undefined);
  const kept = r.cls === 'object' ? keptIn(store, r) : undefined;
  const number = museumNumber(r);
  const lines: (Raw | string | '')[] = [
    nameLine(v.forms),
    v.when ? h`<p class="years">${v.when}</p>` : '',
    v.desc ? h`<p class="lede">${v.desc}</p>` : '',
    kept ? h`<p class="kept">${hasPage(store, kept.holder) ? h`<a href="${kept.holder.url}">${kept.line}</a>` : kept.line}${number ? h` ${t('object.number', number)}` : ''}</p>` : '',
    v.tie ? h`<p>${t('rec.tie', country().name)} ${v.tie}</p>` : '',
  ];
  const top = pageHead({ standing: standingOf(store, v), title: r.cls === 'holder' ? t('holder.title', v.title, country().name) : v.title, lines });

  // The sources of the tension cards join the numbered list of the page, after its own.
  const notes = new Notes();
  v.sources.forEach((s, i) => notes.add({ id: s.id, loc: `\u0000${i}` }));
  const cardsHtml = tensions(r, notes);
  const sources = [...v.sources, ...sourceRows(store, notes).slice(v.sources.length)];

  const leftWords = f?.left_to_others ?? [];
  const said = v.frame ? v.frame.accounts.list.map((a) => a.text.s.toLowerCase()).join(' ') : '';
  const used = leftWords.filter((w) => said.includes(w.toLowerCase()));
  const quoted = (list: readonly string[]) => join(list.map((w) => h`“${w}”`), ', ');

  const fact = (key: string): Raw | '' => { const row = v.facts.find((x) => x.key === key); return row ? join(row.parts.map(part), '; ') : ''; };
  const edition = r.cls === 'work' ? v.facts.filter((x) => /edition|translation/i.test(x.key)) : [];
  const glance = { ...v, facts: v.facts.filter((x) => !edition.includes(x)) };
  const [credit, provenance] = [fact('credit line'), fact('provenance')];
  const next: (Step | undefined)[] = v.quiet ? [] : [
    ...(r.cls === 'place' || r.cls === 'monument' ? movesOfPlace(store, r.cls === 'place' ? r : store.byId.get(first(r, 'located_in') ?? '') ?? r) : []),
    ...(r.cls !== 'place' && r.cls !== 'monument' && area ? [{ text: t('next.height', inText(area.label)), href: heightUrl(area) }] : []),
    v.chapter ? { text: t('next.era', v.chapter.label), href: eraUrl(v.chapter.id) } : undefined,
    seen(v.later) ? { text: t('next.later', v.later!.label), href: v.later!.url } : v.way?.next && seen(v.way.next) ? { text: t('next.inList', v.way.next.label), href: v.way.next.url } : undefined,
    r.cls === 'source' ? { text: t('source.all'), href: '/register/source/' } : undefined,
  ];

  // A page under a frame has the blocks of its own order alone (section 2.24): no table, no list of ties, no stair.
  const framed = Boolean(v.frame && v.quiet);
  const body = h`${v.home ? h`<aside class="terrace m-notice"><h2>${t('rec.home', v.home.name)}</h2><p>${t('rec.home.text', v.home.name, country().name)}${v.home.url ? h` <a href="${v.home.url}" rel="external">${t('rec.home.link', v.home.name)}</a>.` : ''}</p></aside>` : ''}
${r.cls === 'place' ? terrace('eras', t('place.eras'), eraByEra(store, v)) : ''}
${r.cls === 'state' ? terrace('held', t('state.heights'), heightsHeld(store, r)) : ''}
${r.cls === 'work' ? h`${terrace('text', t('work.text'), h`<p>${t('work.noText')}</p>`)}${terrace('edition', t('work.edition'), edition.length ? h`<dl class="facts">${edition.map((x) => h`<div><dt>${capital(x.label)}</dt><dd>${join(x.parts.map(part), '; ')}</dd></div>`)}</dl>` : '')}` : ''}
${v.pictures.lead ? h`<section class="terrace">${figure(store, v.pictures.lead, { lead: true, of: r })}</section>` : ''}
${v.account ? h`<section class="terrace">${v.account}</section>` : ''}
${v.frame && v.quiet ? '' : terrace('tensions', t('frame.tensions'), cardsHtml)}
${v.frame && v.quiet ? h`<section class="terrace m-account" aria-labelledby="h-account"><h2 id="h-account">${v.frame.core.title}</h2>${v.frame.core.text}</section>${accounts(v.frame, v.quiet.order, v.sources)}${terrace('tensions', t('frame.tensions'), cardsHtml)}${leftWords.length ? terrace('words', t('frame.words'), h`<p>${t('frame.words.own', quoted(leftWords).s)}</p><p>${used.length ? t('frame.words.used', quoted(used).s) : t('frame.words.unused')}</p>`) : ''}<section class="terrace">${v.frame.written}</section>` : ''}
${r.cls === 'object' ? terrace('left', t('object.left'), provenance ? h`<p>${provenance}</p>` : credit ? h`<p>${t('object.left.credit')}</p><p>${credit}</p>` : h`<p>${t('object.left.none')}</p>`) : ''}
${r.cls === 'state' ? terrace('rulers', t('state.rulers'), rulers(store, r)) : ''}
${r.cls === 'holder' ? h`${terrace('holds', t('holder.holds'), holdings(store, r))}${terrace('says', t('holder.says'), h`<p>${t('holder.says.none')}</p>`)}` : ''}
${framed ? '' : h`${terrace('facts', t('rec.atAGlance'), h`${facts(glance, r.cls === 'place' && v.position && mapList(store).some((x) => x.list.includes(r)) ? `/map/#${r.slug}` : '')}${r.cls === 'place' && metresOf(r) === undefined ? h`<p>${t('place.noHeight')}</p>` : ''}${v.remarks.map((x) => h`<p class="m-derived">${x}</p>`)}${r.page ? h`<p><a href="${r.page}" rel="external">${r.cls === 'source' ? t('source.open') : t('rec.website')}</a></p>` : ''}`)}
${terrace('names', t('rec.names'), names(v))}
${r.cls === 'source' ? terrace('taken', t('source.taken'), taken(store, r)) : ''}
${v.stops.length ? terrace('stops', t('rec.stops'), h`<ol>${v.stops.map((s) => h`<li>${s.rec ? linked(store, s.rec) : s.text}${cites(s.note)}</li>`)}</ol>`) : ''}
${r.cls === 'holder' ? '' : terrace('conn', r.cls === 'person' ? t('person.joined') : t('rec.connections'), joined(ctx, v))}
${v.near.length ? terrace('near', t('rec.near'), h`<ul class="rows">${v.near.map((x) => h`<li>${linked(store, x.rec)} <span class="meta">${t('rec.near.km', x.km < 10 ? x.km.toFixed(1) : String(Math.round(x.km)))}</span></li>`)}</ul>`) : ''}
${v.pictures.more.length ? h`<section class="terrace">${v.pictures.more.map((id) => figure(store, id, { of: r }))}</section>` : ''}
${v.books.length ? terrace('library', t('rec.library'), h`<p class="hint">${t('rec.library.note')}</p><ul>${v.books.map((b) => h`<li><a href="${b.book.url}">${b.book.label}</a> ${b.by} <a href="${b.href}" rel="external">${b.where}</a></li>`)}</ul>`) : ''}`}
${v.ids.length ? terrace('ids', t('rec.ids'), h`<ul>${v.ids.map((x) => h`<li>${x.label}: <a href="${x.href}" rel="external">${x.lang ? name(x.text, x.lang) : x.text}</a></li>`)}</ul>`) : ''}
${v.credits.length ? h`<section class="terrace">${v.credits.map((c) => h`<p class="m-credit">${c.text}${c.source ? h` <a href="${c.source.url}">${c.source.label}</a>` : ''}</p>`)}</section>` : ''}
${sourcesTerrace(sources, v.citeName, r.url)}
${v.quiet ? h`<p class="terrace next wayout">${v.quiet.wayOut.text} <a href="${v.quiet.wayOut.href}">${v.quiet.wayOut.label}</a></p>` : nextStep(next.slice(0, 3))}`;

  const craft = v.quiet && !f ? undefined : craftOf(store, r.cls === 'place' || r.cls === 'monument' ? r.area : undefined);
  const html = frame(store, {
    url: r.url, title: r.cls === 'holder' ? t('holder.title', v.fullTitle, country().name) : v.fullTitle, desc: v.description, jsonLd: v.jsonLd,
    ...(v.card && !f ? { card: v.card } : {}), ...(UNDER[r.cls] ? { under: UNDER[r.cls] } : {}), ...(craft ? { craft } : {}), ...(area && !v.quiet ? { height: area.id } : {}),
    ...(v.quiet ? { tone: v.quiet.tone, look: 'ordinary' } : {}),
  }, top, body);
  ctx.page(r.url, html, { family: f ? 'quiet' : r.cls });
  for (const g of v.groups) if (g.rest) writeList(ctx, { family: 'list', base: g.url, title: `${v.title}: ${g.title}`, items: g.list, from: r.id, cert: g.cert, back: [r.url, r.label] });
}
