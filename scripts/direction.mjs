// Direction card (owner, 24 Nov 2026; design/direction.md): every reel posting from DIRECTION_FROM has review/<channel>/<name>.direction.md,
// 9 lines "N. <Name>: <choice> | Why: <reason>", filled before the build, and the stills check's "STILLS CHECK: APPROVED" line before its render.
//   cardProblems(channel, name, { render }) -> [problems]; render = true also needs the card to exist and to be APPROVED.
//   cardTemplate(channel, name) -> the empty card the starter writes.
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
export const DIRECTION_FROM = '2026-11-25';
export const LINES = ['Hook', 'Pacing curve', 'Camera', 'Light and mood', 'Type motion', 'Transitions', 'Sound moments', 'Rewatch moment', 'Payoff'];
export const BANNED = /\b(default|defaults|steady|simple)\b/i;   // the safe non-answers the owner named
// Kit block (12 Dec 2026; design/direction.md): the look kit (PL, scripts/kit/look.js) pieces and the ShotCraft recipe (SC, scripts/kit/shotcraft.js) a NEW reel uses. REPORT-ONLY until 21 Dec 2026
// (the owner chat decides then whether it fails, like the LOOKKIT audit): kitWarnings() is printed by scripts/review-gate.mjs, never blocks.
export const KIT_FROM = '2026-12-13', KIT_MODE = 'WARN';
export const KIT_PL = ['card', 'ground', 'type scale', 'word captions', 'arrival ring', 'travel', 'idle', 'into-next'];
export const KIT_SC = ['deal', 'rowEmbed', 'downgrade'];
export const kitWarnings = (channel, name) => {
  const p = cardPath(channel, name), f = join(root, p);
  if (!existsSync(f)) return [];
  const txt = readFileSync(f, 'utf8'), out = [], pl = txt.match(/^\s*Kit PL:\s*(.*)$/m), sc = txt.match(/^\s*Kit SC:\s*(.*)$/m);
  if (!pl) out.push(`${p}: no "Kit PL:" line (the look-kit pieces this reel uses: design/direction.md "Kit block")`);
  else if (/TODO/.test(pl[1]) || !KIT_PL.some((k) => pl[1].toLowerCase().includes(k))) out.push(`${p}: "Kit PL:" names no look-kit piece (${KIT_PL.join(', ')})`);
  if (!sc) out.push(`${p}: no "Kit SC:" line (one ShotCraft recipe: ${KIT_SC.join(', ')}; or "none: <reason>")`);
  else if (/TODO/.test(sc[1]) || !(KIT_SC.some((k) => sc[1].includes(k)) || /^none:\s*\S.{9,}/i.test(sc[1]))) out.push(`${p}: "Kit SC:" names no ShotCraft recipe (${KIT_SC.join(', ')}) and gives no "none: <reason>"`);
  // Ref patterns (client, 13 Dec 2026: "ref studies are thorough ... and followed in reels"): a card from the starter carries the line; left at TODO it is reported
  const rp = txt.match(/^\s*Ref patterns:\s*(.*)$/m);
  if (rp && (/TODO/.test(rp[1]) || rp[1].trim().length < 12)) out.push(`${p}: "Ref patterns:" is not filled (the studied patterns this reel uses, by id from design/references.md "Daily reference study", e.g. "RS-44-2 travel arc into slot @3.1"; or "none: <reason>")`);
  return out;
};
export const cardPath = (channel, name) => `review/${channel}/${name}.direction.md`;

export const cardTemplate = (channel, name) => `# Direction card: ${name}
Fill before the build (design/direction.md: the card, and this channel's defaults to avoid). One line each:
"N. <Name>: <the choice, concrete, with times> | Why: <what it does for the viewer>". Not allowed as answers: default, steady, simple.

${LINES.map((l, i) => `${i + 1}. ${l}: TODO | Why: TODO`).join('\n')}

Kit (12 Dec 2026, design/direction.md "Kit block"; required for every NEW reel): which look-kit pieces and which ShotCraft recipe this reel uses.
Kit PL: TODO (name each PL piece this reel uses: ${KIT_PL.join(', ')}; for a piece left out write "not <piece>: <reason>")
Kit SC: TODO (at least ONE recipe that fits the story, with its time: ${KIT_SC.join(', ')}; or "none: <one-line reason>")
Kit PB: TODO (beats "kind @ time (word)", e.g. "deal @0.3 (Download), become @3.4 (opens), into @15.2 (Save)"; world: <kinds>, <cols x rows>, quiet <bands>; design/gold.md "Beat planner")
Kit cast: TODO (motion style from the starter's rotation, design/kit-styles.json; then per hold who acts, e.g. "style bouncy; hold 3.1-4.7: scan bar + nudge chip; hold 13-16: pop badge, emit, tap" (PB.act / PB.relay, at least 2 objects acting, MOTION M7); text fit plan: which labels sit in chips or code lines)

Ref patterns (13 Dec 2026, design/references.md "Daily reference study"): the studied reference patterns this reel uses, each by id with where it lands; the critic finds each one in the draft. Patterns, never the reference's look; the grade is not measured against any reference.
Ref patterns: TODO (e.g. "RS-44-2 travel arc into a visible slot @3.1 (download chip); RS-44-4 burst on landing @3.5"; or "none: <reason>")

Pack (12 Dec 2026, design/packs/README.md; REPORT-ONLY until Mon 21 Dec 2026): ONE style pack per layer, taken completely, its targets copied into the lines above.
Pack: TODO (e.g. "ref-42", or per layer "transitions=ref-42 sound=ref-42 light=ref-42 captions=ref-42 look=ref-42", or "none: <reason>"; check: node scripts/qa/pack-check.mjs ${channel} ${name})

STILLS CHECK: PENDING
`;

export const cardProblems = (channel, name, { render = false } = {}) => {
  const p = cardPath(channel, name), f = join(root, p);
  if (!existsSync(f)) return render ? [`${p} is missing: fill the direction card before the build (design/direction.md; node scripts/starter.mjs writes it)`] : [];
  const txt = readFileSync(f, 'utf8'), out = [];
  LINES.forEach((l, i) => {
    const m = txt.match(new RegExp(`^\\s*${i + 1}\\.\\s+${l}:\\s*(.*?)\\s*\\|\\s*Why:\\s*(.*)$`, 'm'));
    if (!m) { out.push(`${p}: line ${i + 1} "${l}: <choice> | Why: <reason>" is missing`); return; }
    const [, choice, why] = m;
    if (/TODO|\.\.\./.test(choice + why) || choice.length < 15 || why.length < 10) out.push(`${p}: line ${i + 1} (${l}) is not filled (a concrete choice of 15+ characters and a reason)`);
    else if (BANNED.test(choice) || BANNED.test(why)) out.push(`${p}: line ${i + 1} (${l}) says "${(choice + ' ' + why).match(BANNED)[0]}": name a deliberate choice instead`);
  });
  if (render && !/^STILLS CHECK: APPROVED\b.{10,}/m.test(txt)) out.push(`${p}: no "STILLS CHECK: APPROVED (<session>, <date>): ..." line: the stills check approves the card and the stills together before the render`);
  return out;
};
