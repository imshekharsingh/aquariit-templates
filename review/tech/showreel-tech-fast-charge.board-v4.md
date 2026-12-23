# Board v4 (later episode): "Why does the last 20 % take forever?" (23 Dec 2026)

Status: PAUSED. This waits for a later Tech episode slot, after the opener passes (coordinator, 23 Dec 15:15 IST). The episode number and the NEXT card are variables, set at release: POS.install({ n, next }).
Why v4: draft 8 scored 35/50. The glass held a casual viewer to about 17 s. Then the 20 W vs 40 W comparison turned it into a shopping verdict, and the reviewer's non-charger answer flipped to NO.
Fix: the second half stays on the glass. The REASON for the slow drip is the payoff. The charger advice is one short line at the end, with no comparison, no second glass and no verdict card.
Facts: apple.com/batteries/why-lithium-ion only: fast charge to about 80 %, then a slower trickle that extends battery lifespan. The glass is said as a comparison. No spill, no damage numbers, no minutes.

## Script (7 sentences, ~55 words, ~21 s voice, dur ~23)
1. Your phone races to eighty percent.
2. But the last twenty takes forever.
3. That's on purpose.
4. Think of filling a glass, fast at first, then slowly near the top.
5. Your phone does the same, drop by drop, near full.
6. Going slowly there helps your battery last longer. (Apple: "extends battery lifespan"; no number of years said or shown)
7. So a faster charger mostly speeds up the first part. (one line, no comparison picture)
8. Send this to someone who thinks their charger is broken.

## Picture (one world, one camera; draft 8 look kept: dark glass screen with a cobalt glow, lit water, graphite charger, clock + keys)
- 0-5 s: as draft 8 (race to 80 %, then the crawl with clock and keys waking at about 3 s; captions from 0.0 s; the battery steps every 0.5 s so nothing is still for more than 1 s).
- 5-7 s: the turn ("That's on purpose"): the battery blooms; push to 1.2.
- 7-12 s: battery -> glass morph; thick pour to the 80 % line (GRASP 0.8 s); then drops, each one with a ring and a notch.
- 12-16 s: the glass stays (NO morph back). Each drop now lands with a small "+" tick on a health ring around the glass that stays full. A calendar strip under it turns page by page (no year numbers) while the ring holds (payoff: slow = lasts). Pull out to 1.0, glass on the screen.
- 16-19 s: the one charger line: the charger flips 20 W -> 40 W in place, and the screen's first pour replays fast for 0.6 s while the drops stay the same pace. One beat, no second glass, no chart.
- 19-23 s: keep frame: the full glass on the phone, the charger, and the clock at morning. Send card on 2.5 s+. DEPENDS is not needed; if the series wants a stamp, put it once on the charger at line 7. Then the NEXT card, with the send card and the glass dimmed to about 40 % under it (the last frame still shows the object).

## Carry-overs from the draft 8 review (finish)
- Captions from 0.0 s; no still stretch over 1 s in the hook.
- The send card sits 40 px+ under the Nº tag; keep the tag on over NEXT (kit change in scripts/kit/payorskip.js).
- Story card 32 px+ above the caption band; source pill inset 32 px and aligned with the card header.
- Effects about 1.5 dB lower (N14 +7.6 dB); bed stays at -12.8 dB under the voice.

## Build notes
The draft 8 scene (scripts/explainer/tech-fast-charge.html on main) already has the glass, the morphs, the drops, the clock and keys, the dark lit look and the ending over NEXT. v4 deletes the split and the verdict card and adds the health ring + year strip, so it is one build, two at most. New voice needed (script changes).
