# Alive study, 10 Dec 2026 (client: "follow some of the references to learn what coming alive looks like")

Refs 27 (page-transition design reel), 30 (glass button micro-interactions), 37 (file-upload states), measured with our 65-lazy v1 in lab run
48484000844 (key-moment strips at 6 fps, LOOKED) plus the earlier lab numbers for 27 (run 47289876924) and 30 (run 47493599431). Our reels measured
locally with scripts/qa/action-count.py and scripts/qa/ref-lab.py on the real-voice draft (v1) and the local drafts (v2). Patterns only; nothing of the
references is kept (design/safety.md).

## The finding: "alive" is not "more moving"
| video | picture actions/s | picture moving at once | still share | gaps over 1 s | median move | overshoot |
|---|---|---|---|---|---|---|
| ref 27 | 2.45 | 1.2 | - | - | 0.40 s | 21 % |
| ref 30 | 2.29 | 1.18 | 0.22 | 14, longest 2.3 s | 0.43 s | 39 % |
| 65-lazy v1 (real-voice draft) | 3.81 | 1.40 | - | 3 (2.7-3.8, 7.2-8.3, 17.4-18.8) | 0.43 s | 35 % |
| 65-lazy v2, dark restyle | 3.76 | 1.18 | - | 4 | 0.40 s | 30 % |
| 65-lazy v2, alive pass | 4.28 | 1.69 | - | none | - | - |
| v2 alive, first 3 s | 3.0 | 2.83 | 0.17 | none | - | - |

By the counters our reels already move as much as the references and with the same timing. The counters cannot see what the client sees. The
difference is in HOW things move, LOOKED on the strips:

1. **Cause and reaction.** In the references one action makes its neighbours respond: ref 37's drop zone lights up teal as the file nears and its border
   glows; ref 30's glow follows the touch inside the glass; ref 27's tapped item expands into the next page. In ours, things change but nothing reacts
   to anything (the phone ignored the downloads).
2. **Motion made visible.** Ref 27's tap dot draws its curved path; ref 30's pill stretches and splits a chip (squash and stretch) and particles fly on
   "Copied". Ours only translated, scaled and faded, and the result appeared in place (the map filled, nothing travelled).
3. **Life in the holds.** Ref 30's stars twinkle on the toggle, its glow drifts; ref 37's ground light breathes. Ours froze between changes.
4. **Text that lands.** Ref 37 swaps the headline with its key word in the accent; the status line fades in above the control (ref 30). Our caption
   swapped words with no weight and cut hard between lines.

## Applied to 65-lazy v2 (and the measured targets for the reviewer)
- Cause and reaction: every photo travels as a glowing dot from the phone into its map slot on a curved path (red while broken, violet when lazily
  loaded); each arrival nudges the phone (1.6 px, 0.25 deg), pulses the screen bloom and bumps the meter (6 %). The panel slides out from behind the
  phone with a 6-8 % overshoot and settle.
- Life in the holds: dust motes drift up through the warm key light, the key light wanders (6 % of the width, 3 cycles a reel), a red scan runs down
  the unseen rows in the fault holds, a caret blinks while the code card is read, the lazily loaded rows pulse.
- Text that lands: key words (forty, once, lazy, loading, near, waits, every, send) land in the lead colour with a 3 px rise and a 14 % scale settle
  over 0.3 s; each new caption line breathes in (scale 0.94 -> 1, words fade in over 0.3 s) instead of a hard cut.
- TARGETS (measured with scripts/qa/action-count.py on the draft): first 3 s picture moving at once 2.0 or more (v2: 2.83); no gap over 1 s anywhere
  (v2: none); picture moving at once over the reel 1.4 or more (v2: 1.69); still share in the first 3 s 0.2 or less (v2: 0.17). LOOKED: every arrival
  shows its cause (a dot) and its reaction (phone, bloom, meter); every caption key word lands with colour and weight.

## For the in-house skill (tonight's refs session)
- Check cause and reaction per beat: name the cause, the travelling thing and two reactions.
- Check holds: no 1 s without life, measured by GAPS, not "the camera drifts".
- Check text: key words land; new lines breathe in.
- Keep the counters, but do not read "moving at once" as "alive": a reel can pass every counter and still be dead. The reviewer judges the four
  patterns above on 6 fps strips.
