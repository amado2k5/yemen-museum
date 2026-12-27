// The two pages on helping the museum: Volunteer and Donate. What is missing is read from the records, so a page never
// asks for what the museum has by now. docs/engineering/03-information-architecture.md, section 2.30.
import { repositoryUrl } from '#engine/site/kit/views.ts';
import { h, join, num, type Raw } from '#engine/site/lib/html.ts';
import type { R, Store } from '#engine/site/lib/store.ts';
import { t } from '#engine/site/lib/strings.ts';
import { heightUrl, metresOf } from './land.ts';
import { mail, SHOP, terrace } from './shell.ts';

/** The first sentence of a page, and its terraces. */
type Page = [first: string, parts: Raw];

/** The ways to give, as https://islam.museum/en/support/ named them on 27 December 2026. They belong to the whole family. */
const GIFTS: readonly (readonly [name: string, url: string, note?: string])[] = [
  ['PayPal', 'https://www.paypal.com/donate/?business=KHXBWQAVZK3VE&no_recurring=0&item_name=Support+islam.museum%21+An+ad-free%2C+open-source+archive+mapping+14+centuries+of+Islamic+history%2C+figures%2C+and+heritage.&currency_code=CAD'],
  ['GoFundMe', 'https://www.gofundme.com/f/help-keep-islammuseum-free-for-everyone'],
  ['LaunchGood', 'https://www.launchgood.com/v4/campaign/build_the_worlds_first_open_digital_museum_of_islam_islammuseum'],
  ['Buy Me a Coffee', 'https://buymeacoffee.com/islammuseum'],
  ['Patreon', 'https://www.patreon.com/14118699/join', 'A membership, paid every month.'],
  ['GitHub Sponsors', 'https://github.com/sponsors/amado2k5', 'Every month or once.'],
  ['Raisely', 'https://build-islam-museum.raiselysite.com/', 'Every month or once.'],
];

export function volunteer(store: Store): Page {
  const of = (cls: string): R[] => store.byClass.get(cls) ?? [];
  const places = of('place');
  const empty = store.areas.filter((a) => !places.some((p) => p.area === a.id));
  const lacks = [
    empty.length ? h`<li>These heights have no town or village yet: ${join(empty.map((a) => h`<a href="${heightUrl(a)}">${a.label}</a>`), ', ')}.</li>` : '',
    places.some((p) => metresOf(p) === undefined) ? h`<li>For some places the museum does not know how high they stand.</li>` : '',
    h`<li>On the line of the eras, this is all that is told so far: ${join(store.chapters.map((c) => h`<a href="/era/${c.id.slice(7)}/">${c.label}</a>`), ', ')}.</li>`,
    of('work').some((r) => r.kind === 'inscription-text') ? '' : h`<li>There is no inscription in Musnad, the old script of the south of Arabia.</li>`,
    of('group').length ? '' : h`<li>No people and no community of Yemen has a page of its own yet.</li>`,
    of('media').length ? '' : h`<li>There is no picture of any town, building or object.</li>`,
  ].filter((x) => x !== '');
  return ['A terrace stands only as long as people mend its wall. This museum needs many hands too.', h`<section class="terrace"><p>In the west of Yemen the mountains are cut into terraces, from the plain up to the heights. When a stone falls out of a wall, somebody has to put it back. A museum is kept up in the same way: one name, one date, one correction at a time.</p>
<p>AI agents built this museum, and no human historian has reviewed its texts. People who know the land can see what the agents missed. The work is not paid.</p></section>
${terrace('missing', 'What is missing today', h`<p>The museum holds <span data-claim="records:place">${num(places.length)}</span> ${places.length === 1 ? 'place' : 'places'} so far. Much of the land is still empty here.</p><ul>${lacks}</ul>`)}
${terrace('do', 'What you can do from home', h`<ul><li><strong>Tell us about your town or village.</strong> How do its people say its name, and how do they write it? Which book or page tells its history or says how high it stands?</li>
<li><strong>Read a page on something you know.</strong> Tell us what is wrong or missing, and where the right answer is written. Teachers, students and historians are very welcome.</li>
<li><strong>Help with a language or a script.</strong> Do you speak Mehri or Soqotri, or can you read Musnad? The names on our pages should be right in every one of them.</li>
<li><strong>Offer a photograph that you already have.</strong> It must be your own work. The museum can show it only under an open licence, with your name beside it. Please write before you send it.</li>
<li><strong>Improve the programs.</strong> The code and the records are open in <a href="${repositoryUrl()}" rel="external">${t('about.method.code')}</a>.</li></ul>`)}
${terrace('safe', 'Your safety comes first', h`<p>Yemen is at war. Please do not travel for this museum, and do not take photographs where it is dangerous or forbidden. What you know and what you have at home is enough.</p>
<p>Do not tell us who holds a town or a road today, or where anybody is. Do not send the names of private people. The museum takes no side in the war, and you do not have to tell us yours.</p>`)}
${terrace('begin', 'How to begin', h`<p>Write to ${mail()}. Tell us which town, height or page you know about, and what you would like to do. There is no form to fill in and no account to open.</p>
<p>The museum adds a statement only when a source supports it. So the most useful letter also names a book, an article or a page that others can open.</p>
<p>You can also help the whole family of museums: islam.museum tells you how on <a href="https://islam.museum/en/volunteer/" rel="external">its own page for volunteers</a>.</p>`)}`];
}

export function donate(): Page {
  return ['Every page of this museum is free. A gift helps to keep it that way.', h`<section class="terrace"><p>One stone does not make a terrace, but the wall needs every stone. A small gift helps in the same way.</p>
<p>No page is ever sold. A gift gives nobody a say in what the museum tells.</p></section>
${terrace('ways', 'The ways to give', h`<p>Choose the service that you know best. Each link opens the site of that service.</p>
<ul class="rows">${GIFTS.map(([name, url, note]) => h`<li><a href="${url}" rel="external">${name}</a>${note ? h` <span class="desc">${note}</span>` : ''}</li>`)}</ul>
<p>The service handles the payment. The museum never sees your card.</p>`)}
${terrace('goes', 'Where the money goes', h`<p>These ways to give belong to <a href="https://islam.museum/" rel="external">islam.museum</a>, the parent of this museum. Your gift goes to the whole family of museums, not to the museum of Yemen alone.</p>
<p>The founder of islam.museum pays the costs of the museums. You can see <a href="https://islam.museum/en/support/" rel="external">what they are</a> on the site of islam.museum.</p>
<p>A gift here is not aid for people in Yemen. It pays for museums on the web. If you want to help people who suffer in the war, please give to a relief organisation.</p>`)}
${terrace('other', 'Other ways to help', h`<ul class="rows"><li><a href="/about/volunteer/">${t('part.volunteer')}</a> <span class="desc">Give what you know: a name, a source, a correction.</span></li><li><a href="${SHOP}" rel="external">${t('part.shop')}</a> <span class="desc">The shop of the family of islam.museum.</span></li></ul>
<p>Do you have a question about a gift? Write to ${mail()}.</p>`)}`];
}
