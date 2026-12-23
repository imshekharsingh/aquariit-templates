// The client gate (owner chat, 11 Dec 2026; design/archive/client-gate.md, design/archive/draft-check.md): before the ONE render of a covered reel, the client's 10 seconds on the
// DRAFT video in the app must have said Good (or the owner chat made the call after a cut-off with no reply), and the reviewer must have scored every client note.
// Read by scripts/review-gate.mjs (render gate) and scripts/check.mjs (the reel card of a reel with a draft in progress). Lines in review/<ch>/<name>.md:
//   CURRENT DRAFT: #<n>                                        the builder, right after the draft is in the app (draft-upload prints the number)
//   - DRAFT #<n> (<date time>): Good                           whoever reads the Feedback, VERBATIM from "DRAFT <name> #<n>: Good"
//   - DRAFT #<n> (<date time>): Not yet: <the client's words>
//   - OWNER CHAT CALL <date>: <reason>                         the cut-off passed with no reply (the owner chat's call, in plain words why)
//   - CLIENT D<n>: <the note as a rule>                        in the LOCKED list, one per Not yet note
//   CLIENT NOTES: <a> of <b> hold (draft #<n>)                 the reviewer: every client note scored PASS (a = b = the number of Not yet notes so far)
// Rules (the lines after the LAST "CURRENT DRAFT" line decide): the latest client line is Good for the current draft or an OWNER CHAT CALL; the reviewer wrote
// CLIENT NOTES a of a hold; a Not yet on the current draft blocks the render even when the critic wrote CRITIC: READY.
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { isLean } from './lean.mjs';
const root = join(dirname(fileURLToPath(import.meta.url)), '..');
export const CONFIG = JSON.parse(readFileSync(join(root, 'design/client-gate.json'), 'utf8'));
export const CLIENT_GATE_FROM = CONFIG.from;
// is this reel covered? flag in captions.json wins over the date (true = on, false = off); the exempt list is never covered
export const covered = (name, e, cfg = CONFIG) => {
  if (!e || e.sample || e.hold || e.superseded || (cfg.exempt || []).includes(name)) return false;
  if (e.clientGate === false) return false;
  if (e.clientGate === true) return true;
  return !!e.postOn && e.postOn >= cfg.from && e.postOn < '2099';
};
const RX = {
  cur: /^\s*[-*]?\s*CURRENT DRAFT:\s*#(\d+)\b/,
  react: /^\s*[-*]?\s*DRAFT #(\d+)\s*(?:\(([^)]*)\))?\s*:\s*(Good|Not yet)\b:?\s*(.*)$/,
  call: /^\s*[-*]?\s*OWNER CHAT CALL\s+(\S[^:]*):\s*(\S.*)$/,
  notes: /^\s*[-*]?\s*CLIENT NOTES:\s*(\d+) of (\d+) hold\b(?:[^#\n]*#(\d+))?/,
  locked: /^\s*[-*\d.)]*\s*CLIENT D(\d+):\s*\S/,
};
export const parseClient = (text) => {
  const o = { cur: null, curAt: -1, events: [], notes: [], noteLines: [], locked: [], bad: [] };
  String(text || '').split('\n').forEach((l, i) => {
    let m;
    if ((m = RX.cur.exec(l))) { o.cur = +m[1]; o.curAt = i; }
    else if ((m = RX.react.exec(l))) { const ev = { at: i, kind: m[3] === 'Good' ? 'good' : 'notyet', n: +m[1], date: (m[2] || '').trim(), note: (m[4] || '').trim() };
      if (!ev.date) o.bad.push(`the client line for draft #${ev.n} has no date (write "DRAFT #${ev.n} (<date time>): ...")`);
      if (ev.kind === 'notyet' && !ev.note) o.bad.push(`the Not yet on draft #${ev.n} has no note (copy the client's words verbatim)`);
      o.events.push(ev); if (ev.kind === 'notyet') o.notes.push(ev); }
    else if ((m = RX.call.exec(l))) o.events.push({ at: i, kind: 'call', date: m[1].trim(), note: m[2].trim() });
    else if ((m = RX.notes.exec(l))) o.noteLines.push({ at: i, a: +m[1], b: +m[2], n: m[3] ? +m[3] : null });
    else if ((m = RX.locked.exec(l))) o.locked.push(+m[1]);
  });
  return o;
};
// problems that stop the render of a covered reel
// finish (18 Dec 2026, client yes: "make the likely-last draft at full finish"; scripts/review-gate.mjs --finish, the Showreel workflow's finish=yes): the render is
// made BEFORE the client's Good and shown as the next draft, so his Good posts that exact file. The wait for his Good on the current draft is dropped; every
// Not yet note must still be locked and scored "CLIENT NOTES: n of n hold" by the reviewer (on the fixed quick draft), and review-gate adds CRITIC: READY.
export const clientProblems = (name, text, p = `review/<ch>/${name}.md`, { finish = false } = {}) => {
  const c = parseClient(text), out = c.bad.map((b) => `${p}: ${b}`);
  if (c.cur === null) return [...out, `${p}: no "CURRENT DRAFT: #<n>" line: the builder writes it once the draft is in the app (node scripts/draft-upload.mjs prints the number) and waits for the client (.claude/skills/studio-draft-check/SKILL.md)`];
  const after = c.events.filter((x) => x.at > c.curAt && (x.kind === 'call' || x.n === c.cur)), last = after[after.length - 1];
  if (finish) { /* the client's Good comes on the finish draft itself */ }
  else if (!last) out.push(`${p}: waiting for the client on draft #${c.cur}: no "DRAFT #${c.cur} (<date>): Good" line after "CURRENT DRAFT: #${c.cur}" (and no "OWNER CHAT CALL <date>: <reason>"). Do not render.`);
  else if (last.kind === 'notyet') out.push(`${p}: the client said Not yet on draft #${c.cur} ("${last.note.slice(0, 80)}"): apply the note with the reviewer's fix list, make the next draft. A CRITIC: READY does not clear a client Not yet.`);
  // every Not yet note is a locked line (CLIENT D<n>: ...), as many as the notes of that draft
  for (const d of new Set(c.notes.map((x) => x.n))) { const need = c.notes.filter((x) => x.n === d).length, got = c.locked.filter((x) => x === d).length;
    if (got < need) out.push(`${p}: the client's Not yet on draft #${d} is not in the LOCKED list (${got} of ${need}): add "CLIENT D${d}: <the note as a rule>" under LOCKED`); }
  const nl = c.noteLines.filter((x) => x.at > c.curAt).pop();
  if (!nl) out.push(`${p}: the reviewer has not written "CLIENT NOTES: n of n hold (draft #${c.cur})" on the current draft (every client note scored PASS; 0 of 0 when there are none)`);
  else if (nl.a !== nl.b) out.push(`${p}: CLIENT NOTES: ${nl.a} of ${nl.b} hold: a client note is not met yet; fix it and ask the reviewer again`);
  else if (nl.b !== c.notes.length) out.push(`${p}: CLIENT NOTES says ${nl.b} but the CLIENT section holds ${c.notes.length} Not yet note${c.notes.length === 1 ? '' : 's'}: the reviewer scores every one`);
  else if (!finish && nl.n !== null && nl.n !== c.cur) out.push(`${p}: CLIENT NOTES is for draft #${nl.n}, the current draft is #${c.cur}: the reviewer scores the current draft`);
  return out;
};
// the reel card (design: .claude/skills/studio-handover/SKILL.md): the top of the review file carries the five things a new session needs
export const CARD_FIELDS = [['IDEA', /^[ \t]*IDEA:[ \t]*(?!<)\S/m], ['STEP', /^[ \t]*STEP:[ \t]*(?!<)\S/m], ['NEXT', /^[ \t]*NEXT:[ \t]*(?!<)\S/m], ['TRIED AND REJECTED', /^[ \t]*TRIED AND REJECTED:[ \t]*(?!<)\S/m],
  ['CLIENT section', /^#{1,4}\s*CLIENT\b(?!\s*NOTES)/m], ['LOCKED section', /^#{1,4}\s*LOCKED\b/m]];
export const cardProblems = (name, text, p = `review/<ch>/${name}.md`) => {
  const top = String(text || '').split('\n').slice(0, 80).join('\n'), miss = CARD_FIELDS.filter(([, re]) => !re.test(top)).map(([k]) => k);
  return miss.length ? [`${p}: the reel card is missing ${miss.join(', ')} in its first 80 lines (the hand-over card: .claude/skills/studio-handover/SKILL.md; template review/TEMPLATE.md)`] : [];
};
// a reel with a draft in progress: covered, and its draft file or a CURRENT DRAFT line exists
export const inProgress = (name, e, text, rt = root) => covered(name, e) && (/^\s*[-*]?\s*CURRENT DRAFT:/m.test(text || '') || existsSync(join(rt, 'review', e.channel, `${name}.draft.md`)));
export const clientGateRender = (name, e, rt = root, { finish = false } = {}) => {
  if (!covered(name, e)) return [];
  const f = join(rt, `review/${e.channel}/${name}.md`);
  return existsSync(f) ? clientProblems(name, readFileSync(f, 'utf8'), `review/${e.channel}/${name}.md`, { finish }) : [];
};
export const cardGate = (caps, rt = root) => {
  const out = [];
  for (const [name, e] of Object.entries(caps || {})) {
    if (!e || !e.channel || !covered(name, e) || isLean(e)) continue;   // LEAN MODE (23 Dec 2026, scripts/lean.mjs): the reel card is a note, not a gate
    const f = join(rt, `review/${e.channel}/${name}.md`), t = existsSync(f) ? readFileSync(f, 'utf8') : '';
    if (inProgress(name, e, t, rt)) out.push(...cardProblems(name, t, `review/${e.channel}/${name}.md`));
  }
  return out;
};
