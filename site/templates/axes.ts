// The two orders of the museum: the heights from west to east, and the eras along the ploughed line.
// docs/engineering/03-information-architecture.md, sections 2.2 to 2.6.
import type { Ctx } from '#engine/site/kit/museum.ts';
import { areaView, chapterView, chapterYears, crossingView, timelineView, type ClassGroup, type RecordView } from '#engine/site/kit/views.ts';
import { h, num, type Raw } from '#engine/site/lib/html.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import type { Area, R, Store } from '#engine/site/lib/store.ts';
import { t } from '#engine/site/lib/strings.ts';
import { crossingUrl, eraUrl, heightOf, heightUrl, keptIn, levelOf, movesOfHeight, rows, rowsOf, slugOf } from './land.ts';
import { counted, frame, link, nameLine, nextStep, pageHead, sourcesTerrace, terrace, type Step } from './shell.ts';

type Chapter = Store['chapters'][number];
const groups = (list: readonly ClassGroup[], most = 12, top = false): Raw => h`${list.map((g) => (top ? h`<h2>${g.label} ${counted(g.list.length)}</h2>` : h`<h3>${g.label} ${counted(g.list.length)}</h3>`)).map((head, i) => h`${head}${rows(list[i]!.rows.slice(0, most))}`)}`;
const placesLine = (a: Area, n: number): Raw => n === 0 ? h`${t('land.noplace')}` : h`<span data-claim="records:place:area:${slugOf(a.id)}">${num(n)}</span>${t(n === 1 ? 'land.place' : 'land.places')}`;

/** The profile: the heights from west to east, each with its metres and its places. CSS draws the steps. */
export function profile(store: Store): Raw {
  return h`<ol class="profile wide">${store.areas.map((a) => { const x = heightOf(store, a); return h`<li data-level="${levelOf(x.high)}"><div class="step"><a href="${heightUrl(a)}">${a.label}</a>${x.range ? h` <span class="meta">${x.range}</span>` : ''} <span class="meta">${placesLine(a, x.places.length)}</span></div></li>`; })}</ol>`;
}

/** The ploughed line: the eras in the order of time. CSS draws the rows and the bends. */
export function ploughed(store: Store, o: { to?: (c: Chapter) => string | undefined; extra?: (c: Chapter) => Raw | string } = {}): Raw {
  return h`<ol class="line wide">${store.chapters.map((c) => { const href = o.to ? o.to(c) : eraUrl(c.id); return h`<li>${href ? h`<a href="${href}">${c.label}</a>` : h`<span class="plain">${c.label}</span>`} <span class="meta years">${chapterYears(c)}</span>${o.extra ? h` <span class="desc">${o.extra(c)}</span>` : ''}</li>`; })}</ol>`;
}

const moveList = (moves: readonly Step[]): Raw => h`<ul>${moves.map((s) => h`<li>${s.href ? h`<a data-move="${s.move ?? 'climb'}" href="${s.href}">${s.text}</a>` : h`<p>${s.text}</p>`}</li>`)}</ul>`;
const recordBlocks = (v: RecordView | undefined, url: string): Raw | '' => (v ? sourcesTerrace(v.sources, v.citeName, url) : '');

export function heightPages(ctx: Ctx): void {
  const { store } = ctx;
  const first = store.areas[0]!;
  const sentence = t('heights.sentence');
  ctx.page('/height/', frame(store, { url: '/height/', title: t('head.heights'), desc: sentence, under: '/height/' }, pageHead({ title: t('head.heights'), lines: [h`<p class="lede">${sentence}</p>`] }),
    h`${store.areas.map((a) => { const x = heightOf(store, a); const v = areaView(store, a); return h`<section class="terrace" aria-labelledby="h-${slugOf(a.id)}"><h2 id="h-${slugOf(a.id)}"><a href="${heightUrl(a)}">${a.label}</a></h2>${x.range ? h`<p class="meta years">${x.range}</p>` : ''}${v.record?.desc ? h`<p>${v.record.desc}</p>` : ''}<p class="meta">${placesLine(a, x.places.length)}</p>${v.units.length ? rows(v.units) : ''}</section>`; })}${nextStep([{ text: t('heights.start', first.label), href: heightUrl(first), move: 'climb' }])}`), { family: 'heights' });

  for (const a of store.areas) {
    const v = areaView(store, a);
    const x = heightOf(store, a);
    const url = heightUrl(a);
    const moves = movesOfHeight(store, a);
    const of = (cls: string) => v.groups.find((g) => g.cls === cls);
    const stands = ['monument', 'work', 'object'].map(of).filter((g): g is ClassGroup => Boolean(g));
    const others = ['person', 'state', 'group', 'event', 'route', 'topic'].map(of).filter((g): g is ClassGroup => Boolean(g));
    const abroad = (of('object')?.list ?? []).filter((r) => keptIn(store, r));
    const towns = (of('place')?.list ?? []).filter((r) => !store.admin.levels.some((l) => l.kind === r.kind));
    const eras = ploughed(store, { to: (c) => (v.chapters.find((y) => y.chapter.id === c.id)?.count ? crossingUrl(a.id, c.id) : undefined), extra: (c) => { const n = v.chapters.find((y) => y.chapter.id === c.id)?.count ?? 0; return n ? counted(n) : t('height.era.none'); } });
    const top = pageHead({ standing: [...(x.range ? [[x.range] as const] : []), [placesLine(a, x.places.length)]], title: a.label, lines: [v.record ? nameLine(v.record.forms) : '', v.record?.desc ? h`<p class="lede">${v.record.desc}</p>` : ''] });
    ctx.page(url, frame(store, { url, title: a.label, under: '/height/', height: a.id, ...(typeof a.craft === 'string' ? { craft: a.craft } : {}), ...(v.record ? { desc: v.record.description, jsonLd: v.record.jsonLd } : {}) }, top,
      h`${moves.some((s) => s.href) ? h`<nav class="terrace moves" aria-label="${t('move.label')}">${moveList(moves)}</nav>` : h`<div class="terrace moves">${moveList(moves)}</div>`}
${v.record?.account ? h`<section class="terrace">${v.record.account}</section>` : ''}
${terrace('towns', t('height.towns'), h`${rows(v.units)}${rowsOf(store, towns.slice(0, 12))}`)}
${terrace('eras', t('height.eras'), eras)}
${terrace('stands', t('height.stands'), stands.length ? groups(stands) : '')}
${terrace('abroad', t('height.abroad'), rowsOf(store, abroad.slice(0, 12), {}, (r) => keptIn(store, r)!.line))}
${others.length ? h`<section class="terrace">${groups(others)}</section>` : ''}
${v.total ? '' : h`<section class="terrace"><p>${t('height.none')}</p></section>`}
${recordBlocks(v.record, url)}${nextStep(moves)}`), { family: 'height' });

    // The height in one era. An empty page is not written.
    for (const c of store.chapters) {
      const cv = crossingView(store, a, c);
      if (!cv.total) continue;
      const curl = crossingUrl(a.id, c.id);
      const full = (y: Area) => (crossingView(store, y, c).total ? crossingUrl(y.id, c.id) : heightUrl(y));
      const at = store.chapters.indexOf(c);
      const along = (to: Chapter | undefined, key: string): Step | undefined => (to ? { text: t(key, to.label), href: crossingView(store, a, to).total ? crossingUrl(a.id, to.id) : eraUrl(to.id) } : undefined);
      const title = t('cross.title', a.label, c.label);
      ctx.page(curl, frame(store, { url: curl, title, desc: t('cross.desc', a.label, c.label), under: '/height/', height: a.id, ...(typeof a.craft === 'string' ? { craft: a.craft } : {}) },
        pageHead({ standing: [[a.label, url], [c.label, eraUrl(c.id)]], title, lines: [h`<p class="years">${cv.years}</p>`] }),
        h`<section class="terrace">${groups(cv.groups, 100, true)}</section>${nextStep([...movesOfHeight(store, a, full), along(store.chapters[at + 1], 'era.further'), along(store.chapters[at - 1], 'era.back')])}`), { family: 'height-era' });
    }
  }
}

export function eraPages(ctx: Ctx): void {
  const { store } = ctx;
  const first = store.chapters[0];
  const sentence = t('eras.sentence');
  const events = timelineView(store, { classes: ['event'], most: 5 }).filter((x) => x.rows.length);
  ctx.page('/era/', frame(store, { url: '/era/', title: t('head.eras'), desc: sentence, under: '/era/' }, pageHead({ title: t('head.eras'), lines: [h`<p class="lede">${sentence}</p>`] }),
    h`<section class="terrace">${ploughed(store, { extra: (c) => store.byId.get(c.id)?.desc ?? '' })}</section>
${terrace('events', t('eras.events'), events.length ? h`${events.map((x) => h`<h3><a href="${eraUrl(x.chapter.id)}">${x.chapter.label}</a></h3>${rows(x.rows)}`)}` : '')}
${nextStep([first ? { text: t('eras.start', first.label), href: eraUrl(first.id) } : undefined])}`), { family: 'eras' });

  store.chapters.forEach((c, i) => {
    const v = chapterView(store, c);
    const url = eraUrl(c.id);
    const states = (store.byClass.get('state') ?? []).filter((s) => s.chapter === c.id);
    const ruled = store.areas.map((a) => ({ a, list: states.filter((s) => s.rel?.some((e) => (e[0] === 'reached' || e[0] === 'under_state') && e[1] === a.id)) }));
    const left = v.areas.filter((x) => x.count);
    const order = ['state', 'person', 'monument', 'work', 'object', 'event', 'place', 'group', 'route', 'topic'];
    const lists = order.map((cls) => v.groups.find((g) => g.cls === cls)).filter((g): g is ClassGroup => Boolean(g));
    const top = pageHead({ standing: [[t('era.onLine', i + 1, store.chapters.length), '/era/']], title: c.label, lines: [h`<p class="years">${v.years}</p>`, v.record?.desc ? h`<p class="lede">${v.record.desc}</p>` : ''] });
    ctx.page(url, frame(store, { url, title: c.label, under: '/era/', ...(v.record ? { desc: v.record.description, jsonLd: v.record.jsonLd } : {}) }, top,
      h`${terrace('ruled', t('era.ruled'), h`<ol class="rows">${ruled.map(({ a, list }) => h`<li><a href="${heightUrl(a)}">${a.label}</a>${list.length ? h` <span class="desc">${list.map((s: R, n) => h`${n ? ', ' : ''}${hasPage(store, s) ? link(s) : s.label}`)}</span>` : h` <span class="meta">${t('era.ruled.none')}</span>`}</li>`)}</ol>`)}
${v.record?.account ? h`<section class="terrace">${v.record.account}</section>` : ''}
${terrace('left', t('era.left'), left.length ? h`<ul class="rows">${left.map((x) => h`<li><a href="${crossingUrl(x.area.id, c.id)}">${x.area.label}</a> ${counted(x.count)}</li>`)}</ul>` : '')}
${v.total ? h`<section class="terrace">${groups(lists)}</section>` : h`<section class="terrace"><p>${t('era.none')}</p></section>`}
${recordBlocks(v.record, url)}${nextStep([v.later ? { text: t('era.further', v.later.label), href: eraUrl(v.later.id) } : undefined, v.earlier ? { text: t('era.back', v.earlier.label), href: eraUrl(v.earlier.id) } : undefined, v.later || v.earlier ? undefined : { text: t('era.all'), href: '/era/' }])}`), { family: 'era' });
  });
}
