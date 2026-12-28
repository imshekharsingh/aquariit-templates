// Comments reader test (client, 25 Dec 2026): src/comments-read.js against fake Instagram and YouTube answers. Nothing real is called.
import { readComments, hideNames } from '../../src/comments-read.js';
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const TOKEN = 'SECRET-TOKEN', calls = [], logs = [];
for (const k of ['log', 'warn', 'error', 'info']) { const real = console[k]; console[k] = (...a) => { logs.push(a.join(' ')); real(...a); }; }
const fake = (routes) => async (url, init) => { const u = new URL(url); calls.push({ url: String(url), init }); const v = routes(u.pathname, u.searchParams);
  if (v instanceof Error) throw v; const [status, body] = Array.isArray(v) ? v : [200, v];
  return typeof body === 'string' ? new Response(body, { status }) : Response.json(body, { status }); };
const T = '2026-10-31T11:02:09+0000', ig = (routes, posts, extra = {}) => readComments({ platform: 'instagram', token: TOKEN, account: 'webin20sec', posts, fetch: fake(routes), ...extra });
const yt = (routes, posts, extra = {}) => readComments({ platform: 'youtube', token: TOKEN, account: 'UCus', posts, fetch: fake(routes), ...extra });
const err = (status, code, sub) => [status, { error: { code, error_subcode: sub, message: 'has ' + TOKEN } }], why = (status, reason) => [status, { error: { code: status, errors: [{ reason }] } }];

// ---------- names ----------
ok('a tagged viewer becomes @viewer', hideNames('@the.sality just make it 14.10') === '@viewer just make it 14.10');
ok('the full stop after a name stays', hideNames('thanks @asta_.cc. Nice') === 'thanks @viewer. Nice');
ok('names with underscores, accents and hyphens go whole', hideNames('@_ann @żółw @a-b·c!') === '@viewer @viewer @viewer!');
ok('our own accounts stay', hideNames('@webin20sec and @re.toggle.') === '@webin20sec and @re.toggle.' && hideNames('@MyHandle hi', ['@myhandle']) === '@MyHandle hi');
ok('CSS at-rules are not people', hideNames('use @media or @container (width)') === 'use @media or @container (width)');
ok('a name that only starts like ours is hidden', hideNames('@webin20sec_fan') === '@viewer');

// ---------- Instagram ----------
const reply = { id: 'r1', text: '@fan On it', timestamp: '2026-10-31T12:00:00+0000', like_count: 0 };
let r = (await ig((p, q) => p === '/m1/comments' && !q.get('after')
  ? { data: [{ ...reply, username: 'webin20sec' }, { id: 'c1', text: 'Fix it @friend', username: 'fan', timestamp: T, like_count: 3, replies: { data: [reply], paging: { next: 'x', cursors: { after: 'R2' } } } }], paging: { next: 'https://x?access_token=' + TOKEN, cursors: { after: 'P2' } } }
  : p === '/m1/comments' ? { data: [{ id: 'c2', text: '👏', timestamp: '2026-11-01T00:00:00+0000' }] }
    : { data: [{ id: 'r2', text: 'ok', username: 'fan', timestamp: '2026-10-31T13:00:00+0000', like_count: 1 }] }, [{ id: 'm1', count: 4 }]))[0];
ok('Instagram: both pages and the extra replies are read, each comment once, oldest first', r.complete && r.rows.map((x) => x.id).join() === 'c1,r1,r2,c2');
ok('Instagram: a reply knows its comment', r.rows[1].parentId === 'c1' && r.rows[2].parentId === 'c1' && r.rows[0].parentId === null);
ok('Instagram: our reply is ours even when only one of its two copies has the name', r.rows[1].ours && !r.rows[0].ours && !r.rows[2].ours && !r.rows[3].ours);
ok('Instagram: time in UTC, likes, hidden names', r.rows[0].at === '2026-10-31T11:02:09.000Z' && r.rows[0].likes === 3 && r.rows[0].text === 'Fix it @viewer');
ok('rows hold only the agreed fields', r.rows.every((x) => Object.keys(x).sort().join() === 'at,id,likes,ours,parentId,text,who') && !JSON.stringify(r).includes('fan'));
ok('the paging link with the token is never followed', calls.every((c) => new URL(c.url).hostname === 'graph.instagram.com'));
r = await ig(() => ({ data: [] }), [{ id: 'a', count: 2 }, { id: 'b', count: 0 }, { id: 'c' }]);
ok('counted but empty = incomplete, so stored rows are kept', !r[0].complete && r[0].error === 'hidden');
ok('a true zero, or an unknown count, is complete and empty', r[1].complete && !r[1].rows.length && r[2].complete);
r = (await ig((p, q) => q.get('after') ? err(500, 2) : { data: [{ id: 'c1', text: 'x', timestamp: T }], paging: { next: 'x', cursors: { after: 'P2' } } }, [{ id: 'm', count: 60 }]))[0];
ok('a read that stops half way is incomplete with no rows', !r.complete && !r.rows.length && r.error === 'network');
r = (await ig(() => ({ data: [{ id: 'c' + Math.random(), text: 'x', timestamp: T }], paging: { next: 'x', cursors: { after: 'again' } } }), [{ id: 'm', count: 9 }]))[0];
ok('endless pages stop', !r.complete && r.error === 'too-long');
for (const [name, v, code] of [['a refused key', err(400, 190), 'token'], ['a missing permission', err(403, 10), 'permission'], ['the hourly limit', err(400, 4), 'limit']]) {
  const n = calls.length; r = await ig(() => v, [{ id: 'a', count: 1 }, { id: 'b', count: 1 }]);
  ok(`${name} stops the account after one call`, calls.length === n + 1 && r.length === 2 && r.every((x) => !x.complete && x.error === code)); }
r = await ig((p) => p.startsWith('/gone') ? err(400, 100, 33) : p.startsWith('/net') ? new Error('down ' + TOKEN) : p.startsWith('/cut') ? [200, '{"da'] : { data: [{ id: 'c', text: 'x', timestamp: T }] },
  [{ id: 'gone', count: 1 }, { id: 'net', count: 1 }, { id: 'cut', count: 1 }, { id: 'fine', count: 1 }]);
ok('one bad post does not stop the others', r.map((x) => x.error).join() === 'gone,network,network,' && r[3].complete);
ok('no answer carries the token', !JSON.stringify(r).includes(TOKEN));

{ const h = (await ig((p, q) => ({ data: [{ id: 'c1', text: 'x', username: 'fan', timestamp: T, hidden: true }, { id: 'c2', text: 'y', username: 'fan', timestamp: T, hidden: false }] }), [{ id: 'm1', count: 2 }]))[0].rows; ok('Instagram: hidden comments are marked', h[0].hidden === true && h[1].hidden === false);
  const o = (await ig((p, q) => (/hidden/.test(q.get('fields')) ? err(400, 100) : { data: [{ id: 'c1', text: 'x', username: 'fan', timestamp: T }] }), [{ id: 'm1', count: 1 }]))[0]; ok('Instagram: without the hidden mark the comments are still read', o.complete && o.rows.length === 1 && !('hidden' in o.rows[0])); }
// ---------- YouTube ----------
const yc = (id, who, text, at) => ({ id, snippet: { textDisplay: text, authorDisplayName: '@Fan', authorChannelId: { value: who }, likeCount: 2, publishedAt: at } });
const thread = (id, n, replies, at) => ({ id, snippet: { totalReplyCount: n, topLevelComment: yc(id, 'UCfan', 'Why @Fan-1?', at) }, replies: replies && { comments: replies } });
r = (await yt((p, q) => p.endsWith('/comments') ? { items: [yc('y1.a', 'UCus', 'We tested it', '2026-12-02T00:00:00Z'), yc('y1.b', 'UCfan', 'ok', '2026-12-03T00:00:00Z')] }
  : q.get('pageToken') ? { items: [thread('y2', 1, [yc('y2.a', 'UCfan', 'x', '2026-12-05T00:00:00Z')], '2026-12-04T00:00:00Z')] }
    : { items: [thread('y1', 2, [yc('y1.a', 'UCus', 'We tested it', '2026-12-02T00:00:00Z')], '2026-12-01T00:00:00Z')], nextPageToken: 'n' }, [{ id: 'v1', count: 5 }]))[0];
ok('YouTube: threads, pages and the missing replies are read', r.complete && r.rows.map((x) => x.id).join() === 'y1,y1.a,y1.b,y2,y2.a');
ok('YouTube: ours by channel id, parents set, names hidden', r.rows[1].ours && !r.rows[2].ours && r.rows[1].parentId === 'y1' && r.rows[0].text === 'Why @viewer?' && !JSON.stringify(r).includes('Fan'));
ok('YouTube: the key travels in the header, not in the address', calls.filter((c) => c.url.includes('googleapis')).every((c) => !c.url.includes(TOKEN) && c.init.headers.Authorization === 'Bearer ' + TOKEN));
ok('YouTube: comments switched off = complete and empty', (await yt(() => why(403, 'commentsDisabled'), [{ id: 'v', count: 0 }]))[0].complete);
ok('YouTube: a sign-in without the comments permission', (await yt(() => why(403, 'insufficientPermissions'), [{ id: 'v', count: 1 }]))[0].error === 'permission');
ok('YouTube: the daily allowance used up', (await yt(() => why(403, 'quotaExceeded'), [{ id: 'v', count: 1 }]))[0].error === 'limit');
ok('YouTube: an expired key and a deleted video', (await yt(() => why(401, 'authError'), [{ id: 'v' }]))[0].error === 'token' && (await yt(() => why(404, 'videoNotFound'), [{ id: 'v' }]))[0].error === 'gone');

// ---------- the call itself ----------
let threw = 0; for (const a of [{ platform: 'tiktok' }, { account: '' }, { token: '' }]) await readComments({ platform: 'instagram', token: 't', account: 'x', posts: [], ...a }).catch(() => threw++);
ok('a wrong platform, or no key or account, is refused', threw === 3);
ok('nothing was logged by the reader', logs.every((l) => /^(PASS|FAIL) /.test(l)));
console.log(bad ? `COMMENTS READ TEST: ${bad} failed` : 'COMMENTS READ TEST: all pass'); process.exit(bad ? 1 : 0);
