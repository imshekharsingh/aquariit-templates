# Next 7 days (1 Dec rules): topics for 2-8 Dec 2026

Prepared 1 Dec 2026 (owner yes, 1 Dec; no renders). Rules: A1-A6 at the top of each design/rules-*.md (15-18 s, the fixed thing on
screen in the first second next to the broken thing, one fix, no lists, 14:00 IST). The builder still builds each reel on its own day and
re-reads the source pages that morning; if a line changed, use the new wording or swap to the spare.

Evidence (Instagram collect, 1 Dec 2026 run, REEL lines and the "Posts" list of every post per channel):
- Web: 1,043-2,357 for the six single-fix 15-17 s reels of 24-30 Nov (tabs wiggle 2,357, form red 1,304, scroll bar 1,307, dropdown cut off
  1,159, controls blue 1,177, :has 1,043); the five-fixes list, 20.8 s, 253.
- Turns Out: price list 1,078 and text on a busy photo 1,018 (40-43% skipped); grey text, label, invite, all caps, line spacing 104-131
  (55-68% skipped). Earlier: thumb misses the button 1,115, lines too long 751.
- Tech: wireless charging worth it 1,442, laptop plugged in 1,422, AI memory 1,203 (32-43% skipped); the four map reels 106-128.
New-topic check: every topic below was read against all of captions.json and against all 50 web, 50 tech and 14 Turns Out posts in that
list. The proposed reel names are unused. Not reused on purpose: field-sizing (showreel-51-fieldsize, built and hidden), enterkeyhint and
one-time-code (inside the 29 Nov list reel), storage 256/238 (held), battery cycles (hidden).

How web facts were read: the MDN page source (github.com/mdn/content) and browser-compat-data on raw.githubusercontent.com, 1 Dec 2026.
Tech facts: support.apple.com, 1 Dec 2026 (apple.com, support.apple.com and developer.android.com are the maker hosts this container reaches).
Turns Out sources: w3.org was read here; nngroup.com and practicaltypography.com are blocked from sessions, so those pages are named and
must be read in the Sources workflow on the build day (drop any claim the page does not support), as design/c3-queue.md already does.

## Web (one a day, 14:00 IST). First second = the same phone screen twice, broken left, fixed right (KM.split, as in showreel-50-popover)

| Day | Name | First-second picture (broken / fixed) | The one spoken line | Source and support | Why it should pass the 3-second test |
|---|---|---|---|---|---|
| Wed 2 Dec | showreel-56-viewport | a shop page shrunk to a postage stamp, text too small to read / the same page filling the phone, readable | "Why is your page tiny on a phone? The phone pretends to be a desktop, then shrinks the page to fit. One line fixes it: the viewport tag, width equals device width. Follow for one fix a day." (36 words) | MDN meta name="viewport": narrow screens "render pages in a virtual window or viewport that is wider than the screen, and then shrink the rendered result down" (its example: 980px shrunk to 640px); fix `<meta name="viewport" content="width=device-width" />`. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport · support (html.elements.meta.name.viewport): Chrome Android 18, Firefox Android 4, Safari iOS 3 | the biggest before/after of the week: anyone sees tiny against readable with the sound off, and everyone has pinched a page like this |
| Thu 3 Dec | showreel-57-playsinline | a feed where tapping play throws the video to full screen and the page is gone / the same video playing in its card, page still there | "Why does your video jump to full screen? On an iPhone, a video without one word must play full screen. Add playsinline, and it plays right where it is. Follow for one fix a day." (34 words) | WebKit blog "New video policies for iOS": "<video> elements without playsinline attributes will continue to require fullscreen mode for playback on iPhone." https://webkit.org/blog/6784/new-video-policies-for-ios/ · MDN video: playsinline plays "within the element's playback area" (and its absence does not always mean fullscreen: say "on an iPhone"). https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video · support: Chrome 75, Safari 10; Firefox no (it already plays inline) | a sudden full-screen takeover is motion in the first half second; the fixed side stays calm beside it |
| Fri 4 Dec | showreel-58-label | a settings row: the finger taps the words "Remember me" three times, MISSES counts up, the tiny box stays empty / one tap on the words ticks the box | "Why do you have to hit the tiny box? The words beside it are just text. Wrap them in a label, and the whole line becomes the tap target. Follow for one fix a day." (34 words) | MDN label: "When a user clicks or touches/taps a label, the browser passes the focus to its associated input"; the "increased hit area" helps "those using a touch-screen device". https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label · support: every browser (label for: Chrome 1, Firefox 1, Safari 4 or earlier) | a counter climbing on missed taps is the tab-wiggle grammar (2,357); a user annoyance, not a developer one |
| Sat 5 Dec | showreel-59-sharp | a shop header on a phone: the logo soft and fuzzy under a zoom lens / the same logo crisp | "Why is your logo blurry on phones? A phone packs two or three pixels into each one, so a normal image gets stretched. Give it a second, bigger file with srcset, two x. Follow for one fix a day." (38 words) | MDN img srcset: a pixel density descriptor, "to provide an image resource to be used when the pixel density is double the standard density, use the pixel density descriptor 2x"; src counts as 1x. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img · support: Chrome 34, Firefox 38, Safari 8. (The "two or three" is our demo phone's ratio: show the device pixel ratio we draw, do not claim a typical number.) | blurry against sharp reads on mute; use an invented logo with fine lines so the blur is obvious at phone size |
| Sun 6 Dec | showreel-60-selectall | a coupon code "SAVE-20-TODAY": a long press grabs only "20", the paste fails / one tap selects the whole code | "Why does copying this code take three tries? A long press grabs one piece. One line of CSS, user-select: all, and a single tap selects the whole code. Follow for one fix a day." (33 words) | MDN user-select, value `all`: "The content of the element shall be selected atomically: If a selection would contain part of the element, then the selection must contain the entire element". https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/user-select · support: Chrome 54, Firefox 69; Safari on iPhone needs `-webkit-user-select: all` too (show both lines) | everyone has fought selection handles on a code; the broken side fails three times while the fixed side works once |
| Mon 7 Dec | showreel-61-clamp | a two-column product grid: one long title pushes its card taller, prices and buttons out of line / every title stops at two lines with "…", the row lines up | "Why are your cards all different heights? One long title pushes everything down. Line clamp, two, cuts every title at two lines with three dots. Now the prices line up. Follow for one fix a day." (36 words) | MDN line-clamp: "allows limiting of the contents of a block to the specified number of lines"; the working form today is `display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden`. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp · support: -webkit-line-clamp Chrome 6, Firefox 68, Safari 5 (unprefixed: Safari 18.2 only) | a ragged row snapping into a level row is one clean move; shopping grids are seen daily |
| Tue 8 Dec | showreel-62-tel | a plumber's page: the finger taps the phone number, nothing happens, then it tries to copy it digit by digit / one tap and the call sheet slides up | "Why can't you tap this number to call? It is plain text. Make it a link that starts with tel, colon, and one tap opens the dialler. Follow for one fix a day." (32 words) | MDN a href: links "can use any URL scheme supported by browsers: Telephone numbers with tel: URLs"; example `<a href="tel:+49.157.0156">`. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a · support: every browser (a href: Chrome 1, Firefox 1, Safari 1) | a dead tap against a call sheet sliding up; the viewer has been that customer |

Order: strongest first-second picture first (2 and 3 Dec), so the new 14:00 slot is judged on good topics. Spare if one is swapped on
its morning: a button label that breaks into two lines (`white-space: nowrap`, MDN white-space; not fact-read today).

## Turns Out (one a day, 14:00 IST). Held list: nothing left that fits
design/archive/c3-research-2026-11-24.md's seven held reels and all ten of design/c3-queue.md are posted (the Posts list, 21-30 Nov). The only
unposted design reel is the optical centre one, and it is not an everyday before-and-after fix (rules-c3.md A5; the owner could not see the
flaw), so it is skipped. All seven below are new, with invented names and brands, ONE fix each (A3 replaces "three fixes"), on the model of
the two that broke out: a thing people use, a flaw that stops them doing something, the fixed version beside it from the first frame.

| Day | Name | First-second picture (before / after, side by side) | The one spoken line | Source (read on the build day) | Why it should pass the 3-second test |
|---|---|---|---|---|---|
| Wed 2 Dec | showreel-c3-phone-number | a "Room to let" flyer on a lamp post: ten digits in one unbroken row / the same number in three groups | "Try to remember this number. Ten digits in a row, and it's gone. Turns out, we remember in small groups. Split it in three. Same number, now it sticks." (29 words) | NN/g "How Chunking Helps Content Processing" (nngroup.com/articles/chunking/): its phone-number example. Blocked here: read in the Sources workflow; say only what the page says | a dare in the first line (try to remember it) that the viewer can test on themselves in two seconds; sibling of the price list (1,078): numbers made usable |
| Thu 3 Dec | showreel-c3-open-hours | a bakery door sign: the opening hours as one long sentence / days down the left, times lined up on the right | "Is this shop open on Sunday? You have to read the whole sign. Turns out, times belong in a table. Days on the left, hours lined up. Now you find it in a second." (33 words) | Butterick "Tables" (practicaltypography.com/tables.html), already read for the price list (design/c3-queue-sources.json) | a question the viewer tries to answer from the sign; the closest relative of the best Turns Out reel (the price list) |
| Fri 4 Dec | showreel-c3-form-labels | a sign-up form on a phone: grey hints inside the boxes that vanish on typing, three filled boxes with no names / the names sit above each box | "What was this box for? The hint vanished when you typed. Turns out, labels belong above the box, not inside it. Now you can check every answer." (27 words) | W3C WAI Forms tutorial, "Placeholder text" (read 1 Dec): it "disappears from form fields when users start entering text", which "makes it more difficult for users to check their responses before submitting the form". https://www.w3.org/WAI/tutorials/forms/instructions/ · second: NN/g "Placeholders in Form Fields Are Harmful" (Sources workflow) | everyone has deleted their own text to see a hint again; phone-app stage like the thumb reel (1,115) |
| Sat 5 Dec | showreel-c3-two-buttons | a "Delete photo?" popup with two identical grey buttons, the thumb hovering / one button filled, one plain | "Which one do you tap? Both buttons look the same, so you stop and read. Turns out, one action should lead. Fill the main one, keep the other plain. No more guessing." (31 words) | NN/g "Visual Hierarchy in UX" (already in design/c3-queue-sources.json); second: NN/g on primary and secondary buttons (find and read on the build day; drop the second if not found) | a held breath over a delete popup; the answer is one colour change, seen at a glance |
| Sun 6 Dec | showreel-c3-slide-wall | a meeting-room screen with a slide of eight bullet lines / the same slide with one short line, large | "Nobody is reading this slide. Eight lines, so they read ahead and stop listening to you. Turns out, a slide holds one idea. Keep one line. Say the rest out loud." (30 words) | Butterick "Presentations" (practicaltypography.com/presentations.html; Sources workflow; if it does not support "one idea a slide", use its wording) | anyone who has sat in a meeting knows the left slide; a wall of text against one line is the biggest size contrast available |
| Mon 7 Dec | showreel-c3-name-badge | an event badge on a lanyard: a huge logo and a tiny name / the name fills the badge, the logo small | "Who is this? The logo is huge and the name is tiny. Turns out, the biggest thing gets read first. Make the name the biggest. Now you can greet them." (29 words) | NN/g "Visual Hierarchy in UX" (size as the first signal; in design/c3-queue-sources.json) | a question the viewer cannot answer from the left badge; squinting at a badge is a shared experience |
| Tue 8 Dec | showreel-c3-wifi-sign | a café counter card: the Wi-Fi password in a curly script where 0 and O, l and 1 look the same / the same password in plain, clearly different characters | "Is that a zero or an O? You type the Wi-Fi password three times. Turns out, some fonts make letters and digits look alike. Use one where each is different." (30 words) | No source read yet. Find a typography source on confusable characters on the build day; if none supports it, build the spare instead | the viewer tries to read the password themselves; a daily café moment |

Spare (if a source does not hold): a notice with justified text and wide gaps between words, set left-aligned instead (Butterick
"Justified text", Sources workflow). Engine: the design kit with DT.keep / DT.proof, but the before thumbnail stays beside the board from
frame 0 (see design/archive/gold.md "1 Dec fit").

## Tech (Mon, Wed, Fri at 14:00 IST). Real-product explainers, the question-and-verdict format of laptop plugged in / wireless charging / AI memory; no map look

| Day | Name | First-second picture (the answer) | The one spoken line | Source (maker's page, read 1 Dec 2026) | Why it should pass the 3-second test |
|---|---|---|---|---|---|
| Wed 2 Dec | showreel-tech-wet-rice | a wet phone lowered toward a bowl of rice, a big red NO stamped on it; beside it the same phone standing in moving air, DRY | "Wet phone? Skip the rice. Apple says rice grains can damage it. Tap it gently, port down, to shake the water out. Then leave it in moving air, and wait thirty minutes before charging." (34 words) | Apple Support "If you see a liquid-detection alert on your iPhone": "Don't put your iPhone in a bag of rice. Doing so could allow small particles of rice to damage your iPhone."; "Tap your iPhone gently against your hand with the connector facing down"; "Leave your iPhone in a dry area with some airflow"; "After at least 30 minutes, try charging". https://support.apple.com/en-us/102643 | a myth nearly everyone believes, overturned by the maker in the first second (the verdict NO is the opening frame, like the reels at 1,200-1,400) |
| Fri 4 Dec | showreel-tech-fast-charger | a phone on a charger with a big 50% and a clock hand at 30 minutes, the word YES | "Is a fast charger worth it? Yes. With a twenty watt adapter, Apple says an iPhone reaches about fifty percent in around thirty minutes. Some newer models do it in twenty, with forty watts." (34 words) | Apple Support "Fast charge your iPhone" (page dated 22 Oct 2026): "use a 20W adapter or higher to charge up to 50 percent battery in around 30 minutes"; "up to 50 percent battery in around 20 minutes with a 40W adapter or higher" (the models are listed on the page: name them exactly as the page does on the build day). https://support.apple.com/en-us/102574 | the same question shape as "Is wireless charging worth it?" (1,442, our best tech reel), with one number to remember |
| Mon 7 Dec | showreel-tech-esim-safer | a stolen phone: a hand pulls the SIM tray out and the phone goes dark on the map; beside it a phone with no tray, still on the map, the word SAFER | "Is eSIM safer than a SIM card? Yes. A thief can pull a SIM card out in seconds. An eSIM is built into the phone, so, as Apple puts it, it can't be removed if the phone is lost or stolen." (40 words: trim to 36 on the build day) | Apple Support, eSIM: "eSIM is more secure than a physical SIM because it can't be removed if your iPhone or iPad is lost or stolen." https://support.apple.com/en-us/119606 (apple.com/esim leads there) · "An eSIM is an industry-standard digital SIM built into your iPhone" https://support.apple.com/en-us/118669. Do not claim the phone stays findable: the page does not say that; show only the tray | a theft in the first second is a story; the verdict is one word and the reason is one picture |

Brand rule: the product is named as text and may be shown plainly to identify it (design/archive/rules-tech.md, design/safety.md item 7); wording
stays factual ("Apple says"). Each tech reel: 4 shots, one voice line a shot (see design/archive/gold.md "1 Dec fit").

# Topic bank, 25-27 Nov 2026 (researched 24 Nov night by a Sonnet session; Fable only picks)

How to use: the builder picks ONE option per channel and day (the two marked PICK are the recommendation), copies its facts into the reel
config, and re-reads the two URLs the morning of the build (web facts must still read the same). Nothing here repeats captions.json or
topics.md. Turns Out is not in this file (fixed design order). Tech 25 Nov is skipped (storage-gap is built).

How the facts were checked (24 Nov, this session): web facts were read in the MDN page source (github.com/mdn/content, files/en-us/web/...)
and browser support in MDN's browser-compat-data (github.com/mdn/browser-compat-data). developer.mozilla.org itself is blocked from this
container, so the MDN page link is the public page for the same file. Tech facts were read on apple.com, support.apple.com and
developer.android.com (the only maker hosts this container can reach). Every tech option below uses only those pages. Other maker hosts
(samsung.com, google, usb.org, bluetooth.com) could not be opened, so no option leans on them.
Gold look (design/archive/gold.md): web = black look, one still phone/card, hook top-left with one accent word, a number meter that steps on each
event, red for the bug and mint for the fix, no frame or glow. Tech = dark room, one lit hero object, a new world every 3-5 s, one huge
number that changes when the voice says it, amber for the problem and cyan for the payoff.

## WEB

### Tue 1 Dec
(builder on this account, one-reel day; facts read 1 Dec in the MDN content source and browser-compat-data on raw.githubusercontent.com)

**W1-1 PICK: your gradient jumps instead of gliding (@property)**
- Hook: "Why does your gradient jump?" Tension: a CSS variable that holds a colour is plain text, so a transition on it snaps; the same buttons glide once it is registered.
- Learn: `@property --c { syntax: "<color>"; inherits: false; initial-value: #ffb347; }` then `transition: --c .5s`; also "<angle>" (a ring that turns) and "<percentage>" (a stop that slides).
- Fact 1: registered custom properties can be transitioned and animated because browsers can interpolate their values; unregistered -- properties behave like string substitution. https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API
- Fact 2: syntax and inherits are required, initial-value is required unless the syntax is `*`. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property
- Fact 3: support: Chrome 85, Firefox 128, Safari 16.4 (css.at-rules.property).
- Built 1 Dec as showreel-55-glide.


### Mon 30 Nov
(researched 30 Nov by the web builder on the other account; ESCALATE day, so a new topic TYPE, not another layout shift. Facts for W30-1 read in the MDN content source and browser-compat-data on raw.githubusercontent.com, 30 Nov. The other four are options only, NOT re-checked today.)

**W30-1 PICK: your checkboxes and sliders are the browser's blue, not your brand (accent-color)**
- Hook: "Why are your controls blue?" Tension: the brand colour stops at the buttons; checkbox, radio, slider and progress bar come out in the browser's default blue.
- Learn: `:root { accent-color: #ff5fa8; }` recolours them all, no custom controls.
- Fact 1: `accent-color` "sets the accent color for user-interface controls generated by some elements"; it applies to `<input type="checkbox">`, `radio`, `range` and `<progress>`. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/accent-color
- Fact 2: support (browser-compat-data, css.properties.accent-color): Chrome 93, Firefox 92, Safari 15.4 (partial before 26.2: no minimum contrast for legibility).
- re-checked 30 Nov: same.
- Fit: black look, one live settings page (rule on top, result below, reference 23): the blue controls clash with a pink Save pill, then recolour in a wave, three times. Why pick: visible on mute in frame 0, no explanation needed, new topic type (a colour fix on native controls), all engines, designers and non-developers see it too.

**W30-2: the page jumps sideways when the menu opens (scrollbar-gutter)**: desktop-only symptom (phones have overlay scrollbars), so weak for this audience. Not re-checked.
**W30-3: a lone last word on its own line (text-wrap: pretty)**: static, not dynamic (rule 15). Not re-checked.
**W30-4: four FAQ rows push the page away (details name)**: the leftover W28-5, accordion again. Not re-checked.
**W30-5: the photo shoves the button (aspect-ratio)**: the leftover W28-3; layout shift again (five of the last ten). Not re-checked.

### Tue 25 Nov
**W25-1 PICK: your text box grows by itself (field-sizing)**
- Hook: "You wrote JavaScript to grow this textarea. CSS does it in one line." Tension: a myth that auto-grow needs `scrollHeight` code.
- Learn: `textarea { field-sizing: content; }` makes a textarea grow with its text, and a max-height then adds the scrollbar.
- Fact 1: field-sizing lets form controls "adjust in size to fit their contents"; a textarea with it grows in height, and once a height limit is reached it scrolls. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing
- Fact 2: support (browser-compat-data): Chrome 123, Firefox 152, Safari 26.2. Same page, "Browser compatibility".
- Fit with gold: tabwiggle's counter-on-a-phone grammar: a chat box on the one big phone, a LINES meter that steps as each line is typed. Not a copy: the subject is a growing box, not a shifting bar.
- Prop from the idea: the JS lines (`el.style.height = el.scrollHeight + 'px'`) sit on a code card and get struck out one by one as the box grows on its own.
- Why pick: the visible bug (a clipped message in a chat box) is obvious in frame 0, the fix is one line, and the number to show is a count of JS lines in OUR demo code card (count them when building; do not claim a typical number).

**W25-2 PICK: this form is red before you type a letter (:user-invalid)**
- Hook: "This form is red before you type anything." Tension: `:invalid` fires on an empty required field at page load.
- Learn: style `:user-invalid` instead of `:invalid`; the error only shows after the person has interacted.
- Fact 1: `:user-invalid` matches an invalid control "after the user has interacted with it". https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-invalid
- Fact 2: support: Chrome 119, Firefox 88, Safari 16.5 (same page).
- Fit: black look, the form card is the hero, a RED FIELDS counter reads 3 at load and 0 after the fix, mint on the fixed state. Not the form-jump reel (showreel-38 was about the error line moving, this is about when it shows).
- Prop: a row of three input boxes lit red like warning lamps before the first tap; they go dark until the finger leaves the field.
- Why pick: best "bug in frame 0" of the five, and a number that changes (3 red to 0).

**W25-3: wrapping that ends with one lonely word (text-wrap: pretty)**
- Hook: "Why does the last line hold one word?" Tension: the orphan is not your copy, it is how lines wrap. (`balance` was posted; `pretty` is the body-text one.)
- Learn: `p { text-wrap: pretty; }` avoids a short last line in body copy; `balance` is for headings only.
- Fact 1: `pretty` "favors better layout over speed", for body copy where orphans should be kept to a minimum. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-style
- Fact 2: support for `pretty`: Chrome 130, Safari 26, Firefox not yet (same page; say "not in Firefox" on screen or skip the support line).
- Fit: black look, one paragraph card, the orphan word circled in red then pulled up. Prop: a single word hanging off the end of a paragraph like a dropped thread, pulled back by the fix.
- Weakness: Firefox gap and a subtle effect; it needs a big paragraph at phone size to read.

**W25-4: your hero image waits in line (loading="lazy" on the first image)**
- Hook: "You made your page faster. This one attribute made it slower." Tension: lazy loading on the top image delays it.
- Learn: never put `loading="lazy"` on the image the first screen shows; give the main image `fetchpriority="high"`.
- Fact 1: lazy-loaded images in the viewport may not be loaded yet when the load event fires, because that event only counts eager images. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img (the `loading` attribute)
- Fact 2: `fetchpriority="high"` fetches a resource at high priority; MDN gives the case of an image that "significantly contributes" to Largest Contentful Paint. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/fetchpriority . Support: `loading` Chrome 77 / Firefox 75 / Safari 15.4; `fetchpriority` Chrome 101 / Firefox 132 / Safari 17.2.
- Fit: the waterfall as a stack of bars is a chart (gold bans bars and chart labels); instead show a phone where the hero photo arrives 1 s late, a seconds meter that steps. Prop: a queue of people at a door, the hero image last in line.
- Weakness: needs a timing number from a real measure that we do not have yet; a made-up delay would break the fact rule.

**W25-5: the carousel flies past photos (scroll-snap-stop: always)**
- Hook: "One flick, five photos skipped." Tension: the carousel has snap points, and a fast swipe still skips them (follow-up to showreel-33-carousel).
- Learn: `scroll-snap-stop: always` on each photo makes a swipe stop at every one.
- Fact 1: `scroll-snap-stop` defines whether the scroll container may "pass over" snap positions; `normal` can pass through, `always` stops. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-snap-stop
- Fact 2: support: Chrome 75, Firefox 103, Safari 15 (same page).
- Fit: black look, one phone, a PHOTOS SEEN meter. Weakness: close to showreel-33 (a carousel), so use last.

### Sat 28 Nov
(researched 28 Nov by the web builder; facts read in MDN content source on raw.githubusercontent.com and browser support in browser-compat-data, 28 Nov. Bug type: visible in the first second, not a rule explained in words; E23, rules-web.md 14-15.)

**W28-1 PICK: this menu is cut off by its own card (popover)**
- Hook: "Why does your dropdown get cut off?" Tension: a menu inside a card with `overflow: hidden` is sliced at the card edge; no z-index fixes it.
- Learn: `<div popover>` plus `<button popovertarget>`: the open menu goes to the top layer and ignores the parent's `overflow`.
- Fact 1: open popovers "appear above all other elements in the top layer, and won't be influenced by parent elements' position or overflow styling". https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover
- Fact 2: support (browser-compat-data, api.HTMLElement.popover): Chrome 114, Firefox 125, Safari 17 (same page, "Browser compatibility").
- Fit: black look, KM.split: BROKEN card slices the menu at its edge (items 3-4 missing, a hard line through the text), FIXED card shows all 4 items. A number counts ITEMS SHOWN 2 of 4 -> 4 of 4. Prop: a sliced menu like a bread loaf cut at the card edge.
- Why pick: the bug is a cut-off menu, visible on mute in frame 0, no explanation needed; all engines; new topic type (a clipped layer) after six tap/scroll/form fixes.

**W28-2 PICK: the toast snaps in and vanishes (@starting-style)**
- Hook: "Why does your popup just appear?" Tension: a CSS transition does nothing on an element's first style, or when `display` changes from none, so the popup blinks in with no motion.
- Learn: `@starting-style { opacity: 0; transform: translateY(12px) }` gives the transition a start; the popup eases in.
- Fact 1: transitions "are by default not triggered on an element's initial style update, or when its display type changes from none"; `@starting-style` provides the starting values. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@starting-style
- Fact 2: support: Chrome 117, Firefox 129, Safari 17.5 (css.at-rules.starting-style).
- Fit: BEFORE pane pops in at full strength in one frame (a hard flash), AFTER pane rises and fades over 0.4 s. Motion is the point (rule 11), like the wiggle family. Weakness: a pop-in is only a few frames; the demo repeats the popup 3 times to count POP-INS 3.

**W28-3: the image loads and shoves the text down (aspect-ratio)**
- Hook: "Why does the button jump when the photo loads?" Tension: an image with no reserved space is 0 px tall until it arrives, then pushes everything down.
- Learn: `img { aspect-ratio: 16 / 9; width: 100%; }` reserves the space before the photo loads.
- Fact 1: `aspect-ratio` "allows you to define the desired width-to-height ratio of an element's box". https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/aspect-ratio
- Fact 2: support: Chrome 88, Firefox 89, Safari 15 (same page).
- Fit: KM.split is built for exactly this (study clip scripts/explainer/demo/split.html), so the risk is a copy of the study clip's look; use a feed card, not the study clip's photo. Weakness: close to fontswap / form shift reels (layout shift again).

**W28-4: back to top teleports (scroll-behavior: smooth)**
- Hook: "Why does Back to top teleport?" Tension: an anchor or Back-to-top link jumps in one frame, the eye loses where it is.
- Learn: `html { scroll-behavior: smooth; }` glides to the target.
- Fact 1: `smooth` scrolls "in a smooth fashion using a user-agent-defined easing function over a user-agent-defined period of time"; the default `auto` scrolls instantly. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-behavior
- Fact 2: support: Chrome 61, Firefox 36, Safari 15.4 (same page).
- Fit: a long list on the one phone, a POSITION meter that jumps 0 to 100 in one frame vs a glide. Weakness: anchor-link reel (showreel-25-anchor) is close; and the user's own prefers-reduced-motion should be named in the caption.

**W28-5: four accordion rows open and push the page away (details name)**
- Hook: "Why does your FAQ push everything off screen?" Tension: every open `<details>` stays open and the page grows under the thumb.
- Learn: give the rows the same `name`: `<details name="faq">`; opening one closes the others, no JavaScript.
- Fact 1: "give multiple `<details>` elements the same `name` value to group them. Only one of the grouped `<details>` elements can be open at a time". https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details
- Fact 2: support: Chrome 120, Firefox 130, Safari 17.2 (html.elements.details.name).
- Fit: KM.split with an OPEN ROWS counter 4 -> 1. Weakness: showreel-31-menus already did an accordion row (grid-template-rows), so the topic is an accordion again.

**KEEP W27-2 (leftover, re-read 28 Nov): the hidden page behind the popup still takes taps (inert)**
- Facts as in the Thu 27 Nov entry. Support row re-read 28 Nov: `inert` is Chrome 102, Firefox 112, Safari 15.5 (browser-compat-data, api.HTMLElement.inert; the attribute row follows it). MDN text unchanged: inert content cannot be clicked or focused, a modal `<dialog>` from `showModal()` escapes inertness.
- Same weakness as before: the keyboard focus dot is faint on a phone; backup only.

### Wed 26 Nov
**W26-1 PICK: CSS can select a parent (:has)**
- Hook: "CSS can't select a parent. It can." Tension: a 20-year-old rule that stopped being true.
- Learn: `.card:has(input:checked) { ... }` styles the card when its checkbox is on, no JS class toggling.
- Fact 1: `:has()` "represents an element if any of the relative selectors ... match", a way of selecting a parent. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:has
- Fact 2: support: Chrome 105, Firefox 121, Safari 15.4 (same page).
- Fit: black look, a list of option cards (plans, toppings) as the hero; ticking the box lights the whole card mint; a JS counter on a code card drops to 0 lines. Prop: a family tree where the child is tapped and the parent lights.
- Why pick: strongest "myth that changed" of the 15, big visible result, one line of code.
- re-checked 26 Nov: same (MDN :has() page read 26 Nov: Baseline widely available since Dec 2023; "selecting a parent element" wording unchanged).

**W26-2 PICK: will-change makes it faster (it does not)**
- Hook: "This one line makes every animation faster. Everyone believes it." Tension: MDN says the opposite for the common use.
- Learn: do not put `will-change` in the stylesheet "just in case"; use it as a last resort for a problem you measured, and remove it after.
- Fact 1: "Use the will-change property as a last resort ... Don't use it to anticipate performance problems." https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change
- Fact 2: in a stylesheet it keeps the browser's optimizations "for a much longer time"; excessive use "will result in excessive" memory use (same page, "Usage notes").
- Fit: black look; the hero is a phone with ten cards, each one with a small weight tag that grows as `will-change` is added. No memory number on screen unless measured; show the words, not a made-up MB. Prop: a backpack that gets heavier with each "just in case" item.
- Why pick: a real surprise (a performance tip that backfires), and the fix is to delete a line.
- re-checked 26 Nov: same (MDN will-change page read 26 Nov: Baseline widely available since Jan 2020; "last resort" guidance unchanged).

**W26-3: a menu with no JavaScript (popover)**
- Hook: "This menu closes when you tap outside. There is no JavaScript." Tension: light dismiss and Esc are free.
- Learn: `<button popovertarget="m">` and `<div popover id="m">`: open, outside tap and Esc all work.
- Fact 1: `auto` popovers can be "light dismissed" by clicking outside, opening another popover, or Esc. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover
- Fact 2: when shown, focus order is updated so the popover is next in the tab sequence (https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using). Support: check browser-compat-data `html.global_attributes.popover` the morning of the build (the file was not read tonight).
- Fit: black look, one phone, a TAP-OUTSIDE meter. Weakness: support not confirmed tonight, so lower.

**W26-4: the tap ring that nobody wants (:focus-visible)**
- Hook: "Delete the focus ring and you lock out half your users." Tension: the common "outline: none" fix.
- Learn: `:focus-visible` shows the ring for keyboard use and hides it for taps.
- Fact 1: browsers no longer draw a ring on every focus; for example, clicking a button with a pointer generally does not show focus. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:focus-visible
- Fact 2: support: Chrome 86, Firefox 85, Safari 15.4 (same page).
- Fit: black look. Weakness: a phone viewer has no keyboard, so the bug is invisible at phone size (see owner-feedback 21 Nov, optical-centre: never build on something the viewer must feel). Lowest rank.

**W26-5: one line recolours every checkbox (accent-color)**
- Hook: "These checkboxes are native. Why are they purple?" Tension: you do not need a custom checkbox.
- Learn: `accent-color: #5fe3c0` on a form or `:root`.
- Fact 1: `accent-color` sets the accent colour for controls generated by some elements, such as a checkbox. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/accent-color
- Fact 2: support: Chrome 93, Firefox 92, Safari 15.4 for the value, 26.2 for the property in this record (browser-compat-data shows two rows; re-read before use).
- Fit: black look, a settings list with toggles turning mint. Weakness: pretty, but no tension and little to teach.

### Thu 27 Nov
**W27-1 PICK: a scroll progress bar with no JavaScript (animation-timeline: scroll())**
- Hook: "This progress bar has no scroll listener." Tension: the bar follows the page, and no code runs on scroll.
- Learn: `animation-timeline: scroll()` ties a CSS animation to the scroll position instead of to time.
- Fact 1: `animation-timeline` sets the timeline that controls a CSS animation; `scroll()` is an anonymous scroll-progress timeline. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline
- Fact 2: support: Chrome 115, Firefox 159, Safari 26 (same page).
- Fit: black look, one phone with a long article scrolling, the bar on top filling in mint; a SCROLL EVENTS counter stays at 0. Prop: a thermometer along the screen edge. Not a copy of tabwiggle: here the motion is the point and the scroll drives the whole reel.
- Why pick: great motion for a video, a real number (0 listeners), all three engines.
- re-checked 27 Nov: same (browser-compat-data: Chrome 115, Firefox 159, Safari 26; MDN page reachable).

**W27-2 PICK: the hidden page behind the popup still takes taps (inert)**
- Hook: "The popup is open. You can still tab into the page behind it." Tension: showreel-13-popup fixed the scroll, not the focus.
- Learn: `<main inert>` while the popup is open: nothing behind can be focused or clicked.
- Fact 1: `inert` makes an element and its descendants non-focusable and non-clickable, links, buttons and form controls included. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert
- Fact 2: a modal `<dialog>` opened with `showModal()` escapes inertness (same page). Support: re-read `html.global_attributes.inert` before building (not read tonight).
- Fit: black look; a phone with a popup and a focus dot that jumps behind it. Weakness: needs a keyboard/screen reader view, which is faint on a phone; second pick only.
- re-checked 27 Nov: not changed in the text; support row of `inert` not re-read (browser-compat-data path not reachable from the session), so W27-2 stays a backup.

**W27-3: Hindi words hyphenate in Chrome only (hyphens: auto and lang)**
- Hook: "Why does your text break words in half in one browser and not another?" Tension: `hyphens: auto` does nothing without `lang`.
- Learn: add `lang="en"` (or `hi`) to `<html>` and `hyphens: auto` on the text.
- Fact 1: "Browsers will only hyphenate if [the lang] attribute is present and the appropriate hyphenation dictionary is available." https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens
- Fact 2: support per language (browser-compat-data): Hindi hyphenation Chrome 87, not Safari or Firefox; English Chrome 55, Firefox 6, Safari 5.1. Same page.
- Fit: black look, a narrow card with a long word. India angle: Hindi works only in Chrome. Weakness: a long-word overflow reel already exists (showreel-23-sideways).

**W27-4: a long page that scrolls like a short one (content-visibility: auto)**
- Hook: "Your long page is slow to open. One line skips the part you cannot see." Tension: the browser lays out everything, even below the screen.
- Learn: `section { content-visibility: auto; contain-intrinsic-size: auto 500px; }`.
- Fact 1: `content-visibility` lets the browser skip rendering work for off-screen elements until needed. https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content-visibility
- Fact 2: support: Chrome 85, Firefox 125, Safari 18 (`auto` value in Safari 26; same page). MDN pairs it with `contain-intrinsic-size` so the scrollbar does not jump.
- Fit: a long feed with a "RENDERED" meter that counts only what is on screen. Weakness: no honest speed number without a measurement; use a count of boxes, not milliseconds.

**W27-5: animate a menu to height: auto (interpolate-size)**
- Hook: "You can't animate to height: auto. Until now." Tension: a 15-year-old impossibility.
- Learn: `:root { interpolate-size: allow-keywords; }` then `transition: height .3s`.
- Fact 1: `allow-keywords` enables interpolation between a length and an intrinsic size such as `auto` (not between two intrinsic sizes). https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size
- Fact 2: support: Chrome 129 only; Firefox no; Safari "preview" (same page). A reel must say "Chrome" on screen. Lowest rank for a mixed audience; showreel-35-list already taught the grid-rows trick.

## TECH (25 Nov skipped: storage-gap is built)

**STALE (owner, 25 Nov 2026): every tech option below (T26-1 to T27-5) is marked stale: older facts and phone-heavy. Do not pick from it.** The daily tech
research pulls fresh news (last 7 days, primary sources, each option names its date; rules-tech.md N1-N4) and tomorrow's pick comes from that.

Every tech fact below is read on the maker's own page tonight. Brands may be named as text (rules-tech.md).

### Mon 30 Nov (tech)
Researched 30 Nov 2026 (builder on the other account). No maker newsroom opened from this container (Samsung, Google, Apple, Bluetooth SIG, standards bodies: proxy 403 or no DNS); only developer.android.com is reachable. The Inputs session (30 Nov, NO SKIP DAYS) allowed an evergreen how-it-works topic whose facts sit on a reachable primary page; N1 (news in the last 7 days) is not met today and said so in the review file.
**T30-1 PICK: your phone measures how far the router is with no GPS (Android Wi-Fi RTT)** (evergreen, page read 30 Nov 2026)
- Hook: "Your phone knows how far your router is." Tension: indoors, with no GPS, a clock does the work.
- Fact 1: Wi-Fi RTT "calculates the distance between two devices by measuring the time a packet takes to make a round trip between the devices and multiplying that time by the speed of light"; three or more access points: "typically accurate within 1-2 meters". https://developer.android.com/develop/connectivity/wifi/wifi-rtt
- Fact 2: "The requesting device doesn't need to connect to the access points"; only the requesting device can determine the distance; needs IEEE 802.11-2016 FTM on both phone and access point, Android 9 (API 28)+, location services on (same page).
- Fit: 2.5D map: ping, reply, timer, three routers, no login, 1-2 m; opens on a phone and a router with a ping. Not posted before.

### Sat 28 Nov (tech)
Researched 28 Nov 2026 (Sonnet builder). The last-7-days pool is thin: only Samsung's and Google's own feeds (news.samsung.com/global/feed, blog.google/rss) opened from this container, so every option below is read in the maker's feed text (title, date, body). Apple's feed stopped at 19 Nov; Bluetooth SIG's newest post is 5 Nov; other maker hosts are blocked here. Yesterday (27 Nov) was AI / chatbots, laptop, xray: so no AI option leads, and format must not be xray today. One phone option in the list: none.
**T28-1 PICK: a lost tag can be found with no phone near it: the relay chain (Galaxy SmartTag3, Galaxy Find Network)**
- Date and note: (Samsung Newsroom, 23 Nov 2026) KEEP-candidate, process topic: a signal that hops through steps nobody sees
- Hook: "Can a tag with no internet be found?" Tension: the tag has no SIM and no GPS, yet the owner sees it on a map.
- Learn: the tag only sends short Bluetooth signals; any nearby Galaxy device that has offline finding on picks one up and passes it on; the owner opens the map. The location is encrypted so only the owner can read it.
- Fact 1: "Nearby Galaxy devices that have enabled offline finding detect BLE signals periodically transmitted by the tag and relay them to SmartThings servers. More than 900 million participating Galaxy devices worldwide form the Galaxy Find Network." https://news.samsung.com/global/the-technology-behind-more-precise-finding-with-galaxy-smarttag3-and-smartthings (23 Nov 2026)
- Fact 2: "Location information is encrypted using a unique private key for each device. Only the tag's owner can access its location — Samsung account servers and the devices that relay the signals cannot view this information." Location History keeps up to seven days (same page).
- Fit: 2.5D map: tag (hub) -> a passing device -> servers -> owner's map; panels 1-3 words; the opening is real life (a map app showing a tag dot "Last seen"). Not a phone topic. Not a repeat of the held tag-sounding reel (that was Channel Sounding distance; this is the relay). Say "Samsung's Galaxy SmartTag3"; no comparison with other trackers.
**T28-2: how a screen draws 1,100 pictures a second (Samsung Odyssey G6)**
- Date and note: (23 Nov 2026) T26N-2, re-read 28 Nov: same
- Hook: "How many pictures can a screen draw in one second?"
- Learn: a 1,100 Hz screen redraws every 0.9 ms; Dual Mode trades resolution for speed.
- Weakness: close to the screen-120hz reel, a gaming niche.
- Fact 1: 27-inch G60H, "world's first gaming monitor to support a refresh rate of up to 1,100Hz in HD"; Dual Mode HD up to 1,100Hz or QHD (2,560 x 1,440) up to 600Hz; 1ms GtG. https://news.samsung.com/global/samsung-launches-odyssey-g6-the-worlds-first-1100hz-gaming-monitor
- Fact 2: Odyssey Clear Motion reduces motion blur; DisplayPort 2.1 and two HDMI 2.1; availability and price vary by market; macOS does not support Dual Mode or 600Hz. Maths (ours): 1,100 Hz is one picture every 0.91 ms.
- Maths (ours, 29 Nov): 60 Hz is one picture every 16.7 ms; 1,100 / 60 = 18.3, about 18 times as many pictures. The redraw meter in the reel ticks one picture every 0.6 s against 0.91 ms: 0.6 / 0.000909 = 660 times slower (label SLOW-MO 660X).
- Fit: GPU -> cable -> panel steps; weak: close to the screen-120hz reel (17 Nov), a gaming niche.
**T28-3: Search can now read your Wallet and Drive when you opt in (Google Search Personal Intelligence)**
- Date and note: (Google blog, 23 Nov 2026) AI-adjacent: weak after yesterday
- Hook: "Your Google Search can now read your own files, if you let it."
- Learn: opt-in links of Wallet, Drive and the Gemini app to Search's AI Mode.
- Weakness: AI-adjacent after yesterday's AI reel; page body blocked here.
- Fact 1: users can "securely opt in" to connect Google Wallet, Drive and the Gemini app to Personal Intelligence in AI Mode. https://blog.google/products-and-platforms/products/search/google-search-personal-intelligence-apps/ Only the feed summary was read; the page body is blocked here, so re-read before use.
**T28-4: a hard test for AI answers (Humanity's First Exam, Google DeepMind and Kaggle)**
- Date and note: (24 Nov 2026) AI, weak after yesterday
- Hook: "Google built an exam AI answers can fail."
- Learn: a benchmark and hackathon to test how reliable chatbots are.
- Weakness: nothing a viewer can picture; AI again.
- Fact 1: "a Kaggle hackathon to test LLM reliability across 544 prompts" (feed summary only). https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/ Nothing a viewer can picture; lowest rank.
**T28-5: Google Photos holiday updates (five new tools)**
- Date and note: (23 Nov 2026) software, no gadget
- Hook: "Five new tricks for your holiday photos."
- Learn: Gemini for video tasks, people filters on shared albums.
- Weakness: software menu changes, no gadget, no mechanism to draw.
- Fact 1: five updates: Gemini for video tasks and filtering shared albums by people (feed summary only). https://blog.google/products-and-platforms/products/photos/google-photo-tools-holiday-season-2026/ No mechanism to draw; lowest rank.

### FRESH, researched 26 Nov 2026 (news from 19-25 Nov, primary pages read 26 Nov; all global; N1-N4)
Only one phone-category option (T26N-5) and battery cycles (25 Nov, a phone) was yesterday, so it is the weakest.
**T26N-1 PICK your tag can now tell which way your keys are, from 60 m (Galaxy SmartTag3, Bluetooth 6.0 Channel Sounding)** (news 23 Nov 2026)
- Hook: "Old trackers say 'near'. This one points." Tension: the same Bluetooth, a new way to measure distance.
- Learn: Bluetooth 6.0 Channel Sounding measures phase and time of flight across many channels instead of signal strength, so the tag can show direction and distance from up to about 60 m (UWB takes over for finer finding within 20 m).
- Fact 1: Compass View "extends the maximum finding range to approximately three times that of its predecessor"; Channel Sounding "measures changes in radio wave phase and time of flight across multiple channels to calculate distance more precisely", conventional BLE uses RSSI. https://news.samsung.com/global/the-technology-behind-more-precise-finding-with-galaxy-smarttag3-and-smartthings (23 Nov 2026)
- Fact 2: tag weighs 9.15 g, about 33% lighter and 35% smaller by volume than its predecessor, battery up to 550 days standard, 790 in Power Saving Mode (same page). Also Location History keeps 7 days; Galaxy Find Network of more than 900 million devices.
- Fit: colour world: a purple tag on a dark floor, glowing rings that tighten and a compass needle, a 3D number 60 m counting up on the spoken word; cables are not needed, the rings are the picture. Not a phone topic.
- Why pick: an accessory with a real mechanism change (RSSI to phase and time), a big number, and a picture (rings, compass) that does the explaining. Say "Samsung's SmartTag3"; no winner/loser versus other trackers.
**T26N-2 the first 1,100 Hz monitor (Samsung Odyssey G6)** (news 23 Nov 2026)
- Hook: "A new screen draws 1,100 pictures every second." Tension: how fast is fast enough.
- Fact 1: 27-inch Odyssey G6 (G60H), "world's first gaming monitor to support a refresh rate of up to 1,100Hz in HD"; Dual Mode: HD up to 1,100Hz or QHD (2,560 x 1,440) up to 600Hz; 1ms GtG. https://news.samsung.com/global/samsung-launches-odyssey-g6-the-worlds-first-1100hz-gaming-monitor
- Fact 2: Odyssey Clear Motion reduces motion blur; availability and price vary by market (same page). Maths: 1,100 Hz is one picture every 0.91 ms (ours, say "about 0.9 ms").
- Fit: a giant 3D number 1100 and a ruler of frames; close to screen-120hz (posted 17 Nov), so lower rank.
**T26N-3 Google plans data-center racks in space (Project Suncatcher, Blue Origin)** (news 19 Nov 2026)
- Hook: "Google is planning to launch AI computers into orbit." Tension: why put a data center above the sky.
- Fact 1: Blue Origin's New Glenn will deploy satellites, "each with roughly the capacity of a data center rack", into sun-synchronous orbit, targeted for Q1 2029. https://blog.google/innovation-and-ai/models-and-research/google-research/blue-origin-project-suncatcher-partnership/ (19 Nov 2026)
- Fact 2: the goal is to "scale AI infrastructure in space by tapping into the abundant solar power in orbit" (same page). It is a long-term moonshot: say "plans", never "will".
- Fit: racks drifting over a dark curved floor, a sun rim light; weakness: far from a purchase; the viewer cannot act on it.
**T26N-4 smart glasses go on sale 10 Dec (Samsung intelligent eyewear)** (announced 12 Nov, 14 days old: borderline, not in the 7-day window)
- Fact 1: release in the US and South Korea on Dec. 10, pre-orders open, 30 designs with Gentle Monster and Warby Parker, about 41 g, Gemini built in. https://news.samsung.com/global/samsung-announces-december-release-for-intelligent-eyewear-bringing-a-smarter-way-to-see-the-world
- Weakness: older than 7 days; only the release date is the news.
**T26N-5 One UI 9.5 beta opens (Samsung, phone)** (18 Nov, 8 days: borderline)
- Fact 1: beta open to Galaxy S26 series users in select markets including Germany, India, Korea, Poland, the UK and the U.S.; new camera controls. https://news.samsung.com/global/samsung-begins-one-ui-9-5-beta-program
- Weakness: software menu changes, a phone, and nothing a stranger can picture. Lowest rank.

### Thu 26 Nov
**[STALE] T26-1 PICK your phone battery has a number of lives (500 vs 1000 cycles)**
- Hook: "Your battery is rated for 500 charges. On newer phones, double." Tension: a number that changed.
- Learn: what a "complete charge cycle" is, and that an 80% capacity rating is a design target, not a deadline.
- Fact 1: iPhone 14 and earlier batteries "are designed to retain 80 percent of their original capacity at 500 complete charge cycles under ideal conditions". https://support.apple.com/en-us/101575
- Fact 2: iPhone 15 models "are designed to retain 80 percent of their original capacity at 1000 complete charge cycles under ideal conditions" (same page; the page names only 15 models, so do not say 16 or 17 without re-reading).
- Fit with the ai-memory gold: the x-ray phone, the battery cell lit amber, one huge number that changes on the spoken word (500 to 1000), cyan on the payoff. Not a copy: a cell and a charge counter, not a memory board.
- Prop: a battery cell with a tally scratched into it, 500 marks then 1000.
- Not a repeat: charge-80, heat-battery and drain-zero covered habits; this is the rated lifespan.

**[STALE] T26-2 PICK your phone can measure how far the router is (Wi-Fi ranging, RTT)**
- Hook: "Your phone can measure the distance to your router, with no GPS." Tension: indoor position without satellites.
- Learn: with Wi-Fi RTT a phone times the round trip of a signal to three or more access points and works out where it is, within about 1-2 m, without joining those networks.
- Fact 1: "The result is typically accurate within 1-2 meters" when you measure three or more access points. https://developer.android.com/develop/connectivity/wifi/wifi-rtt
- Fact 2: the phone "doesn't need to connect to the access points to measure distance" (same page). Say "Android phones with the feature and routers that support it"; it is not on every phone or router.
- Fit: dark room, a phone hero, three routers as small lit towers, rings that tighten on the spoken number. Prop: three rings meeting at one dot, the phone.
- Why pick: nothing like it was posted; real 3D props (rings in space) suit the gold look.

**[STALE] T26-3 the phone that measures to 10 cm (ultra-wideband)**
- Hook: "Your phone can tell which way you are standing to 10 centimetres." Tension: the precision number.
- Learn: UWB is a radio for ranging between devices, much finer than Bluetooth.
- Fact 1: UWB is "a radio technology focused on precise ranging (measuring the location to an accuracy of 10 cm) between devices". https://developer.android.com/develop/connectivity/uwb
- Fact 2: its bandwidth is greater than 500 MHz (or over 20% fractional bandwidth) (same page). Make the claim about Android's UWB API only; no iPhone claim from this page.
- Fit: two phones facing, a cone of rings between them. Weakness: the second fact is a spec the viewer will not feel.

**[STALE] T26-4 why your Android notification arrives late (Doze)**
- Hook: "Your phone delays your messages on purpose." Tension: it is a design choice, not a bug.
- Learn: while a phone sits still, unplugged, with the screen off, Android bunches network, jobs and syncs into rare windows; messages sent with the right push priority can come through.
- Fact 1: in Doze the system "prevents apps from accessing the network and defers their jobs, syncs, and standard alarms". https://developer.android.com/training/monitoring-device-state/doze-standby
- Fact 2: it runs pending work in a "maintenance window", and "over time" schedules them less often (same page).
- Fit: the phone on a night table, a window of light opening now and then. Weakness: the fix is for app makers; the viewer's fix (battery settings per app) must be checked on the maker's page that morning.

**[STALE] T26-5 Android ranks your apps (App Standby Buckets)**
- Hook: "Your phone has put every app in a bucket. Yours may be in the worst one." Tension: a hidden ranking.
- Learn: apps you open rarely get fewer background jobs and alarms, but only while the phone is on battery.
- Fact 1: the bucket "determines how frequently the app's jobs run and how often the app can trigger alarms". https://developer.android.com/topic/performance/appstandby
- Fact 2: the limits "apply only while the device is on battery power", and each maker may set its own rules (same page).
- Fit: buckets as lit glass jars. Weakness: the viewer cannot see their own bucket, so there is nothing to act on; lowest rank.

### Fri 27 Nov
**[STALE] T27-1 PICK the switch almost nobody should turn on (Lockdown Mode)**
- Hook: "Apple built a mode that breaks your phone on purpose." Tension: protection that removes features.
- Learn: what Lockdown Mode turns off, and that it is for the very few people who may be targeted.
- Fact 1: "an optional, extreme protection that's designed for the very few individuals who, because of who they are or what they do, might be personally targeted". https://support.apple.com/en-us/105120
- Fact 2: incoming FaceTime calls are blocked unless you have called that person in the past 30 days, and configuration profiles can't be installed (same page).
- Fit: a phone in a vault of dark glass, a list of switches turning off one by one on the spoken word; cyan on "calls and SOS still work". Prop: a phone behind bank-vault doors.
- Why pick: a surprise with a purpose (most people should not use it), safe, factual; keep the tone calm, no fear.

**[STALE] T27-2 PICK your earbuds have a new codec (LE Audio, LC3)**
- Hook: "Your earbuds' audio codec is about to change." Tension: the codec every pair uses is being replaced; say only what the page says (LC3 replaces SBC).
- Learn: Bluetooth LE Audio brings LC3, broadcast audio (one source, many listeners) and better mic quality.
- Fact 1: "LC3 ... replaces the SBC codec used for A2DP (media) and mSBC in HFP (voice). LC3 is more efficient, reconfigurable, and higher quality." https://developer.android.com/develop/connectivity/bluetooth/ble-audio/overview
- Fact 2: with BLE Audio, input and output sampling can reach 32 kHz on headsets using microphones, where Bluetooth classic lowers audio quality (same page); Broadcast Audio lets users broadcast to friends and family or join public broadcasts.
- Fit: a pair of earbuds as the lit hero, sound rings; a huge number 32 kHz.

**[STALE] T27-3 that battery claim is a recipe (Apple Watch Ultra 4, over 2 days)**
- Hook: "'Over 2 days' on a watch means 630 time checks." Tension: the claim has a script.
- Learn: how to read a battery claim: the test list is on the maker's page.
- Fact 1: "Over 2 days (up to 50 hours)"; the test includes 630 time checks, 190 notifications, 30 minutes of app use, two 60-minute workouts, 12 hours of sleep tracking. https://www.apple.com/watch/battery/
- Fact 2: "Over 3 days (up to 84 hours) in Low Power Mode" with 1100 time checks and 330 notifications (same page); charging "about 45 minutes to 80%".
- Fit: a watch hero, the counters ticking on the spoken number. Weakness: same format as showreel-tech-phone-claim (22 hours); use only if the audit asks for a wearable.

**[STALE] T27-4 earbuds that are also a hearing test (AirPods Pro 3)**
- Hook: "Your earbuds can run a hearing test at home." Tension: a gadget crossing into health.
- Learn: what the feature is for (mild to moderate hearing loss) and where it is available.
- Fact 1: users can take a "scientifically validated Hearing Test" and use a Hearing Aid feature for "mild to moderate hearing loss". https://www.apple.com/airpods-pro/
- Fact 2: up to 8 hours of listening time with Active Noise Cancellation on a single charge (same page). Check the footnotes about countries before saying "available in India" (not read tonight).
- Fit: earbuds in a dark room with a waveform. Weakness: the feature varies by country and the page is marketing; a diplomatic framing is needed (rules-tech.md).

**[STALE] T27-5 why you must touch the pay terminal (NFC range)**
- Hook: "Tap to pay is not wireless. It is 4 centimetres." Tension: the "wireless" you have to touch.
- Learn: NFC needs about 4 cm or less, which is why a case or a wallet in between can stop it.
- Fact 1: "NFC is a set of short-range wireless technologies, typically requiring a distance of 4 cm or less to initiate a connection". https://developer.android.com/develop/connectivity/nfc
- Fact 2: NFC lets you share small payloads of data between a tag and a device, or between two devices (same page). Thin; add a second primary source (an Apple or terminal maker page) before building.
- Fit: a phone and a card terminal with a 4 cm ruler of light. Weakness: showreel-tech-applepay-number covers tap to pay, so it is close to a repeat.

## Picks in one line each
| Day | Channel | Pick 1 | Pick 2 |
|---|---|---|---|
| 25 Nov | web | W25-1 field-sizing: one visible bug, one line, a counter that goes to 0 | W25-2 :user-invalid: the form is red in frame 0 |
| 26 Nov | web | W26-1 :has: a myth that changed, a big visible result | W26-2 will-change: a tip that backfires |
| 27 Nov | web | W27-1 animation-timeline: great motion, all engines | W27-2 inert: a bug behind the popup (weaker on a phone) |
| 26 Nov | tech | STALE: T26-1 battery cycles: a number that doubled, fits the x-ray phone | T26-2 Wi-Fi ranging: new to the channel, 3D rings |
| 27 Nov | tech | T27-1 Lockdown Mode: surprise with a purpose, safe | T27-2 LE Audio codec: a real change on screen, re-word the hook |

## Open checks before a build (do these the morning of the build, they take a minute)
- Re-read the two URLs of the picked option; if a line changed, use the new wording.
- Web W26-3 (popover) and W27-2 (inert): re-read the support row in browser-compat-data before using.
- Tech T27-4 and T27-3 depend on pages that change with each new model; read the footnotes the same morning.
