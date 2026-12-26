// The results of the field. A name is looked up in the small files that the build wrote; nothing but the names of those
// files is asked of the host. Three answers have their own words: results, no result, and an index that did not come.
import { answer, askedIn, idKeys, idUrl, scriptOf, searchAddress } from './search-keys.js';
import { passageUrl, snippet, textLookup } from './search-text.js';

const box = document.getElementById('find-results');
const list = document.getElementById('find-list');
const status = document.getElementById('find-status');
const input = document.getElementById('q');
const root = document.documentElement;
const S = JSON.parse(box.dataset.strings);
const PLACES = '/register/place/';
const files = new Map();
let index;
let textIndex;
let run = 0;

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

async function names(q) {
  index ??= await getJson('/search/index.json');
  if (!index) { files.clear(); return { q, hits: [], loose: [], failed: true }; }
  const found = await answer(q, index, getJson, await getJson('/search/guides.json'));
  const byId = [];
  for (const key of idKeys(q)) for (const [url, label, hint] of (await getJson(idUrl(key)))?.[key] ?? []) byId.push({ url, label, name: label, hint });
  const have = new Set(byId.map((x) => x.url));
  return { q, ...found, ...(byId.length ? { short: false } : {}), hits: [...byId, ...found.hits.filter((x) => !have.has(x.url))], loose: found.loose ?? [] };
}
async function texts(q) {
  textIndex ??= await getJson('/search/text/index.json');
  if (!textIndex?.n) return [];
  const got = await textLookup(q, textIndex, getJson);
  const all = await Promise.all(got.hits.slice(0, 6).map(async (n) => ({ passage: (await getJson(passageUrl(n, textIndex.per)))?.p[n % textIndex.per], terms: got.terms })));
  return all.filter((x) => x.passage);
}

function row(hit) {
  const li = el('li', {}, hit.url ? el('a', { href: hit.url }, hit.label) : el('span', { class: 'plain' }, hit.label));
  if (hit.name !== hit.label && !hit.label.startsWith(hit.name)) { const { lang, dir } = scriptOf(hit.name); li.append(' ', el(dir ? 'bdi' : 'span', { lang, dir }, hit.name)); }
  if (hit.hint) li.append(' ', el('span', { class: 'meta' }, hit.hint));
  return li;
}
const rows = (hits) => el('ul', { class: 'rows' }, ...hits.slice(0, 50).map(row));

function paint(found, passages) {
  const q = found.q.trim();
  list.replaceChildren();
  box.hidden = !q;
  if (!q) { status.textContent = ''; return; }
  const none = !found.hits.length && !found.loose.length && !(passages ?? []).length && !found.guide;
  const line = found.failed ? [S.failed, el('a', { href: PLACES }, S.failedLink), S.failedEnd]
    : found.short ? [S.short]
      : found.hits.length ? [say(found.hits.length === 1 ? S.one : S.many, found.hits.length, found.as ?? q)]
        : none && passages !== null ? [say(S.none, q), el('a', { href: PLACES }, S.noneLink), S.noneEnd] : [];
  status.replaceChildren(...line);
  if (found.failed || found.short) return;
  if (found.guide) list.append(el('h2', {}, found.guide[0]), el('ul', { class: 'rows' }, ...found.guide[1].map(([url, label]) => el('li', {}, el('a', { href: url }, label)))));
  if (found.hits.length) list.append(rows(found.hits));
  if (found.loose.length) list.append(el('h2', {}, S.similar), rows(found.loose));
  if (passages?.length) {
    list.append(el('h2', {}, S.texts), el('ul', { class: 'rows' }, ...passages.map(({ passage: [url, title, kind, heading, text], terms }) =>
      el('li', {}, el('a', { href: url }, heading ? `${title}: ${heading}` : title), ' ', el('span', { class: 'meta' }, kind), el('span', { class: 'desc' }, ...snippet(text, terms).map(([piece, hit]) => (hit ? el('mark', {}, piece) : piece)))))));
  }
}

async function find(q) {
  const mine = ++run;
  if (q.trim()) root.setAttribute('data-asked', '');
  const found = q.trim() ? await names(q) : { q, hits: [], loose: [] };
  // A slower answer to an older question is dropped.
  if (mine !== run) return;
  paint(found, null);
  const passages = q.trim() && !found.short && !found.failed ? await texts(q).catch(() => []) : [];
  if (mine !== run) return;
  paint(found, passages);
  root.toggleAttribute('data-empty', !found.hits.length && !found.loose.length && !passages.length);
  root.setAttribute('data-answered', '');
}

let timer;
input.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(() => find(input.value), 180); });
input.form.addEventListener('submit', (event) => {
  event.preventDefault();
  clearTimeout(timer);
  // The address can be kept and sent on. The words stand behind the "#".
  if (input.value.trim()) history.replaceState(null, '', searchAddress(input.value));
  find(input.value);
});
const asked = () => {
  const q = askedIn(location.hash).get('q');
  // Another "#" leads to a place on the page ("#main").
  if (q === null) return;
  clearTimeout(timer);
  input.value = q;
  find(q);
};
addEventListener('hashchange', asked);
asked();
