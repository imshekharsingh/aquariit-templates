# showreel-85-jumpbar: STORYBOARD v1 (20 Dec 2026, web TRIAL experiment 2, post Mon 21 Dec as an Instagram Trial by the client, after the main reels at 20:00 IST)

New scene (storyboard-first rule 2): K12 clean-UI page + K13 in-place fix (Ref 49). Read first: CLAUDE.md, design/core.md, design/posting-plan.md, design/trial-plan.json "experiments" 2.
Experiment 2 changes ONE thing from the web mould: the HOOK is a statement in the viewer's own words, not a question (on screen, in the voice's first line and in the
post text's first line). Everything else stays: house look web-ink-vermilion, a fault you did on your own phone, one hero, continuous motion, ~17 s, a send line.
Cap $10, at most 2 draft rounds (coordinator, 20 Dec).

## Idea in one line
You tap "Reviews" in a shop page's sticky tab bar and the page jumps so the Reviews title lands under the bar; you scroll back up, tap Sizes, same again.
One line, html { scroll-padding-top: 64px; }, and every jump stops just below the bar.

## Topic test (core 1)
A fault you did with your own thumb on your own phone (section tabs, "jump to" links, table of contents on shop, recipe and docs pages). Felt loss: the
title you asked for is the one thing you can't see, and you scroll back every time. Searchable: "sticky header covers heading", "anchor link hidden under
header", "scroll-padding-top". Not a reel before (no scene uses scroll-padding or scroll-margin).

## Facts (primary source, MDN content repo + browser-compat-data, read 20 Dec 2026)
- scroll-padding-top "defines offsets for the top of the optimal viewing region of the scrollport: the region used as the target region for placing
  things in view of the user. This allows the author to exclude regions of the scrollport that are obscured by other content (such as fixed-positioned
  toolbars or sidebars)". On the root (html) it applies to the page's own scroll, so a jump to #reviews stops below the bar.
- Support: Chrome 69, Firefox 68, Safari 14.1 (iOS mirror); standard track.
- On screen: `html { scroll-padding-top: 64px; }` (the bar is 64 px in the scene). Post text: "Use your bar's real height."
- DO NOT SAY: that it fixes every scroll (it is for jumps that bring something into view: links to #ids, scrollIntoView, focus), or that 64px is a rule.

## Script (5 lines, 41 words; speeds .88/.85; real timing from the voice pack)
1. "You tapped Reviews, and the title hid under the bar." (10) STATEMENT hook, mirrors the on-screen hook
2. "So you scroll back up, every single time." (8)
3. "One line fixes it: scroll padding top." (7)
4. "Now every jump lands just below the bar." (8)
5. "Scroll padding equals the bar's height." (6) SEND LINE (formula, 6 words)
Send line: "Scroll padding = the bar's height." (on screen after the last word, over the held fixed page)

Hook: "You tapped Reviews. It hid under the bar." (8 words, two lines, "under the bar." vermilion) on 0.0-3.4 s. No code word before ~7 s.
Opening count at 1.5 s: the page (with its bar and the dot on Reviews), the hook, the caption (3 things).

## Shots (one page, still camera)
0.0-0.6: frame 0 mid-jump, dot on Reviews; lands with the title under the bar. 1.45-2.0: re-tap, lands under the bar again (KM.bugs .45 / 1.95).
"under" (~2.6): the bar slides up and thins; the hidden title shows in a dashed vermilion box; back down by ~4.0. "bar": a bracket draws down the bar's height.
"back": the dot drags the page down 64 px, the title shows. "every": tap Sizes, hidden again. "time": drag back again.
"One line": the code card drops under the page; "scroll" glows the selector; "padding top": 64px flies onto the bar's chip, the bracket turns mint, the pen draws
the mint padding band under the bar, the second bracket matches it. "every" (line 4): tap Reviews, the page jumps and stops with the title just below the bar;
"below": the title lights mint (PR.restyle) with a mint underline, motes rise. Last line: the formula; marks "bar: 64px" and "padding: 64px" on the held page.

## Roles (side pieces, 4 max)
sticky bar = the cause, touch dot = the viewer, code card = the fix, padding band = the fix made visible.

## Board score (builder, cap $10; the independent critic grades the DRAFT)
STORY 8 (one told story, felt fault, formula ending), CLARITY 8 (the hidden title shown by the x-ray; 64px lands on the bar it measures). Projected only.
