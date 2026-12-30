// re.toggle films that go up without his approval (client 29 Dec 2026, 23:31 IST: "skip approval and post it but make sure you have put right efforts in it"). The ONLY other road
// to an upload than his approval, so it is narrow and lives in one place: reviewRows (src/upload-core.js) asks it, everything else reads the rows it gets from there.
//   - re.toggle only, by the film's name AND its captions entry; the channel is written here, not in a setting. Never a trial.
//   - no film that was in the app before the audit (numbers 1 to 39, 42 and 43: they wait for his OK), nor 46 Sparrows (planned to be his choice), only new ones and stored after design/no-ok.json "films_from" (the end of the audit).
//   - one line per film with the signature of the exact film, cover and post text the coordinator passed. Another file or word = no line (reviewValid compares it with the files now).
//   - any answer of his own (approved, not fit) replaces the line; hold, channel pause and the double-post guard work as for every upload.
//   - it is shown in the app for NOTICE_MS before it can start, so there is time to stop it.
//   - the coordinator judges the pictures and cannot hear: the app and the record say so (HOW).
// The "on" switch is false until the audit is done. Test: scripts/qa/no-ok-test.mjs
import NO_OK from '../design/no-ok.json' with { type: 'json' };
export const NO_OK_CHANNEL = 'toggle', OLD = (n) => n <= 39 || n === 42 || n === 43 || n === 46, NOTICE_MS = 60 * 60e3, HOW = 'pictures checked by the studio, sound not listened to';
const NAME = /^showreel-toggle-(\d{1,4})-[a-z0-9-]{1,40}$/, SIG = /^v(\d{13})\.c(\d{13})\.t[a-z0-9]+$/, ISO = /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z$/;
const ms = (t) => (ISO.test(t || '') ? Date.parse(t) : NaN);
// '' = this line may release its film, else why not
export function passProblem(f, cfg = NO_OK) {
  const from = ms(cfg && cfg.films_from), n = NAME.exec((f && f.reel) || ''), s = SIG.exec((f && f.sig) || '');
  if (!n) return 'not a re.toggle film';
  if (OLD(+n[1])) return 'made before the audit: it waits for his OK';
  if (!Number.isFinite(from)) return 'films_from (the end of the audit) is not set';
  if (!s) return 'no signature of the film, its cover and its words';
  if (+s[1] < from) return 'stored before the audit was done';
  if (!Number.isFinite(ms(f.at)) || ms(f.at) < +s[1] || ms(f.at) < +s[2]) return 'marked before the film or the cover was stored';
  if (f.how !== HOW) return 'the record does not say how it was checked';
  if (typeof f.passed !== 'string' || f.passed.trim().length < 20) return 'no words of the coordinator about this film';
  return '';
}
// the lines as rows of reel_review, for the films he has not answered himself. rows: { reel: row } as the database holds them, raw (also a row in any other state)
export function passRows(rows, cfg = NO_OK) {
  const out = {}; if (!cfg || cfg.on !== true || !Array.isArray(cfg.films)) return out;
  for (const f of cfg.films) { if (passProblem(f, cfg) || rows[f.reel]) continue;
    const at = new Date(ms(f.at) + NOTICE_MS), i = new Date(+at + 5.5 * 36e5).toISOString();
    out[f.reel] = { reel: f.reel, state: 'approved', day: i.slice(0, 10), time: i.slice(11, 16), sig: f.sig, note: null, at: at.toISOString(), pass: true }; }
  return out;
}
