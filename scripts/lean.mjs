// LEAN MODE (client, 23 Dec 2026, via the owner chat: "checklist is not an intelligence"; design/BRIEF.md).
// For every reel posting from LEAN_FROM, on every channel, the scripts block ONLY on what a viewer would call broken or wrong:
// false facts, unreadable or overlapping text, text under Instagram's buttons, flicker, missing or badly levelled sound, a cut ending,
// wrong size or a corrupt file. Taste checks (grades, storyboard scores, palette / look match, fill, elements per 10 s, hero-acts %,
// required kit pieces, bar / learning pass lines, direction cards, client-gate lines) still RUN and PRINT, as "taste: reported, not blocking".
// The posting safeguards stay: web never posts itself, nothing posts twice, Hold works (scripts/auto-post-gate.mjs, the Worker).
// REVERT: set LEAN_FROM to '9999-12-31' (one line) or revert the one PR that added this file.
// Python twin: scripts/qa/lean.py (same date, same Output QA set). Test: scripts/lean-test.mjs.
export const LEAN_FROM = '2026-12-24';
// scene-file checks that cannot tell which reel a scene posts as (required kit pieces, colour repeat) follow the switch as a whole
export const LEAN_ON = LEAN_FROM < '9999';
export const isLean = (e) => !!(e && e.postOn && e.postOn >= LEAN_FROM);

// Output QA checks that stay blocking (a viewer would call the reel broken or wrong). Everything else is reported only.
//   FLICKER flicker / pop; LOUD loudness and true peak; SOUND the render used a real mix (not the synthesized fallback);
//   ENDING the last word is heard and not cut; PACE a voice line too fast to follow (coordinator 23 Dec: frames can't show it); STRAY words after the script; SYNC the voice names a card that is on screen;
//   NUMBERS spoken numbers match the screen; LICENCE real media is licensed and credited; EDGES content cut by the frame edge.
export const BROKEN_OQA = ['FLICKER', 'LOUD', 'SOUND', 'ENDING', 'PACE', 'STRAY', 'SYNC', 'NUMBERS', 'LICENCE', 'EDGES'];
// draft.mjs rows that stay blocking besides the Output QA ones (BED LEVEL is report-only already; N14 = effects drown the voice).
export const BROKEN_DRAFT = [...BROKEN_OQA, 'N14', 'SCRIPT'];
// preflight-all.mjs fails that stay blocking: the preview could not be made, the Output QA run crashed, text hidden or too small,
// the render size, text stacked on the frame edge, and the review lint (which itself only asks for the lean items below).
export const BROKEN_PREFLIGHT = ['PREVIEW', 'OQA', 'TEXT-CLEAR', 'TEXT-SIZE', 'RENDER-SIZE', 'EDGE-STACK', 'REVIEW', 'LENGTH', ...BROKEN_OQA.map((c) => `OQA-${c}`)];
export const brokenPreflight = (check) => BROKEN_PREFLIGHT.some((b) => check === b || (b === 'RENDER-SIZE' && check.startsWith('RENDER-SIZE')));
// review file items that stay required: 3 safe zone (text under Instagram's buttons), 4 no overlap, 6 subtitles readable, 7 voice fits and
// is pronounced right, 8 sound levelled, 10 facts checked, 11 post data, 17 no strobes. Dropped: 1 topic score, 2 frame-0 fill, 5 motion,
// 9 payoff, 12 review bookkeeping, 13 after-render note, 14 cuts, 15 dead runs, 16 continuity, 18 element sound, 19 journey, 20 depth.
export const LEAN_ITEMS = [3, 4, 6, 7, 8, 10, 11, 17];
export const TASTE = 'taste: reported, not blocking (lean mode, design/BRIEF.md)';
