// The field, the map, the stair, the pages about the museum and the page for a wrong address.
// docs/engineering/03-information-architecture.md, sections 2.25 to 2.27, 2.30 and 2.31.
import { existsSync, readFileSync } from 'node:fs';
import { join as path } from 'node:path';
import { config, family } from '#engine/tools/lib/config.mjs';
import { ROOT } from '#engine/tools/lib/paths.ts';
import { apiPage } from '#engine/site/kit/api-page.ts';
import type { Ctx } from '#engine/site/kit/museum.ts';
import { repositoryUrl, rowOf } from '#engine/site/kit/views.ts';
import { typefaceCredits } from '#engine/site/lib/assets.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import { h, num, raw, type Raw } from '#engine/site/lib/html.ts';
import { capital } from '#engine/site/lib/labels.ts';
import { dataFiles, dataTermsLine, licenceName, textLicence } from '#engine/site/lib/licence.ts';
import { origin } from '#engine/site/lib/meta.ts';
import type { R, Store } from '#engine/site/lib/store.ts';
import { hasString, t } from '#engine/site/lib/strings.ts';
import { heightUrl, mapList, mapped, metresOf, rowItem } from './land.ts';
import { REGISTER } from './lists.ts';
import { frame, link, mail, nextStep, pageHead, SHOP, terrace } from './shell.ts';
import { donate, volunteer } from './support.ts';

const classLists = (store: Store): Raw => h`<ul class="rows">${REGISTER.map((c) => h`<li><a href="/register/${c}/">${capital(store.schema.classes[c]!.plural)}</a></li>`)}</ul>`;
const words = (keys: readonly string[], prefix: string): Record<string, string> => Object.fromEntries(keys.filter((k) => hasString(`${prefix}.${k}`)).map((k) => [k, t(`${prefix}.${k}`)]));
/** The places that the map shows: a page, and a sure position. */

// The field has no `name`: without scripts the form then sends no words to the host, and leads to the lists on this page.
export function searchPage(ctx: Ctx): void {
  const { store } = ctx;
  const S = words(['one', 'many', 'none', 'noneLink', 'noneEnd', 'failed', 'failedLink', 'failedEnd', 'short', 'similar', 'texts'], 'find');
  ctx.page('/search/', frame(store, { url: '/search/', title: t('find.field'), desc: t('find.hint'), page: 'search', scripts: ['/assets/find.js'] },
    pageHead({ title: t('find.field') }),
    h`<section class="terrace"><form class="find" action="/search/" role="search"><label for="q">${t('find.field')}</label><input id="q" type="search" autocomplete="off" spellcheck="false" aria-describedby="q-hint"><button type="submit">${t('find.button')}</button><span id="q-hint" class="hint">${t('find.hint')}</span></form>
<noscript><p class="m-notice">${t('find.noscript')}</p></noscript>
<div id="find-results" data-fills="find-results" data-strings="${JSON.stringify(S)}" hidden><p id="find-status" class="status" role="status"></p><div id="find-list"></div></div></section>
${terrace('az', t('find.az'), classLists(store))}${nextStep([{ text: t('names.title'), href: '/register/' }])}`), { family: 'search' });
}

export function mapPage(ctx: Ctx): void {
  const { store, config: c } = ctx;
  const places = mapped(store);
  // The file of the map: the frame of the land, and each place with its height. The script draws it; the list below needs none.
  ctx.out.write('search/map.json', JSON.stringify({ v: 1, frame: c.map?.frame ?? null, places: places.map((r) => ({ slug: r.slug, url: r.url, label: r.label, lat: r.geo![0], lon: r.geo![1], ...(metresOf(r) === undefined ? {} : { m: metresOf(r) }), height: store.areas.find((a) => a.id === r.area)?.label ?? '' })) }) + '\n');
  const S = words(['one', 'many', 'none', 'noneMore', 'failed', 'failedMore', 'view', 'metres', 'zoomIn', 'zoomOut', 'west', 'east', 'north', 'south', 'whole', 'label'], 'map');
  const sentence = t('map.sentence');
  const list = mapList(store);
  ctx.page('/map/', frame(store, { url: '/map/', title: t('map.title'), desc: sentence, scripts: ['/assets/map.js'] }, pageHead({ title: t('map.title'), lines: [h`<p class="lede">${sentence}</p>`] }),
    h`<section class="terrace"><noscript><p class="m-notice">${t('map.noscript')}</p></noscript>
<div id="map" class="map-box wide" data-fills="map" data-strings="${JSON.stringify(S)}"></div>
<p id="map-status" class="status needs-script" data-fills="map-status" role="status"></p>
<p class="hint">${t('map.borders')}</p></section>
${terrace('list', t('map.list'), h`${list.map(({ a, list: l }) => h`<h3><a href="${heightUrl(a)}">${a.label}</a></h3><ul class="rows">${l.map((r) => rowItem(rowOf(store, r), '', r.slug))}</ul>`)}<p><a href="/register/place/">${t('map.rest')}</a></p>`)}${nextStep([{ text: t('next.profile'), href: '/' }])}`), { family: 'map' });
}

export function stairPage(ctx: Ctx): void {
  const { store } = ctx;
  const file = path(ROOT, 'derived', 'graph-plan.json');
  const plan = existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) as { nodes?: number | unknown[] } : undefined;
  const nodes = typeof plan?.nodes === 'number' ? plan.nodes : Array.isArray(plan?.nodes) ? plan.nodes.length : undefined;
  const total = [...store.byClass].filter(([c]) => c !== 'media').reduce((n, [, l]) => n + l.length, 0);
  const S = { ...words(['joined', 'joinedOne', 'none', 'away', 'open', 'unknown', 'same'], 'stair'), relations: Object.fromEntries(Object.entries(store.schema.predicates).map(([k, p]) => [k, p.out])), own: { period: '/era/', area: '/height/' } };
  const sentence = t('stair.sentence');
  const [a = '', b = '', c = ''] = t('stair.holds', '|', '|').split('|');
  ctx.page('/stair/', frame(store, { url: '/stair/', title: t('stair.title'), desc: sentence, scripts: ['/assets/stair.js'] }, pageHead({ title: t('stair.title'), lines: [h`<p class="lede">${sentence}</p>`] }),
    h`<section class="terrace"><form id="stair-form" class="stair-form needs-script" action="/stair/"><div><label for="stair-from">${t('stair.from')}</label><input id="stair-from" type="text" autocomplete="off" spellcheck="false"></div><div><label for="stair-to">${t('stair.to')}</label><input id="stair-to" type="text" autocomplete="off" spellcheck="false"></div><button type="submit">${t('stair.show')}</button></form>
<noscript><p class="m-notice">${t('stair.noscript')} <a href="/register/">${t('names.title')}</a></p></noscript>
<div id="stair-answer" data-fills="stair" data-strings="${JSON.stringify(S)}" role="status"></div>
${nodes === undefined ? '' : h`<p class="meta">${a}${num(nodes)}${b}<span data-claim="records">${num(total)}</span>${c}</p>`}</section>${nextStep([{ text: t('names.title'), href: '/register/' }])}`), { family: 'stair' });
}

export function aboutPages(ctx: Ctx): void {
  const { store } = ctx;
  const { title } = config();
  const { parent } = family();
  const PAGES = ['', 'method', 'sources', 'data', 'api', 'cite', 'accessibility', 'privacy', 'volunteer', 'donate'] as const;
  const url = (key: string) => (key ? `/about/${key}/` : '/about/');
  const name = (key: string) => t(key ? `about.${key}.title` : 'about.title');
  const others = (key: string): Raw | '' => terrace(`others-${key || 'about'}`, t('about.others'), h`<ul class="rows">${PAGES.filter((k) => k !== key).map((k) => h`<li><a href="${url(k)}">${name(k)}</a></li>`)}</ul>`);
  const write = (key: string, first: string, top: Raw, body: Raw) => ctx.page(url(key), frame(store, { url: url(key), title: name(key), desc: first }, top, h`${body}${others(key)}${nextStep([{ text: t('next.profile'), href: '/' }])}`), { family: 'about' });
  const page = (key: (typeof PAGES)[number], first: string, body: Raw) => write(key, first, pageHead({ title: name(key) }), h`<section class="terrace"><p class="lede">${first}</p>${body}</section>`);
  /** A page that carries the emblem: its first sentence stands beside it, and each part is a terrace of its own. */
  const marked = (key: (typeof PAGES)[number], first: string, parts: Raw) => write(key, first, pageHead({ title: name(key), lines: [h`<p class="lede">${first}</p>`], emblem: true }), parts);
  const sources = (store.byClass.get('source') ?? []).slice().sort((a, b) => (a.sort < b.sort ? -1 : 1));
  const collections = sources.filter((s) => ['dataset', 'museum-collection'].includes(s.kind));
  const files = dataFiles(store);
  const total = [...store.byClass].filter(([c]) => c !== 'media').reduce((n, [, l]) => n + l.length, 0);

  marked('', `${title} is a museum of the history of Yemen on the web, and a visitor enters it by height.`,
    h`<section class="terrace"><p>The land rises from the plain of the Red Sea to the mountains and falls again to the desert and the long valleys of the east. The museum follows that rise. Each step of the land is a page, each town states how high it stands, and two words lead on: “Climb” and “Go down”. A second order runs across the first: the eras, on one line that turns at the end of each row, as the ox ploughs.</p>
<p>The north and the south of the land are both told in full. Where the story has two sides, both stand on the page, each under its own name, and the museum gives no verdict.</p>
<p>${title} is one of the museums of the family of <a href="${parent.url}" rel="external">${parent.name}</a>. AI agents built it under the direction of the founder of islam.museum; <a href="/about/method/">${name('method')}</a> says how. The museum is at its beginning: it holds <span data-claim="records">${num(total)}</span> records, and each of them names its sources.</p></section>
${terrace('letters', 'Write to the museum', h`<p>The museum reads letters at ${mail()}. Write with a question, a comment or a concern, if you have found a mistake, if you would like to work with the museum, or if you would like to help.</p>
<p>Say which page, town or height your letter is about. If you know a book or a page that proves your point, name it.</p>`)}
${terrace('part', 'Take part', h`<ul class="rows"><li><a href="/about/volunteer/">${name('volunteer')}</a> <span class="desc">What the museum lacks, and how you can help from home.</span></li><li><a href="/about/donate/">${name('donate')}</a> <span class="desc">The ways to give, and where the money goes.</span></li><li><a href="${SHOP}" rel="external">${t('part.shop')}</a> <span class="desc">The shop of the family of islam.museum.</span></li></ul>`)}
${terrace('emblem', 'The emblem and the typefaces', h`<p>The emblem shows three terraces, one above the other. The lowest is brown like brick, and the highest is green like the fields in the mountains. ChatGPT drew it for this museum in December 2026.</p>
<p>The words of the museum are set in Alegreya and Alegreya Sans, and Arabic in Markazi Text. One Arabic sign is set in Scheherazade New. The four typefaces are open, under the SIL Open Font License.</p>
<ul>${typefaceCredits().map((f) => h`<li>${f.family === f.cutFrom ? f.family : `${f.family}, cut from ${f.cutFrom}`}. ${f.copyright} <a href="${f.licence!}">The licence</a></li>`)}</ul>`)}`);

  marked('volunteer', ...volunteer(store));
  marked('donate', ...donate());

  page('method', 'AI agents built this museum under the direction of the founder of islam.museum.',
    h`<p>The agents are AI models. They wrote the programs that make the pages, they collected the records from open data and from books, and they wrote the texts. Each text names the model that wrote it and the day. No picture and no text of the museum is made up: where no source could be opened, the museum says nothing. No human historian has reviewed the texts yet. If you can, <a href="/about/volunteer/">read one of them for the museum</a>.</p>
<h2>Sources</h2><p>Every record names its sources, and a number beside a statement leads to the source that proves it. <a href="/about/sources/">${name('sources')}</a> lists them with their licences.</p>
<h2>Second readers</h2><p>Some subjects are told in more than one way. For these the museum first states what the sources agree on, and then gives each account under the name of those who hold it, in an order that is fixed beforehand. Such a page is shown only after a second reader has read it. The second reader is an AI model that had no part in writing the page. It checks that nothing serious is left out, that each label is right, and that the museum's own voice takes no side.</p>
<h2>Names that the museum does not give</h2><p>This museum names an armed group of the modern period only if it became a government, an army or a legal party, or signed a published agreement with a state, and no official list of terrorist organisations holds it. For every other group it tells what was done, where, when and to whom.</p>
<h2>The graph</h2><p>The records and the ties between them also stand in a graph. <a href="/stair/">${t('stair.title')}</a> asks it how two records are joined. Every page is complete without it.</p>
<h2>What the museum is not</h2><p>The museum tells history. It gives no travel advice and does not say whether a place can be visited today.</p>
<p>The programs and the records are open: <a href="${repositoryUrl()}" rel="external">${t('about.method.code')}</a>.</p>`);

  page('sources', 'Every fact of the museum comes from a source that a visitor can open.',
    h`<h2>Collections of data</h2><p>The museum takes data from <span data-claim="data-sources">${num(collections.length)}</span>${t('about.sources.tail')}</p>
<ul class="rows">${sources.map((s) => h`<li>${hasPage(store, s) ? link(s) : s.label}${licenceName(store, s) ? h` <span class="meta">${licenceName(store, s)}</span>` : ''}${s.desc ? h` <span class="desc">${s.desc}</span>` : ''}</li>`)}</ul>
<p>A source that may only be read is used for its facts and is linked. The museum takes neither words nor pictures from it.</p>
<h2>Texts</h2><p>The texts of the museum are under ${textLicence()}. ${dataTermsLine(store)}</p>
<h2>Pictures</h2><p>The museum shows a picture only when the page of the picture itself states a licence that allows it, and the name of its maker or holder stands beside it. At its beginning the museum shows no picture of a record.</p>`);

  page('data', 'The records of the museum are open data, and anyone may take them.',
    h`<p>Each class of records is one file. A file holds one record on each line, as JSON, and it is packed with gzip. The file <a href="/data/index.json">/data/index.json</a> lists them all.</p>
<ul class="rows">${files.map((f) => h`<li><a href="/data/${f.name}">${f.name}</a> <span class="meta">${f.licence}</span></li>`)}</ul>
<p>${dataTermsLine(store)} The texts are under ${textLicence()}.</p>`);

  // The engine writes the words of this page. Each part is a terrace, and its heading keeps the id of the engine: the footer leads to #mcp.
  // The engine links a page of the licences; here the licences stand on the page of the sources.
  const api = apiPage(store);
  const own = (body: Raw): Raw => raw(body.s.replace(/<a href="\/about\/licences\/">[^<]*<\/a>/, h`<a href="${url('sources')}">${name('sources')}</a>`.s));
  write('api', api.line, pageHead({ title: api.title, lines: [h`<p class="lede">${api.line}</p>`] }),
    h`<section class="terrace">${api.intro}</section>${api.sections.map((s) => h`<section class="terrace" aria-labelledby="${s.id}"><h2 id="${s.id}">${s.title}</h2>${own(s.body)}</section>`)}`);

  page('cite', 'Every page of the museum can be cited, and its address does not change.',
    h`<p>A record page gives a line to copy under the heading “${t('rec.cite')}”. It has this form:</p>
<p>“Name of the page.” <cite>${title}</cite>. ${origin()}/place/zabid/</p>
<p>The address of a record stays the same when the record grows. If a record is joined with another one, the old address leads to the new page. A text of the museum names the day on which it was written; add the day on which you read the page.</p>`);

  page('accessibility', 'The museum is made to be read by everyone, on any screen and with any tool.',
    h`<h2>What works</h2><ul><li>Every page can be read and used with the keyboard alone. The first link of a page leads past the header to the text.</li><li>Every page is complete without scripts. The field, the map and the stair have a list behind them.</li><li>The page follows the light or the dark setting of the device, and the switch in the footer changes it.</li><li>Text in Arabic is real text, marked with its language, so that a screen reader changes its voice.</li><li>The page moves only when a visitor climbs or goes down, and not at all where the device asks for less movement.</li></ul>
<h2>What is known to fail</h2><p>The map draws its places with a script and offers no way to read distances. The list under the map holds the same places.</p>
<h2>How to report</h2><p>If something does not work for you, write to ${mail()}. A fault can also be reported in the open repository of the museum: <a href="${repositoryUrl()}/issues" rel="external">${t('about.accessibility.report')}</a>.</p>`);

  page('privacy', 'The museum sets no cookies and has no accounts.',
    h`<p>The field runs in the browser. What is typed is sent neither to the museum nor to its host: in the address of a look-up the words stand behind the sign #, and a browser keeps that part to itself. The page asks the host for small files of names, and each file is named after the first letters of a word or after a number.</p>
<p>The stair sends the names of two records to the graph service of the museum, and nothing about the visitor.</p>
<p>The browser stores the choice of the theme on the device alone.</p>
<h2>When you write or give</h2><p>If you write to ${mail()}, your letter goes by e-mail. The museum then has your address and what you wrote. The pages of the site ask for neither.</p>
<p>The links to the shop and to the ways to give lead to other sites, which have rules of their own about your data. The service that you choose handles the payment, and the museum never sees your card.</p>
<h2>The host</h2><p>The host of the site, Cloudflare, adds one script to each page (<code>/.webmcp/bridge.js</code>), which lets a program that a visitor uses ask for the tools of the page.</p>`);
}

export function notFoundPage(ctx: Ctx): void {
  const { store } = ctx;
  ctx.notFound(frame(store, { url: '/404.html', title: t('notfound.title'), index: false }, pageHead({ title: t('notfound.title'), lines: [h`<p class="lede">${t('notfound.text')}</p>`] }),
    h`<section class="terrace"><form class="find" action="/search/" role="search" data-find><label for="lost-q">${t('find.field')}</label><input id="lost-q" type="search" autocomplete="off" spellcheck="false"><button type="submit">${t('find.button')}</button></form></section>
${terrace('heights', t('head.heights'), h`<ol class="rows">${store.areas.map((a) => h`<li><a href="${heightUrl(a)}">${a.label}</a></li>`)}</ol>`)}${nextStep([{ text: t('names.title'), href: '/register/' }])}`));
}
