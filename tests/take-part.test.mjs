// The emblem, the ways to take part and the address for letters (docs/engineering/03-information-architecture.md, sections 2.30, 3.1 and 3.2).
// The records are read as a build reads them; no built site is needed.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { h } from '#engine/site/lib/html.ts';
import { load } from '#engine/site/lib/store.ts';
import { frame, MAIL } from '../site/templates/shell.ts';
import { donate, volunteer } from '../site/templates/support.ts';

const store = load();
const page = frame(store, { url: '/about/donate/', title: 'x' }, h``, '');
const header = /<header[\s\S]*<\/header>/.exec(page)[0];
const footer = /<footer[\s\S]*<\/footer>/.exec(page)[0];

test('the header and the footer of every page lead to Volunteer, Shop and Donate, and carry the emblem', () => {
  for (const [name, part] of [['header', header], ['footer', footer]]) {
    for (const href of ['/about/volunteer/', 'https://shop.islam.museum/', '/about/donate/']) assert.ok(part.includes(`href="${href}"`), `${name}: no link to ${href}`);
    assert.match(part, /<img class="emblem" src="\/emblem\.svg" alt="" width="\d+" height="\d+">/, name);
  }
  assert.match(header, /href="\/about\/donate\/" aria-current="page"/);
  assert.doesNotMatch(footer, /aria-current/);
});

test('the emblem in the page and the icon of the browser are one drawing', () => {
  const read = (file) => readFileSync(new URL(`../site/static/${file}`, import.meta.url), 'utf8');
  assert.equal(read('emblem.svg'), read('favicon.svg'));
});

test('the page Donate names the seven ways to give, character by character, and says whose they are', () => {
  const [, body] = donate();
  const links = [...body.s.matchAll(/href="([^"]+)"/g)].map((m) => m[1].replaceAll('&amp;', '&'));
  for (const url of [
    'https://www.paypal.com/donate/?business=KHXBWQAVZK3VE&no_recurring=0&item_name=Support+islam.museum%21+An+ad-free%2C+open-source+archive+mapping+14+centuries+of+Islamic+history%2C+figures%2C+and+heritage.&currency_code=CAD',
    'https://www.gofundme.com/f/help-keep-islammuseum-free-for-everyone',
    'https://www.launchgood.com/v4/campaign/build_the_worlds_first_open_digital_museum_of_islam_islammuseum',
    'https://buymeacoffee.com/islammuseum',
    'https://www.patreon.com/14118699/join',
    'https://github.com/sponsors/amado2k5',
    'https://build-islam-museum.raiselysite.com/',
  ]) assert.equal(links.filter((l) => l === url).length, 1, url);
  assert.match(body.s, /whole family of museums/);
});

test('both pages give the address for letters, and Volunteer sends nobody into danger', () => {
  assert.equal(MAIL, 'yemen@islam.museum');
  for (const [, body] of [volunteer(store), donate()]) assert.ok(body.s.includes(`href="mailto:${MAIL}"`));
  assert.match(volunteer(store)[1].s, /unsafe or forbidden|dangerous or forbidden/);
});
