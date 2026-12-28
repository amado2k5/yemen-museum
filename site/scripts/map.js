// The map: the places of the museum with a sure position, each labelled with its height. It is drawn here as lines
// and words from one small file of the build; no tile and no picture comes from another host. The list under the map
// holds the same places without a script.
const box = document.getElementById('map');
const status = document.getElementById('map-status');
const root = document.documentElement;
const S = JSON.parse(box.dataset.strings);
const NS = 'http://www.w3.org/2000/svg';

const say = (text, ...args) => text.replace(/\{(\d)\}/g, (_, i) => String(args[Number(i)]));
const el = (tag, attrs = {}, ...kids) => {
  const node = tag === 'svg' || tag === 'g' || tag === 'line' || tag === 'circle' || tag === 'rect' || tag === 'text' ? document.createElementNS(NS, tag) : tag === 'a:svg' ? document.createElementNS(NS, 'a') : document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) if (v !== undefined && v !== false) node.setAttribute(k, v);
  node.append(...kids);
  return node;
};
const degrees = (n) => `${Math.round(n * 10) / 10}°`;

let data;
/** The part of the land in view: west, south, east, north, in degrees. */
let view;
let whole;

/** The view from the address: "#box=west,south,east,north", or "#<slug>" for one place. */
function asked() {
  const hash = decodeURIComponent(location.hash.slice(1));
  const b = /^box=(-?[\d.]+),(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)$/.exec(hash);
  if (b) { const [w, s, e, n] = b.slice(1).map(Number); if (e > w && n > s) return [w, s, e, n]; }
  const place = data.places.find((p) => p.slug === hash);
  return place ? [place.lon - 1, place.lat - 0.6, place.lon + 1, place.lat + 0.6] : whole;
}

// The drawing stays one element, and the mark of a place stays the same link while the place is in view: a redraw
// moves it and never takes it away from under the keyboard.
const svg = el('svg', { role: 'group' });
const lines = el('g');
const marks = el('g');
const line = el('p', { class: 'hint map-view' });
const shown = new Map();
// A drawing has no z-index: the place with the focus is drawn once more over its neighbours, with its ring, so that no
// other name covers it. The order of the links stays the order of the list.
const over = el('g', { class: 'over', 'aria-hidden': 'true' });
svg.append(lines, marks, over);
function lift() {
  const mark = marks.contains(document.activeElement) ? document.activeElement.closest('a') : null;
  if (!mark?.matches(':focus-visible')) { over.replaceChildren(); return; }
  const [ring, dot, words] = mark.children;
  const [d, w] = [dot.getBBox(), words.getBBox()];
  const [x, y] = [Math.floor(Math.min(d.x, w.x)) - 5.5, Math.floor(Math.min(d.y, w.y)) - 5.5];
  ring.setAttribute('x', x);
  ring.setAttribute('y', y);
  ring.setAttribute('width', Math.ceil(Math.max(d.x + d.width, w.x + w.width) - x) + 5);
  ring.setAttribute('height', Math.ceil(Math.max(d.y + d.height, w.y + w.height) - y) + 5);
  // Draw the focused mark above the other places, using the same rounded bounds as its outline.
  const copy = [...mark.children].map((kid) => kid.cloneNode(true));
  over.replaceChildren(...copy);
}
marks.addEventListener('focusin', lift);
marks.addEventListener('focusout', () => over.replaceChildren());

function draw() {
  const [w, s, e, n] = view;
  if (!svg.isConnected) { svg.setAttribute('aria-label', S.label); box.replaceChildren(svg, line); }
  const width = Math.max(box.clientWidth, 200);
  const height = Math.max(svg.clientHeight || box.clientHeight, 120);
  // One degree is as wide as it is high: the view is fitted into the room that the page keeps.
  const scale = Math.min(width / (e - w), height / (n - s));
  const [ox, oy] = [(width - (e - w) * scale) / 2, (height - (n - s) * scale) / 2];
  const x = (lon) => ox + (lon - w) * scale;
  const y = (lat) => oy + (n - lat) * scale;
  svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
  const span = Math.max(e - w, n - s);
  const every = span > 8 ? 2 : span > 3 ? 1 : 0.5;
  const grid = [];
  for (let lon = Math.ceil(w / every) * every; lon <= e; lon += every) grid.push(el('line', { class: 'graticule', x1: x(lon), x2: x(lon), y1: y(n), y2: y(s) }));
  for (let lat = Math.ceil(s / every) * every; lat <= n; lat += every) grid.push(el('line', { class: 'graticule', x1: x(w), x2: x(e), y1: y(lat), y2: y(lat) }));
  lines.replaceChildren(...grid);
  const seen = data.places.filter((p) => p.lon >= w && p.lon <= e && p.lat >= s && p.lat <= n);
  for (const [slug, mark] of shown) if (!seen.some((p) => p.slug === slug)) { mark.remove(); shown.delete(slug); }
  for (const p of seen) {
    let mark = shown.get(p.slug);
    if (!mark) {
      mark = el('a:svg', { href: p.url }, el('rect', { class: 'ring' }), el('circle', { class: 'mark', r: 7 }), el('text', {}, p.m === undefined ? p.label : say(S.metres, p.label, p.m)));
      shown.set(p.slug, mark);
      marks.append(mark);
    }
    const left = x(p.lon) > width - 140;
    const [, dot, words] = mark.children;
    dot.setAttribute('cx', x(p.lon));
    dot.setAttribute('cy', y(p.lat));
    words.setAttribute('x', x(p.lon) + (left ? -12 : 12));
    words.setAttribute('y', y(p.lat) + 5);
    words.setAttribute('text-anchor', left ? 'end' : 'start');
  }
  lift();
  line.textContent = say(S.view, degrees(w), degrees(e), degrees(s), degrees(n));
  status.textContent = seen.length ? say(seen.length === 1 ? S.one : S.many, seen.length) : `${S.none} ${S.noneMore}`;
  root.toggleAttribute('data-empty', !seen.length);
}

function move(dx, dy, zoom = 1) {
  const [w, s, e, n] = view;
  const [cx, cy] = [(w + e) / 2 + dx * (e - w) / 4, (s + n) / 2 + dy * (n - s) / 4];
  const [hw, hh] = [(e - w) / 2 * zoom, (n - s) / 2 * zoom];
  if (hw < 0.05 || hw > 40) return;
  view = [cx - hw, cy - hh, cx + hw, cy + hh];
  draw();
}

function tools() {
  const button = (label, act) => { const b = el('button', { type: 'button' }, label); b.addEventListener('click', act); return b; };
  box.after(el('div', { class: 'map-tools' },
    button(S.zoomIn, () => move(0, 0, 0.5)), button(S.zoomOut, () => move(0, 0, 2)),
    button(S.west, () => move(-1, 0)), button(S.east, () => move(1, 0)), button(S.north, () => move(0, 1)), button(S.south, () => move(0, -1)),
    button(S.whole, () => { view = whole; draw(); })));
}

try {
  const res = await fetch('/search/map.json');
  if (!res.ok) throw new Error(String(res.status));
  data = await res.json();
  whole = Array.isArray(data.frame) && data.frame.length === 4 ? data.frame : [41, 11, 55, 20];
  // A link to one place leads to its line in the list below; with the map drawn, the map shows the place.
  const show = () => { view = asked(); draw(); if (view !== whole) box.scrollIntoView({ block: 'center' }); };
  tools();
  show();
  addEventListener('hashchange', show);
  // A new size is drawn in the same frame, so that no mark moves after the page has settled.
  let size = `${box.clientWidth} ${box.clientHeight}`;
  new ResizeObserver(() => {
    const now = `${box.clientWidth} ${box.clientHeight}`;
    if (now === size) return;
    size = now;
    draw();
  }).observe(box);
} catch {
  box.replaceChildren(el('p', {}, S.failed));
  status.textContent = S.failedMore;
  root.setAttribute('data-broken', '');
}
root.setAttribute('data-map-ready', '');
