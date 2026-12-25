// scripts/mp4-seconds.mjs on hand-made files: header first, header last, 64-bit header, a server without ranges, a file that is no MP4
import { reelLengths } from '../mp4-seconds.mjs';
let bad = 0; const ok = (name, c) => { if (!c) bad++; console.log(`${c ? 'PASS' : 'FAIL'} ${name}`); };
const box = (type, body) => { const h = Buffer.alloc(8); h.writeUInt32BE(8 + body.length, 0); h.write(type, 4, 'latin1'); return Buffer.concat([h, body]); };
const mvhd = (scale, n, long) => { const b = Buffer.alloc(long ? 112 : 100); if (long) { b[0] = 1; b.writeUInt32BE(scale, 20); b.writeBigUInt64BE(BigInt(n), 24); } else { b.writeUInt32BE(scale, 12); b.writeUInt32BE(n, 16); } return box('moov', box('mvhd', b)); };
const ftyp = box('ftyp', Buffer.from('isom0000')), film = box('mdat', Buffer.alloc(300000));
const files = { first: Buffer.concat([ftyp, mvhd(1000, 24500), film]), last: Buffer.concat([ftyp, film, mvhd(600, 9900)]), long: Buffer.concat([ftyp, mvhd(1000, 13300, true), film]), whole: Buffer.concat([ftyp, mvhd(1000, 5000)]), text: Buffer.from('<html>not a film</html>') };
let sent = 0;
const get = async (url, { headers }) => { const f = files[url], [a, b] = headers.Range.slice(6).split('-').map(Number); if (url === 'whole') return new Response(f, { status: 200 }); const part = f.subarray(a, b + 1); sent += part.length; return new Response(part, { status: 206 }); };
const got = await reelLengths([...Object.keys(files), 'gone'].map((id) => ({ id })), async (id) => { if (id === 'gone') throw new Error('refused'); return id; }, get);
ok('header before the film', got.first === 24.5);
ok('header after the film', got.last === 16.5);
ok('64-bit header', got.long === 13.3);
ok('no ranges, not an MP4, refused: left out', !('whole' in got) && !('text' in got) && !('gone' in got));
ok('the films are not downloaded', sent < 400000);
console.log(bad ? `MP4 SECONDS TEST: ${bad} FAILED` : 'MP4 SECONDS TEST: all passed'); process.exit(bad ? 1 : 0);
