// The next days, film by film: which one can't be approved yet and why, and which place is empty (2 Jan 2027: four re.toggle films had a day, but without their "looked at" line the app never
// offered them, and Monday would have stayed empty). Used by the morning look at the live app (scripts/qa/studio-plan-check.mjs, "shots plan"); test: scripts/qa/next-days-test.mjs
// Only what the client can see counts: `app` = the app's own items [{ d, at, n, ch, kind, st }], `caps` = captions.json, `offered` = every film the trial plan names.
export const PLACES = { web: [0, 1, 2, 3, 4, 5, 6], 'web-trial': [0, 1, 2, 3, 4, 5, 6], toggle: [0, 1, 2, 3, 4, 5, 6], aquarii: [0, 1, 2, 3, 4, 5, 6], tech: [1, 3, 5], c3: [2, 4, 6], story: [3, 5, 0] };   // weekdays, 0 = Sunday (client, 1 Jan 2027)
const WHY = { checking: 'finished, but no "looked at" line yet', coming: 'its film is not in the store yet', remake: 'being remade', rework: 'sent back, being reworked', unknown: 'the app could not read its approval' }, GOOD = /^(review|ready|posted)$/;
export function nextDays(app, caps, from, days = 4, reviews = {}) {
  const out = []; for (const [n, r] of Object.entries(reviews)) if (r && r.state === 'approved' && r.valid && r.day >= from && (caps[n] || {}).hidden) out.push(`${r.day} ${r.time || '--:--'} ${n}: approved, but hidden, so it does not go up (right if a newer film replaced it)`);
   for (let k = 0; k <= days; k++) {
    const t = Date.parse(from + 'T00:00:00Z') + k * 864e5, d = new Date(t).toISOString().slice(0, 10), w = new Date(t).getUTCDay(), here = app.filter((x) => x.d === d), have = new Set(here.filter((x) => GOOD.test(x.st)).map((x) => (x.kind === 'trial' ? x.ch + '-trial' : x.ch)));
    for (const x of here) if (!GOOD.test(x.st)) out.push(`${d} ${x.at || '--:--'} ${x.n || x.ch}: ${WHY[x.st] || x.st}`);
    for (const [n, m] of Object.entries(caps)) if (m && m.hidden && !m.sample && m.postOn === d && !here.some((x) => x.n === n)) out.push(`${d} ${m.postAt || '--:--'} ${n}: still hidden`);
    for (const [p, l] of Object.entries(PLACES)) if (l.includes(w) && !have.has(p)) out.push(`${d} ${p}: NOTHING that is approved or can be approved`);
  } return out; }
