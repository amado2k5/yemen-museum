// On every page of The Terraces: the switch of the theme, the field of the header, and the one movement of the museum.
import { searchAddress } from './search-keys.js';

const root = document.documentElement;

// The switch says the theme that it gives.
const button = document.querySelector('[data-switch="theme"]');
if (button) {
  const dark = () => (root.dataset.theme ?? (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')) === 'dark';
  const paint = () => { button.textContent = dark() ? button.dataset.light : button.dataset.dark; };
  button.addEventListener('click', () => {
    root.dataset.theme = dark() ? 'light' : 'dark';
    try { localStorage.setItem('theme', root.dataset.theme); } catch { /* The choice then holds for this page. */ }
    paint();
  });
  paint();
  button.hidden = false;
}

// The field: the words go behind the "#" of the address of the results, which a browser sends to no server.
for (const form of document.querySelectorAll('form[data-find]')) {
  form.addEventListener('submit', (event) => {
    const words = form.querySelector('input')?.value.trim();
    if (!words) return;
    event.preventDefault();
    location.assign(searchAddress(words));
  });
}

// Climb and Go down: the page goes to the next height in four steps, then the next page opens. A device that asks
// for less movement gets none.
const still = matchMedia('(prefers-reduced-motion: reduce)');
addEventListener('click', (event) => {
  const link = event.target instanceof Element ? event.target.closest('a[data-move]') : null;
  if (!link || still.matches || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  root.dataset.move = link.dataset.move === 'down' ? 'down' : 'climb';
  setTimeout(() => { location.assign(link.href); }, 280);
});
// A page that comes back from the memory of the browser stands still.
addEventListener('pageshow', () => { delete root.dataset.move; });
