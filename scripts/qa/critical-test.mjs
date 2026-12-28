// The red card (25 Dec 2026, src/critical.js): kept without the database, told to the phones once per level, first in the row. Run: node scripts/qa/critical-test.mjs
import assert from 'node:assert/strict';
import { criticalList, setCritical, markCritical, readItems, triesCritical, keyCritical, dbBlocked, limitsTick, cleanupTick, CLEAN_LATE, phones } from '../../src/critical.js';
import worker from '../../src/worker.js';
const R2 = () => { const m = new Map(); return { m, get: async (k) => (m.has(k) ? { text: async () => m.get(k) } : null), put: async (k, v) => { m.set(k, v); } }; };
const T = Date.parse('2026-12-26T06:00:00Z'), item = (level, id = 'limit-rows-read') => ({ id, level, title: 'Database rows read today: ' + level + '%', text: 'x' });
let env = { REELS: R2() }, told = []; const send = async (p) => { told.push(p); return 1; };
assert.deepEqual(await criticalList(env, T), []);
await setCritical(env, 'limit', [item(70)], send, T); await setCritical(env, 'limit', [item(70)], send, T); assert.equal(told.length, 1, 'told once at 70');
await setCritical(env, 'limit', [item(90)], send, T); await setCritical(env, 'limit', [item(90)], send, T); assert.equal(told.length, 2, 'and once more at 90'); assert.match(told[1].body, /uploads wait/);
await triesCritical(env, send, T); await triesCritical(env, send, T + 6e4); assert.equal(told.length, 3, 'a burst of wrong passwords is told once');
let l = await criticalList(env, T); assert.deepEqual(l.map((x) => x.kind), ['limit', 'security'], 'worst first'); assert.ok(!('told' in l[0]));
await setCritical(env, 'limit', [], send, T); assert.deepEqual((await criticalList(env, T)).map((x) => x.kind), ['security'], 'an empty list takes only its own kind away');
assert.deepEqual(await criticalList(env, T + 864e5 + 1), [], 'the password item leaves after a day');
await setCritical(env, 'limit', [item(70)], send, T); assert.equal(told.length, 4, 'the next day it is told again');
env = { REELS: R2() }; let up = 0; const flaky = async () => { up++; return up > 1 ? 1 : 0; }; for (let i = 0; i < 3; i++) await setCritical(env, 'limit', [item(70)], flaky, T); assert.equal(up, 2, 'no phone reached: tried again, then quiet');
await keyCritical(env, { site: 'ig', ch: 'tech' }, true, 'Tech', T); assert.match((await criticalList(env, T))[0].title, /Instagram stopped accepting our key: Tech/); await keyCritical(env, { site: 'ig', ch: 'tech' }, false, 'Tech', T); assert.equal((await criticalList(env, T)).length, 1);
assert.equal(await markCritical(env, 'security', 'nothing', null, send, T), null);
// the database does not answer: the card is set, the phones come from the copy
const subs = [{ endpoint: 'e', p256dh: 'p', auth: 'a' }]; env = { REELS: R2(), DB: { prepare: () => ({ all: async () => ({ results: subs }), first: async () => ({ name: 'x' }) }) } }; await phones(env); assert.equal(await dbBlocked(env, send, T), null);
const dead = { prepare: () => ({ all: async () => { throw new Error('D1_ERROR: daily limit exceeded'); }, first: async () => { throw new Error('D1_ERROR: daily limit exceeded'); } }) };
env.DB = dead; assert.deepEqual(await phones(env), subs); told = []; await dbBlocked(env, send, T); await dbBlocked(env, send, T + 12e4); assert.equal(told.length, 1); assert.match((await criticalList(env, T))[0].title, /limit is used up/);
env.DB = { prepare: () => ({ first: async () => { throw new Error('network'); } }) }; env.REELS = R2(); assert.equal(await dbBlocked(env, send, T), null, 'another fault says nothing about the limit');
for (const b of [null, {}, { kind: 'x', items: [] }, { kind: 'limit', items: [{ id: '../a', title: 't' }] }, { kind: 'limit', items: [{ id: 'abc' }] }]) assert.equal(readItems(b), null);
assert.equal(readItems({ kind: 'limit', items: [{ ...item(70), p: 72 }] }).items[0].title, 'The app\u2019s daily reading limit: 72% used');
let calls = 0; const f = async (u, o) => { calls++; assert.match(u, /upkeep\.yml/); assert.equal(JSON.parse(o.body).inputs.job, 'limits'); return { status: 204 }; };
for (let m = 0; m < 60; m += 2) await limitsTick('t', 'o/r', T + m * 6e4, f); assert.equal(calls, 1, 'once an hour'); assert.equal(await limitsTick('', 'o/r', T + 50 * 6e4, f), null);
// the nightly clean-up: quiet while it runs, one card when it stopped, looked at once an hour
const H40 = T + 40 * 6e4, note = (ago, old = []) => env.REELS.put('critical/cleanup.json', JSON.stringify({ at: new Date(H40 - ago).toISOString(), old })); env = { REELS: R2() };
await note(20 * 36e5); await cleanupTick(env, send, H40); assert.equal((await criticalList(env, H40)).length, 0);
await note(CLEAN_LATE + 36e5); assert.equal(await cleanupTick(env, send, T), null); await cleanupTick(env, send, H40); let n0 = told.length; await cleanupTick(env, send, H40 + 36e5); assert.equal(told.length, n0, 'told once'); assert.match((await criticalList(env, H40))[0].title, /clean-up has stopped/);
await note(36e5, ['showreel-a']); await cleanupTick(env, send, H40); assert.deepEqual((await criticalList(env, H40)).map((x) => x.id), ['film-old'], 'the clean-up card leaves by itself');
env = { REELS: R2() }; await cleanupTick(env, send, H40); await cleanupTick(env, send, H40 + 35 * 36e5); assert.equal((await criticalList(env, H40)).length, 0, 'no record yet: quiet, and the 36 hours start here');
await cleanupTick(env, send, H40 + 36 * 36e5); assert.equal((await criticalList(env, H40)).length, 1);
// through the app itself, with a database that throws on everything
env = { REELS: R2(), DB: { prepare: () => { throw new Error('D1_ERROR: exceeded'); }, batch: async () => { throw new Error('x'); }, exec: async () => { throw new Error('x'); } }, STAGE_KEY: 'stage-key-test', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('') } };
const go = (p, o = {}) => worker.fetch(new Request('https://x.test' + p, { redirect: 'manual', ...o }), env, { waitUntil() {}, passThroughOnException() {} }), body = JSON.stringify({ kind: 'limit', items: [item(70)] });
assert.equal((await go('/api/critical')).status, 401); assert.equal((await go('/api/critical', { method: 'POST', body })).status, 401);
assert.equal((await go('/api/critical', { method: 'POST', body, headers: { 'X-Stage-Key': 'stage-key-test' } })).status, 200);
const login = await go('/login', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) }), Cookie = (login.headers.get('set-cookie') || '').split(';')[0];
assert.equal((await (await go('/api/critical', { headers: { Cookie } })).json()).items.length, 1, 'signing in and the card both work while the database is blocked');
assert.equal((await go('/api/critical', { method: 'POST', body, headers: { Cookie } })).status, 401, 'a signed-in page cannot write it');
env.REELS.put('critical/store.json', JSON.stringify({ gb: 5 })); assert.equal((await go('/api/store')).status, 401); assert.equal((await (await go('/api/store', { headers: { Cookie } })).json()).gb, 5, 'the Storage view reads one file, no database');
const lim = async () => (await go('/api/limits', { headers: { Cookie } })).json(), key = { 'Content-Type': 'application/json', 'X-Stage-Key': env.STAGE_KEY }, sendAll = (all) => go('/api/critical', { method: 'POST', headers: key, body: JSON.stringify({ kind: 'limit', items: [], all }) });
assert.equal((await go('/api/limits')).status, 401); assert.deepEqual((await lim()).all, []);
assert.equal((await sendAll([{ id: 'limit-requests', p: 12.4, text: 'App requests today: 12% (12400 of 100,000)' }, { id: 'limit-timer', p: null, text: 'App timer: 100 ms typical' }])).status, 200); assert.deepEqual((await lim()).all.map((x) => x.p), [12, null], 'the Limits list is kept beside the cards');
await sendAll([{ id: '../x', p: 1, text: 'x' }]); assert.equal((await lim()).all.length, 2, 'a wrong list changes nothing');
console.log('CRITICAL TEST: PASS');
