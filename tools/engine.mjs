// Fetches the engine that museum.json names into .engine/, checks its commit, and installs what it needs.
//   node tools/engine.mjs
// The same file in every museum. When .engine is a symbolic link, somebody works on both at once: it is left alone.
import { execFileSync } from 'node:child_process';
import { existsSync, lstatSync, readFileSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const DIR = join(ROOT, '.engine');
const FROM = process.env.MUSEUM_ENGINE_URL ?? 'https://github.com/amado2k5/museum-engine.git';
const stop = (message) => { console.error(message); process.exit(1); };
const git = (...args) => execFileSync('git', args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit'] }).trim();
const present = lstatSync(DIR, { throwIfNoEntry: false });

if (present?.isSymbolicLink()) {
  console.log('.engine is a symbolic link to a working copy of the engine: it is left as it is.');
  process.exit(0);
}
const { ref, sha } = JSON.parse(readFileSync(join(ROOT, 'museum.json'), 'utf8')).engine ?? {};
if (!/^v\d+\.\d+\.\d+$/.test(ref ?? '')) stop('museum.json: engine.ref must be a version like v1.2.3.');
if (!/^[0-9a-f]{40}$/.test(sha ?? '')) stop('museum.json: engine.sha must be the full commit of that version.');

if (present && !existsSync(join(DIR, '.git'))) stop('.engine is there and is not a checkout of the engine: look at it, then move it away.');
if (present && git('-C', DIR, 'status', '--porcelain')) stop('.engine has changes that are not committed: nothing was touched.');
if (!present || git('-C', DIR, 'rev-parse', 'HEAD') !== sha) {
  if (present) rmSync(DIR, { recursive: true });
  git('-c', 'advice.detachedHead=false', 'clone', '--quiet', '--depth', '1', '--branch', ref, FROM, DIR);
  const got = git('-C', DIR, 'rev-parse', 'HEAD');
  if (got !== sha) {
    rmSync(DIR, { recursive: true });
    stop(`The version ${ref} of the engine is the commit ${got}, and museum.json names ${sha}. Nothing was installed.`);
  }
}
if (process.argv.includes('--no-install')) process.exit(0);
execFileSync('npm', ['ci', '--no-audit', '--no-fund'], { cwd: DIR, stdio: 'inherit' });
console.log(`.engine is ${ref} (${sha.slice(0, 7)}).`);
