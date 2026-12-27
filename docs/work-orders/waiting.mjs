// The pictures that wait for a look, by the engine's own rule: id, the reason, the object or place that it shows, its set.
// Run it from the root of the museum, after an import:  node docs/work-orders/waiting.mjs [source]
// It reads and changes nothing. `source` is a word of the id, for example "met". The Commons queue
// (ingest/reports/commons-queue.jsonl) holds other pictures: those that have no record yet.
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

process.env.MUSEUM_ROOT ??= process.cwd();
const at = (path) => pathToFileURL(join(process.cwd(), '.engine', path)).href;
const { museumRule } = await import(at('tools/safety/pictures/read.ts'));
const { rule, recs } = museumRule();
const by = new Map(recs.map((r) => [r.id, r]));
const want = process.argv[2];
let n = 0;
for (const [id, v] of [...rule.held].sort(([a], [b]) => (a < b ? -1 : 1))) {
  if (v.state !== 'waiting' || (want && !id.startsWith(`media/${want}-`))) continue;
  n++;
  const shows = (by.get(id)?.rel ?? []).filter((e) => e[0] === 'depicts').map((e) => e[1]).join(', ');
  console.log([id, v.why, shows || '-', v.says].join('\t'));
}
console.error(`${n} pictures wait`);
