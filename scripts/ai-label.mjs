// Instagram's "AI info" label, decided per reel (27 Dec 2026; rules and sources: design/runbook-reels.md "AI label"). Instagram asks for it on photorealistic
// video and on realistic-sounding audio, and names a reel with a realistic AI voiceover as an example. YouTube is separate: scripts/yt-publish.mjs reads "aiLabel".
//   wantsLabel(ch, m)   captions.json "igAiLabel" (true / false) wins; else true for the channels that speak with our computer voice, or when "aiLabel" is true
//   labelOn(cfg)        the switch, design/auto-post.json "instagram_ai_label": while it is off, only a dry run sends the label (or a reel with "aiLabel": true)
export const VOICED = ['web', 'tech', 'c3', 'aquarii'];
export const wantsLabel = (ch, m) => (typeof (m || {}).igAiLabel === 'boolean' ? m.igAiLabel : VOICED.includes(ch) || (m || {}).aiLabel === true);
export const labelOn = (cfg) => !!((cfg || {}).instagram_ai_label || {}).on;
// problems with the settings, for scripts/check.mjs: page = templates/index.html (its own copy of the switch must say the same)
export function labelProblems(cfg, caps, page) {
  const out = [], s = (cfg || {}).instagram_ai_label;
  if (!s || typeof s.on !== 'boolean') out.push('design/auto-post.json: "instagram_ai_label" needs "on": true or false');
  const p = (String(page).match(/IG_AI_LABEL = (true|false)/) || [])[1];
  if (p !== String(labelOn(cfg))) out.push(`templates/index.html: IG_AI_LABEL is ${p}, design/auto-post.json says ${labelOn(cfg)}: change both together`);
  for (const [name, m] of Object.entries(caps || {})) {
    if (!m || m.sample) continue;
    if ('igAiLabel' in m && typeof m.igAiLabel !== 'boolean') out.push(`captions.json ${name}: "igAiLabel" must be true or false`);
    if (m.igAiLabel === false && VOICED.includes(m.channel) && !m.igAiLabelWhy) out.push(`captions.json ${name}: "igAiLabel": false on a channel with our computer voice needs "igAiLabelWhy" (e.g. no voice and clearly drawn)`);
    if (!m.hidden && m.channel === 'toggle' && m.postOn >= '2027-01-05' && typeof m.igAiLabel !== 'boolean') out.push(`captions.json ${name}: add "igAiLabel": true if anything in it could pass for real footage or a photo, else false`);
  }
  return out;
}
