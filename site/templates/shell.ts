// The frame of every page of The Terraces: the brick header with the six words and the field, the heading block, the
// terraces, the footer. docs/engineering/03-information-architecture.md, sections 1 and 3; 04-design-system.md.
import { config, family } from '#engine/tools/lib/config.mjs';
import { head, type HeadOpts } from '#engine/site/kit/head.ts';
import { cites, name, sourceLine } from '#engine/site/kit/parts.ts';
import type { NameRow, SourceRow } from '#engine/site/kit/views.ts';
import { h, join, num, raw, type Raw } from '#engine/site/lib/html.ts';
import { dataTermsLine, textLicence } from '#engine/site/lib/licence.ts';
import { origin } from '#engine/site/lib/meta.ts';
import type { Area, R, Store } from '#engine/site/lib/store.ts';
import { t } from '#engine/site/lib/strings.ts';

export const LOOK = { firstFonts: ['Alegreya', 'Alegreya Sans'], themeColour: { dark: '#94593D', light: '#7B4B33' } } as const;

/** The six words of the header, in their order, with the classes whose pages stand under each. */
export const WORDS = [
  ['/height/', 'head.heights'], ['/era/', 'head.eras'], ['/peoples/', 'head.peoples'],
  ['/inscriptions/', 'head.inscriptions'], ['/builders/', 'head.builders'], ['/trade/', 'head.trade'],
] as const;
export const UNDER: Readonly<Record<string, string>> = {
  place: '/height/', area: '/height/', period: '/era/', event: '/era/', group: '/peoples/', work: '/inscriptions/',
  state: '/builders/', person: '/builders/', monument: '/builders/', topic: '/trade/', route: '/trade/',
};
/** The address for letters, and the shop of the family. */
export const MAIL = 'yemen@islam.museum';
export const SHOP = 'https://shop.islam.museum/';
/** The three ways to take part, in the header and in the footer of every page. */
const PART = [['/about/volunteer/', 'part.volunteer'], [SHOP, 'part.shop'], ['/about/donate/', 'part.donate']] as const;
const FOOT = [
  ['/about/', 'foot.about'], ['/about/sources/', 'foot.sources'], ['/about/data/', 'foot.data'], ['/about/method/', 'foot.method'],
  ['/about/cite/', 'foot.cite'], ['/about/accessibility/', 'foot.accessibility'], ['/about/privacy/', 'foot.privacy'],
  ['/register/', 'names.title'], ['/map/', 'map.title'], ['/walks/', 'walks.title'], ['/stair/', 'stair.title'],
] as const;

export type Standing = readonly (readonly [text: string | Raw, href?: string])[];
export type PageOpts = HeadOpts & {
  /** The word of the header under which the page stands ("/height/"). */
  under?: string;
  /** The name of the page for the styles: "home" and "search" have the field in their own text. */
  page?: string;
  /** The building craft that closes the terraces of this page: of its height. */
  craft?: string;
  /** The height on which the page stands, for the scale at the right edge. */
  height?: string;
  scripts?: readonly string[];
  /** The mark of a framed page, and its look: "ordinary" keeps the brick heading. */
  tone?: string; look?: string;
};

/** The standing line: where the thing stands on the land. */
export function standing(parts: Standing): Raw | '' {
  if (!parts.length) return '';
  const items = h`<ul>${parts.map(([text, href]) => h`<li>${href ? h`<a href="${href}">${text}</a>` : text}</li>`)}</ul>`;
  // A landmark without a link is no way to anywhere: the line then stands as plain words.
  return parts.some(([, href]) => href) ? h`<nav class="standing" aria-label="${t('standing.label')}">${items}</nav>` : h`<div class="standing">${items}</div>`;
}

/** One line of names in other scripts and languages, under the heading. */
export const nameLine = (forms: readonly NameRow[]): Raw | '' => (forms.length ? h`<p class="forms">${join(forms.map((n) => h`${name(n.text, n.lang)}${n.latin ? h` ${name(n.latin, n.latinLang)}` : ''}${cites(n.note)}`), ' · ')}</p>` : '');

/** The address for letters as a link. The two comments ask the host, Cloudflare, to leave the address readable without a script. */
export const mail = (): Raw => h`${raw('<!--email_off-->')}<a href="mailto:${MAIL}">${MAIL}</a>${raw('<!--/email_off-->')}`;
/** The emblem beside words that name the museum: decoration, so it has no words of its own. */
const emblem = (size: number): Raw => h`<img class="emblem" src="/emblem.svg" alt="" width="${size}" height="${size}">`;
/** The three links. `url` marks the page itself in the header; the footer is the same on every page and marks none. */
const partLinks = (url = ''): Raw => h`<ul>${PART.map(([href, key]) => h`<li><a href="${href}"${href === SHOP ? raw(' rel="external"') : ''}${href === url ? raw(' aria-current="page"') : ''}>${t(key)}</a></li>`)}</ul>`;

/** The heading block: the standing line, the heading, and the lines that belong to it. `emblem` shows the emblem large beside them. */
export const pageHead = (o: { standing?: Standing; title: string | Raw; lines?: readonly (Raw | string | '')[]; emblem?: boolean }): Raw => h`<div class="page-head"><div class="in">${o.emblem ? h`<img class="emblem" src="/emblem.svg" alt="${t('emblem.alt')}" width="160" height="160">` : ''}${standing(o.standing ?? [])}<h1>${o.title}</h1>${(o.lines ?? []).filter((l) => l !== '' && String(l) !== '')}</div></div>`;

/** One terrace: a section with its heading. Nothing when it holds nothing. */
export function terrace(id: string, title: string | Raw, body: Raw | '' | undefined, cls = ''): Raw | '' {
  if (!body || !body.s.trim()) return '';
  return h`<section class="terrace${cls ? ` ${cls}` : ''}" aria-labelledby="h-${id}"><h2 id="h-${id}">${title}</h2>${body}</section>`;
}

/** The sources of a page and how to cite it: one terrace. */
export function sourcesTerrace(list: readonly SourceRow[], citeName: string, url: string): Raw {
  const cite = h`<h3 id="h-cite">${t('rec.cite')}</h3><p>“${citeName}${/[.!?]$/.test(citeName) ? '' : '.'}” <cite>${config().title}</cite>. ${origin()}${url} <a href="/about/cite/">${t('cite.more')}</a></p>`;
  return h`<section class="terrace" aria-labelledby="h-sources"><h2 id="h-sources">${t('rec.sources')}</h2>${list.length ? h`<p class="hint">${t('rec.sources.intro')}</p><ol class="sources">${list.map(sourceLine)}</ol>` : ''}${cite}</section>`;
}

/** The block that ends every page: at most three ways on. */
export type Step = { text: string; href?: string; move?: 'climb' | 'down' };
export function nextStep(steps: readonly (Step | undefined)[]): Raw | '' {
  const list = steps.filter((s): s is Step => Boolean(s));
  if (!list.length) return '';
  const items = h`<ul>${list.map((s) => h`<li>${s.href ? h`<a${s.move ? raw(` class="move" data-move="${s.move}"`) : ''} href="${s.href}">${s.text}</a>` : h`<p>${s.text}</p>`}</li>`)}</ul>`;
  return list.some((s) => s.href) ? h`<nav class="terrace next" aria-label="${t('next.label')}">${items}</nav>` : h`<div class="terrace next">${items}</div>`;
}

/** The scale of heights at the right edge of a wide screen: the steps from west to east, the one of this page marked. */
function scale(store: Store, here: string): Raw {
  return h`<aside class="scale" aria-labelledby="h-scale"><h2 id="h-scale">${t('scale.title')}</h2><ol>${store.areas.map((a: Area) => h`<li><a href="/height/${a.id.slice(5)}/"${a.id === here ? raw(' aria-current="true"') : ''}>${a.label}</a></li>`)}</ol></aside>`;
}

export const link = (r: Pick<R, 'url' | 'label'>): Raw => h`<a href="${r.url}">${r.label}</a>`;
export const counted = (n: number): Raw => h`<span class="count">${num(n)}</span>`;

/** A whole page. `top` is the heading block, `body` the terraces. */
export function frame(store: Store, o: PageOpts, top: Raw, body: Raw | ''): string {
  const { title, lang } = config();
  const { parent, sisters } = family();
  const attrs = [o.page ? ` data-page="${o.page}"` : '', o.craft ? ` data-craft="${o.craft}"` : ''].join('');
  const main = [o.tone ? ` data-tone="${o.tone}"` : '', o.look ? ` data-look="${o.look}"` : ''].join('');
  const terraces = h`<div class="terraces">${body}</div>`;
  return h`<!doctype html>
<html lang="${lang}" dir="ltr">
<head>
${head(LOOK, { early: ['/assets/theme.js'], ...o })}
</head>
<body${raw(attrs)}>
<a class="skip" href="#main">${t('site.skip')}</a>
<header class="site-head"><div class="bar"><a class="home" href="/">${emblem(36)}<span>${title}</span></a>
<nav class="part" aria-label="${t('part.label')}">${partLinks(o.url)}</nav>
<nav class="words" aria-label="${t('nav.label')}"><ul>${WORDS.map(([href, key]) => h`<li><a href="${href}"${o.under === href ? raw(' aria-current="page"') : ''}>${t(key)}</a></li>`)}</ul></nav>
<form class="find" action="/search/" role="search" data-find><label for="find-q">${t('find.field')}</label><input id="find-q" type="search" autocomplete="off" spellcheck="false" aria-describedby="find-hint"><button type="submit">${t('find.button')}</button><span id="find-hint" class="hint">${t('find.hint')}</span></form>
<p class="find-link"><a href="/search/">${t('find.button')}</a></p></div></header>
<main id="main" tabindex="-1"${raw(main)}>
${top}
${o.height ? h`<div class="with-scale">${terraces}${scale(store, o.height)}</div>` : terraces}
</main>
<footer class="site-foot"><div class="bar"><p class="mark"><a href="/">${emblem(44)}<span>${title}</span></a></p>
<nav aria-label="${t('part.foot')}">${partLinks()}</nav>
<nav aria-label="${t('foot.museum')}"><ul>${FOOT.map(([href, key]) => h`<li><a href="${href}">${t(key)}</a></li>`)}</ul></nav>
<button type="button" class="switch" data-switch="theme" data-dark="${t('switch.theme.dark')}" data-light="${t('switch.theme.light')}" hidden>${t('switch.theme')}</button>
<nav aria-label="${t('foot.family')}"><h2>${t('foot.family')}</h2><ul><li><a href="${parent.url}" rel="external">${parent.name}</a></li>${sisters.map((s: { url: string; name: string }) => h`<li><a href="${s.url}" rel="external">${s.name}</a></li>`)}</ul></nav>
<p>${t('foot.line', textLicence(), dataTermsLine(store))}</p></div></footer>
${['/assets/site.js', ...(o.scripts ?? [])].map((s) => h`<script type="module" src="${s}"></script>`)}
</body>
</html>
`.s;
}
