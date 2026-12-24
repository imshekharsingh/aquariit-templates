// The double guard of the YouTube Shorts uploader (client, 24 Dec 2026: "a fail-safe mechanism so that one reel doesn't get posted twice on Instagram or
// Shorts"). One reel goes on a channel once, ever: main reel, web trial, repost and the older-reels queue all count as the same reel. Pure, so
// scripts/qa/yt-guard-test.mjs can test it; scripts/yt-publish.mjs reads the channel, and src/worker.js shortsClaim keeps the record and the lock.
import { createHash } from 'node:crypto';
import { sameShort } from './yt-words.mjs';

// the studio's mark, sent as a tag with every upload: it stays the same when the title is changed on YouTube
export const reelTag = (reel) => 'aq' + createHash('sha256').update(String(reel)).digest('hex').slice(0, 12);

const SMALL = new Set('a an and are as at be by for from in is it its of on or so that the this to turns out when why what how your you'.split(' '));
const wordsOf = (t) => new Set(String(t || '').toLowerCase().replace(/#\w+/g, ' ').replace(/['\u2019]/g, '').split(/[^\p{L}\p{N}]+/u).filter((w) => w && !SMALL.has(w)));
export const alike = (a, b) => { const x = wordsOf(a), y = wordsOf(b); if (x.size < 3 || y.size < 3) return 0; let n = 0; for (const w of x) if (y.has(w)) n++; return n / (x.size + y.size - n); };

// ours: { reel, titles: [every title this reel has or had], bytes, seconds, not: [ids a person looked at and said are another reel] }; list: every video on the channel as { id, title, tags, bytes, seconds, privacy }.
// null = not there. sure = it is this reel; not sure = it looks like it, so nothing goes up and a person looks.
export function onChannel(ours, list) {
  const real = list.filter((v) => !/^\s*\[test\]/i.test(v.title || '')), tag = reelTag(ours.reel), titles = (ours.titles || []).filter(Boolean), no = new Set(ours.not || []);
  const pick = (why, sure, f) => { const v = real.find(f); return v ? { ...v, why, sure } : null; };
  return pick('it carries this reel\u2019s mark', true, (v) => (v.tags || []).includes(tag))
    || pick('it has the same title', true, (v) => !no.has(v.id) && titles.some((t) => sameShort(v.title, t)))
    || pick('it is the same video file', true, (v) => !!ours.bytes && Number(v.bytes) === Number(ours.bytes))
    || pick('it has nearly the same title and length', false, (v) => !no.has(v.id) && !!ours.seconds && !!v.seconds && Math.abs(v.seconds - ours.seconds) <= 1.5 && titles.some((t) => alike(v.title, t) >= 0.5));
}

// length of an MP4 in seconds, from its moov/mvhd box; 0 when it cannot be read
export function mp4Seconds(bytes) {
  const b = Buffer.from(bytes.buffer, bytes.byteOffset, bytes.byteLength), i = b.indexOf('mvhd');
  if (i < 0 || i + 36 > b.length) return 0;
  const v1 = b[i + 4] === 1, scale = b.readUInt32BE(i + (v1 ? 24 : 16)), dur = v1 ? Number(b.readBigUInt64BE(i + 28)) : b.readUInt32BE(i + 20);
  return scale ? dur / scale : 0;
}
export const isoSeconds = (t) => { const m = /^P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:([\d.]+)S)?$/.exec(t || ''); return m ? (+m[1] || 0) * 86400 + (+m[2] || 0) * 3600 + (+m[3] || 0) * 60 + (+m[4] || 0) : 0; };
