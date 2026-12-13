// Style-pack check (12 Dec 2026; design/packs/README.md): REPORT-ONLY (WARN) until Mon 21 Dec 2026, like the Kit block. Never blocks, never exits non-zero for a miss.
//   node scripts/qa/pack-check.mjs <channel> <name> [--ear file.json] [--measure file.json] [--motion file.json]
// Reads review/<channel>/<name>.direction.md for a "Pack:" line ("Pack: ref-42", or per layer "Pack: sound=ref-42 light=ref-42 ..."), loads design/packs/<id>.json and prints,
// per target of each chosen layer, whether the reel's OWN measurements meet it: MEET / MISS / NOT MEASURED (a target is never guessed).
// Measurements: ear = the studio-ear json (scripts/qa/ear.py: review/<channel>/<name>.ear/*-ear.json), measure = review/<channel>/<name>.measure.json (any
// numbers the builder or lab measured, keyed as in the pack's "metric" paths, e.g. {"landing_overshoot_pct": 1.4, "stagger_ms_min": 40}).
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
export const PACK_MODE = 'WARN', PACK_UNTIL = '2026-12-21', LAYERS = ['transitions', 'sound', 'light', 'captions', 'look'];

// "Pack: ref-42" -> every layer from ref-42; "Pack: sound=ref-42 light=ref-42" -> only those layers; "Pack: none: <reason>" -> {}.
export const parsePackLine = (text) => {
  const m = String(text).match(/^\s*Pack:\s*(.*)$/m);
  if (!m) return null;
  const v = m[1].trim();
  if (/^none\b/i.test(v)) return { none: true, layers: {}, reason: v.replace(/^none:?\s*/i, '') };
  const layers = {}, pairs = [...v.matchAll(/\b(transitions|sound|light|captions|look)\s*=\s*([a-z0-9-]+)/g)];
  if (pairs.length) pairs.forEach((p) => { layers[p[1]] = p[2]; });
  else { const id = v.match(/\b([a-z]+-\d+[a-z0-9-]*)\b/); if (id) LAYERS.forEach((l) => { layers[l] = id[1]; }); }
  return { none: false, layers };
};

const get = (o, path) => path.split('.').reduce((a, k) => (a == null ? undefined : a[k]), o);
export const derive = (data) => {   // numbers the pack names that are computed from the raw files
  const ear = data.ear;
  if (ear) {
    ear.masking = ear.masking || {};
    ear.masking.n_inside = ear.masking.checked ? (ear.masking.effects_inside_windows || []).length : undefined;
    if (ear.fold && ear.fold.effects_sure) ear.fold.gap_share = ear.fold.in_gaps / ear.fold.effects_sure;
  }
  return data;
};
export const evaluate = (target, data) => {
  const v = get(data, target.metric);
  if (v === undefined || v === null || (typeof v === 'number' && !Number.isFinite(v))) return { state: 'NOT MEASURED', value: undefined };
  let ok;
  if (target.op === 'between') ok = v >= target.min && v <= target.max;
  else if (target.op === 'lte') ok = v <= target.value;
  else if (target.op === 'gte') ok = v >= target.value;
  else if (target.op === 'is') ok = v === target.value;
  else return { state: 'NOT MEASURED', value: v };
  return { state: ok ? 'MEET' : 'MISS', value: v };
};
export const loadPack = (id) => { const f = join(root, 'design', 'packs', `${id}.json`); return existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : null; };

export const packReport = (channel, name, { ear, measure, motion } = {}) => {
  const card = join(root, 'review', channel, `${name}.direction.md`), out = [];
  if (!existsSync(card)) return { lines: [`PACK: no direction card at review/${channel}/${name}.direction.md (nothing to check)`], counts: {} };
  const sel = parsePackLine(readFileSync(card, 'utf8'));
  if (!sel) return { lines: [`PACK warning: review/${channel}/${name}.direction.md has no "Pack:" line (design/direction.md "Pack"; report-only until ${PACK_UNTIL})`], counts: {} };
  if (sel.none) return { lines: [`PACK: none (${sel.reason || 'no reason given'})`], counts: {} };
  const dir = join(root, 'review', channel, `${name}.ear`);
  const earFile = ear || (existsSync(dir) ? readdirSync(dir).filter((f) => f.endsWith('-ear.json')).map((f) => join(dir, f))[0] : null);
  const mFile = measure || join(root, 'review', channel, `${name}.measure.json`);
  const data = derive({ ear: earFile && existsSync(earFile) ? JSON.parse(readFileSync(earFile, 'utf8')) : undefined, measure: existsSync(mFile) ? JSON.parse(readFileSync(mFile, 'utf8')) : undefined,
    motion: motion && existsSync(motion) ? JSON.parse(readFileSync(motion, 'utf8')).motion : undefined });   // motion = scripts/qa/motion-grammar.mjs --out (13 Dec 2026)
  const counts = { MEET: 0, MISS: 0, 'NOT MEASURED': 0 };
  const ids = [...new Set(Object.values(sel.layers))];
  out.push(`PACK ${ids.join(', ')} for ${channel}/${name} (report-only until ${PACK_UNTIL}); ear file: ${earFile && existsSync(earFile) ? earFile : 'none'}; measure file: ${existsSync(mFile) ? mFile : 'none'}; motion file: ${motion && existsSync(motion) ? motion : 'none'}`);
  for (const [layer, id] of Object.entries(sel.layers)) {
    const pack = loadPack(id);
    if (!pack || !pack.layers[layer]) { out.push(`  PACK warning: pack "${id}" or its layer "${layer}" does not exist (design/packs/)`); continue; }
    for (const t of pack.layers[layer].targets) {
      const r = evaluate(t, data); counts[r.state]++;
      out.push(`  ${r.state.padEnd(12)} ${layer}.${t.id} [${t.basis}] ${t.text}${r.value !== undefined ? ` -> ${typeof r.value === 'number' ? +r.value.toFixed(3) : r.value}` : ''}`);
    }
  }
  const taken = new Set(Object.keys(sel.layers)); const miss = LAYERS.filter((l) => !taken.has(l));
  if (miss.length) out.push(`  PACK warning: no pack for layer(s) ${miss.join(', ')} (one pack per layer, taken completely)`);
  out.push(`PACK-CHECK: ${counts.MEET} meet, ${counts.MISS} miss, ${counts['NOT MEASURED']} not measured. A miss is a WARN in the review, not a gate. Targets are numbers from the pack, not a taste verdict: the client's Good / Not yet is the label.`);
  return { lines: out, counts };
};

if (import.meta.url === `file://${process.argv[1]}`) {
  const a = process.argv.slice(2), flag = (n) => { const i = a.indexOf(n); return i >= 0 ? a.splice(i, 2)[1] : undefined; };
  const ear = flag('--ear'), measure = flag('--measure'), motion = flag('--motion'); const [channel, name] = a;
  if (!channel || !name) { console.error('Usage: node scripts/qa/pack-check.mjs <channel> <name> [--ear f.json] [--measure f.json] [--motion f.json]'); process.exit(2); }
  packReport(channel, name, { ear, measure, motion }).lines.forEach((l) => console.log(l));
}
