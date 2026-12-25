// The length of an MP4 in seconds, from its movie header (moov > mvhd), without downloading the film. Used by scripts/ig-collect.mjs for reel lengths.
// Test: scripts/qa/mp4-seconds-test.mjs
const CHUNK = 65536;

// read(from, to) gives the bytes from..to (inclusive) as a Buffer; null when there is no movie header
export async function mp4Seconds(read) {
  let pos = 0;
  for (let i = 0; i < 12; i++) {   // top-level boxes: ftyp, moov, free, mdat ... (moov may sit after the film)
    const h = await read(pos, pos + 15); if (!h || h.length < 8) return null;
    let size = h.readUInt32BE(0), head = 8; const type = h.toString('latin1', 4, 8);
    if (size === 1) { if (h.length < 16) return null; size = Number(h.readBigUInt64BE(8)); head = 16; }
    if (type === 'moov') {
      const b = await read(pos + head, pos + head + 255), at = b ? b.indexOf('mvhd') : -1; if (at < 0) return null;
      const long = b[at + 4] === 1, scale = b.readUInt32BE(at + (long ? 24 : 16)), n = long ? Number(b.readBigUInt64BE(at + 28)) : b.readUInt32BE(at + 20);
      return scale && n ? Math.round((n / scale) * 100) / 100 : null;
    }
    if (size < 8) return null; pos += size;
  }
  return null;
}

// a reader over HTTP that asks for small ranges and keeps the last one; refuses a server that would send the whole file
export function httpReader(url, get = fetch) {
  let from = 0, buf = Buffer.alloc(0);
  return async (a, b) => {
    if (a < from || b >= from + buf.length) {
      const r = await get(url, { headers: { Range: `bytes=${a}-${a + CHUNK - 1}` }, signal: AbortSignal.timeout(10000) });
      if (r.status !== 206) { await r.body?.cancel(); return null; }
      from = a; buf = Buffer.from(await r.arrayBuffer());
    }
    return buf.subarray(a - from, b - from + 1);
  };
}

// { post id: seconds } for the posts whose file can be read; a failure leaves that post out, it never stops the collect
export async function reelLengths(posts, urlOf, get = fetch) {
  const out = {};
  await Promise.all(posts.map(async (m) => { try { const u = await urlOf(m.id), s = u ? await mp4Seconds(httpReader(u, get)) : null; if (s) out[m.id] = s; } catch { /* left out */ } }));
  return out;
}
