# showreel-92-kbcover: STORYBOARD v1 (23 Dec 2026 ~01:30 IST, web main reel for Fri 25 Dec 20:00 IST)

New scene (storyboard-first rule 2) on the 88-pinchzoom page-card world (kit blocks as inlined there): K12 clean-UI page card, K14 real keyboard, K13 in-place fix.
Read first: CLAUDE.md, design/core.md, design/posting-plan.md, memory growth-audit-22dec + follow-fix (Prashant 22 Dec: all in on web, November winner
families; use the spare weekly usage before the Wed 04:30 IST reset). Cap $20 (audit: $8-10 should do), at most 2 draft rounds. Stop at a reviewed draft;
Thu 24 Dec 12:00 IST read Wednesday's numbers, change what they support, then the finish render (coordinator, 23 Dec 01:10 IST, on Prashant's note).

## Idea in one line
You type your address on a phone checkout and the keyboard slides up over the "Continue to payment" bar. Add interactive-widget=resizes-content to the
viewport tag: the page ends at the keyboard and the button rides right above it.

## Topic test (core 1; November winner family: "button cut off / hidden on phones", 21-dvh, 45-homebar; layout faults 35-list, 26-longname)
A fault the viewer met on their own phone (Android: our reach is India ~5,900, Indonesia ~1,400 a day), already happening in frame 0. Not a reel before
(captions.json read 23 Dec: no interactive-widget, no keyboard-covers topic; 21-dvh = 100vh under the browser bar, 45-homebar = safe-area).
Downside, said plainly: the fix is Chrome-on-Android only (Chrome 108+). iPhone Safari does not read the setting; the caption says so. The Thu 24 trial
thread rejected this topic for that reason; for a MAIN reel to a mostly-Android audience the fault and the fix both hold.

## Facts (primary source: developer.chrome.com/blog/viewport-resize-behavior, read 23 Dec 2026)
- From Chrome 108 on Android the keyboard resizes only the visual viewport by default (resizes-visual); "Elements that use position: fixed remain in place
  and can be obscured by the OSK."
- resizes-content: "Resize both the Visual Viewport and Layout Viewport" (the pre-108 behaviour). Example tag: width=device-width, initial-scale=1.0,
  interactive-widget=resizes-content. Not in Chrome on iOS (WebKit).
- DO NOT SAY: that iPhones do this; that every browser supports it; that the keyboard "pushes" the page in all cases.

## Script (6 lines, 49 words)
1. "You type your address, and the keyboard covers Continue." the viewer's moment
2. "So you close it, just to tap the button." why it's annoying
3. "Chrome on Android stopped shrinking the page for it." the cause (one breath before the turn)
4. "Add interactive widget, resizes content, to your viewport tag." the fix
5. "Now the button rides above the keyboard." the fix landing
6. "Let the keyboard resize the page." formula
Send line: "Send this to whoever built your checkout."

## Shots (one checkout page card, still camera): THE PAGE ACTS ON EVERY LINE
0.0: frame 0 mid-action: you are typing "14 Ro|se Lane", the keyboard is mid-rise, half over "Continue to payment". "covers": the bar is gone; a
vermilion ring + "Button hidden" pill where it is (PP.fault). "close": a tap on the page, the keyboard slides down, City and the bar come back;
"button": your tap lands on Continue. "Chrome": you tap the address again, the keyboard comes back ("Hidden again"); a vermilion dashed line draws
round the page: it still runs under the keyboard. "shrinking": the page edge tries to rise to the keyboard and is pulled back, twice.
"Add": the viewport tag card drops over the page; "interactive-widget=" then "resizes-content" light mint; the value flies to the page edge, which turns
mint; the card folds into the address bar on "tag". "rides": the page shrinks in place to the keyboard's top, the address scrolls into view, Continue
rides up above the keyboard, the title turns to "Keyboard up, button rides above."; your tap lands: the button turns mint with a tick.
Keep frame (L6): formula + send pill; the mint page edge marches, caret blinks, nothing new enters. Series tag + follow line from the kit (series n 83).

## Roles (side pieces, 3)
tap dot = your thumb (no hand), the page edge = what the keyboard does to the page, tag card = the fix.
