// One opening of the live studio app, written down so the opening can be timed and improved without asking the live app again (31 Dec 2026).
//   VIEW_REF=<branch> node scripts/private-view.mjs shots record      (studio-live-shots.mjs hands over to this file)
// Prints how long each read took, and one locked file (record.bin, gzip JSON: { url: { status, type, ms, body } }) for scripts/qa/open-speed.mjs. Reads only: anything that is not a GET stops here.
import { gzipSync } from 'node:zlib';
export async function openRecord(b, B, U, P, devices) {
  const ctx = await b.newContext({ ...devices['iPhone 13'], serviceWorkers: 'block' }), page = await ctx.newPage(), rec = {};
  await page.goto(B + '/login?next=/lab-none'); await page.fill('input[name=username]', U); await page.fill('input[name=password]', P); await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]);
  await ctx.route('**/*', (r) => (r.request().method() === 'GET' && !/\.mp4/.test(r.request().url()) ? r.continue() : r.abort()));
  const jobs = []; page.on('requestfinished', (q) => { const u = new URL(q.url()); if (u.origin !== B || u.pathname.startsWith('/reels/')) return;
    jobs.push((async () => { const r = await q.response(), t = q.timing(), s = await q.sizes(); rec[u.pathname + u.search] = { status: r.status(), type: r.headers()['content-type'] || '', etag: r.headers().etag || '', cc: r.headers()['cache-control'] || '', sent: s.responseBodySize, start: Math.round(t.startTime), wait: Math.round(t.responseStart), ms: Math.round(t.responseEnd), body: (await r.body()).toString('base64') }; })().catch(() => {})); });
  await page.goto(B + '/', { waitUntil: 'commit' }); await page.waitForSelector('.lane', { state: 'attached', timeout: 40000 }); const shown = await page.evaluate(() => Math.round(performance.now())); await page.waitForTimeout(6000); await Promise.all(jobs);
  console.log(`RECORD Today drawn after ${shown} ms on this fast line`);
  const t0 = Math.min(...Object.values(rec).map((x) => x.start)); for (const [u, x] of Object.entries(rec)) console.log(`RECORD ${u.replace(/account=[^&]+/, 'account=…')} ${x.status} starts ${x.start - t0} answers ${x.wait} done ${x.ms} ms, ${Math.round(x.sent / 1024)} KB sent, etag ${x.etag ? 'yes' : 'no'}, ${x.cc}`);
  const two = await page.evaluate(async () => { const out = []; for (const u of ['/', '/showreels/captions.json', '/api/review', '/api/showreels', '/api/trial', '/api/auto']) for (let k = 0; k < 2; k++) { const t = performance.now(), r = await fetch(u, { cache: k || /^.api/.test(u) ? 'no-cache' : 'no-store' }); await r.arrayBuffer(); const e = performance.getEntriesByName(new URL(u, location.href).href).pop(); out.push(`${u} ${Math.round(performance.now() - t)} ms, ${e ? Math.round(e.transferSize / 1024) : '?'} KB`); } return out; });
  two.forEach((l) => console.log('AGAIN ' + l)); console.log('SHOT record ' + gzipSync(JSON.stringify(rec)).toString('base64'));
}
