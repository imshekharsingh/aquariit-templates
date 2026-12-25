// one look: which reels had numbers only from the nearest post (old rule), and what the new rule says
import { chromium, devices } from 'playwright';
const B = 'https://templates.aquariit.com', U = process.env.BASIC_AUTH_USER, P = process.env.BASIC_AUTH_PASS;
const b = await chromium.launch(), page = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
await page.goto(B + '/login?next=/studio/'); await page.fill('input[name=username]', U); await page.fill('input[name=password]', P);
await Promise.all([page.waitForNavigation(), page.click('button[type=submit], input[type=submit]')]); if (!/\/studio\//.test(page.url())) await page.goto(B + '/studio/'); await page.waitForTimeout(12000);
const l = await page.evaluate(() => { const { S, allPosts } = window.__studio, fl = (c) => { let t = String(c || '').split('\n')[0].replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\uFE0F\u200D]/gu, '').replace(/\s+#\S+/g, '').trim(); const m = /^(.{12,}?[?!.])(\s|$)/.exec(t); return (m ? m[1] : t).toLowerCase(); };
  const lines = {}; Object.keys(S.caps).forEach((n) => { if (S.caps[n].caption) lines[fl(S.caps[n].caption)] = n; });
  const all = allPosts(); return { reads: Object.fromEntries(Object.entries(S.perf).map(([k, v]) => [k, v.read_at])), yt: S.ytv && S.ytv.channels, posts: all.length, named: all.filter((p) => p.name).length, guess: all.filter((p) => p.name && p.m.template_id !== p.name).map((p) => { const own = fl((S.caps[p.name] || {}).caption), l = fl(p.m.caption), g = Math.round((Date.parse(p.m.posted_at) - Date.parse(S.ticks[p.name])) / 6e4);
    return [p.ch, p.name, p.trial ? 'TRIAL' : '', p.m.views + ' views', g + ' min from mark', own === l ? 'SAME WORDS' : lines[l] ? 'WORDS OF ' + lines[l] : 'other words: ' + l.slice(0, 50)].join(' | '); }), untagged: all.filter((p) => !p.name).slice(0, 8).map((p) => [p.ch, p.m.posted_at, p.trial, fl(p.m.caption).slice(0, 50)].join(' | ')) }; });
console.log('READS', JSON.stringify(l.reads)); console.log('YT', JSON.stringify(l.yt)); console.log('POSTS', l.posts, 'NAMED', l.named); l.guess.forEach((x) => console.log('GUESS', x)); l.untagged.forEach((x) => console.log('UNTAGGED', x)); await b.close();
