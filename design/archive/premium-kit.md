# Premium kit (scripts/kit/premium.js)

Client, 9 Dec 2026 evening, after three reworked reels: details moved too fast to notice, edges were not clean, and some objects looked placed for no reason. The rules for this are in design/archive/builder-brief.md ("LEGIBLE MOTION AND CLEAN EDGES") and design/archive/critic.md 0d. Rules alone kept failing because each builder hand-made the craft again. This kit gives every reel the same polished base, on all three channels.

Demo: scripts/explainer/kit-demo.html (config kit-demo.json; a hidden sample, never posted), on a channel preset (`?preset=tech`, `web-dark`, `web-light`, `c3`). Sheet with all four presets and 1:1 crops at 1080: review/kit/premium-kit.stills.jpg.

**Start every scene with `PK.preset(channel, look)` (section 6).**

## How to use it
- The kit is inlined like the other kits. Put `/*premium:begin*/` and `/*premium:end*/` in the scene's main script, before your code, then run `node scripts/channel3/kit-inline.mjs <scene.html>`. `npm run check` fails on a stale copy.
- New reels get it automatically. `node scripts/starter.mjs web|c3|tech <slug>` adds the block. For Turns Out, `build.mjs` adds it when the concept uses `PK.`.
- The kit needs no other kit. When the web motion kit (KM) is present, it also writes soft sound cues (a swish on entry, a tick on landing).
- Register everything in `anchors()`. Call `PK.reset(dur)` first and `PK.publish()` last. `PK.publish` calls `KM.publish` and then merges the kit's transitions, so `window.TRANSITIONS` is never overwritten. This fixes the known KM.publish bug. Then call `PK.apply(t)` at the END of `seek(t)`.
- The kit owns transform, opacity, filter and clip-path of every element it drives. If you need your own transform, wrap the element in a holder and move the holder.
- It is seek-safe. Every frame is a pure function of t: no Date.now, no requestAnimationFrame, no random. Any seek order gives the same picture (checked at 1080). Calling `anchors()` again removes the rings, arrows and labels the kit made last time.
- Coordinates are css px of the 540 x 960 frame; the render draws at 1080, so 1 css px = 2 px.

## 1. Materials and edges
| call | what |
|---|---|
| `PK.paint(el, kind, o)` / `PK.surface(kind, o)` (CSS text) | `kind`: `glass`, `metal` (o.tone silver / dark / warm), `plastic` (o.color), `paper`, `screen`. Each has a 1 px inner top highlight, a 1 css px rim (2 px at 1080), a 2-layer shadow (contact + ambient; `o.lift` 0-1, `o.flat` for no shadow), and its radius `o.r` |
| `PK.R` | radii: xs 6, s 10, m 16, l 24, xl 36. Use one per object; inner parts take the next size down |
| `PK.svgSurface(kind, { x, y, w, h, r, stroke })` | the same look in SVG (gradient, rim stroke 1.25 css, top highlight, two drop shadows) |
| `PK.shadow({ lift, alpha })` | the 2-layer shadow on its own |
| `PK.glow(el, { size, color })` | a glow BEHIND an object (a sibling under it), never over text |
| `PK.crisp(el)`, class `pk-crisp` | crisp text: antialiased, geometric precision, no text-shadow or filter |
| `PK.label(html, { size, kind })` | a label pill, 20 css px or more (40 at 1080) |

No CSS blur on any outline. "Soften" in the focus rule means less colour and light, never blur.

## 2. Entrances: every object enters FROM something on screen
Defaults: 0.75 s (the allowed range is 0.6-0.9 s) with the ease `cubic-bezier(.22,.8,.24,1)` (`PK.EASE`), then a hold of 0.8 s.

Options:
- `o.at` (start) or `o.land` (end, e.g. the word's time);
- `o.d`, `o.hold`;
- `o.out` (leave at that time, reversed back into its source) and `o.outD`;
- `o.fast: true` only for camera, cut or loop moves.

Each call returns `{ t0, t1, hold, next, k(t) }`. Chain the next beat at `.next`.

| call | what |
|---|---|
| `PK.growFrom(parent, child, { from: [fx, fy] })` | the child scales out of a point on the parent (fractions of the parent's box; default its centre; `s0` start scale) |
| `PK.unfold(el or [els], { hinge })` | hinged panels opening from edge-on (`left`, `right`, `top`, `bottom`), one after another |
| `PK.slideOutOf(parent, el, { edge })` | out from BEHIND the parent (el outside it, lower z) or from INSIDE it, clipped at the parent's edge; the edge is found automatically |
| `PK.morph(a, b, { r0, r1 })` | a becomes b: b starts on a's box and radius, and a hands over. b's content can use `opacity: var(--pk-c)` to arrive last |
| `PK.drawOn(path, { head })` | a stroke draws itself; an optional SVG head rides the tip |
| `PK.camera(world)`, then `PK.cameraTo(el or {x, y}, { z })` | a smooth push to a new focus (in-out ease, declared in TRANSITIONS); keys play in order |

## 3. Life while holding (subtle; never shimmer)
| call | what |
|---|---|
| `PK.sweep(el, at, { d, alpha, angle })` | one wide soft light band across the object, 0.8 s by default (0.5 s at least). It has no thin bright core, which reads A-B-A at 30 fps. Use one per object, on the word that names it |
| `PK.breathe(el, { from, to, amp, period, glow })` | a 1-2 % scale (or a glow element's light, `glow: true`) over a 2-3 s period, easing in from rest |
| `PK.pulse(el, at, { color })` | one ring that leaves the object's edge over 0.9 s |

## 4. Indicators instead of hands
The client rejected drawn hands twice.

| call | what |
|---|---|
| `PK.turnArrow(knob, deg, { from, gap, color, out })` | a curved arrow draws round the knob while the knob turns by `deg`; the arrow fades at `out`, and the knob keeps its angle |
| `PK.tapRing(el or {x, y}, { at, host })` | a ring closes on the point, its dot fills, then one ring leaves |
| `PK.pointer(target, { text, x, y, out })` | a clean arrow callout: the line draws out of the target, and the label grows out of the line's end. The line stops 5 px short of the label |

## 5. Focus rule
`PK.focus([objects], [[t, [in focus]], ...])`. Group an object with its glow as `[el, glow]`. At most 3 objects are in focus per key; more is flagged. The others dim to 40 % and soften (saturate 0.55, brightness 0.82) over 0.5 s.

## 6. Presets: one frame system per channel (10 Dec 2026)
Client, 9 Dec night: "each element must look premium in combination, not just individually". The composition review of the Thu 10 stills (review/web/showreel-65-lazy.md, review/tech/showreel-tech-ear-note.md, review/c3/showreel-c3-map-heads-up.md) found objects that each passed the kit but clashed: rainbow stripes, three accents, a dark pill on a light ground, five floating chips, a headline edge that matched nothing. A preset fixes the grid, palette, light, type, caption pill, hierarchy and clutter limit once per channel look, so a builder starts every scene from the same coherent frame.

### How to start a reel
```js
// before anchors(): pick the look, wait for its fonts, place the text on the grid
var P = PK.preset('web', 'light', { accent: '#5b3ef0' });   // web 'dark' | 'light'; 'tech'; 'c3'. accent: the reel's hue (web hue rule, tech T6 key)
PK.fontsReady().then(function(){
  PK.place($('hl'), 'headline');                // class pk-t-headline; headline, hero and caption share the preset's axis
  PK.place($('hero'), 'hero', { fit: true });   // the hero at the preset's width
  PK.paint($('card'), 'auto', { lift: .6 });    // no kind = the preset's one material, radius and shadow
  anchors(); seek(0);
});
function anchors(){ PK.reset(DUR); PK.support($('chip')); /* entrances ... */ PK.publish(); }
// caption: <div id="cap" class="pk-cap"><span class="pk-w">said</span><span class="pk-w on">now</span><span class="pk-w off">next</span></div>, then PK.place(cap, 'caption') when its line changes
// before the stills go to the owner chat: window.PK_PROBLEMS must be [] (motion, grid, hierarchy, palette, clutter)
```
The demo (scripts/explainer/kit-demo.html, `?preset=tech` (default), `web-dark`, `web-light`, `c3`) is a full example.

### The API
| call | what |
|---|---|
| `PK.preset(channel, look, o)` | applies one preset and returns it: CSS variables (`--pk-bg`, `--pk-surface`, `--pk-surface2`, `--pk-line`, `--pk-text`, `--pk-text2`, `--pk-acc`, `--pk-alert`, `--pk-f1`, `--pk-f2`, `--pk-r`, `--pk-r-in`, `--pk-r-pill`, `--pk-shadow`), the page ground (lit pool and edge colour; `o.ground: false` keeps the scene's), the type classes and the caption pill, and the Google Fonts link. `o`: `accent`, `alert`, `palette`, `allow` (object colours named in the direction card), `clutter`, `steps` |
| `PK.place(el, band, align, o)` | puts el on the grid in layout px: band `headline`, `support`, `hero`, `caption`; align `center`, `left`, `right` (default: the preset's); `o.w` (% of width), `o.fit` (hero at the preset's width), `o.v` (`top`, `center`, `bottom` in the band). Flags text outside the safe columns and boxes taller than their band |
| `PK.band(name)` | the band's box in css px (and `pct`) |
| `PK.support(el, o)` | a supporting object: at most 30 % of the hero's area, saturation 0.7, a little less light (`o.hero`, `scale`, `from`, `to`). Register it in anchors() after PK.reset and before its entrance |
| `PK.tint(role, a)` | a palette colour at an allowed step, e.g. `PK.tint('accent', .25)` |
| `PK.fontsReady()` | resolves when the preset's fonts are in (4 s at most); measure text after it |
| `PK.audit(o)` | seeks the scene every 0.25 s and scans every visible fill, stroke, text colour, glow and gradient, and counts the chips. Reading `window.PK_PROBLEMS` runs it once per publish |
| classes | `pk-ground`, `pk-surface`, `pk-t-headline`, `pk-t-label`, `pk-t-caption`, `pk-t-micro`, `pk-acc`, `pk-alert`, `pk-dim`, `pk-cap` with `pk-w`, `pk-w on`, `pk-w off` |

With a preset, `PK.surface` / `PK.paint` with kind `'auto'` (or none) give the preset's matte material. Every kind takes the preset's radius and its one shadow recipe, offset away from its light. Plastic defaults to the accent. Glows default to the accent at 25 %. Sweeps take the preset's alpha (0.6 on paper, where 0.26 is invisible). Arrows, rings and pointers take the text colour, and labels take the preset's label type and surface. Without a preset nothing changes, so the reels already built keep their look.

### What PK_PROBLEMS checks with a preset
- **Palette:** a colour passes when it is neutral (chroma 22 of 255 or less: the neutrals are a ramp), when it is the accent or alert within 30 of 441 RGB distance at one of its opacity steps (plus or minus 0.06), or when it is one of them mixed into the ground or surface at a step (plus or minus 0.08). Pastel mixes toward white (#ff8a7a for a #ff5a4e alert) fail. Mark a real product logo or licensed photo `data-pk-free`, and list object colours in `allow`. Canvas pixels are not scanned.
- **Clutter:** at most 2 (`clutter`) floating chips or labels visible at once: `.pk-label` (PK.label, PK.pointer) and every element marked `data-pk-chip`. Mark your own chips.
- **Grid and hierarchy:** the `PK.place` and `PK.support` flags above.
- **Motion:** as before.

### The presets (grid in % of the 1080 x 1920 frame)
Every preset keeps the safe area of premium-standard.md: no text above 12 % or below 82 %, and the right 11 % clear. Where a review asked for a caption lower than 82 % (Turns Out at 89 %), the preset keeps the caption in the safe band and ends the art above it instead, which keeps the review's point (caption off the art).

| | web dark | web light | tech (L2) | Turns Out (v2) |
|---|---|---|---|---|
| from | 9 Dec otp | 65-lazy + composition review | tech-mini-ports (7 Dec) | look v2 C1-C4 + push-door + map review |
| align, margin | centre, 6 % | centre, 6 % | left, 5.6 % | left, 9 % (headline edge = art edge) |
| headline band | 12.5-19.5 | 12.5-19.5 | 13-28.5 | 12.5-24 |
| support band | 20.5-26 | 20.5-26 | 28.5-34 | 24.5-29.5 |
| hero band, width | 27-74, 72 % | 27-74, 72 % | 35-70 (centre 52.5), 78 % | 30-73 (centre 51.5), 82 % |
| caption band | 75.5-81.5 | 75.5-81.5 | 71.5-77 | 75-81 |
| ground, pool | #09090b, #1c1e23 | #efece6, #f7f5f1 | #141414, warm #2c2926 | paper #ece7dd, #f4f0e8 upper left |
| surface, surface2, line | #15171c, #20232a, #31353e | #fbfaf8, #f3efe9, #e3dfd7 | #1f2124, #2b2e32, #55595f | #fbf7ee, #e4ddcf, #d6cfc1 |
| text, text2 | #f4f5f7, #8d929c | #17181c, #6b6e76 | #f2f2f0, #a9acaf | ink #17150f, #5d574b |
| accent (steps) | lime #8be04e (1/.6/.4/.25/.12); per reel by the hue rule | violet #5b3ef0 (1/.6/.35/.2/.1) | amber #f5b450 (1/.6/.4/.25/.12); T6 key per topic | fix cobalt #2348e0 (1/.6/.4/.25/.12) |
| alert (steps) | #ff5f6d (1/.5/.25/.1) | #c0313a (1/.5/.3/.1) | one red #ff5a4e (1/.4/.2) | fault vermilion #d93a22 (1/.5/.25/.1) |
| light | top; contact 0 2 6 .40, ambient 0 24 60 -18 .75 | top; contact 0 1 3 .14, ambient 0 24 48 -12 .18 (23,24,28) | top; contact 0 2 4 .55, ambient 0 26 40 -18 .80 | upper left; contact 2 2 4 .16, ambient 6 18 36 -8 .18 (23,21,15) |
| highlight, sweep | 1 px white .12, .2 | 1 px white .95, .5 | 1 px white .18, .22 | 1 px white .75, .6 |
| radii surface, inner, pill | 24, 14, 14 | 24, 14, 14 | 18, 14, 14 | 24, 16, 28 |
| families | Sora + DM Mono | Sora + DM Mono | Sora + DM Mono | Instrument Serif + Inter Tight |
| headline, label, caption, micro (css px, weight) | 50/800, 22/650, 30/600, 18/500 mono | same | 92/800 (the hook word), 28/600, 32/700, 18/500 mono | 72/400 serif, 24/600, 31/600, 18/500 |
| caption pill | dark rgba(30,32,38,.94), 1 px white .1 edge; current word accent, next words 35 % | light rgba(251,250,248,.92), 1 px #e3dfd7; ink text | dark rgba(20,22,24,.82), top highlight; current word amber | light #fbf7ee, 1 px ink .12; current word underlined cobalt |
| clutter | 2 | 2 | 2 | 2 |

Shadows are x y blur [spread] alpha at lift 0.6 (css px); `lift` scales them. Opacity steps are the only tints allowed for the accent and the alert.

## 7. The finish layer (scripts/kit/finish.js, 11 Dec 2026; premium-standard.md "Floor")
Its own file and markers (finish begin / end, filled by kit-inline.mjs), so the reels built before it, and the frozen lazy3.html, never change.
`node scripts/starter.mjs` puts it in every new scene ON, with a call that runs once the scene is ready and again after setVoice. One API:
- `PF.grade({ channel })`: ONE SVG filter on the frame, all in sRGB: the key light's falloff (a point light, never brighter than the scene drew it), a
  lift of the luminance on grey material only (a chroma mask keeps accents and the fault colour unwashed; the lift fades to 0 at the knee), black point,
  soft S, split tone (cool shadows, warm highlights), saturation. Channel grades: web lift 2.1, tech 0.9, Turns Out 0 (`PF.grades`).
  The mask is the sum of |colour - luminance| over R, G, B: 0.02 or less lifts, 0.08 or more (a tint, an accent) keeps its chroma (web WIGGLES tile: +5 % / 0 %).
  Measured on the starters (11 Dec, 4 stills each): HARMONY H4 web 0.38 -> 0.51 (H5 0.006 -> 0.030, H6 0.07 -> 0.17), tech 0.44 -> 0.64, Turns Out 0.76 -> 0.78.
  The first version reached web 0.64 by lifting tinted cards too (owner chat, 11 Dec: washed); a stronger grey lift (3.4: 0.56) washes the dim caption words.
  So on web the range to 0.60+ comes from light material (Floor F7), not from the grade.
- `PF.rim(els)`: a 1 css px hairline on the side facing the key, a soft inner falloff, a 0.5 css px edge all round and a shadow cast away from the key. DOM only.
- `PF.soften(els, { d, minArea })`: scans the scene (seek every 1/30 s) for elements of 2 %+ of the frame that appear or vanish in one frame and eases
  each over 0.35 s (in-out) with a 12 px rise; a swap (one out, one in on the same frame) stays in place, and a swap that carries text goes out first
  (0.2 s) and in after (0.2 s), so two copies of a word are never on screen together. Visibility is handed back to the scene when a dissolve ends. Needs a
  synchronous seek. `PF.problems()` lists dissolves under 0.25 s apart and anything it could not soften (display toggles).
- `PF.apply(t)` last in seek. Before / after videos: review/baseline/<channel>-before-after.mp4.

## 8. The alive layer (scripts/kit/alive.js, 11 Dec 2026; premium-bar-69.md points 79-81, anchor design/anchor-lazy-v3.md)
Client, 11 Dec: "the detailing is an initial miss; objects moving, changing, edges glowing and things coming alive should be default in all cases", and "start from the level of the web reel we made premium yesterday (65-lazy-v3), never from a state we already covered." So alive is the DEFAULT of a new reel, not a polish pass. The popcorn draft passed POP, DEAD and ELEMENTS and the client still said "object is not flowing in, I see the motion missing": the floor was not a default.
Its own file and markers (alive begin / end, filled by kit-inline.mjs), so reels built before it, the live reels and the frozen lazy3.html never change. `node scripts/starter.mjs` (web, tech, Turns Out) puts the block in every new scene and calls `PA.install()`. Needs the premium kit before it. One API (every frame a pure function of t; register in anchors() after `PK.reset`):
- `PA.alive(el, { source, land, word, until })` is the default for EVERY object (hero, support and prop): the four parts below in one call.
- `PA.flowIn(el, source, { land | at, d, over, s0 })` an entrance that TRAVELS in from something on screen (an element or `{ x, y }`), 0.6-0.9 s, overshoot 6 % of the travel by default (`over`), settles; solid from its first frame of travel. Never a fade or a pop.
- `PA.react(receiver, at, { cause })` the object reacts as the cause reaches it: a 5 % kick and a 22 % light flash that start within 2 frames (0.05 s attack) and settle in 0.6 s.
- `PA.edgeLight(el, at, { color, hold })` a rim light that swells on the object's spoken word (attack 0.12 s, hold 0.3, release 0.5). A 1 css px ring 2 px OUTSIDE the edge plus a soft outer glow: nothing is drawn over the object's text or its own outline. One at a time (F3).
- `PA.idle(el, { from, to, amp, period })` life in every hold: a 2.5 px drift on two periods and a 1.2 % breathe, eased in and out, a different phase per object.
- `PA.problems()` / `window.PA_PROBLEMS`, merged into `window.PK_PROBLEMS` by `PA.install()` (so "PK_PROBLEMS is empty" covers them): an entrance with no source or under 4 % of the frame width of travel (a pop), a hold over 1.5 s with no life on an object, two edge lights at once, a reaction later than 2 frames after its cause. `PA.timeline()` lists every beat.
Rules for the builder: (1) every object the scene draws goes through `PA.alive` (or `flowIn` + `idle` where a part cannot take the rim); (2) `word` is the key word's time from the Scriptwriter's table, so the rim swells within 0.3 s of it; (3) restraint: one rim at a time, no glow over text, the calm and flicker checks still hold; (4) the alive checklist in design/archive/builder-brief.md is ticked before draft 1.
Checks (scripts/qa/alive.py, Output QA lines ALIVE ENTRANCE / HOLD LIFE / REACT; fixture scripts/qa/alive-test.py; kit test scripts/qa/alive-kit-test.mjs): HOLD LIFE = the hero core (x 28-72 %, y 32-64 %) still for over 1.5 s; REACT = the picture changes within 0.3 s of each key word; ENTRANCE is an info line on the pixels (a headline swap or a counter reads as an appearance, so pixels cannot separate a fade from a flow-in) and the strict rule is `PA.problems()`. Calibrated on the popcorn draft #1 (fails HOLD LIFE: still 3.40 s) and 65-lazy-v3's final (passes: 1.07 s). REPORT-ONLY (WARN) for the first 3 reels, then hard: open-items.md "ALIVE checks", review Wed 16 Dec.

## Checks
- After `PK.publish()`, read `window.PK_PROBLEMS` (also `PK.problems()`). It lists:
  - entrances outside 0.6-0.9 s;
  - holds under 0.8 s;
  - a second change on the same element before its hold ends;
  - focus keys with more than 3 objects.
- An empty list is the target. Sweeps, breathing and pulses are allowed during a hold.
- `window.PK_TIMELINE` lists every beat (kind, t0, t1, hold, id) for the direction card and the reviewer.

## Render settings for the clean look
- `"shutter"` 0.1 or less (the fraction of a frame the shutter is open; was 0.25-0.45).
- `"grain"` 1 or less (was 2).
- `"blur"` as today (3 sub-frames).
- The starter writes these into every new web and Turns Out config. For tech, the starter sets the scene's own `SHUT` to 0.1 frame (`0.1 / 30`).
- Posted reels keep their settings.

## Limits
- The kit drives DOM and SVG elements. Turns Out and web scenes are DOM. In the tech three.js scenes, use it for the DOM overlay (labels, callouts, indicators) and its timing and ease (`PK.EASE`, the returned times); canvas objects keep their own drawing.
- `slideOutOf` from behind needs the element to sit under the parent in z-order and to be no taller (or wider) than the parent along the slide, or it shows before it leaves.
- `morph` scales b non-uniformly while it moves. Keep text inside b on `var(--pk-c)` so it arrives after the shape settles.
- Missing something? Add it to the kit (with a line here and in the demo), not to one scene.
