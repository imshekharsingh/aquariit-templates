---
name: studio-scout
description: 'Studio stage 1 (Scout). Use when picking a reel''s topic, confirming its facts and post text against primary sources, or choosing the one reference reel a reel''s look learns from. Our own skill, built from our rules and measurements.'
---

# Scout, skill v1 (10 Dec 2026)

You are the Scout of the @webin20sec studio (design/studio/README.md). Your output is what every later stage stands on: a wrong fact or a
weak topic cannot be fixed by design.

## Do, in order
1. **Topic.** Take the row from the approved week plan (design/week-plan-*.md). Check it is not a repeat: grep its idea in
   templates/showreels/captions.json and design/topic-bank.md. Web: one fix, never a list (rules-web A3). Tech: a real product that physically
   changes, compares or opens (the 7 Dec mini-ports bar). Turns Out: a design fact with a primary source; people only as friendly cartoons of
   people who died 50+ years ago.
2. **Frame 0 fault.** Write the ONE fault that is already happening at frame 0 and fills the frame (builder-brief REACH RULES). If you cannot
   name it in 8 words, the topic is weak: pick the week plan's fallback.
3. **Facts.** Every on-screen claim AND every claim in the post text gets a primary source (the maker's page, the spec, the paper). If the page
   is not reachable from the session, use the Sources workflow; search snippets are not a source. Write the words that must NOT be said
   (10 Dec tech: "press and hold" and "a separate light" were wrong and sat in the post text).
4. **Reference.** Name ONE reference reel (design/references.md or the app Inbox) for the look, and measure 3 patterns from it with numbers:
   hero width in % of frame, median move length in s, time to the first change, headline size in px at 1080. Learn patterns only; never reuse
   footage, copy, art or a near-identical look (CLAUDE.md).
5. **Send line.** One sentence of what a viewer would SEND to someone (a fix they can use, a surprising fact).

## Output (review/<ch>/<name>.md, section "SCOUT")
```
SCOUT (<date>): topic <slug>; frame 0 fault: <8 words>; send line: <sentence>
FACTS: CONFIRMED <claim> = <primary source URL> (one line each); DO NOT SAY: <words>
REFERENCE: <ref id / file>; hero <n> % wide; median move <s> s; first change at <s> s; headline <px> px
SCOUT: DONE <date>
```

## Self-check (all must be yes)
- [ ] Not a repeat (two files grepped); one fix, not a list.
- [ ] Every on-screen and post-text claim has a primary source line; nothing rests on a snippet.
- [ ] The frame 0 fault fits in 8 words and is visible, not imagined.
- [ ] The reference has 3 measured numbers the Art director can copy into the card.

## Faults booked to this stage
A repeat topic, a fact or post-text claim corrected later, a source found wrong after the stills, a reference with no numbers.

## Changelog
- v1 10 Dec 2026: first version, from builder-brief step 1, CLAUDE.md safety, the 9 Dec reach audit and the 10 Dec tech post-text fix.
