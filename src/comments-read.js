// Reads viewers' comments for the app's Library (client, 25 Dec 2026). Read-only: it never posts, hides or deletes anything.
// Runs in the Worker, which holds the keys, so comment text never passes through GitHub (this repository and its Actions logs are public).
// Rules: nothing here logs; usernames are never returned; @names in the text become @viewer (our own accounts stay); an error is one short code, never the
// platform's own message. The caller replaces a post's stored rows only when `complete` is true.
//
//   readComments({ platform, token, account, posts, own, fetch }) -> [{ postId, complete, rows, error }]
//     platform  'instagram' | 'youtube'
//     token     Instagram: the account's stored token. YouTube: a fresh access token with the youtube.force-ssl scope.
//     account   Instagram: our username, without @. YouTube: our channel id (UC...).
//     posts     [{ id, count }]: media or video ids; count = the platform's own number of comments (leave it out if unknown)
//     own       more of our @names to keep in the text (YouTube handles)
//     row       { id, parentId (null for a top-level comment), at (ISO, UTC), likes, text, ours, who }, oldest first; Instagram adds hidden: true | false when it says so
//               who = 1, 2, 3 ... for the different viewers of one conversation (never a name; null for us, or when the platform did not say)
//     error     null, or 'token' | 'permission' | 'limit' | 'gone' | 'hidden' | 'network' | 'too-long' | 'other'
//   'token', 'permission' and 'limit' concern the whole account: the posts after it are returned incomplete with the same code, without being asked for.
const IG = 'https://graph.instagram.com', YT = 'https://www.googleapis.com/youtube/v3';
export const OUR_NAMES = ['webin20sec', 'techin20sec', 'itturns.out', 'onelastthing.stories', 're.toggle', 'aquariitechnologies'];
const CSS_AT = new Set(['media', 'container', 'supports', 'keyframes', 'layer', 'property', 'import', 'charset', 'namespace', 'page', 'scope', 'view-transition', 'starting-style',
  'position-try', 'font-face', 'counter-style']); // viewers of a web channel write CSS: "@media" is not a person
const STOP = new Set(['token', 'permission', 'limit']), PAGES = 20, TIMEOUT_MS = 10000;

export function hideNames(text, own = []) {
  const keep = new Set([...OUR_NAMES, ...own].filter(Boolean).map((n) => String(n).replace(/^@/, '').toLowerCase()));
  return String(text ?? '').replace(/@+([\p{L}\p{N}\p{M}_][\p{L}\p{N}\p{M}_.·-]*)/gu, (all, raw) => {
    const name = raw.replace(/[.·-]+$/u, ''), rest = raw.slice(name.length), low = name.toLowerCase();
    return keep.has(low) || CSS_AT.has(low) ? all : '@viewer' + rest;
  });
}

const iso = (t) => { const d = new Date(String(t || '').replace(/([+-]\d\d)(\d\d)$/, '$1:$2')); return Number.isNaN(+d) ? null : d.toISOString(); };
class ReadError extends Error { constructor(code) { super(code); this.code = code; } }

async function ask(fetcher, url, init) {
  let res, body = null;
  try { res = await fetcher(url, { ...init, signal: AbortSignal.timeout(TIMEOUT_MS) }); body = await res.json(); }
  catch { if (!res || res.ok) throw new ReadError('network'); } // no answer, or an answer cut short
  return { ok: res.ok && !(body && body.error), status: res.status, body: body || {}, error: (body && body.error) || {} };
}

// ---------- Instagram ----------
async function igGet(fetcher, token, path, params) {
  const u = new URL(IG + path); for (const [k, v] of Object.entries({ ...params, access_token: token })) u.searchParams.set(k, v);
  const r = await ask(fetcher, u.toString()), c = +r.error.code;
  if (r.ok) return r.body;
  if (c === 190 || r.status === 401) throw new ReadError('token');
  if (c === 10 || (c >= 200 && c < 300)) throw new ReadError('permission');
  if ([4, 17, 32, 613].includes(c) || r.status === 429) throw new ReadError('limit');
  if (c === 100 && +r.error.error_subcode === 33) throw new ReadError('gone');
  throw new ReadError(r.status >= 500 ? 'network' : 'other');
}
// follows the cursor, never Instagram's own `next` link: that link carries the token
async function igRest(fetcher, token, path, params, first) {
  const out = [...(first.data || [])]; let page = first, n = 1;
  while (page.paging && page.paging.next && page.paging.cursors && page.paging.cursors.after) {
    if (++n > PAGES) throw new ReadError('too-long');
    page = await igGet(fetcher, token, path, { ...params, after: page.paging.cursors.after }); out.push(...(page.data || []));
  }
  if (page.paging && page.paging.next && !(page.paging.cursors && page.paging.cursors.after)) throw new ReadError('other');
  return out;
}
async function igPost(fetcher, token, account, post) {
  try { return await igRows(fetcher, token, account, post, 'id,text,username,timestamp,like_count,hidden'); }
  catch (e) { if (e instanceof ReadError && e.code === 'other') return igRows(fetcher, token, account, post, 'id,text,username,timestamp,like_count'); throw e; }   // the comments matter more than the hidden mark
}
async function igRows(fetcher, token, account, post, F) {
  const path = `/${encodeURIComponent(post.id)}/comments`, params = { fields: `${F},replies.limit(50){${F}}`, limit: '50' };
  const top = await igRest(fetcher, token, path, params, await igGet(fetcher, token, path, params)), seen = new Map(), us = account.toLowerCase();
  // Instagram lists a reply twice, once on its own and once under its comment, and each copy can miss the username: both copies are merged
  const add = (c, parentId) => {
    const old = seen.get(c.id) || { id: String(c.id), parentId: null, at: null, likes: 0, text: '', ours: false, by: '' };
    seen.set(c.id, { ...old, parentId: parentId || old.parentId, at: old.at || iso(c.timestamp), likes: Math.max(old.likes, +c.like_count || 0), text: old.text || String(c.text || ''),
      ours: old.ours || String(c.username || '').toLowerCase() === us, by: old.by || String(c.username || ''), ...(typeof c.hidden === 'boolean' || 'hidden' in old ? { hidden: c.hidden === true || old.hidden === true } : {}) });
  };
  for (const c of top) {
    add(c, null);
    if (c.replies) for (const r of await igRest(fetcher, token, `/${encodeURIComponent(c.id)}/replies`, { fields: F, limit: '50' }, c.replies)) add(r, String(c.id));
  }
  return [...seen.values()];
}

// ---------- YouTube ----------
async function ytGet(fetcher, token, path, params) {
  const u = new URL(YT + path); for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
  const r = await ask(fetcher, u.toString(), { headers: { Authorization: 'Bearer ' + token } }), why = String(((r.error.errors || [])[0] || {}).reason || '');
  if (r.ok) return r.body;
  if (why === 'commentsDisabled') return { items: [] }; // comments are off on this video: a full answer, with nothing in it
  if (r.status === 401) throw new ReadError('token');
  if (/quota|rateLimit/i.test(why) || r.status === 429) throw new ReadError('limit');
  if (r.status === 404) throw new ReadError('gone');
  if (r.status === 403) throw new ReadError('permission');
  throw new ReadError(r.status >= 500 ? 'network' : 'other');
}
async function ytAll(fetcher, token, path, params) {
  const out = []; let pageToken = '', n = 0;
  do {
    if (++n > PAGES) throw new ReadError('too-long');
    const p = await ytGet(fetcher, token, path, pageToken ? { ...params, pageToken } : params); out.push(...(p.items || [])); pageToken = p.nextPageToken || '';
  } while (pageToken);
  return out;
}
async function ytPost(fetcher, token, account, post) {
  const rows = new Map(), add = (c, parentId) => { const s = c.snippet || {};
    rows.set(c.id, { id: String(c.id), parentId, at: iso(s.publishedAt), likes: +s.likeCount || 0, text: String(s.textDisplay ?? s.textOriginal ?? ''), ours: !!s.authorChannelId && s.authorChannelId.value === account, by: (s.authorChannelId && s.authorChannelId.value) || '' }); };
  for (const t of await ytAll(fetcher, token, '/commentThreads', { part: 'snippet,replies', videoId: post.id, maxResults: '100', textFormat: 'plainText' })) {
    const top = t.snippet && t.snippet.topLevelComment; if (!top) throw new ReadError('other');
    add(top, null);
    let replies = (t.replies && t.replies.comments) || [];
    // a thread carries only its first few replies; the rest are asked for
    if ((+t.snippet.totalReplyCount || 0) > replies.length) replies = await ytAll(fetcher, token, '/comments', { part: 'snippet', parentId: top.id, maxResults: '100', textFormat: 'plainText' });
    for (const r of replies) add(r, String(top.id));
  }
  return [...rows.values()];
}

// the viewers of one conversation become 1, 2, 3 ...; their names stop here
function numbered(rows) {
  const talks = {};
  return rows.map(({ by, ...r }) => { const t = talks[r.parentId || r.id] ||= []; if (by && !r.ours && !t.includes(by)) t.push(by); return { ...r, who: by && !r.ours ? t.indexOf(by) + 1 : null }; });
}

export async function readComments({ platform, token, account, posts, own = [], fetch: fetcher = (...a) => fetch(...a) }) {
  const read = { instagram: igPost, youtube: ytPost }[platform];
  if (!read) throw new Error('readComments: platform must be instagram or youtube');
  if (!token || !account) throw new Error('readComments: token and account are needed'); // without the account every reply of ours would look like a viewer's
  const us = String(account).replace(/^@/, ''), out = []; let stop = null;
  for (const post of posts || []) {
    const no = (error) => out.push({ postId: String(post.id), complete: false, rows: [], error });
    if (stop) { no(stop); continue; }
    try {
      const rows = await read(fetcher, token, us, post);
      if (!rows.length && +post.count > 0) { no('hidden'); continue; } // counted but not shown to us: never a reason to clear what is stored
      rows.sort((a, b) => String(a.at).localeCompare(String(b.at)) || a.id.localeCompare(b.id));
      out.push({ postId: String(post.id), complete: true, rows: numbered(rows).map((r) => ({ ...r, text: hideNames(r.text, [...own, us]) })), error: null });
    } catch (e) { const code = e instanceof ReadError ? e.code : 'other'; if (STOP.has(code)) stop = code; no(code); }
  }
  return out;
}
