// Studio alert (client, 27 Dec 2026: "if something fails, you get to know about it"). Wakes the uploads thread when an upload, a Short or a release fails, or when an
// approved reel passed its time and nothing started. It runs on GitHub, so it works while the app is broken. It writes one comment on the standing pull request
// inbox/uploads; the uploads thread listens there. The repository is public: only a reel's name, the reason the job already printed, and the run's link.
//   node scripts/studio-alert.mjs run       after a finished run (.github/workflows/studio-alert.yml): env RUN_ID, RUN_NAME, RUN_TITLE, RUN_RESULT, RUN_URL
//   node scripts/studio-alert.mjs note "<LATE|LAPSED> <key> <HH:MM>"   from the app's timer (src/upload-late.js)
// env: GH_TOKEN (actions read, contents, pull-requests and issues write), GITHUB_REPOSITORY
import { say, comments, gh, REPO, istNow } from './app-inbox.mjs';
const clean = (s, n = 260) => String(s || '').replace(/^\S+Z\s+/, '').replace(/::error::|##\[error\]/g, '').replace(/@/g, '').replace(/[`<>\[\]]/g, '').replace(/\s+/g, ' ').trim().slice(0, n);
export const TEST_REEL = 'showreel-alert-test';   // a forced failure for trying the whole road: ig-publish.yml reel=showreel-alert-test channel=tech auto=1 dry=1
// he stopped it himself: no fault, no alert (the words come from autoReady and reviewValid in src/worker.js)
const HIS = /sent back for rework|not reviewed in the app yet|not approved in the app|held in the app|switched off for this channel in the app|moved it to a later time|his time keeps moving|the new reel has its slot/;
const HIS_GATE = /✗ Not posted by the studio: (he marked it not fit|he has not approved it yet)\s*$/;   // the job's first look (auto-post-gate.mjs), and nothing else was wrong
// r: { name, title, result }, log: the run's log text, jobs: [{ name, conclusion }] -> { key, text } or null (nothing to tell)
export function readRun(r, log = '', jobs = []) {
  const test = r.title.includes(TEST_REEL), what = clean(r.title, 140).replace(/^(Instagram publish|YouTube Short) · /, '');
  const lines = log.split('\n').filter((l) => !/\[36;1m|\becho\b/.test(l));   // the script GitHub prints before it runs it is not a result
  if (/^Template pipeline$/.test(r.name)) {   // a branch that fails its checks is that thread's own work; only a release that went wrong wakes anyone
    const d = jobs.find((j) => j.name === 'deploy'); if (!d || !['failure', 'timed_out'].includes(d.conclusion)) return null;
    return { key: 'release', text: `**A release failed** (${clean(r.title, 90)}). Step: ${clean((d.steps || []).find((s) => s.conclusion === 'failure')?.name || 'unknown', 90)}.\n\nCheck now that the app opens, that GET /api/auto answers, and that the next approved upload is still in its list. If not, put the previous version back first and look for the cause after.` };
  }
  if (!test && /TOKEN CHECK|DRY RUN|· (check|list|dress|retitle) /.test(r.title)) return null;
  const twice = lines.find((l) => /POSTED TWICE:/.test(l));
  if (twice) return { key: 'twice ' + what, text: `**The same reel is on the account twice: ${what}**\n\n${clean(twice)}\n\nLook at the account. Taking a post down is the client's decision, so tell the coordinator.` };
  if (['success', 'skipped', 'neutral'].includes(r.result)) return null;
  const why = [...lines].reverse().find((l) => /✗|TRY AGAIN LATER|STOPPED BEFORE PUBLISHING|did not go up/.test(l)) || [...lines].reverse().find((l) => /##\[error\]/.test(l)) || '';
  if ((/STOPPED BEFORE PUBLISHING/.test(why) && HIS.test(why)) || HIS_GATE.test(why)) return null;
  const pub = jobs.find((j) => j.name === 'publish'), again = /TRY AGAIN LATER/.test(why), onlyShort = /^YouTube (Short|backlog)$/.test(r.name) || (pub && pub.conclusion === 'success');
  return { key: (onlyShort ? 'short ' : 'upload ') + what, text: `**${test ? 'TEST, nothing is wrong: ' : ''}${onlyShort ? 'A Short' : 'An upload'} did not go up: ${what}**\n\nReason: ${clean(why) || 'the job ended as "' + clean(r.result, 30) + '" without one'}\n\n${test ? 'Answer the thread that started this test: say that this woke you, and when.' : again ? 'The studio starts it again by itself in about 10 minutes, so do not upload it by hand. If the next try fails too, look at the account first, then the uploader list (push-check.yml).' : onlyShort ? 'The reel itself is on Instagram. Pass this to the Shorts thread.' : 'Uploads thread: look at the account first (never post twice), then the uploader list (push-check.yml). Say in the project what happened and whether it still goes out today.'}` };
}
// the app's timer: LATE = past its time and nothing is uploading it, LAPSED = his approval stopped counting and its time is near
export function readNote(t) {
  const m = /^(LATE|LAPSED) (showreel-[a-z0-9-]{1,60}|trial:\d{4}-\d{2}-\d{2}(?:-r)?) (\d{2}:\d{2})$/.exec(String(t || '').trim()); if (!m) return null;
  return m[1] === 'LATE' ? { key: 'late ' + m[2], text: `**Past its time and not up: ${m[2]}** (approved for ${m[3]} IST)\n\nNothing is uploading it now. Uploads thread: look at the account first (never post twice), then the uploader list (push-check.yml) for the reason.` }
    : { key: 'lapsed ' + m[2], text: `**An approved reel will not go up: ${m[2]}** (${m[3]} IST)\n\nIts video, cover or words changed after the approval, or its video is not in the store. Uploads thread: find out which change did it. Undo the change, or have the coordinator ask for the approval again before its time.` };
}
const MARK = (k) => `<!-- alert: ${k} -->`;
// the same alert is written once in two hours: the timer asks twice, and a retry fails for the same reason
export const isRepeat = (list, key, now = Date.now()) => (list || []).some((c) => String(c.body || '').includes(MARK(key)) && now - Date.parse(c.created_at) < 2 * 3600e3);
async function tell(a, url) {
  if (!a) { console.log('ALERT: nothing to tell'); return; }
  if (!a.text.includes('TEST, ') && isRepeat(await comments('uploads'), a.key)) { console.log('ALERT: already told: ' + a.key); return; }
  await say('uploads', `${a.text}\n\n${url ? 'Run: ' + url + '\n\n' : ''}${istNow()}\n${MARK(a.key)}`); console.log('ALERT TOLD: ' + a.key);
}
if (process.argv[1] && process.argv[1].endsWith('studio-alert.mjs')) {
  const [cmd, text] = process.argv.slice(2), E = process.env;
  try {
    if (cmd === 'note') { const a = readNote(text); if (!a) throw new Error('note needs "LATE|LAPSED <key> <HH:MM>"'); await tell(a); }
    else if (cmd === 'run') {
      const jobs = ((await gh('GET', `/repos/${REPO}/actions/runs/${E.RUN_ID}/jobs?per_page=50`)).j || {}).jobs || []; let log = '';
      if (E.RUN_NAME !== 'Template pipeline') for (const j of jobs) { const l = await gh('GET', `/repos/${REPO}/actions/jobs/${j.id}/logs`); if (typeof l.j === 'string') log += l.j + '\n'; }
      await tell(readRun({ name: E.RUN_NAME || '', title: E.RUN_TITLE || '', result: E.RUN_RESULT || '' }, log, jobs), E.RUN_URL);
    } else throw new Error('usage: run | note <text>');
  } catch (e) { console.error('::error::STUDIO ALERT: ' + e.message); process.exit(1); }
}
