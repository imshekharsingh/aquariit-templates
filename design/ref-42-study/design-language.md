# Ref 42 design language (study session, 12 Dec 2026)

Distilled from design/ref-42-study/moments.md (M01-M62). This is NOT a rule list and changes no gate or rulebook: it is a set of techniques, each
with what it is, why it works, where it is in Ref 42, how we would build it (existing kit piece or MISSING) and how to check it on our MP4 side by
side with the moment. Ids (L1...) are for direction cards to name, per line, which technique a moment uses (brief step 6, once the client agrees).

Kit names: PK = scripts/kit/premium.js, PL = look.js, PA = alive.js, SC = shotcraft.js, PF = finish.js; sound = scripts/showreel/sound.py.

## Story devices

**L1 One sentence, one small working system.** Each spoken phrase gets its own little scene that DOES something (a dock fills and a window opens
for "big news", a terminal types and a folder fills for "change your files"). Why: the eye always has a new answer to "what is happening",
so 80 s of talking never feels like slides. Where: M03, M13, M26-M27, M31-M32, M55. Build: no single kit piece; the direction card writes one
"system" per line (cause -> effect inside the frame). Check: per caption group, name the verb on screen; a group whose picture has no verb
(only something appearing) is a miss.

**L2 Callbacks.** Earlier objects come back, sometimes in a new role: the orbit tiles become the dock tiles, the teleprompter shows the reel's
own captions, the M05 chat returns at 66.7 s, the mascot returns three times, the final grid holds every app seen. 12 in 80 s. Why: recognition
is a reward; the reel feels designed as one piece, and the ending feels earned. Build: MISSING as a planning habit (direction cards have no
"callback" column); technically it is just reusing the scene's own elements. Check: list objects that appear in two separate moments; Ref 42
has about one callback per 7 s.

**L3 Promise, then payoff.** An empty dashed slot, a skeleton widget or a drawn path is shown BEFORE the thing that fills it (M08 slot and arc,
M09-M11 grey widgets filled in colour on "useful", M57 skeleton comments). Why: the eye predicts and is then proved right: satisfying. The
same empty slot AFTER a departure reads as a hole (68-enterkey 11.4-11.6 s). Build: PL.travel lands in a visible slot (exists, but its path is
invisible; Ref 42 draws the path: MISSING option "visible dashed path"); skeleton-to-content swap MISSING. Check: every empty space on screen
must be filled later in the same shot; time from promise to payoff 0.3-4 s.

**L4 Show the wrong idea, then cancel it.** Widgets struck through (M25), toys with a red X that drain and fall (M33-M34), a shield with a slash
(M46). Why: negation can't be drawn directly; showing then cancelling is instant to read. Build: SC.downgrade covers part of it; a strike line
and a colour drain exist as pieces (PK.drawOn, a saturation tween). Check: the cancel lands on the negating word ("aren't", "not", "doesn't").

**L5 The viewer's own action is shown.** The typed prompt (M13, M56), the right-click menu (M16), "APPS" typed into the comment box (M58),
a permission dialog (M30). Why: the viewer rehearses the action; the CTA becomes a picture. Build: typing exists in our reels (68-enterkey types
a search); cursor travel + press: SC.press. Check: the typed or clicked word matches the caption word on the same frame.

## Object worlds

**L6 A working world inside each object.** Nothing is a flat icon: the app card has a turning planet, an orbiting satellite, a chart drawing
itself; the teleprompter's text scrolls; the system monitor's graphs move; the ring of mini windows each runs its own loop. Why: the client's
"working world inside each object"; an object that works is believable and alive without any outside motion. Where: M05, M07, M14, M19, M51,
M52, M55. Build: PA.idle and PL.idle give drift and edge shimmer only (outside life); INNER loops (orbit, scroll, live graph, blinking caret)
are hand-built per reel: MISSING as kit pieces (proposal: PK.orbit, PK.scrollText, PK.liveGraph, PK.caret). Check: at any frame, the hero has
at least one inner moving part; count inner-alive items per 2 s window (Ref 42 median 2, peak 9-10 at 65.5-66.7 s).

**L7 Familiar real-UI grammar, redrawn.** Dock, start menu, context menu, dialog, toggle, notification banner, comment panel: drawn clean and
generic, behaving exactly like the real thing (menu opens at the click, toggle knob slides, banner drops from the top). Why: instant recognition,
zero explanation. Build: PL.card for the surface; behaviours are hand-built. Check: each UI part behaves as it does on a real device.

**L8 Little people and characters.** A mascot that blinks and sways, rows of tiny figures with "?" marks, people popping out of a gift, a crowd for
"anyone". Why: warmth; abstract nouns ("people", "who", "anyone") become faces. Build: MISSING for web/tech (Turns Out has its own figures).
Check: a plural-people word gets people on screen.

## Transformations

**L9 One object changes form into the next.** Tile -> 6 apps (M02); chat card -> own window (M07, M53); planet -> icon (M07); Install orange ->
Installed green (M18); bell target -> notification (M28); dialog -> status card (M31); toolbox -> gift (M37); typed text -> posted comment (M59).
9 in 80 s. Why: the idea "X becomes Y" is seen, not said, and the eye never has to find a new object. Build: PK.morph exists (shape tween);
"shed the frame" (a card loses its chat chrome and becomes a window while its inner content keeps running) is MISSING. Check: at a form change
the inner content does not stop or jump (Ref 42 M07: the planet keeps turning through the change); duration 6-10 frames.

**L10 Selection before change.** A dashed orange outline marks the object about to change (M06, M53), the grid dims except the "?" tile
(M24), the free card lifts (M43). Why: the eye is placed before the action, so the action reads in one beat. Build: PA.edgeLight (a solid rim);
the DASHED selection outline is MISSING. Check: an outline appears 0.3-0.6 s before the change and on the key word.

## Motion

**L11 Travel along a drawn path into a promised slot, with sound before touch.** M08: arc drawn first, icon ease-in 0.30 s, 1.5 % overshoot,
0.13 s settle, burst on contact. M47: a "?" badge travels 0.7 s ease-in-out and ripples its target. Build: PL.travel (invisible path) + PL.arrive
/ PL.burst. Check: path visible before travel; contact frame = burst frame; sound onset 1-3 frames before contact.

**L12 Group stagger and dealing.** Dock tiles, widgets, plan cards, ticks, people, mini windows: always one after another, 1-4 frames apart, in
reading order (left to right or top to bottom), each with a small overshoot. Why: rhythm, and the eye follows the order. Build: SC.deal, SC.fan,
PL.travel with a list. Check: no group appears all at once; stagger 33-133 ms.

**L13 Cause reaches, then reaction.** Branch lines draw to bell/terminal/folder, each gets a tick on arrival (M26-M27); Allow click -> green
dots on the rows (M31-M32). Build: PA.react, PL.arrive. Check: each reaction within 2 frames of its cause's arrival, in order.

**L14 Exits make room, they do not end.** The old group slides up or dissolves while the next arrives in the same move (no empty frame, no
cut, no camera). Build: PL.into. Check: no frame between scenes with no hero.

**L15 Pace rhythm: busy, then rest.** Busy moments (M02, M08, M51) are followed by calm ones (M09-M10 grey hold 1.3-3 s, M28 banner hold
1.1 s, M48-M49 settings hold). Ref 42 has 11 calm spans over 1 s; the calm spans still have inner life or are read-time for text. Build: no
piece; the direction card plans calm. Check: after each burst, the next 1-2 s are calmer (frame change under half).

## Light and colour

**L16 Light lives in the ground and follows the hero.** A radial lift behind the hero, warmed when the hero is orange; it moves with the hero
within 2-4 frames (window up at 7.4 s, icon at 8.0 s, dock at 9.0 s). Build: PL.ground (static per scene); FOLLOWING light is MISSING
(proposal: PL.ground(host, hero, {follow: true, lag: 3 frames})). Check: sample the ground brightness at the hero centre vs 50 % of the width
away on every frame; the bright point tracks the hero.

**L17 Colour switches on with meaning.** Grey skeleton -> colour on "useful" (M11); toys drain to grey on "not" (M34); green = done, red =
no / warning, yellow = caution (only 56-64 s), orange = the key thing. Why: colour is the story. Build: a saturation tween per element; no kit
piece. Check: each colour change sits on its word; red and yellow appear only with a negative or caution word.

**L18 One orange at a time.** Orange marks the key word, the selected object and the reward (bursts), almost never two things at once
(exception M22: the same icon in two places). Accent share 3-8 %. Build: PA.edgeLight one-at-a-time budget (exists). Check: count orange
regions per frame (Ref 42: one, rarely two).

**L19 Rewards are light: bursts and halos on arrival.** 8 tick-ray bursts in 80 s (one per 10 s: 1.87, 3.47, 8.97, 23.47, 26.40, 47.70,
49.30, 79.60), plus rings and halos. Build: PL.burst (24 rays, 2.3x, 0.47 s) and PL.arrive exist; our kit reports a third burst as a problem
(a study note only: Ref 42 uses eight, each on a real arrival or key word). Check: every burst sits on a landing or key word; none in the calm
spans.

## Sound (the new part)

**L20 Sound marks arrivals, not motion.** About 22 separate effects in 80 s, nearly all on landings, key words or state changes, and mostly in
the voice's gaps. No whooshes on moves, no thuds, no bed music. Why: each sound is an event the ear can count; the voice stays clear. Build:
our cue list puts swish/move/whoosh on travels (the opposite habit). Check: list our effects; a sound on a move with no arrival is a miss.

**L21 Sound leads the touch.** The droplet at 8.905 s starts about 60-90 ms (2 frames) before the landing frame; the 5.82 s droplet 50 ms
before the planet. Why: the ear expects the hit as the object arrives; a sound a hair early feels in sync, a late one feels slow. Build: cue
time = contact time - 0.06 s. Check: onset offset -90 to 0 ms against the contact frame.

**L22 Pitch tells direction and progress.** Rising droplets for "something came to life / arrived"; a pitch-stepped pop series that rises as a
row fills (3.40 s: 1.94 -> 2.09 -> 2.22 -> 2.30 kHz); falling bell cascades for "settled, done"; alternating tick pitches in a train (64.9 s:
1.5 / 1.9-2.0 kHz) so repeats never sound the same. Build: blip and pop take p (pitch step) per cue: the stepping is possible today by giving
p = 0, 2, 4, 5... per tile; the rising glide and the cascade are MISSING (see the sound palette). Check: in a series, each repeat differs in
pitch; up for arrival, down for settle.

**L23 Section turns get the biggest sound.** The one big rising arc (0.9 -> 3.45 kHz) is at 56.0 s, where good news turns to caution, and
plays in a voice gap at the voice's peak level. Build: MISSING (a "turn" cue). Check: one per reel, on the section change.

## Captions

**L24 The key word and its visual event share a frame.** 13 of 15 orange words land on the same frame as their event (burst, highlight,
pop, shield). Build: PL.captions with voice word times (exists). Check: key-word frame = event frame (+-1).

**L25 The caption and the picture say the same word twice.** "teleprompter" typed in the prompt as it is said (M13), "APPS" typed in the
comment box (M58), "install" lit in the menu and the caption together (M17). Build: typing synced to voice word times (hand-built). Check: the
typed word appears within 2 frames of the caption word.

---

## Sound palette (recipes; offline proof in design/ref-42-study/kit-proof.md)

All Ref 42 effects are pitched, short and clean (no noise layers heard). Mono. Recipes below are parameters for a future sound.py cue kind;
they are NOT added to sound.py (no tooling change in this study). Levels: peak 10-20 dB under the voice peak for small ones, up to the voice
peak for the one section turn.

1. **droplet** (M05 5.82 s, M08 8.905 s, M18 23.92 s, M25 33.9 s): one sine with a weak 2nd harmonic (6 %), attack 2 ms, the pitch glides UP
   fast and settles: f(t) = f0 + (f1 - f0)(1 - e^(-3t/glide)), glide 35 ms; decay tau 30 ms; length 120-160 ms. Ref values: 2.28 -> 2.48 kHz
   (landing plip, then a second plip 2.05 -> 2.18 kHz 50 ms later); 1.05 -> 2.6 kHz in 85 ms (planet appears); 0.52 -> 1.45 kHz in 130 ms
   with harmonics (Installed). Lead the contact by 60 ms.
2. **glass fall** (bell cascade: 9.10, 26.40, 47.60, 49.50, 55.10, 70.00 s): 6-8 sine partials on a falling geometric scale from about 4 kHz
   (up to 8-9 kHz on bigger moments) down to 1.3-1.5 kHz, each entering 30-40 ms after the last, each ringing with tau 180 ms; total about
   0.5 s; 20-25 dB under the voice when it follows a landing in a gap, up to 4 dB under on a key word (55.1 s).
3. **turn** (56.00 s): one continuous arc: 0.9 -> 3.45 kHz in 90 ms (ease-out), then a smooth fall to about 1.5 kHz by 250 ms, harmonics at
   35 % and 15 %, decay tau 70 ms after the peak. Once per reel.
4. **step pops** (3.40 s dock fill): short tones 60-80 ms each, pitch rising one step per item (1.94, 2.09, 2.22, 2.30 kHz), the last item a
   brighter ping about 3.5 kHz. Our blip/pop with p rising per item is close; check that their downward pitch drop (pop starts 1.6x high and
   falls) is replaced by a flat or rising pitch.
5. **tick train** (64.92-65.46 s): 8 ticks 60-70 ms apart, alternating about 1.5 and 1.95 kHz, 25-40 ms each, 10-20 dB under the voice.
6. **sparkle** (32.70 s): 20-30 very short partials 1.5-9 kHz scattered over 0.4 s. Once.
7. **soft tone pair** (3.90 s): two low sines about 900 and 800 Hz, 100 ms each, for a window settling.
Licensed samples are not needed: every one of these is a plain synthesis (sines and envelopes).
