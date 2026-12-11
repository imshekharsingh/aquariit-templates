// Builds a Turns Out design-tutorial scene: template.html + core.js + <slug>.js (the concept: CSS, BOARD markup, script) -> <slug>.html,
// then inlines the web motion kit. Usage: node scripts/channel3/design/build.mjs <slug> [more slugs]
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const D = new URL('./', import.meta.url).pathname;
const COPIES = { spacing: 'menu-spacing.html', optical: 'optical-centre.html', myth: 'stop-centring.html', fixit: 'fix-invite.html', photo: 'text-on-photo.html', thumb: 'tap-targets.html', resume: 'resume.html', measure: 'line-length.html', group: 'event-poster.html', caps: 'all-caps.html', leading: 'line-spacing.html', contrast: [], prices: 'price-list.html', card: 'card-margins.html', resume2: '../previews/c3-resume2.html', contrast2: ['../previews/c3-greytext2.html', 'grey-text.html'] };   // scene -> scripts/channel3/<copy> (showreel-c3-menu-spacing, the reference cut)
for (const slug of process.argv.slice(2)) {
  const src = readFileSync(D + slug + '.js', 'utf8'), part = (k) => { const m = src.match(new RegExp('/\\*' + k + ':begin\\*/([\\s\\S]*?)/\\*' + k + ':end\\*/')); return m ? m[1].trim() : ''; };
  let h = readFileSync(D + (/template:v2/.test(src) ? 'template-v2.html' : 'template.html'), 'utf8')   // look v2 (5 Dec 2026): a concept with the marker template:v2 builds on the paper template
   .replace('/*CSS*/', () => part('css')).replace('<!--BOARD-->', () => part('board')).replace('<!--STAGE-->', () => part('stage')).replace('/*CORE*/', () => readFileSync(D + 'core.js', 'utf8')).replace('/*CONCEPT*/', () => part('script'));
  // the premium kit (scripts/kit/premium.js, 9 Dec 2026): a concept that uses PK gets the kit block before the core (kit-inline fills it)
  if (/\bPK\./.test(src) && !h.includes('/*premium:begin*/')) h = h.replace(/\/\*CORE\*\/|(?=var DT = )/, (m) => '/*premium:begin*/\n/*premium:end*/\n' + m);
  // the looks kit (scripts/kit/looks.js, 11 Dec 2026): a concept on a channel look gets PK.preset('c3') = its look, right after the premium kit
  if (/\/\*look:[a-z0-9-]+\*\//.test(src) && h.includes('/*premium:end*/') && !h.includes('/*looks:begin*/')) h = h.replace('/*premium:end*/\n', () => '/*premium:end*/\n/*looks:begin*/\n/*looks:end*/\n');
  // the finish kit (scripts/kit/finish.js, 11 Dec 2026): a concept that calls PF gets its block right before the core too
  if (/\bPF\./.test(src) && !h.includes('/*finish:begin*/')) h = h.replace(/\/\*CORE\*\/|(?=var DT = )/, (m) => '/*finish:begin*/\n/*finish:end*/\n' + m);
  // the alive kit (scripts/kit/alive.js, 11 Dec 2026): a concept that calls PA gets its block right after the finish kit (before the core)
  if (/\bPA\./.test(src) && !h.includes('/*alive:begin*/')) h = h.replace(/\/\*CORE\*\/|(?=var DT = )/, (m) => '/*alive:begin*/\n/*alive:end*/\n' + m);
  // a concept that names a channel look (/*look:<name>*/, written by node scripts/starter.mjs c3 from 11 Dec 2026) is recoloured with it outside the kit blocks
  { const lk = (src.match(/\/\*look:([a-z0-9-]+)\*\//) || [])[1]; if (lk) { const L = await import('../../kit/look.mjs'); const ch = Object.keys(L.LOOKS).find((c) => L.LOOKS[c].look === lk);
      if (!ch) throw new Error(slug + ': look ' + lk + ' is not in scripts/kit/looks.json'); h = L.applyLook(ch, h); } }
  writeFileSync(D + slug + '.html', h);
  execFileSync('node', [D + '../kit-inline.mjs', D + slug + '.html'], { stdio: 'inherit' });
  // a finished reel made from this scene keeps a copy next to its config (the stills and gate tools read the scene beside the config)
  for (const [scene, copy] of Object.entries(COPIES)) if (scene === slug) for (const f of [].concat(copy)) writeFileSync(D + '../' + f, readFileSync(D + slug + '.html', 'utf8'));
  // a reel made with scripts/starter.mjs c3 <slug> (24 Nov 2026): its config scripts/channel3/<slug>.json seeks scripts/channel3/<slug>.html
  if (!(slug in COPIES) && existsSync(D + '../' + slug + '.json') && (JSON.parse(readFileSync(D + '../' + slug + '.json', 'utf8')).seek || '').endsWith('/' + slug + '.html'))
    writeFileSync(D + '../' + slug + '.html', readFileSync(D + slug + '.html', 'utf8'));
}
