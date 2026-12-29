// One page per reel that offers its code ("Comment SLIDER and I'll send you the page", 29 Dec 2026): templates/tips/<word>/index.html, public like /tips/.
// scripts/tips/pages/<word>.html is the complete code. The page runs that very file in a frame and shows it as text, so what people try is what they copy.
// scripts/tips/pages/<word>.json: { "title", "lead", "height" (of the live part, px), "tryIt", "parts": [{ "title", "why", "code" }], "note", "reel"? }. --check only compares (npm run check).
import { readFileSync, writeFileSync, readdirSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..'), dir = join(root, 'scripts', 'tips', 'pages');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const code = (t, id) => `<div class="code"><button class="copy" type="button">Copy</button><pre tabindex="0"${id ? ` id="${id}"` : ''}><code>${esc(t)}</code></pre></div>`;
let bad = 0;
for (const f of readdirSync(dir).filter((x) => x.endsWith('.json')).sort()) {
  const word = f.replace('.json', ''), c = JSON.parse(readFileSync(join(dir, f), 'utf8')), full = readFileSync(join(dir, word + '.html'), 'utf8').trim();
  if (!/^[a-z]{3,16}$/.test(word)) throw new Error(`${f}: the file name is the word people comment, small letters only`);
  for (const k of ['title', 'lead', 'height', 'tryIt', 'parts', 'note']) if (!c[k]) throw new Error(`${f}: ${k} is missing`);
  const page = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>${esc(c.title)} · webin20sec</title>
<meta name="description" content="${esc(c.lead)}">
<meta name="theme-color" content="#0f131d">
<link rel="icon" href="/icons/icon.svg" type="image/svg+xml">
<style>
  :root{--bg:#0f131d;--card:#191f2d;--ink:#f6f2ea;--mute:#a9afbf;--line:#2c3447;--hot:#ffb547}
  *{box-sizing:border-box;margin:0}
  html{-webkit-text-size-adjust:100%}
  body{background:var(--bg);color:var(--ink);font:400 17px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
  main{max-width:600px;margin:0 auto;padding:28px 20px 72px}
  a{color:var(--hot)}
  :focus-visible{outline:3px solid var(--hot);outline-offset:3px;border-radius:8px}
  h1{font:800 2.1rem/1.1 system-ui,sans-serif;letter-spacing:-.02em;margin:6px 0 12px;text-wrap:balance}
  h2{font:800 1.3rem/1.2 system-ui,sans-serif;letter-spacing:-.01em;margin:44px 0 6px}
  .handle{font-weight:700;color:var(--mute);font-size:.95rem}
  .try{margin:24px -4px 0;border-radius:24px;background:radial-gradient(circle at 50% 120%,#5a3515,#1b1c26 62%);overflow:hidden}
  iframe{display:block;width:100%;height:${+c.height}px;border:0}
  .hint{padding:0 20px 20px;text-align:center;font-weight:600}
  .code{position:relative;margin-top:14px;border-radius:14px;background:var(--card);border:1px solid var(--line)}
  pre{overflow:auto;padding:16px 16px 60px;font:500 .84rem/1.6 ui-monospace,SFMono-Regular,Menlo,monospace;color:#e6e2d9}
  pre:not(#all){white-space:pre-wrap;overflow-wrap:anywhere}
  #all{max-height:420px}
  .copy{position:absolute;right:10px;bottom:10px;min-height:44px;padding:0 20px;border:0;border-radius:999px;background:var(--hot);color:#1d1a17;font:700 .95rem system-ui,sans-serif;cursor:pointer}
  .note{margin-top:14px;color:var(--mute)}
  footer{margin-top:52px;padding-top:22px;border-top:1px solid var(--line);color:var(--mute)}
</style>
</head>
<body>
<main>
  <p class="handle">@webin20sec</p>
  <h1>${esc(c.title)}</h1>
  <p>${esc(c.lead)}</p>
  <div class="try"><iframe title="Live demo" sandbox="allow-scripts" srcdoc="${esc(full.replace('background: #0f131d;', 'background: transparent;'))}"></iframe><p class="hint">${esc(c.tryIt)}</p></div>
${c.parts.map((p, i) => `  <h2>${i + 1}. ${esc(p.title)}</h2>\n  <p>${esc(p.why)}</p>\n  ${code(p.code)}`).join('\n')}
  <h2>The complete code</h2>
  <p>Paste it into an empty file, save it as ${word}.html and open it. It needs nothing else.</p>
  ${code(full, 'all')}
  <p class="note">${esc(c.note)}</p>
  <footer>${c.reel ? `<a href="${esc(c.reel)}" rel="noopener">Watch the reel</a> · ` : ''}A new fix every day on <a href="https://www.instagram.com/webin20sec/" rel="noopener">Instagram</a>. <a href="/tips/">Older fixes, all running</a></footer>
</main>
<script>
document.querySelectorAll('.copy').forEach(function(b){ b.addEventListener('click', function(){ var pre = b.nextElementSibling;
  function done(){ b.textContent = 'Copied'; setTimeout(function(){ b.textContent = 'Copy'; }, 1800); }
  function byHand(){ var r = document.createRange(), s = getSelection(); r.selectNodeContents(pre); s.removeAllRanges(); s.addRange(r); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} if (ok) done(); else b.textContent = 'Selected, now copy'; }
  if (navigator.clipboard) navigator.clipboard.writeText(pre.textContent).then(done, byHand); else byHand(); }); });
</script>
</body>
</html>
`;
  const out = join(root, 'templates', 'tips', word, 'index.html');
  if (process.argv.includes('--check')) { if (!existsSync(out) || readFileSync(out, 'utf8') !== page) { console.error(`✗ templates/tips/${word}/index.html is out of date: run node scripts/build-tip-pages.mjs`); bad = 1; } else console.log(`✓ tips page ${word} up to date`); }
  else { mkdirSync(dirname(out), { recursive: true }); writeFileSync(out, page); console.log(`Wrote templates/tips/${word}/index.html`); }
}
process.exit(bad);
