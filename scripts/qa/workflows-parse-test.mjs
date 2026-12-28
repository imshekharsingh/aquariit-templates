// Every workflow file must load (28 Dec 2026: a one-line run: with ": " in it broke ig-collect.yml on main, and nothing here noticed). Run: node scripts/qa/workflows-parse-test.mjs
import { readFileSync, readdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
const D = '.github/workflows/', files = readdirSync(D).filter((f) => /\.ya?ml$/.test(f)).map((f) => D + f);
// a plain (unquoted, one-line) value may not hold ": ". Lines inside a | or > block are skipped
export function faults(text) {
  const out = []; let block = -1;
  text.split('\n').forEach((l, i) => {
    if (!l.trim()) return; const ind = l.search(/\S/); if (block >= 0) { if (ind > block) return; block = -1; }
    const m = /^(\s*(?:- )?)([\w-]+):\s+(.*)$/.exec(l); if (!m || /^\s*#/.test(l)) return;
    if (/^[|>][+-]?\d?\s*(#.*)?$/.test(m[3])) { block = m[1].length; return; }
    if (/^["'[{&*#]/.test(m[3])) return;
    if (/:\s/.test(m[3].replace(/\s#.*$/, ''))) out.push(`line ${i + 1}: ${m[2]}:`);
  });
  return out;
}
let bad = 0; const ok = (n, c) => { if (!c) { bad++; console.log('FAIL ' + n); } };
ok('the fault of 28 Dec is seen', faults('steps:\n  - run: a; else echo "MESSAGES: no"; fi').length === 1 && !faults('steps:\n  - run: |\n      echo "MESSAGES: no"').length);
for (const f of files) { const l = faults(readFileSync(f, 'utf8')); ok(`${f} (${l.join(', ')})`, !l.length); }
// the real parser too, where the machine has it (GitHub's runners do)
const p = spawnSync('python3', ['-c', 'import sys\ntry:\n import yaml\nexcept ImportError:\n print("no parser"); sys.exit(0)\nb=0\nfor f in sys.argv[1:]:\n try:\n  d=yaml.safe_load(open(f)); assert d.get("jobs"), "no jobs"\n except Exception as e:\n  b=1; print(f, str(e).replace(chr(10)," "))\nsys.exit(b)', ...files], { encoding: 'utf8' });
if (p.error) console.log('no python here: only the quick look ran'); else ok('parser: ' + p.stdout.trim(), p.status === 0);
console.log(bad ? `WORKFLOWS PARSE TEST: ${bad} FAILED` : `WORKFLOWS PARSE TEST: PASS (${files.length} files)`); process.exit(bad ? 1 : 0);
