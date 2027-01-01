// Our pages on Facebook and LinkedIn, as they stand there (client, 1 Jan 2027: "keep taking note of what are you suggesting and we are adding to pages so that we revisit in future to update per our
// status, similar to IG and YT pages in app"). Shown in Growth > Channel details under Instagram and YouTube (templates/studio/index.html "PAGES"). A record only: the app never talks to either site.
// NOT in templates/studio/profiles.json: that file is public, and he doesn't want anyone to connect these pages with the studio. One page = one locked box (src/linkedin.js; sent by scripts/pages-load.mjs):
// { pages: true, ch, site: 'facebook' | 'linkedin', version, open, changed: 'YYYY-MM-DD', items: [{ id, label, text, where, use } or { id, label, size, wide, where, use }] }, then its PNGs one after another.
// Loading a page again replaces it. Read only when he opens Channel details; the client's own sign-in only (worker.js). Test: scripts/qa/pages-test.mjs
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
const no = (code, why, s = 400) => json({ error: code, why }, s), CHS = ['web', 'tech', 'c3', 'story', 'toggle', 'aquarii'], ID = /^[a-z0-9]{1,16}$/, VER = /^[a-z0-9]{4,40}$/, PNG = [137, 80, 78, 71, 13, 10, 26, 10], READY = new WeakSet();
export const SITE_NAME = { facebook: 'Facebook', linkedin: 'LinkedIn' };
const HOME = { facebook: /^https:\/\/(www\.)?facebook\.com\/[\w.\-/?=&]*$/, linkedin: /^https:\/\/(www\.)?linkedin\.com\/[\w.\-/?=&]*$/ }, FILE = /^(web|tech|c3|story|toggle|aquarii)-(facebook|linkedin)-[a-z0-9]{1,16}-[a-z0-9]{4,40}\.png$/;
export const pageKey = (ch, site, id, ver) => `c/pg/${ch}-${site}-${id}-${ver}.png`;
export function pages(env, deps = {}) {   // deps = { now }
  const iso = () => new Date(deps.now ? deps.now() : Date.now()).toISOString(), picsOf = (r) => r.items.filter((x) => x.size).map((x) => pageKey(r.ch, r.site, x.id, r.version));
  async function dbOf() { if (!READY.has(env.DB)) { await env.DB.prepare('CREATE TABLE IF NOT EXISTS page_rec (ch TEXT NOT NULL, site TEXT NOT NULL, body TEXT NOT NULL, upd TEXT NOT NULL, PRIMARY KEY (ch, site))').run(); READY.add(env.DB); } return env.DB; }
  // the same shape as a platform in profiles.json, so the page draws both alike
  async function list() {
    const l = (await (await dbOf()).prepare('SELECT body FROM page_rec ORDER BY site, ch').all()).results || [], out = {};
    for (const { body } of l) { const r = JSON.parse(body); (out[r.ch] ||= []).push({ key: r.site, name: SITE_NAME[r.site], open: r.open, changed: r.changed, items: r.items.map(({ size, ...x }) => ({ ...x, state: 'ok', ...(size ? { file: '/api/pages/picture/' + pageKey(r.ch, r.site, x.id, r.version).slice(5) } : {}) })) }); }
    return json({ channels: out });
  }
  async function picture(f) {
    const o = FILE.test(f) && env.REELS ? await env.REELS.get('c/pg/' + f) : null; if (!o) return no('not-found', 'That picture is no longer there.', 404);
    return new Response(o.body, { headers: { 'Content-Type': 'image/png', 'Content-Length': String(o.size), 'Cache-Control': 'private, max-age=86400', 'X-Content-Type-Options': 'nosniff' } });
  }
  // m = the opened box, pic = the bytes after its words. The answer goes to a public log: no name, no word, not even which page
  async function load(m, pic = new Uint8Array(0)) {
    const ch = String(m.ch || ''), site = String(m.site || ''); if (!CHS.includes(ch) || !SITE_NAME[site]) return no('page', 'Which page?');
    const db = await dbOf(), had = await db.prepare('SELECT body FROM page_rec WHERE ch = ?1 AND site = ?2').bind(ch, site).first(), old = had ? picsOf(JSON.parse(had.body)) : [], drop = async (keep) => { for (const k of old) if (!keep.includes(k)) try { await env.REELS.delete(k); } catch { /* one small file stays */ } };
    if (m.remove === true) { await db.prepare('DELETE FROM page_rec WHERE ch = ?1 AND site = ?2').bind(ch, site).run(); await drop([]); return json({ ok: true, removed: !!had }); }
    const l = Array.isArray(m.items) ? m.items : []; if (!VER.test(String(m.version || ''))) return no('version', 'The page has no version.'); if (!/^\d{4}-\d\d-\d\d$/.test(String(m.changed || ''))) return no('changed', 'The page has no day it was last changed.'); if (m.open && !HOME[site].test(m.open)) return no('open', 'The address is not on that site.');
    if (!l.length || l.length > 20 || new Set(l.map((x) => x.id)).size !== l.length) return no('items', 'One to twenty lines, each with its own id.');
    const items = [], files = []; let at = 0;
    for (const x of l) { const t = String(x.text || ''), n = x.size; if (!ID.test(String(x.id || '')) || !String(x.label || '').trim()) return no('line', 'A line has no id or label.'); if (!!t.trim() === !!n || t.length > 5000) return no('line', 'A line needs either words or a picture.');
      const y = { id: x.id, label: String(x.label).slice(0, 60), where: String(x.where || '').slice(0, 300), use: String(x.use || '').slice(0, 300) };
      if (n) { if (!Number.isInteger(n) || n < 9 || at + n > pic.length) return no('picture', 'A picture is missing.'); const b = pic.slice(at, at + n); at += n; if (PNG.some((v, i) => b[i] !== v)) return no('picture', 'A picture is not a PNG.'); files.push([pageKey(ch, site, x.id, m.version), b]); items.push({ ...y, size: n, ...(x.wide ? { wide: true } : {}) }); }
      else items.push({ ...y, text: t }); }
    if (at !== pic.length) return no('picture', 'There are more pictures than lines for them.');
    for (const [k, b] of files) await env.REELS.put(k, b, { httpMetadata: { contentType: 'image/png' } });
    await db.prepare('INSERT INTO page_rec (ch, site, body, upd) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(ch, site) DO UPDATE SET body = excluded.body, upd = excluded.upd').bind(ch, site, JSON.stringify({ ch, site, version: m.version, open: m.open || '', changed: m.changed, items }), iso()).run();
    await drop(files.map((f) => f[0])); return json({ ok: true, version: m.version, picture: !!files.length });
  }
  async function api(request, p) {
    try { if (!env.DB) return no('unavailable', 'The pages could not load right now.', 503); if (request.method !== 'GET') return no('forbidden', 'Not allowed.', 403);
      return p === '/api/pages' ? await list() : p.startsWith('/api/pages/picture/') ? await picture(p.slice(19)) : no('not-found', 'Not found.', 404);
    } catch { return no('unavailable', 'The pages could not load right now.', 503); }
  }
  return { api, load };
}
