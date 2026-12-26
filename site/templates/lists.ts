// The names from A to Z, and every list that has pages. docs/engineering/03-information-architecture.md, sections 2.28
// and 2.29.
import type { Ctx } from '#engine/site/kit/museum.ts';
import { azView, listView, type AzView, type ListPage, type RowOpts } from '#engine/site/kit/views.ts';
import { h, num, raw, type Raw } from '#engine/site/lib/html.ts';
import { capital, kindLabel } from '#engine/site/lib/labels.ts';
import { byImportance, type R, type Store } from '#engine/site/lib/store.ts';
import { t } from '#engine/site/lib/strings.ts';
import { rows } from './land.ts';
import { counted, frame, nextStep, pageHead, terrace } from './shell.ts';

/** The classes of the register, places first. */
export const REGISTER = ['place', 'monument', 'work', 'object', 'person', 'state', 'group', 'event', 'route', 'topic', 'holder', 'source'] as const;
const base = (cls: string): string => `/register/${cls}/`;
const classTitle = (store: Store, cls: string): string => capital(store.schema.classes[cls]!.plural);

function pager(p: ListPage): Raw | '' {
  if (p.pages < 2) return '';
  return h`<nav class="pager" aria-label="${t('list.pages')}"><p>${t('list.page', p.n, p.pages)}</p><ul>${p.prev ? h`<li><a rel="prev" href="${p.prev}">${t('list.prev')}</a></li>` : ''}${
    p.numbers.map((x) => (x ? h`<li><a href="${x.url}"${x.n === p.n ? raw(' aria-current="page"') : ''}>${x.n}</a></li>` : h`<li aria-hidden="true">…</li>`))}${p.next ? h`<li><a rel="next" href="${p.next}">${t('list.next')}</a></li>` : ''}</ul></nav>`;
}

export type ListInfo = {
  family: string; title: string; full?: string;
  /** The page that the list belongs to: the next step leads there. */
  back: readonly [href: string, label: string];
  top?: Raw | '';
  /** The name of the number of records for the check `claims`. A list without one prints no number. */
  claim?: string;
};
/** "12 records", with the number marked as a claim. */
export const countLine = (total: number, claim: string): Raw => { const [before = '', after = ''] = t('list.count', '|').split('|'); return h`<p class="count">${before}<span data-claim="${claim}">${num(total)}</span>${after}</p>`; };

function writePages(ctx: Ctx, list: ListPage[], o: ListInfo): void {
  for (const p of list) {
    const title = `${o.full ?? o.title}${p.pages > 1 ? t('list.titlePage', p.n) : ''}`;
    const top = pageHead({ standing: [[o.back[1], o.back[0]]], title: o.title, lines: [p.total && o.claim ? countLine(p.total, o.claim) : ''] });
    ctx.page(p.url, frame(ctx.store, { url: p.url, title, desc: t('list.desc', o.full ?? o.title) }, top,
      h`<section class="terrace">${o.top ?? ''}${rows(p.rows) || h`<p>${t('list.empty')}</p>`}${pager(p)}</section>${nextStep([{ text: o.back[1], href: o.back[0] }])}`), { family: o.family });
  }
}
export const writeList = (ctx: Ctx, o: ListInfo & RowOpts & { base: string; items: readonly R[] }): void => writePages(ctx, listView(ctx.store, o), o);

const letterNav = (az: AzView): Raw | '' => (az.letters.length ? h`<nav class="letters" aria-label="${t('list.letters')}"><ul>${az.letters.map((l) => h`<li><a href="${l.url}">${l.letter.toUpperCase()} ${counted(l.count)}</a></li>`)}</ul></nav>` : '');

/** `/register/`, the page of each class, and the lists by letter and by kind. */
export function registerPages(ctx: Ctx): void {
  const { store } = ctx;
  const all = ['/register/', t('names.title')] as const;
  ctx.page('/register/', frame(store, { url: '/register/', title: t('names.title'), desc: t('names.desc') }, pageHead({ title: t('names.title'), lines: [h`<p class="lede">${t('names.desc')}</p>`] }),
    h`<section class="terrace"><ul class="rows">${REGISTER.map((c) => h`<li><a href="${base(c)}">${classTitle(store, c)}</a> ${counted((store.byClass.get(c) ?? []).length)}</li>`)}</ul></section>${nextStep([{ text: t('next.profile'), href: '/' }])}`), { family: 'names' });
  for (const cls of REGISTER) {
    const items = store.byClass.get(cls) ?? [];
    const title = classTitle(store, cls);
    const az = azView(store, { base: base(cls), items, featured: items.slice().sort(byImportance).slice(0, 6) });
    const kinds = Map.groupBy(items, (r) => r.kind);
    const kindTitle = (k: string) => capital(kindLabel(store, { cls, kind: k }, true));
    const kindNav = kinds.size > 1 ? terrace(`kinds-${cls}`, t('names.kinds'), h`<ul class="rows">${[...kinds.keys()].sort().map((k) => h`<li><a href="${base(cls)}kind/${k}/">${kindTitle(k)}</a> ${counted(kinds.get(k)!.length)}</li>`)}</ul>`) : '';
    ctx.page(base(cls), frame(store, { url: base(cls), title: t('names.class', title), desc: t('names.classDesc', store.schema.classes[cls]!.label) },
      pageHead({ standing: [[all[1], all[0]]], title: t('names.class', title), lines: [items.length ? countLine(items.length, `records:${cls}`) : ''] }),
      h`${items.length ? h`<section class="terrace">${letterNav(az)}</section>${terrace(`start-${cls}`, t('names.start'), rows(az.featured))}${kindNav}` : h`<section class="terrace"><p>${t('list.empty')}</p></section>`}${nextStep([{ text: all[1], href: all[0] }])}`), { family: 'names' });
    for (const l of az.letters) writePages(ctx, l.pages, { family: 'list', claim: `records:${cls}:letter:${l.letter}`, title: `${title}: ${l.letter.toUpperCase()}`, back: [base(cls), t('names.class', title)], top: letterNav(az) });
    if (kinds.size > 1) for (const [kind, list] of [...kinds].sort(([a], [b]) => (a < b ? -1 : 1))) {
      writeList(ctx, { family: 'list', claim: `records:${cls}:kind:${kind}`, base: `${base(cls)}kind/${kind}/`, title: kindTitle(kind), full: `${title}: ${kindTitle(kind)}`, items: list.slice().sort(byImportance), back: [base(cls), t('names.class', title)] });
    }
  }
}
