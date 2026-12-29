// What the client did with each suggestion (26 Dec 2026): kept as one empty file per answer in the private store, never a database read.
// Also checks the list itself: at most three live, known kinds, https links to Instagram or YouTube only. Run: node scripts/qa/suggest-test.mjs
import { readFileSync } from 'node:fs';
const { default: worker } = await import('../../src/worker.js');
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const box = new Map(); let down = false;
const REELS = { list: async ({ prefix }) => { if (down) throw new Error('down'); return { objects: [...box.keys()].filter((k) => k.startsWith(prefix)).map((key) => ({ key })), truncated: false }; }, put: async (k, v) => { if (down) throw new Error('down'); box.set(k, v); }, delete: async (k) => { box.delete(k); }, get: async () => null, head: async () => null };
const env = { REELS, DB: { prepare() { throw new Error('the database was asked'); }, batch() { throw new Error('the database was asked'); } }, BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('', { status: 404 }) } };
const go = (p, o = {}) => worker.fetch(new Request('https://x.test' + p, { redirect: 'manual', ...o }), env, { waitUntil() {}, passThroughOnException() {} });
const login = await go('/login', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) });
const Cookie = (login.headers.get('set-cookie') || '').split(';')[0], post = async (b, h = { 'X-Requested-With': 'reel', Cookie }) => (await go('/api/suggest', { method: 'POST', headers: { 'Content-Type': 'application/json', ...h }, body: JSON.stringify(b) })).status, state = async () => JSON.stringify((await (await go('/api/suggest', { headers: { Cookie } })).json()).state);
ok(await state() === '{}', 'nothing answered yet');
ok(await post({ id: 'share-x', as: 'done' }) === 200 && await post({ id: 'link-y', as: 'skip' }) === 200 && await state() === '{"share-x":"done","link-y":"skip"}', 'Done and Skip are kept');
ok(await post({ id: 'share-x', as: 'skip' }) === 200 && await state() === '{"link-y":"skip","share-x":"skip"}' && box.size === 2, 'a changed answer replaces the first one');
ok(await post({ id: 'share-x', as: null }) === 200 && await state() === '{"link-y":"skip"}', 'Undo takes it back');
ok(await post({ id: '../v/film', as: 'done' }) === 400 && await post({ id: 'share-x', as: 'gone' }) === 400 && await post({ id: 'share-x' }) === 400 && box.size === 1, 'an odd id or answer writes nothing');
ok(await post({ id: 'share-x', as: 'done' }, {}) === 401 && await post({ id: 'share-x', as: 'done' }, { Cookie }) === 403 && box.size === 1, 'signed out, or from another site: refused');
// a trial he says he shared is looked up on Instagram before Done is believed (client 26 Dec 2026)
{ const real = globalThis.fetch, db = env.DB, asked = []; let says = { is_shared_to_feed: false }, saved = 0; const row = (q) => ({ bind: () => row(q), first: async () => (/ig_media/.test(q) ? { username: 'webin20sec' } : { token: 'tok-test' }), run: async () => ({}) });
  ok(await post({ id: 'share-18165858544508464', as: 'done' }) === 502 && ![...box.keys()].some((k) => /share-18/.test(k)), 'a shared trial that could not be checked is not marked done');
  env.DB = { prepare: row, batch: async (l) => { saved += l.length; } }; globalThis.fetch = async (u) => { asked.push(String(u)); return new Response(JSON.stringify(says), { status: 200 }); };
  ok(await post({ id: 'share-18165858544508464', as: 'done' }) === 409 && !saved && ![...box.keys()].some((k) => /share-18/.test(k)), 'Instagram says it is still a trial: Done is refused');
  says = { is_shared_to_feed: true }; ok(await post({ id: 'share-18165858544508464', as: 'done' }) === 200 && saved === 2 && box.has('suggest/share-18165858544508464.done'), 'Instagram says it is shared: done, and the Library knows at once');
  ok(asked.length === 2 && asked.every((u) => u === 'https://graph.instagram.com/18165858544508464?fields=is_shared_to_feed') && await post({ id: 'share-18165858544508464', as: 'skip' }) === 200 && asked.length === 2, 'one read of that one post, nothing else; Skip asks nothing');
  await post({ id: 'share-18165858544508464', as: null }); globalThis.fetch = real; env.DB = db; }
down = true; ok((await go('/api/suggest', { headers: { Cookie } })).status === 503, 'a store fault says so instead of showing answered ones again'); down = false;
const j = JSON.parse(readFileSync(new URL('../../templates/studio/suggestions.json', import.meta.url), 'utf8'));
ok(j.live.length <= 3 && new Set(j.live.map((x) => x.id)).size === j.live.length && j.live.every((x) => /^[a-z0-9-]{3,60}$/.test(x.id) && ['recommended', 'good'].includes(x.kind) && ['instagram', 'youtube'].includes(x.platform) && x.title && x.why && x.why.length <= 120 && /^https:\/\/(www\.instagram\.com|studio\.youtube\.com|(www\.)?youtube\.com)\//.test(x.link)), 'suggestions.json: at most three, each complete');
console.log('SUGGEST TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);
