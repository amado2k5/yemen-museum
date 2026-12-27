// The home page, the four landing pages of the header that are no axis (Inscriptions, Builders, Trade, Peoples), and the
// walks. docs/engineering/03-information-architecture.md, sections 2.1, 2.7 to 2.9, 2.22, 2.23 and 2.32.
import { existsSync, readFileSync } from 'node:fs';
import { join as path } from 'node:path';
import { config } from '#engine/tools/lib/config.mjs';
import { ROOT } from '#engine/tools/lib/paths.ts';
import { frameView, quietNotice } from '#engine/site/kit/frames.ts';
import type { Ctx } from '#engine/site/kit/museum.ts';
import { figure } from '#engine/site/kit/parts.ts';
import { sourceRows } from '#engine/site/kit/views.ts';
import { cardOf } from '#engine/site/lib/cards.ts';
import { date } from '#engine/site/lib/dates.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import { h, join, num, type Raw } from '#engine/site/lib/html.ts';
import { capital, kindLabel } from '#engine/site/lib/labels.ts';
import { leavesOf, Notes, prose } from '#engine/site/lib/prose.ts';
import type { R, Store } from '#engine/site/lib/store.ts';
import type { Story } from '#engine/site/lib/story.ts';
import { t } from '#engine/site/lib/strings.ts';
import { ploughed, profile } from './axes.ts';
import { areaOf, eraUrl, heightUrl, inText, metresOf, movesOfHeight, rowsOf, slugOf } from './land.ts';
import { writeList } from './lists.ts';
import { counted, frame, link, nextStep, pageHead, sourcesTerrace, terrace, type Step } from './shell.ts';

const of = (store: Store, cls: string): R[] => store.byClass.get(cls) ?? [];
const none = (): Raw => h`<p>${t('list.empty')}</p>`;
const linked = (store: Store, r: R): Raw => (hasPage(store, r) ? link(r) : h`${r.label}`);
const walksOf = (store: Store): R[] => of(store, 'story');

export function homePage(ctx: Ctx): void {
  const { store } = ctx;
  const { title, tagline } = config();
  const walks = walksOf(store).slice(0, 3);
  const total = [...store.byClass].filter(([c]) => c !== 'media').reduce((n, [, l]) => n + l.length, 0);
  const [a = '', b = '', c = ''] = t('home.holds.line', '|', '|').split('|');
  ctx.page('/', frame(store, { url: '/', title, page: 'home' }, pageHead({ title, lines: [h`<p class="lede">${tagline}</p>`] }),
    h`<section class="terrace"><form class="find" action="/search/" role="search" data-find><label for="home-q">${t('find.field')}</label><input id="home-q" type="search" autocomplete="off" spellcheck="false" aria-describedby="home-hint"><button type="submit">${t('find.button')}</button><span id="home-hint" class="hint">${t('find.hint')}</span></form></section>
${terrace('profile', t('home.profile'), profile(store))}
${terrace('line', t('home.line'), ploughed(store))}
${terrace('walks', t('walks.title'), h`${walks.length ? h`<ul class="rows">${walks.map((r) => h`<li>${link(r)} <span class="desc">${r.desc ?? ''}</span></li>`)}</ul>` : h`<p>${t('walks.none')} <a href="/height/">${t('walks.none.open')}</a></p>`}<p><a href="/walks/">${t('walks.all')}</a></p>`)}
${terrace('holds', t('home.holds'), h`<p>${a}<span data-claim="records">${num(total)}</span>${b}<span data-claim="records:source">${num(of(store, 'source').length)}</span>${c}</p><ul class="rows"><li><a href="/register/">${t('names.title')}</a></li><li><a href="/map/">${t('map.title')}</a></li></ul>`)}`), { family: 'home' });
}

/** The landing page of one word of the header: the heading, the sentence, the blocks, the next step. */
function landing(ctx: Ctx, o: { url: string; family: string; word: string; sentence: string; blocks: Raw; next: readonly (Step | undefined)[] }): void {
  const title = t(o.word);
  const sentence = t(o.sentence);
  ctx.page(o.url, frame(ctx.store, { url: o.url, title, desc: sentence, under: o.url }, pageHead({ title, lines: [h`<p class="lede">${sentence}</p>`] }), h`${o.blocks}${nextStep(o.next)}`), { family: o.family });
}

export function inscriptionsPage(ctx: Ctx): void {
  const { store } = ctx;
  const works = of(store, 'work');
  const cut = works.filter((r) => r.kind === 'inscription-text');
  const books = works.filter((r) => r.kind !== 'inscription-text');
  const byHeight = store.areas.map((a) => ({ a, list: works.filter((r) => r.area === a.id) })).filter((x) => x.list.length);
  const byEra = store.chapters.map((c) => ({ c, list: works.filter((r) => r.chapter === c.id) })).filter((x) => x.list.length);
  const kinds = Map.groupBy(books, (r) => r.kind);
  for (const { a, list } of byHeight) writeList(ctx, { family: 'list', base: `/inscriptions/height/${slugOf(a.id)}/`, title: t('inscriptions.ofHeight', a.label), items: list, back: ['/inscriptions/', t('head.inscriptions')] });
  for (const { c, list } of byEra) writeList(ctx, { family: 'list', base: `/inscriptions/era/${slugOf(c.id)}/`, title: t('inscriptions.ofEra', c.label), items: list, back: ['/inscriptions/', t('head.inscriptions')] });
  landing(ctx, {
    url: '/inscriptions/', family: 'inscriptions', word: 'head.inscriptions', sentence: 'inscriptions.sentence',
    blocks: h`${cut.length ? '' : h`<section class="terrace"><p>${t('inscriptions.noneCut')}</p></section>`}
${terrace('by-height', t('inscriptions.byHeight'), byHeight.length ? h`<ul class="rows">${byHeight.map(({ a, list }) => h`<li><a href="/inscriptions/height/${slugOf(a.id)}/">${a.label}</a> ${counted(list.length)}</li>`)}</ul>` : '')}
${terrace('by-era', t('inscriptions.byEra'), byEra.length ? h`<ul class="rows">${byEra.map(({ c, list }) => h`<li><a href="/inscriptions/era/${slugOf(c.id)}/">${c.label}</a> ${counted(list.length)}</li>`)}</ul>` : '')}
${terrace('books', t('inscriptions.books'), books.length ? h`${[...kinds].sort(([x], [y]) => (x < y ? -1 : 1)).map(([k, list]) => h`<h3>${capital(kindLabel(store, { cls: 'work', kind: k }, true))} ${counted(list.length)}</h3>${rowsOf(store, list.slice(0, 12))}`)}` : none())}`,
    next: [{ text: t('inscriptions.all'), href: '/register/work/' }],
  });
}

export function buildersPage(ctx: Ctx): void {
  const { store } = ctx;
  const BUILT = ['built', 'commissioned', 'commissioned_by', 'designed_by', 'patron_of', 'founder_of', 'founded_by'];
  const monuments = of(store, 'monument');
  const kinds = Map.groupBy(monuments, (r) => r.kind);
  const buildingsOf = (r: R): R[] => [...(r.rel ?? []).filter((e) => BUILT.includes(e[0])).map((e) => e[1]), ...r.inb.filter((e) => BUILT.includes(e[0])).map((e) => e[1])].map((id) => store.byId.get(id)).filter((x): x is R => x?.cls === 'monument').slice(0, 3);
  const named = new Set([...of(store, 'state'), ...of(store, 'person')].flatMap(buildingsOf).map((r) => r.id));
  const nameless = monuments.filter((r) => !named.has(r.id));
  const eras = store.chapters.map((c) => {
    const states = of(store, 'state').filter((s) => s.chapter === c.id);
    const rulers = of(store, 'person').filter((p) => p.chapter === c.id && (p.rel?.some((e) => e[0] === 'ruler_of') || buildingsOf(p).length));
    return { c, states, rulers };
  }).filter((x) => x.states.length || x.rulers.length);
  const built = (r: R) => { const list = buildingsOf(r); return list.length ? list.map((x) => x.label).join(', ') : ''; };
  landing(ctx, {
    url: '/builders/', family: 'builders', word: 'head.builders', sentence: 'builders.sentence',
    blocks: h`${terrace('built', t('builders.built'), kinds.size ? h`<ul class="rows">${[...kinds].sort(([x], [y]) => (x < y ? -1 : 1)).map(([k, list]) => h`<li><a href="${kinds.size > 1 ? `/register/monument/kind/${k}/` : '/register/monument/'}">${capital(kindLabel(store, { cls: 'monument', kind: k }, true))}</a> ${counted(list.length)}</li>`)}</ul>` : none())}
${terrace('who', t('builders.who'), eras.length ? h`${eras.map(({ c, states, rulers }) => h`<h3><a href="${eraUrl(c.id)}">${c.label}</a></h3>${rowsOf(store, states, {}, built)}${rowsOf(store, rulers.slice(0, 24), {}, built)}`)}` : none())}
${terrace('nameless', t('builders.nameless'), rowsOf(store, nameless.slice(0, 24)))}`,
    next: [{ text: t('builders.states'), href: '/register/state/' }, { text: t('builders.people'), href: '/register/person/' }],
  });
}

export function tradePage(ctx: Ctx): void {
  const { store } = ctx;
  const TRADES = ['plant', 'material', 'food', 'craft', 'animal', 'species', 'technology'];
  const trades = of(store, 'topic').filter((r) => TRADES.includes(r.kind));
  const roads = of(store, 'route');
  const ports = store.areas.map((a) => ({ a, list: of(store, 'place').filter((r) => r.area === a.id && (r.kind === 'port' || r.x?.port === true)) })).filter((x) => x.list.length);
  const families = of(store, 'group').filter((r) => r.kind === 'family');
  const walks = walksOf(store).filter((r) => r.x?.subject === 'trade');
  landing(ctx, {
    url: '/trade/', family: 'trade', word: 'head.trade', sentence: 'trade.sentence',
    blocks: h`${terrace('travelled', t('trade.travelled'), rowsOf(store, trades) || none())}
${terrace('roads', t('trade.roads'), rowsOf(store, roads))}
${terrace('ports', t('trade.ports'), ports.length ? h`${ports.map(({ a, list }) => h`<h3><a href="${heightUrl(a)}">${a.label}</a></h3>${rowsOf(store, list)}`)}` : '')}
${terrace('families', t('trade.families'), rowsOf(store, families))}
${terrace('walks', t('trade.walks'), rowsOf(store, walks))}`,
    next: [trades[0] && hasPage(store, trades[0]) ? { text: trades[0].label, href: trades[0].url } : { text: t('names.title'), href: '/register/' }],
  });
}

export function peoplesPage(ctx: Ctx): void {
  const { store } = ctx;
  const groups = of(store, 'group').filter((r) => ['people', 'community', 'religious-community', 'tribe', 'confederation', 'clan'].includes(r.kind)).sort((a, b) => (a.sort < b.sort ? -1 : 1));
  const byHeight = store.areas.map((a) => ({ a, list: groups.filter((r) => r.area === a.id) })).filter((x) => x.list.length);
  landing(ctx, {
    url: '/peoples/', family: 'peoples', word: 'head.peoples', sentence: 'peoples.sentence',
    blocks: h`<section class="terrace">${groups.length ? h`<ul class="rows">${groups.map((r) => h`<li>${hasPage(store, r) ? link(r) : h`<span class="plain">${r.label}</span>`} <span class="desc">${hasPage(store, r) ? r.desc ?? '' : t('peoples.unwritten')}</span></li>`)}</ul>` : none()}</section>
${terrace('by-height', t('peoples.byHeight'), byHeight.length ? h`${byHeight.map(({ a, list }) => h`<h3><a href="${heightUrl(a)}">${a.label}</a></h3>${rowsOf(store, list)}`)}` : '')}`,
    next: [{ text: t('peoples.all'), href: '/register/group/' }],
  });
}

function walkPage(ctx: Ctx, story: Story, r: R): void {
  const { store } = ctx;
  const notes = new Notes();
  const file = path(ROOT, story.file.replace(/\.md$/, '.cites.json'));
  const leaves = leavesOf(existsSync(file) ? readFileSync(file, 'utf8') : null);
  const quiet = quietNotice(store, r.id);
  const intro = prose(story.intro, notes, 1, leaves);
  const texts = [{ id: '', heading: '', html: intro.s }];
  const placeOf = (id: string | undefined): R | undefined => (id ? store.byId.get(id) : undefined);
  const standOf = (p: Story['parts'][number]) => { const place = placeOf(p.place); return { place, area: areaOf(store, place?.area), m: metresOf(place) }; };
  const parts = story.parts.map((p, i) => {
    const f = quiet && p.views.length ? frameView(r.id, p, notes, leaves) : undefined;
    const text = f && quiet ? h`${f.core.text}<p class="m-derived">${quiet.order}</p>${f.accounts.list.map((a) => h`<section><h3>${a.label}</h3>${a.text}</section>`)}${f.after ?? ''}` : h`${p.text ? prose(p.text, notes, 1, leaves) : ''}${p.views.map((v) => h`<section><h3>${v.label}</h3>${prose(v.text, notes, 2, leaves)}</section>`)}${p.views.length ? h`<p class="m-derived">${t('story.views.note')}</p>` : ''}${p.after ? prose(p.after, notes, 1, leaves) : ''}`;
    texts.push({ id: `s-${p.n}`, heading: p.title, html: text.s });
    const { place, area, m } = standOf(p);
    const era = p.period ? store.byId.get(p.period) : undefined;
    const see = p.see.map((id) => store.byId.get(id)).filter((x): x is R => Boolean(x));
    const after = story.parts[i + 1];
    const then = after ? standOf(after).m : undefined;
    const word = after === undefined ? '' : m !== undefined && then !== undefined && then > m ? 'walk.climb' : m !== undefined && then !== undefined && then < m ? 'walk.down' : 'walk.next';
    const where = join([area ? h`<a href="${heightUrl(area)}">${area.label}</a>` : '', place ? linked(store, place) : '', era ? linked(store, era) : ''].filter((x) => x !== ''), ' · ');
    return h`<section class="terrace" id="s-${p.n}" aria-labelledby="h-s-${p.n}"><h2 id="h-s-${p.n}">${p.title}</h2>${where.s ? h`<p class="meta">${where}</p>` : ''}${p.picture ? figure(store, p.picture) : ''}${text}${see.length ? h`<p><strong>${t('walk.closer')}:</strong> ${join(see.map((x) => linked(store, x)), ' · ')}</p>` : ''}${after ? h`<p class="moves"><a href="#s-${after.n}">${t(word, word === 'walk.next' ? after.title : inText(after.title))}</a></p>` : ''}</section>`;
  });
  const last = story.parts.map(standOf).filter((x) => x.area).at(-1)?.area;
  const card = cardOf(store, r);
  const way = h`<ol class="rows">${story.parts.map((p) => { const { area } = standOf(p); return h`<li><a href="#s-${p.n}">${p.title}</a>${area ? h` <span class="meta">${area.label}</span>` : ''}</li>`; })}</ol>`;
  ctx.page(r.url, frame(store, { url: r.url, title: story.title, desc: story.line, ...(card ? { card } : {}), ...(quiet ? { tone: quiet.tone } : {}) },
    pageHead({ standing: [[t('walks.title'), '/walks/']], title: story.title, lines: [h`<p class="lede">${story.line}</p>`] }),
    h`${terrace('way', t('walk.way'), way)}<section class="terrace">${intro}</section>${parts}<section class="terrace"><p class="m-written">${[t('story.written', story.front.by, date(story.front.written)), ...(story.front.revised ?? []).map((x) => t('rec.revised', x.by, date(x.on)))].join(' ')} <a href="/about/method/">${t('rec.written.how')}</a>.</p></section>
${sourcesTerrace(sourceRows(store, notes), story.title, r.url)}${quiet ? h`<p class="terrace next wayout">${quiet.wayOut.text} <a href="${quiet.wayOut.href}">${quiet.wayOut.label}</a></p>` : nextStep(last ? [{ text: t('next.height', inText(last.label)), href: heightUrl(last) }, ...movesOfHeight(store, last)].slice(0, 3) : [{ text: t('walks.all'), href: '/walks/' }])}`),
  { family: 'walk', text: { title: story.title, kind: capital(kindLabel(store, r)), parts: texts } });
}

export function walkPages(ctx: Ctx): void {
  const { store } = ctx;
  const list = walksOf(store);
  const sentence = t('walks.sentence');
  const heights = (r: R): string => { const s = store.stories.get(r.slug); const seen = [...new Set((s?.parts ?? []).map((p) => areaOf(store, p.place ? store.byId.get(p.place)?.area : undefined)?.label).filter((x): x is string => Boolean(x)))]; return seen.join(' · '); };
  ctx.page('/walks/', frame(store, { url: '/walks/', title: t('walks.title'), desc: sentence }, pageHead({ title: t('walks.title'), lines: [h`<p class="lede">${sentence}</p>`] }),
    h`<section class="terrace">${list.length ? h`<ul class="rows">${list.map((r) => h`<li>${link(r)} <span class="desc">${r.desc ?? ''}</span>${heights(r) ? h` <span class="meta">${heights(r)}</span>` : ''}</li>`)}</ul>` : h`<p>${t('walks.none')} <a href="/height/">${t('walks.none.open')}</a></p>`}</section>${nextStep([{ text: t('next.profile'), href: '/' }])}`), { family: 'walks' });
  for (const r of list) walkPage(ctx, store.stories.get(r.slug)!, r);
}
