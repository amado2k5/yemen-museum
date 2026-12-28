// The Terraces, the museum of Yemen: its pages, in the order of docs/engineering/03-information-architecture.md.
// The design is the museum's own (docs/engineering/04-design-system.md, site/design.json).
import type { Museum } from '#engine/site/kit/museum.ts';
import { eraPages, heightPages } from './templates/axes.ts';
import { buildersPage, homePage, inscriptionsPage, peoplesPage, tradePage, walkPages } from './templates/landings.ts';
import { registerPages } from './templates/lists.ts';
import { CLASS_INDEX, RECORD_CLASSES, recordPage } from './templates/record.ts';
import { LOOK } from './templates/shell.ts';
import { aboutPages, mapPage, notFoundPage, searchPage, stairPage } from './templates/tools.ts';

const slug = (id: string): string => id.slice(id.indexOf('/') + 1);

export default {
  styles: { sheet: ['tokens.css', 'fonts.css', 'fallback.css', 'base.css'] },
  ...LOOK,
  engineScripts: ['search-keys.js', 'search-text.js', 'theme.js'],
  classIndex: CLASS_INDEX,
  // An era and a height have their one page in the museum's own two orders.
  standsFor: { period: (r) => `/era/${slug(r.id)}/`, area: (r) => `/height/${slug(r.id)}/` },
  llms: () => 'The Terraces tells the history of Yemen by height: `/height/` lists the steps of the land from west to east, and `/era/` the eras in the order of time. `/register/` lists every record by name. `/about/volunteer/` says what the museum lacks and `/about/donate/` how to give. Letters: yemen@islam.museum.',
  pages(ctx) {
    homePage(ctx);
    heightPages(ctx);
    eraPages(ctx);
    inscriptionsPage(ctx);
    buildersPage(ctx);
    tradePage(ctx);
    peoplesPage(ctx);
    for (const cls of RECORD_CLASSES) for (const r of ctx.records(cls)) recordPage(ctx, r);
    walkPages(ctx);
    registerPages(ctx);
    searchPage(ctx);
    mapPage(ctx);
    stairPage(ctx);
    aboutPages(ctx);
    notFoundPage(ctx);
  },
} satisfies Museum;
