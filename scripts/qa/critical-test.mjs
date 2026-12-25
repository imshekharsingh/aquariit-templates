// The red card (25 Dec 2026, src/critical.js): kept without the database, told to the phones once per level, first in the row. Run: node scripts/qa/critical-test.mjs
import assert from 'node:assert/strict';
import { criticalList, setCritical, markCritical, readItems, triesCritical, keyCritical, dbBlocked, limitsTick, phones } from '../../src/critical.js';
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
// through the app itself, with a database that throws on everything
env = { REELS: R2(), DB: { prepare: () => { throw new Error('D1_ERROR: exceeded'); }, batch: async () => { throw new Error('x'); }, exec: async () => { throw new Error('x'); } }, STAGE_KEY: 'stage-key-test', BASIC_AUTH_USER: 'u', BASIC_AUTH_PASS: 'pw-test', ASSETS: { fetch: async () => new Response('') } };
const go = (p, o = {}) => worker.fetch(new Request('https://x.test' + p, { redirect: 'manual', ...o }), env, { waitUntil() {}, passThroughOnException() {} }), body = JSON.stringify({ kind: 'limit', items: [item(70)] });
assert.equal((await go('/api/critical')).status, 401); assert.equal((await go('/api/critical', { method: 'POST', body })).status, 401);
assert.equal((await go('/api/critical', { method: 'POST', body, headers: { 'X-Stage-Key': 'stage-key-test' } })).status, 200);
const login = await go('/login', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ username: 'u', password: 'pw-test' }) }), Cookie = (login.headers.get('set-cookie') || '').split(';')[0];
assert.equal((await (await go('/api/critical', { headers: { Cookie } })).json()).items.length, 1, 'signing in and the card both work while the database is blocked');
assert.equal((await go('/api/critical', { method: 'POST', body, headers: { Cookie } })).status, 401, 'a signed-in page cannot write it');
console.log('CRITICAL TEST: PASS');
