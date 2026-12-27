// The stair: how two records of the museum are joined, tie by tie. The two names are looked up in the files of the
// field; the ties come from the graph service. When the service rests, the page says so and leads to the two records.
import { answer } from './search-keys.js';

const box = document.getElementById('stair-answer');
const form = document.getElementById('stair-form');
const [from, to] = [document.getElementById('stair-from'), document.getElementById('stair-to')];
const root = document.documentElement;
const S = JSON.parse(box.dataset.strings);
const files = new Map();

const say = (text, ...args) => text.replace(/\{(\d)\}/g, (_, i) => String(args[Number(i)]));
const el = (tag, attrs = {}, ...kids) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) if (v !== undefined && v !== false) node.setAttribute(k, v);
  node.append(...kids);
  return node;
};
const getJson = (url) => {
  if (!files.has(url)) files.set(url, fetch(url).then((r) => (r.ok ? r.json() : null)).catch(() => null));
  return files.get(url);
};

/** The id of the record of an address, and the address of an id: an era and a height stand in the museum's own orders. */
const own = Object.entries(S.own);
function idOf(url) {
  const [, first, slug] = /^\/([a-z-]+)\/([^/]+)\/$/.exec(url) ?? [];
  if (!slug) return undefined;
  const cls = own.find(([, base]) => base === `/${first}/`)?.[0] ?? first;
  return `${cls}/${slug}`;
}
function urlOf(id) {
  const at = id.indexOf('/');
  const [cls, slug] = [id.slice(0, at), id.slice(at + 1)];
  return `${S.own[cls] ?? `/${cls}/`}${slug}/`;
}

/** The record that a field names: the first answer of the files of the field. */
async function named(words) {
  const index = await getJson('/search/index.json');
  if (!index) return undefined;
  const found = await answer(words, index, getJson, await getJson('/search/guides.json'));
  const hit = [...found.hits, ...(found.loose ?? [])].find((x) => x.url && idOf(x.url));
  return hit ? { id: idOf(hit.url), label: hit.label, url: hit.url } : undefined;
}
/** The record of an id in the address, with its name where the files of the field give it. */
async function known(id) {
  const url = urlOf(id);
  const index = await getJson('/search/index.json');
  const found = index ? await answer(id.slice(id.indexOf('/') + 1).replaceAll('-', ' '), index, getJson, null).catch(() => null) : null;
  const hit = found?.hits.find((x) => x.url === url);
  return { id, url, label: hit?.label ?? id.slice(id.indexOf('/') + 1).replaceAll('-', ' ') };
}

const open = (a, b) => el('ul', { class: 'rows' }, ...[a, b].filter((x) => x?.url).map((x) => el('li', {}, el('a', { href: x.url }, say(S.open, x.label)))));

async function show(a, b) {
  if (a.id === b.id) { box.replaceChildren(el('p', {}, S.same)); return; }
  let got;
  try {
    const res = await fetch(`/api/graph/path?${new URLSearchParams({ from: a.id, to: b.id })}`);
    if (res.status === 404) got = { found: false };
    else if (!res.ok) throw new Error(String(res.status));
    else got = await res.json();
  } catch {
    box.replaceChildren(el('p', {}, S.away), open(a, b));
    root.setAttribute('data-broken', '');
    return;
  }
  root.removeAttribute('data-broken');
  const path = got.found ? got.paths?.[0] : undefined;
  if (!path) { box.replaceChildren(el('p', {}, S.none), open(a, b)); root.setAttribute('data-empty', ''); return; }
  root.removeAttribute('data-empty');
  const label = new Map(path.nodes.map((n) => [n.id, n.label]));
  const [first, last] = [got.from?.label ?? a.label, got.to?.label ?? b.label];
  if (!from.value) from.value = first;
  if (!to.value) to.value = last;
  box.replaceChildren(
    el('p', {}, say(path.steps.length === 1 ? S.joinedOne : S.joined, first, last, path.steps.length)),
    el('ol', { class: 'ties' }, ...path.steps.map((s) => el('li', {}, label.get(s.a) ?? s.a, ' ', el('span', { class: 'meta' }, S.relations[s.predicate] ?? s.predicate), ' ', label.get(s.b) ?? s.b))),
    open({ ...a, label: first }, { ...b, label: last }));
}

async function ask() {
  const params = new URLSearchParams(location.search);
  const [a, b] = [params.get('from'), params.get('to')];
  if (a) { const x = await known(a); if (!from.value) from.value = x.label; }
  if (a && b) await show(await known(a), await known(b));
  root.setAttribute('data-stair-ready', '');
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const [x, y] = [from.value.trim(), to.value.trim()];
  if (!x || !y) return;
  const [a, b] = await Promise.all([named(x), named(y)]);
  const missing = [[a, x], [b, y]].filter(([found]) => !found).map(([, words]) => el('p', {}, say(S.unknown, words)));
  if (missing.length) { box.replaceChildren(...missing); return; }
  history.replaceState(null, '', `/stair/?${new URLSearchParams({ from: a.id, to: b.id })}`);
  await show(a, b);
});
ask();
