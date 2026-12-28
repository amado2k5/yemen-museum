// The land of The Terraces: the heights, the metres of a place, the move words "Climb" and "Go down", and the rows of a
// list. docs/engineering/03-information-architecture.md, sections 1.2 and 3.4.
import { name } from '#engine/site/kit/parts.ts';
import { distance, rowOf, type Row, type RowOpts } from '#engine/site/kit/views.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import { h, join, num, raw, type Raw } from '#engine/site/lib/html.ts';
import type { Area, R, Store } from '#engine/site/lib/store.ts';
import { t } from '#engine/site/lib/strings.ts';
import type { Step } from './shell.ts';

export const slugOf = (id: string): string => id.slice(id.indexOf('/') + 1);
export const heightUrl = (a: Pick<Area, 'id'>): string => `/height/${slugOf(a.id)}/`;
export const eraUrl = (id: string): string => `/era/${slugOf(id)}/`;
export const crossingUrl = (area: string, era: string): string => `/height/${slugOf(area)}/${slugOf(era)}/`;
export const areaOf = (store: Store, id: string | undefined): Area | undefined => (id ? store.areas.find((a) => a.id === id) : undefined);
export const craftOf = (store: Store, id: string | undefined): string | undefined => { const c = areaOf(store, id)?.craft; return typeof c === 'string' ? c : undefined; };

/** The measured height of a place above the sea, in metres, where a source gives it. */
export function metresOf(r: Pick<R, 'facts'> | undefined): number | undefined {
  const f = r?.facts?.find((x) => x.k === 'elevation');
  return typeof f?.v === 'number' ? f.v : undefined;
}
export const metres = (n: number): string => t('land.metres', num(n));

/** The places of a height, and the lowest and the highest measure among them. */
export function heightOf(store: Store, a: Area): { places: R[]; low?: number; high?: number; range: string } {
  const places = (store.inArea.get(a.id) ?? []).filter((r) => r.cls === 'place');
  const measured = places.map(metresOf).filter((n): n is number => n !== undefined).sort((x, y) => x - y);
  const [low, high] = [measured[0], measured.at(-1)];
  const range = low === undefined || high === undefined ? '' : low === high ? metres(low) : t('land.range', num(low), num(high));
  return { places, ...(low === undefined ? {} : { low }), ...(high === undefined ? {} : { high }), range };
}

/** The step of the profile that CSS draws for a height: by its highest measured place. No measure, no claim about its height. */
export function levelOf(high: number | undefined): string {
  return high === undefined ? 'none' : high <= 300 ? '1' : high <= 1000 ? '2' : high <= 2000 ? '3' : '4';
}

const up = (a: Area): string[] => (typeof a.climb === 'string' ? [a.climb] : []);
const down = (a: Area): string[] => (Array.isArray(a.down) ? (a.down as string[]) : []);
const sure = (r: R): r is R & { geo: [number, number] } => Array.isArray(r.geo) && !r.flags?.includes('geo-doubt');

/** The nearest place of a height that has a page and a sure position. */
function nearest(store: Store, from: R, area: string): R | undefined {
  if (!sure(from)) return undefined;
  const list = (store.inArea.get(area) ?? []).filter((r) => r.cls === 'place' && hasPage(store, r) && sure(r) && !store.admin.levels.some((l) => l.kind === r.kind));
  return list.map((r) => ({ r, km: distance(from.geo, r.geo as [number, number]) })).sort((x, y) => x.km - y.km)[0]?.r;
}

/** The name of a height inside a sentence: "Climb to the escarpment". */
export const inText = (label: string): string => label.replace(/^The /, 'the ');

/** Climb and Go down from a height: the next steps of the land. `to` gives the address of a height (in an era, the same era). */
export function movesOfHeight(store: Store, a: Area, to: (x: Area) => string = heightUrl): Step[] {
  const step = (key: string, id: string): Step | undefined => { const x = areaOf(store, id); return x ? { text: t(key, inText(x.label)), href: to(x), move: key === 'move.climb' ? 'climb' : 'down' } : undefined; };
  const ups = up(a).map((id) => step('move.climb', id)).filter((s): s is Step => Boolean(s));
  const downs = down(a).map((id) => step('move.down', id)).filter((s): s is Step => Boolean(s));
  return [...(ups.length ? ups : [{ text: t('move.highest') }]), ...(downs.length ? downs : [{ text: t('move.lowest') }])];
}

/** Climb and Go down from a place: the nearest place on the next height; without one, the height itself. */
export function movesOfPlace(store: Store, r: R): Step[] {
  const a = areaOf(store, r.area);
  if (!a) return [];
  const to = (key: string, ids: string[]): Step | undefined => {
    const found = ids.map((id) => ({ id, r: nearest(store, r, id) })).filter((x): x is { id: string; r: R } => Boolean(x.r));
    const best = sure(r) ? found.sort((x, y) => distance(r.geo, x.r.geo as [number, number]) - distance(r.geo, y.r.geo as [number, number]))[0] : undefined;
    if (best) { const m = metresOf(best.r); return { text: m === undefined ? t(key, best.r.label) : t(`${key}.m`, best.r.label, num(m)), href: best.r.url, move: key === 'move.climb' ? 'climb' : 'down' }; }
    const x = areaOf(store, ids[0]);
    return x ? { text: t(key, inText(x.label)), href: heightUrl(x), move: key === 'move.climb' ? 'climb' : 'down' } : undefined;
  };
  return [up(a).length ? to('move.climb', up(a)) : { text: t('move.highest') }, down(a).length ? to('move.down', down(a)) : { text: t('move.lowest') }].filter((s): s is Step => Boolean(s));
}

/** The mark of window glass of a class: it shows on the pages of the highlands only, beside the word of the kind. */
const GLASS: Readonly<Record<string, string>> = { place: 'teal', monument: 'teal', object: 'amber', work: 'blue', person: 'red', group: 'red', state: 'red' };

export function rowItem(row: Row, extra: Raw | string = '', id = ''): Raw {
  const meta = join([row.kind, row.where, row.when, row.doubt].filter(Boolean), ' · ');
  const glass = GLASS[row.r.cls];
  return h`<li${id ? raw(` id="${id}"`) : ''}${glass ? raw(` data-glass="${glass}"`) : ''}>${row.url ? h`<a href="${row.url}">${row.label}</a>` : h`<span class="plain">${row.label}</span>`}${row.names.map((n) => h` ${name(n.text, n.lang)}`)}${meta.s ? h` <span class="meta">· ${meta}</span>` : ''}${row.desc ? h` <span class="desc">${row.desc}</span>` : ''}${extra ? h` <span class="desc">${extra}</span>` : ''}</li>`;
}
export const rowsOf = (store: Store, list: readonly R[], o: RowOpts = {}, extra?: (r: R) => string): Raw | '' =>
  (list.length ? h`<ul class="rows">${list.map((r) => rowItem(rowOf(store, r, o), extra?.(r) ?? ''))}</ul>` : '');
export const rows = (list: readonly Row[]): Raw | '' => (list.length ? h`<ul class="rows">${list.map((r) => rowItem(r))}</ul>` : '');

/** "In <holder>, <city>." for an object, and the holder. */
export function keptIn(store: Store, r: R): { holder: R; line: string } | undefined {
  const id = r.rel?.find((e) => e[0] === 'held_by')?.[1];
  const holder = id ? store.byId.get(id) : undefined;
  if (!holder) return undefined;
  const city = holder.facts?.find((f) => f.k === 'city')?.v;
  return { holder, line: typeof city === 'string' ? t('kept.in', holder.label, city) : t('kept.in.holder', holder.label) };
}

/** The places that the map draws: a page, a sure position, and no unit of the administration. */
export const mapped = (store: Store): R[] => (store.byClass.get('place') ?? []).filter((r) => hasPage(store, r) && Array.isArray(r.geo) && !r.flags?.includes('geo-doubt') && !store.admin.levels.some((l) => l.kind === r.kind));
/** The most places of one height that the list under the map names. */
export const MAP_LIST = 12;
/** The places that the list under the map names, height by height: a link to the map leads to one of them. */
export function mapList(store: Store): { a: Area; list: R[] }[] {
  const on = new Set(mapped(store));
  return store.areas.map((a) => ({ a, list: heightOf(store, a).places.filter((r) => on.has(r)).slice(0, MAP_LIST) })).filter((x) => x.list.length);
}
