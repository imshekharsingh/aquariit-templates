# showreel-70-anchor-flip (web; Ref 42 level example, first 10 s only)

## SCOUT
SCOUT (12 Dec): topic anchor-flip, a tooltip that follows its card and flips side at the screen edge (CSS anchor positioning, `position-try-fallbacks`); frame 0 fault: tooltip runs off the screen edge, clipped; send line: two CSS lines keep a tooltip glued to its button and make it flip itself when it would be cut off, no JavaScript measuring.

HOOK (7 words): "Why does your tooltip get cut off?"
Post-text idea (not final, scriptwriter owns it): "Why does your tooltip get cut off? Name the button an anchor, pin the tooltip to it, and give it a fallback: it flips to the other side when there is no room."

FACTS (every claim re-read this session; MDN, web.dev, developer.chrome.com and drafts.csswg.org did NOT resolve from the session, so only the spec source and BCD below were read):
- CONFIRMED anchor positioning = "a positioned element can size and position itself relative to one or more anchor elements elsewhere on the page" = https://raw.githubusercontent.com/w3c/csswg-drafts/main/css-anchor-position-1/Overview.bs (spec source of https://drafts.csswg.org/css-anchor-position-1/ , status WD)
- CONFIRMED `anchor-name` declares an element an anchor; `position-anchor` names the default anchor for the positioned element = same spec source.
- CONFIRMED `position-try-fallbacks` = "a list of additional, alternative position options to try in order to prevent the absolutely positioned box from overflowing its inset-modified containing block"; `flip-block` swaps the block-axis values (e.g. top/bottom), mirroring across a line = same spec source.
- CONFIRMED support: `anchor-name` Chrome 125, Firefox 147, Safari 26, iOS Safari 26 = https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/anchor-name.json
- CONFIRMED support: `position-try-fallbacks` Chrome 128 (earlier name `position-try-options` 125-127), Firefox 147, Safari 26, iOS Safari 26 = https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-try-fallbacks.json
- CONFIRMED support: `position-area` Chrome 129, Firefox 147, Safari 26, iOS Safari 26 = https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/position-area.json
- Feature name/group: https://raw.githubusercontent.com/web-platform-dx/web-features/main/features/anchor-positioning.yml (description: "places an element based on the position of another element ... a tooltip next to the content it references").
- NOT CONFIRMED from a primary page: the "Baseline newly available (13 Jan 2026)" label. It came from a search snippet of web.dev's January 2026 roundup only. The builder says "works in Chrome, Firefox and Safari" (from BCD), not "Baseline", unless the owner chat re-reads web.dev/blog/web-platform-01-2026 on an allowed network.
DO NOT SAY: "Baseline" (until re-read), "works everywhere" or "every browser" (older browsers lack it; Firefox only from 147), "no JavaScript at all" for the whole tooltip (opening/closing may still use a script or `popover`; say "no JavaScript to measure or move it"), "position-try-options" (old name), `inset-area` (old name of `position-area`), "always flips" (only when the default would overflow).

FIRST-10-S PICTURE (cause -> travel -> reaction, several objects per frame):
1. 0-3 s, bug: a row of 4 sand cards (invented "Lumo" app tiles) slides sideways; each card's tooltip (a small pill with an arrow) is stuck to a fixed spot, so the tooltip of the card nearest the edge runs off the right edge and is clipped in half, the others lag a few px behind their card.
2. 3-6 s, fix: a dashed link line travels from each card to its tooltip (the anchor), the code line `position-anchor: --card` types in; every tooltip snaps to its card and moves with it, arrow and shadow following.
3. 6-10 s, reaction: the card group keeps travelling toward the edge; the edge tooltip hits no room and flips across to the other side of its card (`position-try-fallbacks: flip-inline`), the neighbour tooltips react in turn (one nudge each) with a lit ring where each lands; no tooltip is ever clipped.

REPEAT CHECK: not a repeat. Grepped templates/showreels/captions.json (210 entries), review/web/*.md and design/topic-bank.md for anchor-name, position-try, position-area, position-anchor, anchor positioning and tooltip: no hit. showreel-25-anchor is about `#id` links hiding under a header (`scroll-margin`), showreel-50-popover is a menu clipped by `overflow: hidden` (popover top layer), not placement; 67-faq and 68-enterkey are taken and not touched. One fix, not a list (rules-web A3). Fits rules-web rule 1 (a tooltip cut off at the edge is an everyday phone annoyance), rule 2 (bug moving in frame 0), rule 9.

SAFETY (design/safety.md): invented brand "Lumo" only, no real logos, no maps, people, politics, health or money; no claim about any browser vendor beyond version numbers from BCD; tone neutral ("older browsers ignore it"); sand and slate look, no third-party media. PASS.

REFERENCE: Ref 42 (design/references.md, "Ref 42", pixel study, lab run refs-study 48826147426). Patterns to copy as patterns only: windows and cards span 6-92 % of frame width (one hero zone centred at 30-36 % height); median move 0.37 s with travel about 19 % of frame, overshoot share 24 % (an arriving thing lands with about 1.5 % overshoot and a 0.13 s settle, then fires a ring plus a halo that decays about 0.6 s); picture onsets 2.42 per second (first change inside the first 0.5 s, so the fault moves at frame 0); headline about 64-68 px at 1080, one line of 2-5 words. Never reuse its footage, copy or art.

RUNNER-UPS:
- 2. `interpolate-size: allow-keywords` : a menu or accordion that grows to its real `height: auto` with a transition (a stack of cards opening one after another, height number counting up). Facts to read: MDN/BCD `interpolate-size` (topic-bank W27-5 notes the page, BCD not re-read). Risk: near neighbour of showreel-31-menus / 35-list (`0fr to 1fr` trick), and Chromium-first support.
- 3. `inert` on the page behind a popup : Tab focus dot jumps behind the dim layer (bug), then stays inside once `<main inert>` is set (topic-bank W27-2, backup). Risk: focus is faint on a phone, close to showreel-66-focus and 13-popup.

SCOUT: DONE 12 Dec. Chosen: anchor-flip. Open issue for the owner chat: MDN and web.dev were not reachable (network), so the MDN page and the Baseline label are unconfirmed; spec source and BCD are read.
