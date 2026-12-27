// Writes site/fonts/fonts.json, site/fonts/sources.json and site/styles/fonts.css from the ready subsets of the
// fontsource packages that stand in site/fonts/src/. One sign is cut from Scheherazade New by tools/cut-sign.py. No file is cut here: the machine of the first build had no
// fonttools, so each served file is the same bytes as its source, and the manifest states the characters that the
// file really holds (the engine's `readCmap`). With fonttools, `museum fonts:subset` takes the place of this script.
//   node tools/fonts-manifest.ts
import { copyFileSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { readCmap } from '#engine/tools/fonts/cmap.ts';
import { scriptsOf, sourceMark, type Roles, type SourceFace } from '#engine/tools/fonts/faces.ts';

const root = join(import.meta.dirname, '..');
const fonts = join(root, 'site', 'fonts');
const FAMILIES: Record<string, string> = { alegreya: 'Alegreya', 'alegreya-sans': 'Alegreya Sans', 'markazi-text': 'Markazi Text' };
/** The name of a subset of fontsource, as a cut of the engine (tools/fonts/ranges.ts). */
const CUT: Record<string, string> = { latin: 'latin', 'latin-ext': 'latin-ext', arabic: 'arab' };

const config = JSON.parse(readFileSync(join(root, 'museum.json'), 'utf8')) as { scripts: { id: string; lang: string; font?: string }[] };
const roles = (JSON.parse(readFileSync(join(root, 'site', 'design.json'), 'utf8')) as { faces: Roles }).faces;

const faces: SourceFace[] = [];
for (const dir of Object.keys(FAMILIES)) for (const f of readdirSync(join(fonts, 'src', dir)).filter((x) => x.endsWith('.woff2')).sort()) {
  const m = new RegExp(`^${dir}-(latin-ext|latin|arabic)-(\\d+)-(normal|italic)\\.woff2$`).exec(f);
  if (!m) throw new Error(`${dir}/${f}: the name does not say its subset, weight and style`);
  faces.push({ family: FAMILIES[dir]!, file: `${dir}/${f}`, weight: m[2]!, style: m[3]!, subsets: [CUT[m[1]!]!], licence: `${dir}/LICENSE` });
}

/** The sign after the Prophet's name: Markazi Text lacks it, so one file holds it alone (tools/cut-sign.py). */
const SIGN = { family: 'Scheherazade New', file: 'scheherazade-new/scheherazade-new-arabic-400-normal.woff2', weight: '400', style: 'normal', subsets: ['arab'], licence: 'scheherazade-new/LICENSE' } satisfies SourceFace;
const SIGN_FILE = 'scheherazade-new-sign-400-normal.woff2';

const ranges = (codes: Set<number>): string => {
  const list = [...codes].sort((a, b) => a - b);
  const out: string[] = [];
  for (let i = 0; i < list.length; i++) {
    let j = i;
    while (j + 1 < list.length && list[j + 1] === list[j]! + 1) j++;
    const hex = (n: number) => n.toString(16).toUpperCase().padStart(4, '0');
    out.push(i === j ? `U+${hex(list[i]!)}` : `U+${hex(list[i]!)}-${hex(list[j]!)}`);
    i = j;
  }
  return out.join(', ');
};

const rows = faces.map((face) => {
  const bytes = readFileSync(join(fonts, 'src', face.file));
  const file = face.file.slice(face.file.indexOf('/') + 1);
  copyFileSync(join(fonts, 'src', face.file), join(fonts, file));
  const subset = face.subsets![0]!;
  const scripts = scriptsOf(face.family, roles, faces, config.scripts);
  return { family: face.family, weight: face.weight, style: face.style!, subset, file, ...(subset === 'arab' ? { script: 'arab' } : {}), range: ranges(readCmap(bytes)), scripts, source: sourceMark(face, bytes, scripts) };
});

faces.push(SIGN);
const signScripts = scriptsOf(SIGN.family, roles, faces, config.scripts);
rows.push({ family: SIGN.family, weight: SIGN.weight, style: SIGN.style, subset: 'sign', file: SIGN_FILE, script: 'arab', range: ranges(readCmap(readFileSync(join(fonts, SIGN_FILE)))), scripts: signScripts, source: sourceMark(SIGN, readFileSync(join(fonts, 'src', SIGN.file)), signScripts) });

writeFileSync(join(fonts, 'sources.json'), JSON.stringify({ about: 'The faces of The Terraces, as the packages @fontsource/alegreya, @fontsource/alegreya-sans, @fontsource/markazi-text and @fontsource/scheherazade-new (each version 6.0.0, SIL Open Font License 1.1) give them: one file for each subset, weight and style. Of Scheherazade New the museum serves one sign alone, U+FDFA, cut by tools/cut-sign.py. The licence of each face stands beside its files in site/fonts/src/.', faces }, null, 1) + '\n');
writeFileSync(join(fonts, 'fonts.json'), JSON.stringify(rows, null, 1) + '\n');

const css = ['/* The typefaces of The Terraces. tools/fonts-manifest.ts writes this file from site/fonts/fonts.json: do not edit it by hand. */'];
for (const r of rows) css.push(`@font-face { font-family: "${r.family}"; font-style: ${r.style}; font-weight: ${r.weight}; font-display: swap; src: url(../fonts/${r.file}) format("woff2"); unicode-range: ${r.range}; }`);
// The faces of the device that stand behind until a file has come, set to the width of the museum's own letters.
css.push(readFileSync(join(root, 'site', 'fonts', 'fallback.css'), 'utf8').trim());
writeFileSync(join(root, 'site', 'styles', 'fonts.css'), css.join('\n') + '\n');
console.log(`${rows.length} files, ${rows.reduce((n, r) => n + readFileSync(join(fonts, r.file)).length, 0)} bytes`);
