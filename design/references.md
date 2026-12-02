# References the owner shared: techniques and the kit piece that covers each (11 Nov 2026)

Owner, 11 Nov 2026: "Do it now, I can't keep going back to something that needs improvement." Every reel the owner shares as a reference gets
an entry here the same day (design/runbook-daily.md, "Daily improvement loop"): what it showed, its techniques as a short checklist, and for each the kit piece
that covers it, or MISSING. A MISSING technique becomes a kit piece or a dated line in design/todo.md. A reel's review file names the reference
techniques it uses. Patterns are welcome, tweaked for our use (owner, 23 Nov 2026): layout, motion, pacing, type, transitions; never the reference's
footage, copy, art, characters or a near-identical look of that one piece (design/safety.md rule 1). From 23 Nov a reference reel is studied
with the reverse-any-video skill (.claude/skills/) into a pattern card (its format is in that skill).
Kits: kitmotion.js (KM, web), kitsfx.js (web element sound and entrances), kit25d.js (Kt, Turns Out), techreel/ (make.py, scenes/).
## First second (1 Dec 2026): what the first 3 seconds of winners show that stalled reels don't
Study (owner yes 1 Dec 2026; no renders). Frames at 0, 0.5, 1, 2 and 3 s of 11 of our reels (real MP4s from the app) and the owner references 15, 16, 18, 19, 20, 22, 23 (lab sheets, 2 frames a second; refs-study runs 46713108319 and 46713661141, the first run lost ref 19 to a network reset and the second redid 19, 20, 22, 23). Groups: breakouts = web tabwiggle, scrollbar; Turns Out price-list, text-on-photo; tech ai-memory, wireless-worth. Stalled = web formfixes; Turns Out all-caps, line-spacing; tech wifi-rtt, tag-relay. Sizes below are read off the sheets (x4 to 1080 wide), not lab-measured; motion is the mean pixel change between frame 0 and frame 0.5 s.
1. **The problem is already happening by 1 s, shown as a number going up or something moving.** Web breakouts run live counters from 0 (TAPS and WIGGLES 0 to 3 in tabwiggle, JS CALLS 0 to 30 in scrollbar) with a reaction word ("hey!", "again?!", "late!") by 1.5-2 s; tech ai-memory counts 8 GB to 7 to 5 GB over 2 s while chips fly off the phone. The references do the same: ref 15 counts 0, 100, 840,370 in 3 s, ref 18 grows a bar chart in 1 s, ref 20 changes its whole picture four times in 3 s. Stalled web and tech hold one picture: formfixes (the list reads "0 / 5 FIXED" for 3 s), wifi-rtt and tag-relay (a title card, a small diagram and a subtitle). Motion 0-0.5 s: web breakouts 7.2 and 5.5, ai-memory 6.1; stalled formfixes 1.9, wifi-rtt 1.6, tag-relay 1.1. Exception: wireless-worth (1.5) breaks out with two batteries charging side by side and the question large, so a live comparison counts as movement.
2. **A stranger can see what is wrong with the sound off.** Turns Out breakouts show a flaw you see before you read: the price list is a ragged column, ringed in red (frame 0.5 s); the gig poster's white words wash out on the glare (frame 0). Stalled all-caps (a tidy shop flyer) and line-spacing (a recipe card whose text is about 12 px at phone size) look like ordinary good designs; the flaw is only named by a label pill ("ALL CAPS", "ONE BLOCK, NO ROOM"). Pixel contrast, colour and brightness do not separate the groups (web and tech 73-120 contrast dark in both, Turns Out 213-234 light in both), so this is about the flaw being visible, not the look.
3. **One object, few words.** At 1 s the references show one large thing (the Apple logo, a US map, a card grid, one chart) and 6-10 words. Stalled formfixes carries about 30 words (title plus five list rows), wifi-rtt and tag-relay about 20-25 (title, sub-chip, panel, bubble, ping counter, subtitle); the breakouts about 10-15.
4. **The key word or number is the picture.** References give one number or word 3-4 times the body: "100" ringed, "money" in a pill, "video." beside small type, "2025" alone. Web breakout counters are about 140 px, ai-memory "8 GB" about 170 px; the largest word on the stalled reels is about 60-70 px (the title, or a chip), and the Turns Out fix titles are 62 px (the keyword jump gap from Lab v3 stands).
5. **The proof of the point shows by 3 s.** Ref 15's big number, ref 18's chart, ref 20's three company logos with Apple last, ai-memory's 5 GB. None of the Turns Out reels shows its fix by 3 s (breakouts and stalled alike), so the breakout difference there is finding 2, not this one. Treat A2 (fix in the first second) as unmet by every reel looked at here.
6. **The first spoken line does not separate the groups.** Both open with a question or a claim: breakouts "Why do your tabs wiggle?", "These prices are hard to compare", "Is wireless charging worth it?"; stalled "Can a tag be found far from your phone?", "Stop writing in all caps", "Can you cook from this?". What differs is what the picture does while it is said: tabwiggle shows tabs wiggling, formfixes says "Tiny attributes fix them" (the answer category, before any problem) over an unchanged list. So the check is that the line names what is already visible, not that it is a question.
7. **Opening on a title is not the difference.** All four Turns Out reels and the web reels build the hook word by word from frame 0 (frame 0 shows one or two words), as do references 15, 16, 19 and 23, so the hook text style is not what stalls a reel.
8. **Length is not the whole story for tech.** Tech breakouts ran 30.7 s (ai-memory) and 41.7 s (wireless-worth) and still reached 1,200-1,400, while 24-30 s tech map reels stalled; A1's 15-18 s stands for the new reels, but the first 3 s carries more of the result for tech than the length does. Stalled Turns Out reels (14.6 s and 18 s) were as short as the breakouts (17.4 and 19.2 s).
Limits: 11 reels of ours and 7 references, one view of each; the posted numbers are the ones in the 1 Dec audit, not re-pulled; no hold-rate data per second exists, so these are patterns to test, not proof. TEST: the next 6 reels (2-7 Dec) are scored on the FIRST-SECOND CHECKLIST (design/critic.md); compare the checklist score to the 3-second hold once the numbers are in.

STUDY RULES (owner, 28 Nov 2026: "learning from references should be the right place where we should be spending the most"):
1. Reference videos are kept at least 30 days after a reference is closed (the app deletes them only after that), so a better method can study them again.
2. A study is done only when it has produced at least ONE kit piece (or a dated todo line naming it) and ONE reviewer question in design/critic.md; notes alone do not count.
3. Measure, then re-measure: each study runs the reference lab (asks.yml refs-study with "lab": true: crop, action and sound count, moves, key-moment strips, scorecard; skill reverse-any-video "Study with the lab") on the reference AND one of our reels; every week (spare usage night)
   the newest reels of each channel are counted again against the kept references and the gap goes in one line under that reference's card.
4. Lab v2 (29 Nov 2026) adds four readings to every lab run: actions a second with the camera removed, sound-to-picture sync (share within 40 / 80 ms, median offset), voice / effects / music balance (estimates) and the colour world with a SAMENESS score against the channel's last 3 reels. Every gap line a study writes names one of these when it applies, and each is tied to a kit piece or a reviewer question (rule 2).
5. Daily reference check (owner, 29 Nov 2026): every morning the daily starter (04:55 IST) reads the app's new references (asks.yml refs); any new one gets a study session the same morning (lab run, pattern card, one kit piece, one reviewer question, refs-done), and builders read the newest lab block before planning.
6. REQUIRED COVERAGE CARD (owner, 29 Nov 2026; numbered 6 here because rule 5 above was written first): a study is not done until every row of its card says MEASURED (lab line), LOOKED (strip or sheet time) or N/A (why). One line per row: 1 motion density (actions/s, gaps, moving at once); 2 move timing and easing (duration, overshoot); 3 camera language (framing, moves, cuts); 4 transitions (cut, wipe, blur, match cut, morph); 5 captions and on-screen words (placement, style, highlight, words on screen); 6 typography (fonts, sizes at 1080, weights, keyword jump); 7 layout (composition, empty space, Instagram safe zone); 8 colour and light (palette, grade, depth, sameness); 9 sound (hits, bands, sync, voice vs effects, music bed); 10 voice (pace, energy, pauses); 11 script and story (hook, information pace, payoff, ending/loop, call to action); 12 performance (views, likes, comments if visible in the recording, else "not shown").
7. Lab v3 (29 Nov 2026): the lab also prints CAPTIONS / TEXTMAP, TEXTSIZE, BEAT and PERFORMANCE lines, SCORECARD 3 and COVERAGE lines that fill rows 5, 6, 9 and 12 of the coverage card as MEASURED (OCR boxes are word boxes, a little taller than the caps; the beat share is read next to its chance share).
8. Calm sound and the finer action count (29 Nov 2026): the lab's old aim "effects +1 to +4 dB over the voice" is DROPPED (owner: too many tick sounds); the aim is fewer, softer effects under the voice, cues about 20 ms early. The action counter's cell test gained a second rule (6 % of a cell's pixels over 80 levels, besides 15 % over 12), so small pops and pulses now count: numbers measured before 29 Nov are not comparable; the re-measure of refs 15, 16, 18, 19 is under "Counter re-calibration 29 Nov" below.
Older study notes stay in attic/design/film-playbook.md ("Reference study 2" and "3") and design/webin20sec.md ("Density").

## R1. A numbered "20 graphic design styles" list (13 Oct 2026; design/experiments.md E7: 470K saves, 171K shares)
Showed: one subject in many styles, a numbered list building on screen; built to be saved as a reference.
- [x] A numbered list that builds while the picture changes: KM.partProgress (numbered part bar) + the details recap grid (newweb.mjs --details).
- [x] One subject restyled on the beat (theme tokens swap, not a new page): KM.wipe (wipeRestyle) + KM.theme tokens.
- [x] A saveable last frame (all items together): the details recap grid (rules-web.md rule 13).

## R2. A "POV: you edited the whole night" brand film on a monitor (13 Oct 2026; attic/design/film-playbook.md, Reference study 2)
Showed: a sentence that builds word by word, pivot words with their own world, a recurring shape that becomes the wipe, a world change late.
- [x] A sentence that builds word by word, accent words coloured: KM.rise (blur to sharp, word by word), hook .acc spans.
- [ ] Pivot words alone, each with its own world response (a burst for "everywhere", emptiness for "nowhere"): MISSING.
- [ ] One recurring shape that travels through the reel and becomes the transition: MISSING (an object-led wipe).
- [ ] An organic wipe (a liquid wave from the bottom, a brush-smear reveal): MISSING (KM.wipe is a straight top-down wipe).
- [x] A highlighter swipe behind the accent words: KM.sweep.
- [x] A change of world at about three quarters: KM.rig.pushThrough / KM.pushThrough (web), Kt.through and Kt.match (Turns Out).
- [x] The ending opens out (the last frame the widest): KM.rig.pushIn to a lower z (a pull-back), Kt.track.
- [x] Motion from frame 0 (its rack focus): KM.rise on the hook word; a full-frame live blur is not allowed (rules-web.md rule 12).
- Not taken: the POV-on-a-monitor wrapper (a film format, retired with the films).

## R3. Four reels from the owner (14 Oct 2026; attic/design/film-playbook.md, Reference study 3)
Showed: a hub-and-spokes framework tour, a word-per-beat reel, an object-as-transition ad, a product film with icon sentences and snapping letters.
- [x] A framework toured spoke by spoke, labels typing, ending on the whole diagram: techreel hub scenes (rings, pulses along links); KM.type for labels.
- [ ] One object whose own motion is the transition (its swinging tag): MISSING (same piece as R2's travelling shape).
- [ ] Icons inside sentences (a small drawn icon in the line of type): MISSING.
- [ ] Letters spread on guide lines, then snapping into a word: MISSING.
- [x] A mark growing from a dot: KM.morph (a box morphs between shapes and colours).
- Not taken: one huge word per beat with the ground flipping colour every beat (fails FLOW strobes, design/mandatory.md item 17).

## R4. An AI-animated "system" reel (25 Oct 2026; design/webin20sec.md, "Density")
Showed: wall-to-wall voice, a visual event on every stressed word, live readouts, numbers as proof.
- [x] The caption word and its visual land ~0.15 s before the word is spoken: KM.voice (lead .15) + KM.subs.
- [x] A visual event every 0.5-1.3 s, nothing still over 1.2 s: KM.voice cues + the FLOW "dead runs" check (scripts/showreel/flow.mjs).
- [x] A live readout in a corner that changes every beat: KM.specChip (numbers roll), techreel badges (rolling numbers).
- [x] Counters that run up: KM.specChip, Kt.roll (Turns Out), techreel rolling numbers.
- [ ] A hand-drawn ring circling the final figure: MISSING in the web kit.
- [x] Stamps that slam in with a hit: Kt.stamp (Turns Out), techreel verdict stamp.
- [x] Fixed zones (caption block, picture, nothing over the bottom UI): scripts/showreel/layout.mjs (SAFE ZONE, BAND, HOOK).
- Not taken: the cartoon host, its look, income and follower claims, "comment X" giveaways.

## R5. Small UI motions in slow motion (8 Nov 2026; design/playbook.md, details format)
Showed: a compilation of small, satisfying UI motions, each at real speed, then slowed with its curve.
- [x] Slow motion with the camera on reel time: KM.timeScale.
- [x] A live easing curve with a riding dot and an "ms" counter: KM.curveGraph.
- [x] A spec chip whose numbers roll in: KM.specChip; a slow-mo badge: KM.slowmoBadge.
- [x] A numbered part bar: KM.partProgress.
- [x] A recap grid of all the motions at full speed: newweb.mjs --details (scripts/explainer/newdetails.mjs).

## R-trend: research pass for Turns Out (11 Nov 2026, web search; secondary sources unless named)
- R-trend 11 Nov: **Sends per reach is the reach lever for non-followers.** Instagram's head (Mosseri, Jan 2025 video, repeated in 2026 guides:
  Buffer, Sprout Social, SocialPilot) names watch time, likes per reach and sends per reach as the top signals, sends weighing most for people who
  don't follow you. Technique: give the viewer a reason to send (a guess a friend would get wrong). Kit: Kt.choices + the caption's send line. Taken (E19).
- R-trend 11 Nov: **Completion falls with length.** Vendor benchmarks (ttcalculator, Kapwing 2026 stats) agree that shorter clips finish far more
  often (no platform data); our own: watch 12-19 s on 31-35 s reels. Technique: end near the average watch and loop to frame 0. Kit: the guess
  starter ends on the frame-0 view. Taken (rules-c3.md rule 3).
- R-trend 11 Nov: **Quiz / guess-before-reveal reels draw comments and replays** (marketing blogs, mostly a quiz-tool vendor, Typito; Instagram
  also added a native quiz option to Reels). Technique: options on screen, a pause or countdown before the reveal, under 30 s. Kit: Kt.choices,
  Kt.countdown. Taken (E19); weak evidence, so it is a test, not a rule.
- R-trend 11 Nov: **History shorts: a specific date, number or name in the hook; one image every 3-5 s; sepia for the past, full colour for now**
  (FlowShorts, fluxnote guides). Covered: years in the voice and kinetic type, a world change every 3-5 s; the sepia/colour switch is Kt.print. Kept as is.
- Not taken: AI-generated photo-real images and voice-over channels as a format (copyright rules: images are code only).

## R-trend: first weekly research pass, all three channels (11 Nov 2026, web search)
Evidence is thin for our exact niches (no study of CSS or phone-tip reels exists in the results; most pages are tool vendors). Kept only what
has numbers, comes from Instagram itself, or repeats across several sources. Each line: the finding, its source, the technique, the kit piece.
- R-trend 11 Nov: **A caption that asks for comments gets ~3x the comments; a question in it +37%; asking for likes -5%** (Metricool study,
  24.4M posts, 375k accounts, Jan-Feb 2025 vs 2026, via NetInfluencer). Same study: Reels views +27% year on year, average watch per Reel 8.5 s.
  Comments are not one of Instagram's top three signals, but they are the cheapest action we are not asking for on web and tech.
  - [ ] Line 1 of the caption is a question the viewer can answer in one word; the last line asks for that word in the comments (never likes).
  - Kit: the caption is plain text in the config; newweb.mjs and techreel starters do not write a question line: MISSING (todo).
  Queued: E20 (web). Turns Out already does it (E19).
- R-trend 11 Nov: **Speech in the first 3 s beats music-only openings: 3 s retention +11.7%, 10 s +24.7%** (Emplifi, 10,000+ Facebook Reels,
  Mar 2026, via Social Media Today; Facebook, not Instagram). On speech reels, heavy text overlays went with slightly LOWER retention (-6% at 10 s).
  - [x] Voice from frame 0 on all three channels (hook voice in every starter; Mandatory Gate).
  - [ ] Text on screen supports the voice, never competes with it: one line at a time, key words big. Covered by the subtitle band (data-subs)
    and the owner's rule that every spoken line is shown, so no cut to fewer words; watch it in the stills review. Kept as is.
- R-trend 11 Nov: **Series: Meta is testing a native "Series" hub that groups Reels into episodes** (MediaPost, June 2026, via Lindsey Gamble
  and Social Media Today); guides agree (Later via SocialPilot, CreatorFlow) that a named, numbered series gives viewers a reason to follow, each
  part must work alone, and "Part 1" is the best entry point. No independent number isolates the effect, so it is a test, not a rule.
  - [ ] A fixed series name + number on the cover and in frame 0 (small, above the hook), the same name opening the caption.
  - [x] Web already numbers its reels (Nº 09 ...).
  - Kit: Turns Out has no series tag in kit25d.js: MISSING (todo). Queued: E22 (Turns Out), on the topic type that already won 6 of 6.
- R-trend 11 Nov: **Tech tips that get saved: settings and "most people don't know" angles, and things that make the sender look informed**
  (fluxnote "40 viral tech ideas 2026", wreltik "why some reels get saved and shared"; vendors, two sources agree). Settings lists are E17.
  - [ ] Hook names a setting most phones ship with the wrong way ("Your phone ships with this ON"), the curiosity of a default, not a count.
  - Kit: techreel `header` + `hook_toggles` cover it (the switch shown in its factory state at frame 0). Queued: E21 (tech).
- R-trend 11 Nov: **Instagram rewards originality and demotes aggregators** (creators.instagram.com, "Rewarding original creators", extended
  to photos and carousels 2026): reposts with only a watermark, subtitles or credit added lose recommendations. Covered: every scene is our own code.
- R-trend 11 Nov: **Trial Reels** (Instagram feature): a reel is shown to non-followers first, off the grid, with its numbers in ~24 h; Meta
  said 80% of the creators who posted more after trying it grew non-follower reach (secondhand summaries of Meta's 2024 note; eligibility now
  reported as 1,000+ followers by one 2026 blog, unverified). Fits our one-change tests (two hooks of the same reel). Needs the owner (posting): todo.
- R-trend 11 Nov: **Keywords in the caption feed Instagram search, and public posts show in Google and Bing since July 2025** (Metricool;
  several SEO guides agree, Instagram names usernames, bios, captions, hashtags and places as the fields search reads). Covered: the post text
  carries 6 keywords, most specific first.
- Not kept: "hashtags no longer matter" (no primary source found), "TikTok watermark suppression" (not in Instagram's own text), vendor
  hook-rate benchmarks that define the metric differently (NestScale 25-30% vs Blitzcut 60%+), and every "3-5x saves" claim without a method.

- R-sound 12 Nov: **Recorded effects instead of synthesized ones** (owner, 12 Nov 2026: "sound elements feel cheap, as if from kids' toys").
  Source: Kenney's audio packs, https://kenney.nl/assets/interface-sounds, https://kenney.nl/assets/impact-sounds,
  https://kenney.nl/assets/rpg-audio, https://kenney.nl/assets/ui-audio. Licence: CC0 1.0 (public domain, https://creativecommons.org/publicdomain/zero/1.0/):
  no attribution, commercial use allowed. scripts/sound/fetch-samples.sh keeps a pack only if its own License.txt says CC0 and copies that file next to
  the sounds; the Showreel and Tech reel workflows cache them (actions/cache, key cc0-sounds-kenney-v1). Techniques: 2-4 real samples per cue kind
  (paper: book flips; small: wooden/plastic ticks and clicks; snaps: real switches; large: soft impacts; camera air: a cloth swish), a seeded pick,
  +-1 semitone and +-1.5 dB per hit so repeats differ, the synthesized sound's level, pan and timing kept (scripts/showreel/samples.py). Kit piece:
  samples.py (sound.py and techreel/audio/synth.py). The run prints "SOUND SOURCE: recorded CC0 samples ..." or "synthesized (fallback ...)".
  12 Nov, first render: kenney.nl answers HTTP 403 to GitHub runners, so the second source is the Sonic Pi sample set (CC0 Freesound
  recordings), https://raw.githubusercontent.com/sonic-pi-net/sonic-pi/v4.5.1/etc/samples/ ; its README.md: "All other samples in this
  directory are from http://freesound.org and have also been placed in the public domain via the Creative Commons 0 License"
  (http://creativecommons.org/publicdomain/zero/1.0/); the script checks that line before using them and keeps the README next to the
  sounds. Only recorded foley and percussion: perc_snap, perc_snap2 (finger snaps: ticks, clicks, snaps), drum_cymbal_pedal (a closed
  hat chick: taps, touches), drum_tom_hi/mid/lo_soft and drum_bass_soft (soft toms: blips, pops, thuds, hits), perc_swoosh and perc_swash
  (camera air, paper), perc_bell; never the elec_ synth sounds.

## R-trend: tech walkthrough look (12 Nov 2026, web search, standard; owner: "Tech reel doesn't feel like a change at all ... how do we expect to get audiences?")
- R-trend 12 Nov: **Settings tips that travel are a phone screen walked tap by tap.** Press coverage of viral settings videos: a screen recording of
  the settings page walking the viewer through turning a feature off, 820,000+ views (Daily Dot, https://dailydot.com/creepy-iphone-setting);
  "3 settings to turn off" from a faceless tips account, ~2 million views (Daily Dot, https://dailydot.com/news/disable-three-ios-18-settings/);
  numbered steps "open Settings, tap App Store, toggle off" in a 6 million view video (Dexerto,
  https://dexerto.com/tiktok/tiktok-could-be-removed-from-your-iphone-unless-you-disable-this-setting-3059565). Faceless tech guides agree the
  viewer trusts what they can see being tapped (FluxNote, https://fluxnote.io/guides/faceless-instagram-reels-tech-niche; vendor). Techniques:
  ONE phone filling the frame; a touch indicator on each tap with a ripple; the voice names the row as it is tapped; a number in the hook and a
  1/3 counter. Kit piece: techreel/scenes/phonecam.py (topic "look": "phone"); no real platform UI: our own generic drawing, platform names as text only.
- R-trend 12 Nov: **Word-by-word captions, current word highlighted, beat plain subtitles** (vendor data only, no published method: ~34% more watch
  time in one vendor's 80-video test, ~50% vs ~40% completion; Opus, https://www.opus.pro/blog/best-caption-presets-styles-boost-retention;
  ClipSpeed, https://www.clipspeed.ai/blog/11-caption-styles-ranked-viral-performance-2026.html). Direction repeated across sources, size unproven.
  Technique: 2-4 words at a time, heavy face, black outline, the spoken word yellow and lifted. Kit piece: phonecam.captions.
- R-trend 12 Nov: **Text and motion in the first 1-2 s, speech from frame 0** (Emplifi via Pulse, speech in 3 s +~25% 10 s retention; vendor claims
  of up to +50% 3 s hold for a text overlay plus motion vs a static open; https://www.pulse.bot/digital-marketing/news/human-speech-and-presence-help-drive-reels-engagement-26291baf-0b96-441f-aefa-8af987fa02e8).
  Technique: the hook title in a heavy face with the result already flipping on the phone (red → green) by 1.1 s. Kit piece: topic "hook_page".
- Not kept: "zoom on every tap" has no measured source (taken as craft, the screen-recording look, not as evidence); vendor 3 s benchmarks.

## R-trend: weekly research pass, 24 Nov 2026 (spare night, web search, standard)
- Ranking signals: no change since Mosseri's Jan 2025 list. Watch time, likes per reach and sends per reach lead; he said sends count slightly more for people who do not follow you, likes slightly more for followers; no exact weights (Buffer, Oct 2026; SocialPilot, Sep 2026; Social Media Today). Comments are not on his list.
- Hook: every source says show the payoff or the problem in the first 3 s and make a clear promise by 3-5 s. The numbers are creator anecdotes (one 120-video sample, r 0.84 between 3 s retention and total performance), so treated as direction, not proof. Sound-off viewing is large (one unnamed study: 54% of Reels views start muted): every spoken line stays shown.
- Kept: no new technique; confirms rules already in place (frame-0 hook, send line at the end, every line shown). Nothing needs a kit piece or a new experiment. Worth testing next: a closing line written to be sent to one person ("send this to whoever ...") on all three channels, read against sends per reach in the audit.
- Dropped: "real person in the first 3 s" (no data, and our copyright rules).

## Count
5 references, 28 techniques: 21 covered, 7 MISSING (6 pieces: a pivot-word beat, a travelling object as the transition (R2 and R3), an organic
wipe, icons inside sentences, letters snapping into a word, a hand-drawn ring around a number); 3 more not taken by rule.
Research passes (R-trend): 11 trends kept on 11 Nov 2026 (4 Turns Out, 7 all channels); 2 MISSING pieces (a caption question line in the web and
tech starters, a series tag in kit25d.js) and 1 owner item (Trial Reels), all in design/todo.md. Next pass: the spare-usage night, Tue 17 Nov.

## R-puzzle · visual "find the odd one" puzzle reel (owner reference, 13 Nov 2026; future channel idea)
- What it showed: a dark full-frame grid of ~150 small circles, each with a dot orbiting it; one circle spins the other way. On-screen text:
  "Only the 1% with perfect vision can find the single circle that spins in reverse." No voice needed, about 12 s, built to loop.
  Reached small numbers on a small account (about 107 likes, 18 comments, 39 saves), but saves and comments are high for its size.
- Techniques (take the mechanic, never the piece): (1) one-line challenge hook that flatters the viewer ("only X% can..."); (2) a dense
  procedural field with ONE odd element (direction, speed, colour shade, shape, phase); (3) no answer shown, or a reveal after a pause, so
  people rewatch, comment their answer and send it to friends; (4) loops seamlessly so watch time stacks; (5) calm dark palette, subtle motion.
- Kit piece: MISSING (a seeded "odd one out" field generator: grid of N items, one rule-breaker, difficulty knobs, optional delayed reveal).
- Fit: perfect for code-only, faceless, cheap renders (no voice, seconds of render time); could be its own channel. Owner: "We should be
  able to create a channel with such puzzles; we don't copy but take reference. Mark it to pick up in the future."

## R-ref 21 Nov 2026 · owner upload (app References 1 and 2): a Hinglish "AI video editing pipeline" tutorial reel (screen recordings)
- Seen: 47.1K likes, 49.4K comments, 65K shares, 115K saves (the on-screen counts, 17 Nov). Faceless motion graphics on dark UI cards, one accent
  colour; a top progress bar with named steps (SETUP · TOOLS · STYLE · EDIT) and "STEP 02 · ..." headers; big word-by-word captions mid-frame
  with one accent word; hook "But nobody shows the EXACT PROCESS" over a blurred, padlocked timeline, then the payoff promise "$0"; Hinglish voice.
- Why it worked (our read, not measured): saves come from a promised, step-by-step useful outcome; comments almost match likes, which points to a
  comment-to-get-it ask (caption cut off: not verified); the step bar tells the viewer how much is left, so they stay to the end.
- Techniques for us: (1) a labelled step bar at the top (Turns Out: MYTH · PROOF · ORIGIN · TRUTH); (2) captions as big mid-frame words, one accent
  word, instead of a small bottom band; (3) a locked-reveal hook (the answer blurred under a padlock until its word); (4) "the exact ..." framing
  that promises the full story; (5) a voice in the audience's own language (a test only: @itturns.out has 9 followers, no country data yet).
- Not for Turns Out: the topic (AI tools) belongs to @webin20sec / @techin20sec; a comment-to-DM ask needs a DM automation on the owner's account.
- Used: Turns Out E31 (design/c3-plan.md). Refs 1-2 marked studied.


## R-ref 23 Nov 2026 · owner upload in chat: a "60-30-10 colour rule" brand reel (13 s, 3 examples, labelled "AI content")
Showed: top half a glossy liquid/silk background in the active colour with stacking swatch cards (name, %, CMYK/RGB/HEX); bottom half a
realistic website that recolours live as each colour is added (accent lands on buttons, the glasses turn yellow, headphones go violet);
word-by-word captions with the colour word in its colour; three brands in 13 s; CTA "Comment COLOR and I'll DM you the 3 ...".
- [ ] Split screen: the rule on top, its application below, both moving at once. MISSING (web/Turns Out kit).
- [ ] Live transformation of ONE object as each element is added (the payoff happens while you watch). Partly: KM.wipe / theme tokens.
- [ ] Collectible data cards (exact values) that stack: save-worthy. MISSING.
- [ ] A rich, sensory background in the active colour (liquid/silk 3D), changing with each step. MISSING (three.js now used in tech).
- [ ] A new state every ~1 s; 3 examples in 13 s; no setup. Pace rule for web/Turns Out.
- [ ] Comment-keyword CTA ("Comment X and I'll DM you ..."): needs a DM auto-reply on the owner's side. Owner decision.
- [ ] Realistic photo-grade product imagery: the reference uses AI-generated images; our rule is code-drawn only. Owner decision.
Fits: Turns Out design series (design fixes) and web first; tech can borrow split screen + live transformation (spec card on top, the
gadget changing below).


## R-ref 25 Nov 2026 · owner reference: explainer "Why do we need MCP if we already have APIs" (5 clips, app References ids 4-8; studied by the owner chat)
Showed: one continuous 3D world (glossy product block, chips, server racks, glowing cables with real materials, soft depth of field, rim light) the camera travels through; dark ground with colourful objects (purple, warm amber cables, neon green, app tiles); real artifacts (readable code cards, JSON request / response, a login dialog, a dated announcement page, real app logos); "3 x 8 = 24 integrations" as a cable tangle between 3 clients and 8 tiles; an API as layers on a block; the spoken line shown word by word near the top at about 54-64 px, grey spoken words, white current word, key word in a thin blue selection box with square handles. Narrated by an avatar presenter.
- WE TAKE (patterns): one world with recurring objects; colour on the objects against a dark ground; glowing cables as the story carrier; real artifact cards; ideas as pictures; roughly one new state a second. MOVED TO WE DO NOT TAKE (29 Nov 2026, design/safety.md item 20): word-by-word captions near the top with a selection-box key word.
- WE DO NOT TAKE: their avatar or any presenter (owner: no mascot), their footage, their exact look, layout or object arrangement, their script or words, their music. A stranger must not take our frame for theirs (safety.md item 1 check).
- Used: rules-tech.md section L; test scene techkit/scenes/sample-colour-world.html and review/tech/study-25nov/ (side-by-side of our frames).


## R-ref 26 Nov 2026 · owner uploads, app References ids 9-14 (5 reels; 13 is a duplicate of 12), studied whole clip, 1 frame a second
(The first look on 25-26 Nov saw only each clip's first 8 seconds: the preview tool sampled only the start. Fixed in scripts/asks.mjs; `refs` with {"full":[ids]} prints the whole clip.)
- 9 "AI posts reels" (68 s, white + green, flips to dark green at each section): a product world (robot arm, cards, a crowd of avatar coins); a big number counting up (3,200,000 → 3,300,000; 100 → 10x); a new picture every second.
- 10 "27 security checks" (62 s, owner: "Everything, I loved this one"): a 27-item LIST reel, one item every ~2 s, a "01/27 SECURITY PASS" pill counting the whole way; soft blue-pink gradient, frosted white cards with a blue accent;
  each item is a mini story on a recreated real UI (login form, code card, env file, CORS, cookie, dependency tree): the problem shows (red "exposed", "Rejected", "EXPIRED"), then the fix lands (green check, "Accepted");
  one recurring "Your server" card. Ends: the report card, then a typed comment box CTA.
- 11 "100 trial reels" (44 s, cream → dark amber): a 3D wall of cards behind one hero logo; giant counting numbers (30x, 3,100,000, 14K, 1,341); a gauge needle drops; dashboards rebuilt as clean cards.
- 12 "What GitHub actually is" (56 s, black + lime glow, one colour the whole reel): ONE timeline line that grows through the reel (commits as glowing nodes, then a branch, a merge, a tag), a 3D-tilted real repo page, a fork counter, avatar bubbles pouring in,
  a real terminal error then `git reset` and the app works again; a stat card (95.99% of developers).
- 14 "A skill that makes reels" (37 s, cream + terracotta): big serif headline with italic accent words; small check chips pop in; a word-by-word caption pill at the bottom;
  "you might be thinking: the reels must suck" → struck through → "not at all." reversal; a stats card counting up; typed comment box CTA.
SHARED GRAMMAR (all five): 1-3 words appear per beat and build the sentence on screen, the newest word carries the accent (colour, underline or italic), older words go grey;
the picture changes every ~1 s, never a still shot over 2 s; one persistent object that evolves through the reel (the line, the server card, the hero card); numbers count, never sit;
problem shown breaking first, then fixed in the same frame; a real interface rebuilt cleanly as the set (not an icon beside text); one colour world per reel, flipping light/dark only at a section change.
WHICH CHANNEL (studio decision, 26 Nov; the owner left the routing to us):
- Web: 10 (list format with a counting pill, frosted pastel cards, problem → fix micro-beats on recreated UI) and 12 (one growing diagram line as the spine).
- Tech: 9 and 11 (the product is the hero, giant counting numbers, light/dark flip at the section change) and 12 (dark + one neon line, a 3D-tilted real screen).
- Turns Out: 14 (serif headline with italic accent words, check chips, word-by-word caption pill, "you might be thinking" → struck → reversal) and 10's before → after micro-beat.
- All three: the word-build headline, a change every ~1 s, counting numbers, one persistent evolving object.
- WE DO NOT TAKE: any mascot (owner: none), their product names, logos, screens or palettes as they are, their scripts, their 37-68 s length (we keep ours), the comment-for-DM ask (no DM automation on our side).
- Used: 26 Nov web (:has), tech (SmartTag3 channel sounding), Turns Out (fix this invite) builds, before their render.
- Closed 26 Nov (owner: the studio decides what to keep; references are reported as "what we took" and closed, no Keep/Skip list).

## R-ref 27 Nov 2026 · owner upload in chat: a 34 s "system map" explainer (owner: "amazingly designed ... where I want to get our reels to"; reference for tech, web and Turns Out)
Studied from two screen recordings (0-12 s and 12-21 s of the reel, 4 fps measurements, the reel's caption band excluded). The videos stay in the owner chat; nothing of them is in this repo.
- FORMAT: a 2.5D motion-graphics MAP (flat vector shapes, glow, depth by blur and dimming), not 3D. One hub in the centre, 6 numbered nodes around it, lines between them.
- CAMERA: one continuous camera over one big canvas, no hard cuts (scene-cut detector found none); it flies hub -> node 1 -> node 2 ... -> pulls back to the whole map at the end. Every move has a reason: it goes to the next step of the story.
- COLOUR WORLDS: each node owns a colour and a spotlight cone (measured hue per 0.5 s: warm hub, then blue ~214 for 6 s, amber ~35 for 4 s, violet ~252, magenta ~327, teal ~162, crimson ~344); everything not in focus dims to ~20 % but stays visible as context.
- PERSISTENT FRAME: a fixed two-line title at the top for the whole reel; a section pill under it ("03 / 06 · VIDEO GENERATOR") that changes per node; word-by-word captions at the bottom with the key word in the accent colour.
- MINI INTERFACES at each node: a "viral topics" card with a number, a line chart drawing itself, an edit timeline, an approval card with buttons, platform icons fanning out with check badges. Each node shows something WORKING, not an icon alone.
- LIFE: light pulses travel along the lines; numbered badges; neighbours dim but keep their position; the final pull-back reveals the whole system (the payoff).
- MEASURED vs our 3D v7 render 2: motion per frame (mean abs diff) reference 10.8-12.9, v7 21.1; still frames reference 8-13 %, v7 1 %. The reference moves LESS than v7 but reads as far more designed: the quality comes from focus (one subject lit, the rest dimmed), structure (fixed title, section pill, numbered steps) and a reason for every move, not from more motion.
WHICH CHANNEL (studio decision; owner: test on tech first):
- Tech: "how a system works" topics as a node map (e.g. what happens after you tap to pay). Test scene first (owner chat, 27 Nov).
- Web: "how the browser does X" topics as a node map; single-fix topics take only the grammar (colour world per step, spotlight focus, persistent title + section pill, mini UI).
- Turns Out: the grammar only (spotlight focus, colour world per step, section pill, mini UI cards), never the map format; before -> after stays the spine.
- WE DO NOT TAKE: their hub disc look, any brand name or logo, their exact neon palette, their Hinglish captions (we stay in English), their 34 s length as a rule.


### R-ref 27 Nov 2026: rules for the first real 2.5D tech reel (from the tap-to-pay test, critic of render 2, NOT READY, PREMIUM 7.5 / 7.0 / 7.0)
Closer to the reference than the 3D v7 and the better format for "how a system works" topics; the 3D v7 still wins on big, tactile objects. Three faults to design out before the build:
- OPEN ON THE WHOLE MAP, never an empty glow: frame 0 shows the whole small map (all nodes, the lines, a packet already running), then the camera pushes into the hub. No title-only frame, and the first step lands by about 2.8 s.
- NO EMPTY CAPTION BOX: hide the caption pill until its first word. Put a pause mark after every step number in the spoken text and the captions ("One: your phone sends...", "Three: the shop's bank, the acquirer").
- NO SMALL PANEL TEXT: every panel, card and sub-line is at least 24 px at 1080, or it is dropped; panel text is 1-3 words. Node labels in the final pull-back too (scale the final map about 1.25x so its labels read). Use the band under the caption for content only if it clears the Instagram overlay.
- Waive near-grey cross-fades in the qa block (colour waiver with the reason): hue swings on near-grey colours are not cuts.

## R-ref 28 Nov 2026 · action count: owner uploads 15-19 (26 Nov, never studied before) against 3D kit v7 and the 2.5D tech gold
Measured on GitHub with scripts/qa/action-count.py (asks.yml refs-study, run 28 Nov; method in .claude/skills/reverse-any-video "Action count").
References 9-14 could not be counted: their videos were deleted when they were closed (26 Nov). 16 and 17 are the same clip.
- 15 "100 reels to a million views" (26 s, white then dark): a 3D wall of reel cards filling and flipping colour, counters 0 -> 100 -> 1,000,000, a phone card stamped NOT NEEDED, a 100x calendar grid filling, a bar chart growing.
- 16 "an app nobody knows exists" (72 s, white / purple, flips dark per section): a hub icon with cards fanning out, a terminal typing, a SHIPPED stamp, a Live chip, a node network spreading, a ring of tools around a hub, bars rising.
- 18 "fastest growing repos" (52 s, white + green, one continuous take, no cuts): a ranked card per item with a +49.3K counter and a sparkline, icons connecting to a hub by drawn lines, a terminal with checks ticking green, a blur hand-off between items.
- 19 "vibe coders making money" (35 s, white / pink, flips dark at the big number): a map filling with pins, an app-tracker card counting 194,485 -> 430,000, an invoice building line by line, an 81 % ring filling, chips (business / person / company) landing on cards.

| | actions a second (picture) | moving at once | longest still gaps | cuts a minute |
|---|---|---|---|---|
| References 15, 16, 18, 19 | 2.4 - 3.4 | 1.5 - 2.5 | 6-7 gaps over 1 s in 35-72 s (each about 1.1-2 s) | 0 - 23 |
| 3D kit v7 render 4 | 1.8 | 1.3 | 5 gaps in 23 s, 9.7 s in all (42 % of the reel), the longest 3.3 s (11.6-14.9 s) | 0 (23 % camera moves) |
| 2.5D tech gold (ai-words) | 2.3 | 1.35 | 8 gaps in 30 s, the longest 2.6 s at the end | 0 (31 % still) |
ACTION LIST (what the references do that v7 does not, per 10 s of reference):
1. Numbers that keep counting (3-5 per 10 s): every card carries a live number (+45.1K -> +49.3K, 0 -> 100, 81 % ring) that ticks while the voice talks. v7 counts 3 times in 23 s.
2. Small UI that works (3-4): a checklist ticks, a terminal types, an invoice adds lines, a toggle flips, a sparkline draws. v7's apps are icon tiles with dead screens.
3. Stamps and chips landing on objects (1-2): NOT NEEDED, SHIPPED, Live, Free, company. v7 has the big headline words only.
4. Fill-ups of many small things (1): a wall of cards, a map of pins, a grid of days, a dot sphere, bars. v7's cable cascade is its one fill.
5. Selection marks (1): a box or ring snaps round the number being said. v7: none.
6. Lines drawing between icons (1-2), and a blur hand-off to the next card instead of a camera move.
Not taken: their brands, logos, screens, palettes, faces and scripts; their 35-72 s lengths.
FOR V7 (owner yes 28 Nov, part b): build items 1-3 and 5 INSIDE objects already on screen (app screens alive, a connection-log card ticking each
plug, stamps TANGLED / 24 CABLES / 11 on the objects, a selection box on each number), so v7 reaches 2.5+ actions a second, 2+ moving at once
and no gap over 1.2 s, without more camera moves (fast 3D moves strobe: renders 2-4). The 2.5D builders take the same list.
Sound hits a second (SOUND, scripts/qa/action-count.py, refs-study 28 Nov; voice syllables count): references 15 / 16 / 18 / 19 = 1.04 / 1.05 / 1.32 / 1.21, longest quiet 0.8 / 0.7 / 0.4 / 0.2 s; ours: 2.5D tech gold (ai-words) 1.15 (quiet 0.1 s), web popover 1.07 (quiet 0.1 s). Sound is not where we lag: ours matches the references, the gap is in the picture (popover still 49 %, longest picture gap 1.7-2.6 s).

### Lab results 28 Nov (reference lab, scripts/qa/ref-lab.py, run 28 Nov 2026 after the phone-recording crop fix; refs 15, 16, 18, 19 against 3 of our reels)
Crop: refs 15, 16, 19 1038x1914, ref 18 1004x1914 (the app's header, caption and buttons cut), ours 1080x1734 (v7), 1080x1248 (ai-words), 1026x1410 (popover). MOVES and TEXT are heuristics (move counts run high, "ease-in" is over-called because slow tails drop out, text arrival often reads "already on screen" or "unclear"); compare like with like, confirm on the strips.
| | actions/s | moving at once | longest gap s | still share | moves/10 s | move s | overshoot % | hits/s (low/mid/high) | hit dB vs bed |
|---|---|---|---|---|---|---|---|---|---|
| ref 15 (26 s) | 3.42 | 1.56 | 2.1 | 0.13 | 39.2 | 0.37 | 18 | 1.04 (.31/.69/.04) | +2.9 |
| ref 16 (72 s) | 3.59 | 2.70 | 2.6 | 0.02 | 48.3 | 0.43 | 23 | 1.05 (.29/.62/.14) | +3.2 |
| ref 18 (52 s) | 3.08 | 1.66 | 1.4 | 0.10 | 30.6 | 0.50 | 35 | 1.32 (.04/1.14/.14) | +6.1 |
| ref 19 (35 s) | 3.53 | 2.37 | 1.6 | 0.02 | 49.7 | 0.40 | 22 | 1.21 (.08/.96/.17) | +3.3 |
| reference median | 3.47 | 2.0 | 1.85 | 0.06 | 43.7 | 0.42 | 22 | 1.1 | +3.3 |
| ours: 3D kit v7 r4 (tech) | 1.79 | 1.10 | 3.5 | 0.07 | 16.2 | 0.60 | 27 | 0.92 (.44/.39/.09) | +12.3 |
| ours: 2.5D ai-words (tech) | 3.51 | 2.47 | 1.4 | 0.06 | 44.3 | 0.53 | 29 | 1.15 (.30/.51/.34) | +9.1 |
| ours: popover (web) | 3.60 | 1.47 | 1.8 | 0.39 | 32.7 | 0.33 | 12 | 1.07 (.53/.53/0) | +6.2 |
Reference grammar: moves last 0.37-0.50 s (ours 0.33-0.60) and 18-35 % of them overshoot and settle; ref 18 (one continuous take) leans on overshoot (35 %), the cut-based ones on ease-in/ease-in-out; sound is mostly mid clicks (0.6-1.1 a second) with a few low thuds and high ticks, never silent for over 0.8 s, hits only 3-6 dB over the bed.
Our 3 largest gaps per channel (GAP lines of the run), each with what it needs (STUDY RULES 2):
- TECH, 3D kit v7: (1) moves per 10 s 16 against 44 (63 % short); (2) actions a second 1.8 against 3.5 (48 % short); (3) longest still gap 3.5 s against 1.85 (the stills are 4.5-7.3, 7.8-9.9, 11.4-14.9 s). Needs: KIT PIECE "live screen" (a prompt that types, then rows/tiles fill in by themselves, ends on a button; strip ref 19 at 5.5 s shows it in 1 s: typing, layout fill, ticking caption) built inside the apps already on screen, plus KREF.numberFill and KREF.keyword placed in the three long stills; v7 must not add camera moves (31 % of it is already camera). REVIEWER QUESTION (design/critic.md): any still over 1.5 s with nothing moving inside an object?
- TECH, 2.5D ai-words: no gap over 5 % (3.51 actions a second against 3.47, 2.5 things moving at once against 2.0): this look already meets the references on motion. Only note: its hits sit 9 dB over the bed against 3-6 for the references, so it is loud rather than busy. Needs: REVIEWER QUESTION: are the hits more than 6 dB over the bed? (a mix change, not a kit piece).
- WEB, popover: (1) high ticks 0 a second against 0.14 (none at all); (2) still share 0.39 against 0.06 (the still stretches are 3.0-4.3, 7.9-9.2, 12.3-14.1 s); (3) things moving at once 1.5 against 2.0. Needs: KIT PIECE "tick cue": a high tick on every small UI change (KREF.numberFill already carries tick cues; make them a one-line call for any chip, row or toggle); the same live-screen piece to fill the three still stretches. REVIEWER QUESTION: is there a high tick wherever a small thing changes?
- TURNS OUT: not in this run (no c3 reel was given); add the newest c3 reel to the next run (spare usage night) so its gaps get named.
Lab itself: needed one fix after its first real run (the change-based crop kept the app header on the phone recordings); text arrival is the weakest reading, so the strips stay the proof. Next weekly re-measure (STUDY RULES 3): same four references against the newest reel of each channel.

### Lab v2 results (29 Nov 2026, lab with sound sync, balance, camera removal and colour; refs 15, 16, 18, 19 against the newest reel of each channel; builders read this at 04:55)
NOTE (1 Dec 2026): every "effects vs voice / effects over the voice / bed against the voice (est.)" balance number in this block was measured BEFORE the 1 Dec fix of scripts/qa/ref-lab.py (the voice level was a median and sentence-first syllables counted as effects, so it read about 20 dB higher than the Output QA SOUND DETAIL gate on the same MP4: +5.7 dB against -16.7 dB on the event-poster reel). Treat them as unreliable; do not compare new lab runs to them. The fixed lab reads n/a for the effects level where the voice covers the track (our reels: 82-91 %) and says to read SOUND DETAIL; the bed-against-voice figure is now against the speech peak (about 6-7 dB lower than before).
READ THIS FIRST: v2 counts at 30 fps, so its "actions a second" (refs 4.8-6.5, median 6.1) is NOT the 10 fps number of the 28 Nov table (3.5); compare v2 numbers only with v2 numbers. Sound sync sits near chance (about 1 hit a second puts a random hit within 80 ms of an action 15 % of the time; references 16-25 %, ours 12-23 %), so only the SIGN of the median offset and the "any hit within 250 ms" share (refs 42-52 %) mean something. Balance is an estimate from the mixed track (voice syllables are hits; a mislabelled voice window moves the dB by a few).
| | actions/s (30 fps) | camera removed | sound within 80 ms | any hit within 250 ms | median offset | effects vs voice (est.) | music bed (est.) | sameness vs nearest of last 3 |
|---|---|---|---|---|---|---|---|---|
| ref 15 | 6.46 | 6.46 | 21 % | 50 % | -9 ms | +0.9 dB | -17 dBFS (-6 vs voice) | - |
| ref 16 | 6.36 | 6.36 | 25 % | 52 % | -21 ms | +4.4 dB | -25 (-12) | - |
| ref 18 | 4.76 | 5.00 | 16 % | 48 % | -20 ms | +3.6 dB | -29 (-14) | - |
| ref 19 | 5.76 | 5.93 | 16 % | 42 % | -30 ms | +3.8 dB | -23 (-9) | - |
| reference median | 6.1 | 6.1 | 18 % | 49 % | -20 ms (sound early) | +3.7 dB | -24 (-10 vs voice) | reference pairs 46-62, threshold 67 |
| ours: web popover (r2) | 4.93 | 4.93 | 23 % | 50 % | -15 ms | -3.5 dB | -25 (-10) | 47 (flag off) |
| ours: tech tag-relay (2.5D) | 4.67 | 4.57 | 22 % | 50 % | +9 ms | +1.7 dB | -28 (-12) | 73 vs ai-words: FLAG |
| ours: 3D kit v7 r6 | 4.85 | 4.85 | 20 % | 43 % | +45 ms | -7.3 dB | -38 (-20) | 56 vs tag-sounding |
| ours: Turns Out text-on-photo | 4.84 | 4.78 | 12 % | 29 % | +16 ms | n/a (2 effects) | -22 (-6) | 50 vs price-list |
New readings: (1) CAMERA: the references barely use a translating camera (1-3 % camera frames), so removing it changes nothing for them or for the 2.5D and web reels; v7 has 12 % camera frames and translation explains only 1 % of them (its 3D camera zooms and orbits), so its true count is still its raw count. The compensated count is therefore the same story as before: ours sit at 4.6-4.9 a second against 6.1. (2) SYNC: references' sound sits 9-30 ms EARLY (it leads the picture), v7 sits 45 ms LATE and Turns Out 16 ms late, web popover 15 ms early. (3) BALANCE: references' effects sit 1-4 dB OVER the voice with the music bed 6-14 dB under it and no ducking; v7's effects sit 7 dB UNDER the voice and its bed is 20 dB under (-38 dBFS, nearly silent), popover's effects 3.5 dB under; Turns Out's bed is only 6 dB under the voice. (4) COLOUR: calibrated threshold 67; the tech tag-relay reel is 73 against the tech reel before it (ai-words): the lab flags the exact reel the owner called "like the previous reel" on 28 Nov (rule changed after this run: the nearest earlier reel decides, not the mean, which read 56). Palettes: popover black + dark red + green accent (hue 38), tag-relay near-black purple (hue 262, saturation 39 %, contrast 21 %, flat), v7 near-black blue-grey (242), Turns Out dark plum + pink (328). References are light grounds (#e0e1e6, #e8e6e8, #f2f6f5, #edebeb, 45-70 % of the frame, contrast 47-93 %) with ONE magenta or violet accent of 1-6 %; all four of ours are dark grounds (contrast 21-58 % for the tech reels).
Gaps per channel (top 2-3, each tied to a kit piece or a reviewer question, STUDY RULES 2):
- WEB (popover r2): (1) still share 0.33 against 0.06 and 24.7 moves per 10 s against 43.7: KIT PIECE KREF.liveScreen (typing prompt, rows filling, ticking badge, button turning to a check) in every still stretch, plus KREF.tick on each small UI change. REVIEWER QUESTION: name every second where nothing moves inside an object. (2) things moving at once 1.5 against 2.0: start the next action before the last one settles (overlap 0.2 s). (3) effects 3.5 dB under the voice while references sit 3-4 dB over: lift effects +6 dB or duck the voice 3 dB under each hit. REVIEWER QUESTION: are effects at least level with the voice?
- TECH 2.5D (tag-relay): (1) COLOUR: 73 against ai-words, flat purple-black (contrast 21 %): change the GROUND (a light or mid ground like the references, or a clearly different hue 40+ degrees from 262) and the accent, not only the layout; KIT PIECE: a ground swap per beat in a new palette (design/tech-direction.md palette list; ref 22's ground swap). REVIEWER QUESTION: is this reel's ground hue 40+ degrees from the last tech reel's, and is contrast over 50 %? (2) still share 0.11 against 0.06 and moves 31 against 44: KREF.numberFill and KREF.keyword in the still stretches. (3) actions 4.6 against 6.1: more small actions inside objects already on screen (KREF.liveScreen, KREF.tick).
- TECH 3D kit v7 (r6): (1) moves 20.6 per 10 s against 43.7 and a 3.4 s longest still: KREF.liveScreen inside the app screens on show plus KREF.handoff between objects; v7 must not add camera moves (12 % of frames are camera already). REVIEWER QUESTION: any still over 1.5 s with nothing moving inside an object? (2) sound 45 ms LATE and effects 7 dB under the voice with a bed at -38 dBFS: place each effect 20-30 ms BEFORE its picture frame (references lead by 20 ms), raise effects to about +2 dB over the voice and the bed to about -26 dBFS (10-14 dB under the voice). REVIEWER QUESTION: does each hit land on or just before the frame it belongs to, and are effects at least level with the voice? (3) actions 2.05 a second at 10 fps against 3.47: the same live-screen pieces.
- TURNS OUT (text-on-photo): (1) sound: 0.80 hits a second against 1.13 and only 12 % of actions with a hit within 80 ms (29 % within 250 ms against 49 %): a sound hit on every text arrival and every sticker (KREF.tick is the one-line cue; write it into the c3 build's beat list). REVIEWER QUESTION: does every visible change have a sound? (2) the music bed is only 6 dB under the voice (references 10-14): lower it 4-6 dB. (3) actions 4.8 against 6.1: pops and settles on the photo's own parts (an object nudges, a label ticks) inside the held photo; no new camera moves.
- Turns Out 29 Nov (tap-targets): gap 1 sound on every change: closed (1.31 hits/s, 27 % within 80 ms, still +27 ms late), gap 2 bed lower: partly (-9 dB under the voice, aim 10-14), gap 3 small actions in the held object: partly (still share 0.06, 63 moves per 10 s, but onsets below text-on-photo); actions 4.49/s, longest gap 1.4 s
- Turns Out 29 Nov (all-caps, render 2): gap 1 sound on every change: closed (1.17 hits/s), gap 2 bed lower: closed (11 dB under the voice), gap 3 small actions in the held object: partly (reading light through the fixes, 6 picture gaps over 1 s); actions 3.39/s (picture 2.44), longest gap 1.5 s
Calibration note: the threshold of 67 comes from 6 reference pairs (46-62) that are unrelated reels, so it is a "much more alike than strangers" line. Within a channel a shared palette is normal; the flag fires only when the nearest earlier reel is about as alike as the most alike pair of strangers.

Lab v2 result lines (the reviewer re-ran the lab on the real MP4, refs-study run 46212901102):
- WEB 29 Nov showreel-51-fieldsize: gap 1 not closed: still share 0.38 (popover 0.33, reference 0.06), 25.0 moves per 10 s (popover 24.7, reference 43.7); picture onsets 3.33 a second; the timeline is 2 4 5 4 6 7 7 then 1 2 1 1 0, so 0-7 s is busy and 7-12 s is almost still (gap 10.7-12.0 s)
- WEB 29 Nov showreel-51-fieldsize: gap 2 not closed: 1.23 moving at once in the picture (1.69 with sound onsets; popover 1.5, reference 2.0); peak 7 at the fix, but the typing, count and ghost lines mostly take turns
- WEB 29 Nov showreel-51-fieldsize: gap 3 not closed: effects -3.8 dB against the voice (estimate; popover -3.5 dB, references +1 to +4 dB), no ducking (-6.6 dB), bed -25 dBFS; sound hits 1.00 a second, sync +33 ms late
- TECH 29 Nov showreel-tech-hz1100 render 2 (refs-study run 46215466818): gap 1 colour closed (hue 122 against 262, contrast 28 %, SAMENESS 63 against 67) | gap 2 still share closed (0.05) but the payoff hold 25.3-27.6 s shows no countable action | gap 3 actions not closed (1.91 a second against 2.5; render 1 1.88); effects +2.6 dB over the voice, bed -9 dB, sound -21 ms early. Next 2.5D tech reel: actions big enough to count at map scale (tile pops 1.25x, a dot running the pipeline), not more tiny ones.
- LAB 29 Nov tech hz1100 rework (Owner answers run 46227641835): gap 1 colour CLOSED (hue 102 against 262 / 261 / 231, SAMENESS nearest 60 against 70; contrast 30 %, aim 50 %+ not met) | gap 2 still stretches NOT CLOSED (still share 0.02, but 5 gaps over 1 s, longest 2.0 s: 8.5-9.7, 14.9-16.6, 17.4-18.5, 18.5-20.5, 21.7-22.8 s) | gap 3 actions CLOSED on the count (2.88 picture onsets a second against 2.5; local 10 fps preview 4.12, so preview / real is about 1.4) but the sound is NOT met: effects -6.0 dB under the voice (render 2 +2.6), sound +81 ms late (render 2 -21 ms); bed -13 dB (met). Lesson: a shorter, denser voice pushed the effects under it, so re-check the balance after every voice change.
- LAB 29 Nov tech hz1100 last render (Owner answers run 46232010494): gap 1 colour CLOSED (mean hue 98 against 262 / 261 / 231, SAMENESS nearest 60 tag-relay against 70, mean 53; contrast 34 %, aim 50 %+ not met) | gap 2 still stretches NOT CLOSED (still share 0.02, but 5 gaps over 1 s, longest 2.0 s: 4.3-5.7, 8.4-9.8, 10.9-12.5, 15.5-17.1, 18.5-20.5 s; the gaps moved, they did not shrink: the 0.3 s whole-card brightness pulses at 9.55, 10.2, 10.85, 16.05, 16.65, 19.65 s did not count) | gap 3 actions met on the count (2.79 picture onsets a second, rework 2.88, aim 2.5) but the sound is NOT met: effects -5.0 dB UNDER the voice (rework -6.0; refs +1 to +4), sound +69 ms LATE (rework +81; refs about 20 ms early), 15 % of actions with a hit within 80 ms; hits +6.0 dB over the median, bed -29 dBFS / -12 dB under the voice (met). Cause of the sound miss: scripts/showreel/detail.py sets every tick / pop / blip to TARGET_DB -13 under the speech peak, scaled only by g against the reel median g, so doubling every g in the scene changes nothing; the fix is a per-reel detail level in sound.py / detail.py, not the scene.

Lab v2 result lines for the reference-first web reel (the reviewer re-ran the lab on the real MP4, refs-study run 46230328904; BETTER THAN BACKUP: yes):
- WEB 29 Nov showreel-53-formfixes: gap 1 partly closed: still share 0.24 (backup 0.38, reference 0.06), 23.7 moves per 10 s (backup 25.0, reference 43.7), 3.76 picture actions a second (backup 3.33), no gap over 1 s (longest 0.9 s; backup 1.3 s), no still tail; moves are fewer than the backup and the stage holds after each green toast (6.0-6.5, 11.5-12.2 s) are still the stillest parts.
- WEB 29 Nov showreel-53-formfixes: gap 2 partly closed: 1.38 moving at once in the picture (1.79 with sound; backup 1.23 / 1.69, reference 2.0), peak 6; the pill, chip, headline and stage do change together on each item (km1 5.167 s), but between beats one thing moves at a time.
- WEB 29 Nov showreel-53-formfixes: gap 3 closed: effects +2.9 dB against the voice (estimate; backup -3.8 dB, references +1 to +4 dB), bed -24 dBFS (9 dB under the voice, inside 8-14); still no ducking (-0.1 dB) and the sound lands +102 ms late (references lead by about 20 ms).

### R-ref 29 Nov 2026 · ids 20 and 22 (lab run 46183263375, 3D kit v7 r6 measured in the same run)
Crop of both: 1038x1914 (phone recording, app header and buttons cut); ours 1080x1734.
**Ref 20 (11.1 s, owner note: "our 3d kit seems to be using this audio transcript approach, we should not copy anything as is").** A fast brand-story short on a "late to the race" topic: dark hero object centred, a road of logos, a 2025 / 2007 rewind counter, a hard switch to a white ground with a cartoon host and a phone card. The spoken words run as a live one-line subtitle at the top of the frame.
- Scorecard: 2.43 actions/s (picture 1.8, camera removed 3.52 at 30 fps), 2.5 moving at once, longest gap 2.6 s (2.8-4.2, 4.5-7.1), cuts 27/min, moves 33 per 10 s (0.37 s, overshoot 19 %), sound hits sync within 80 ms 4 %, median -73 ms (early), voice 77 %, music bed -14 dB under the voice, palette #17171b 52 % then #eae9e9 33 % (hue 22, sat 12 %).
- Action count: the busiest seconds (8-9 s) hold 6 picture actions: phone enters, DELAYED stamp, a card slides in, rows fill, caption word changes.
**Ref 22 (79.9 s, no note).** An explainer on a numbers study ("are vibe-coded apps making money"): light and dark grounds alternate by beat, a magnifier over a dense app grid, a count-up (1,900,000) with sparks, an envelope reveal with a SHOCK stamp, a live checker log, phones and browser cards stacked, a big 7.6 % with a grid that fills.
- Scorecard: 4.03 actions/s (picture 3.55, camera removed 6.41), 2.5 moving at once, longest gap 2.3 s (16 gaps over 1 s, all short), cuts 15/min, moves 51 per 10 s (0.40 s, overshoot 29 %, mostly overshoot-and-settle), sync within 80 ms 19 %, median -32 ms, voice 85 %, effects +5.2 dB over the voice, music bed -12 dB under the voice, palette #edecea 49 % / #151413 31 % (hue 31, sat 10 %).
**Ours, 3D kit v7 r6:** 2.40 actions/s (picture 2.05, camera removed 4.85), 1.34 moving at once (picture), longest gap 3.4 s (4.9-7.3, 7.8-9.9, 10.9-14.3), moves 20.6 per 10 s, sync within 80 ms 20 %, median +45 ms (late), voice 53 %, effects -7.3 dB under the voice, bed -20 dB; hue 242, sameness 49 against threshold 70 (distinct). GAP lines of the run: moves per 10 s 51 % short, things moving at once 40 % short, longest silence 28 % worse.
**Coverage card (STUDY RULES 6):**
1. Motion density: MEASURED above (ref 22 3.55 picture actions/s, ours 2.05).
2. Move timing and easing: MEASURED (0.37-0.40 s, overshoot 19-29 %; ours 0.50 s, 26 %): ours is slower on every move.
3. Camera language: MEASURED camera share 14 % (ref 20), 6 % (ref 22), 30 % (ours); LOOKED sheets 0-10.5 s: both references stay on flat cards and cut, ours flies a 3D camera.
4. Transitions: LOOKED ref 20 at 5.5-6.0 s (shatter into a white wipe) and ref 22 at 3.5-4.5 s (blur-slide from a light card to a dark one), 11.0 s (blur-out to the next card): cut or wipe in a blur, never a move through space.
5. Captions: LOOKED ref 20 strip 0-10.5 s: one line at the very top, 1-3 words, older words grey, newest bold white, key word in a blue selection box with corner handles. Ref 22 (0-19.5 s): the phrase builds in the upper third, key words boxed in orange. Ours v7 s01 sheet: the same top line, grey-old, bold-new and a blue corner-bracket box. See OWNER CONCERN below.
6. Typography: LOOKED both: a clean grotesque, subtitle about 60-70 px high at 1080 wide, headline numbers 150-600 px, the keyword jumps in size (ref 22 "7.6%" fills a third of the frame); MEASURED line heights 144-615 px in the key strips.
7. Layout: LOOKED: ref 20 hero in the upper half, empty ground, caption at the very top, the Instagram right column free; ref 22 cards fill the middle, bottom third free.
8. Colour and light: MEASURED palettes above; ref 20 and 22 are near-neutral (saturation 10-12 %) with one warm accent; ref 22 swaps light and dark by beat; ours is cool violet-teal (hue 242), sameness 49, distinct from our last 3.
9. Sound: MEASURED above: hits 0.6-1.1 a second in the references, music bed -12 to -14 dB under the voice, effects 0-5 dB over the voice; ours effects sit 7 dB under the voice and 45 ms late.
10. Voice: MEASURED share only (77 % and 85 % voiced, against 53 % in ours): the references speak nearly without pause; pace in words a second not measured (N/A: no transcript in the lab).
11. Script and story: LOOKED: ref 20 hook is a claim in the first words ("it's ... Apple looks ..."), a time jump, a payoff in the last 3 s; ref 22 hook is a question, then a stat, a reveal and a ranked list; both end without a call to action on the frames seen. Ending/loop: ref 22 ends on a list, unverified.
12. Performance: LOOKED the app-chrome counters (small text, read as approximate): ref 20 right column about 17.5K / 171 / 9.7K / 9.4K; ref 22 about 561 / 347 / 1,037. Not shown: views.
- WE TAKE (channel tech, 3D kit and 2.5D): (a) ref 22's count-up with sparks and a live checker log that ticks as the number rises (KREF.liveScreen + numberFill already exist: use them in the long stills of v7); (b) ref 22's blur hand-off between light and dark cards, and a ground swap per beat as a colour-world move (in our own palette); (c) ref 20's hard-cut rhythm: 27 cuts a minute against our 0, as flat insert cards between 3D shots; (d) ref 22's "keyword grows to a third of the frame" jump; (e) a magnifier or a stamp landing on an object (our own stamp wording).
- WE DO NOT TAKE: ref 20's top one-line grey-fade subtitle with a blue selection box and corner handles, its logos, host cartoon, script and the 2025/2007 rewind counter; ref 22's orange keyword boxes, the envelope with SHOCK, its numbers, phones and brand screens, its beige-and-black look as a whole.
- OWNER CONCERN ref 20 vs 3D kit v7 (owner, 29 Nov): TOO CLOSE: the spoken line (top, one line, 1-3 words, older words grey, newest bold, blue selection box) and the same box on the headline words (ONE TOOL, 3 APPS, 8 TOOLS, TANGLED, LESS WIRING). Not alike: the 3D scene, hub and cables, colours, apps, script, counters. THE CHANGE (sent to the v7 and Inputs sessions): drop the selection box and corner brackets everywhere; the spoken line goes to the lower third as two short lines in another face (rounded or mono), the whole phrase visible at once, only the current word lifts 6 px and takes the accent colour, no grey fade of older words; keyword emphasis by an underline draw or colour, never a box; headline words sit on the object they name with the number counting; keep v7's own cool colour world.
- Kit piece (rule 2): CAPTION "phrase" in scripts/explainer/kitref.js (dated todo line, 29 Nov): whole phrase visible, current word lifts and takes the accent, underline draw on the keyword, safe-zone aware, no box. Reviewer question: design/critic.md "Caption and box likeness".

### Counter re-calibration 29 Nov (action-count.py and ref-lab.py: a cell is also active at 6 % of its pixels over 80 levels; Owner answers run 46279427225, refs 15, 16, 18, 19 and the three reels posted 29 Nov)
RESULT: the scale did NOT move. The new rule adds almost nothing on top of the old one, so the references' numbers stay comparable and STUDY RULES (rule 8) keep the 28 Nov scale (reference median about 3.5 picture actions a second at 10 fps, 6.1 at 30 fps). Before (28 Nov / Lab v2) to after, picture actions a second at 10 fps: ref 15 3.42 -> 3.46, ref 16 3.59 -> 3.50, ref 18 3.08 -> 2.89, ref 19 3.53 -> 3.50 (median 3.47 -> 3.48); ours: Turns Out all-caps 2.44 -> 2.44, tech hz1100 2.79 -> 2.67, web formfixes 3.76 -> 3.46. At 30 fps (camera removed): ref 15 6.46 -> 6.96, ref 16 6.36 -> 6.26, ref 18 5.00 -> 4.65, ref 19 5.93 -> 5.85.
READ: the small pops and pulses were mostly counted already; a few counts fell (hz1100, formfixes, ref 18) because the extra active cells now sit inside the 0.3 s "recent" window of a neighbouring region and hide a later onset (a reading from the code, not tested). Lively reels do NOT read more lively with the finer rule, so the gap to the references (3.5 a second) stays as measured. The sound lines of this run (effects vs voice, sound timing) are from the OLD mixer: hz1100 -5.0 dB, +49 ms; formfixes +0.1 dB, +102 ms; all-caps -3.9 dB, -1 ms. The first reels with the calm mixer are the 30 Nov builds; the new aim is fewer, softer effects under the voice, not references' +1 to +4 dB.

### Lab v3 results (29 Nov 2026; Owner answers runs 46282115543 and 46282154177; refs 15, 16, 18, 19, 20, 22 against the three reels posted 29 Nov: Turns Out all-caps, tech hz1100 and web formfixes (the web reel that went out; fieldsize was never posted and is only a comparison))
NOTE (1 Dec 2026): every "effects vs voice / effects over the voice / bed against the voice (est.)" balance number in this block was measured BEFORE the 1 Dec fix of scripts/qa/ref-lab.py (the voice level was a median and sentence-first syllables counted as effects, so it read about 20 dB higher than the Output QA SOUND DETAIL gate on the same MP4: +5.7 dB against -16.7 dB on the event-poster reel). Treat them as unreliable; do not compare new lab runs to them. The fixed lab reads n/a for the effects level where the voice covers the track (our reels: 82-91 %) and says to read SOUND DETAIL; the bed-against-voice figure is now against the speech peak (about 6-7 dB lower than before).
READ THIS FIRST, how far to trust each reading: (1) TEXT counts are upper bounds. "Words on screen" (refs 8-31, ours 15-41) and "new words a second" (15-51) count every word tesseract reads at 4 fps, including small UI text and misreads that flicker between samples; "text on frames" is 100 % for everyone, so it separates nothing. Use them only side by side, and confirm on the strips. Word-box sizes are word boxes (a little taller than the caps); the median is pulled down by small UI words, the LARGEST box and the keyword-to-body ratio are the useful numbers. Highlight kinds are read at 4 fps (a highlight that steps faster than 4 a second is missed). (2) BEAT is weak for almost every video: strength is 0.02-0.08 for all six references and for hz1100 and formfixes (0.13), only Turns Out all-caps reads a steady pulse (0.22); the voice and effects sit in the same track, so a tempo is a guess unless strength is 0.15+. Next to its chance share, the beat share means something only for ref 15 (54 % against 30 %), ref 20 (38 % against 26 %) and all-caps (59 % against 50 %); everywhere else it is chance. (3) PERFORMANCE is read from the button column top to bottom as likes, comments, shares; a hidden count shifts the order, so treat the order as likely, not proven (ref 15 shows comments over likes, which is unusual). Views were never visible. Counts are as shown in the recording on the day it was made.
| | largest word px | median word px | keyword / body | caption style | most text | tempo (strength) | cuts on a beat (chance) | performance (recording) |
|---|---|---|---|---|---|---|---|---|
| ref 15 | 194 | 28 | 4.8 | words appear one by one; one static accent word | top centre | 111 (0.06) | 54 % (30) | 437 / 1,203 / 340 |
| ref 16 | 262 | 26 | 9.9 | words appear one by one | middle centre | 90 (0.03) | 23 % (24) | 97 / 366 / 417 |
| ref 18 | 160 | 40 | 4.0 | words appear one by one | bottom centre | 73 (0.06) | 18 % (19) | not shown |
| ref 19 | 170 | 25 | 5.5 | word-by-word highlight; words appear one by one | top centre | 112 (0.02) | 27 % (30) | 857 / 163 / 837 |
| ref 20 | 156 | 66 | 2.9 | whole lines | middle right | 96 (0.07) | 38 % (26) | 888 / 5K / 9,714 |
| ref 22 | 95 | 21 | 4.7 | word-by-word highlight; words appear one by one | top centre | 106 (0.04) | 28 % (28) | 561 / 347 / 1,037 |
| ours: Turns Out all-caps | 128 | 35 | 3.6 | word-by-word highlight (1 line), static accent word | not copied here | 188 (0.22, steady) | 59 % (50) | not a phone recording |
| ours: tech hz1100 | 70 | 34 | 2.7 | words appear one by one | not copied here | 100 (0.08) | 30 % (27) | not a phone recording |
| ours: web formfixes (posted) | 102 | 34 | 3.0 | words appear one by one; static accent word | top left | 184 (0.13) | 21 % (49) | not a phone recording |
| ours: web fieldsize (comparison, never posted) | 118 | 42 | 2.8 | words appear one by one | not copied here | 158 (0.11) | 46 % (42) | not a phone recording |
What it says: (1) KEYWORD JUMP: references run the largest word 4-10 times the median word (median 4.8) with the biggest box 156-262 px at 1080 wide; ours are 2.7-3.6 times with the biggest box 70-128 px. hz1100's biggest word is 70 px (ref 22, the small-type reference, 95 px; the others 156 px and up): tech and web carry no real keyword jump. Needs: KIT PIECE KREF.keyword at 180+ px for one word per beat; REVIEWER QUESTION: is the biggest word on any key moment under 150 px? (2) CAPTION STYLE: 4 of 6 references move or build words inside the line (word-by-word highlight in refs 19 and 22, words one by one in 15, 16, 18 and 19, 22); ours build words one by one but only formfixes and all-caps keep a static accent word; no reel of ours has a moving highlight except one line of all-caps. Needs: KREF.caption "phrase" highlight (todo line exists); REVIEWER QUESTION: does a highlight move through the caption line? (3) BEAT: the references' music is not a steady pulse either (strength under 0.08), so there is no beat gap to close with this method; only ref 15 and ref 20 cut near a beat at a rate above chance. Not a build target until the music bed can be measured alone. (4) SOUND TIMING (from row 9): the lab's v2 sync still stands: formfixes puts only 13 % of actions within 80 ms of a hit (median +102 ms late), hz1100 14 % (+49 ms), fieldsize 19 % (+33 ms), all-caps 28 % (-1 ms, the best); formfixes' effects sit +0.1 dB against the voice. Lab gaps: web formfixes late by 100 ms is the largest.
Lab itself: OCR word counts need a size floor (words under about 20 px at 1080 wide are mostly UI noise) before they can rank reels; beat needs the bed alone; both noted in design/todo.md.

### R-ref 30 Nov 2026 · ids 23 and 24 (lab run 46323546142; ref 24 is a screenshot, so the lab cannot read it and it is LOOKED at from its preview, run 46324288705)
**Ref 23 (43 s phone recording, owner: "I like the overall flow and animation of this video. I think we can take everything from this particular video").** A "How to edit a video with Claude" tutorial in seven numbered steps (Open, Write a prompt, Add a reference, Add materials, Upload, Ask, Grab a coffee, then a bonus "Revision? Ask again"), a payoff line and a comment prompt. Crop 1038x1914 (app header, caption and buttons cut). One warm cream ground (#ece6da, hue 35, saturation 7 %) with one terracotta accent; a grotesque for the step title, a serif italic for accent words and the payoff.
- PATTERN, the grammar: (1) every step is a SCENE with a fixed anatomy: a small "STEP n / 7" tag and progress dots at the top, the step title in a bold grotesque (about 60-70 px at 1080 wide) with its key word underlined or coloured, ONE product card in the middle that does the thing (a prompt box that types, a video card that plays, a file grid that fills, a ring that counts 0 to 100), a ghost numeral behind the card, and one spoken line at the bottom whose last word takes the accent. (2) Steps change by a fast blur-and-slide (about 0.3 s, 20.5-20.8 s strip: card blurs out, next scene's ghost numeral and title are already there), never a camera move. (3) The counter word ("One." "Two." "Three.") is the first thing of each step, so the viewer always knows where they are. (4) The hook builds on the frame: "How to" then "edit a" then the big word "video." with a filmstrip sliding under it, then the claim "It's stupidly easy." and a fan of seven numbered cards that shows the whole list in one glance before step one (3.0-5.0 s). (5) Payoff beats: the coffee ring counts up while the picture is calm (28-32 s), a strike-through of "Hours of editing" then "Not anymore" in a serif (35-38 s), a last card pair (video card, growing bar chart) and a comment prompt with a keyword chip ("Comment VIDEO") that types into a comment box (42 s).
- Scorecard (ref 23 against our Turns Out card-margins, same run): picture actions/s 3.74 vs 3.00, moving at once 1.96 vs 2.54, longest gap 1.9 s vs 1.1 s, cuts 2.8/min vs 0, moves 34.9 per 10 s (0.33 s, overshoot 27 %, typical ease-in) vs 53.1 per 10 s (0.47 s, 29 %), camera share 3 % vs 1 %, sound 1.35 hits/s vs 1.31, sync within 80 ms 25 % (median -41 ms) vs 13 % (-5 ms), voice 79 % vs 57 %, effects +4.9 dB vs +5.1 dB (old mixer), bed -10 vs -9 dB under the voice, words on screen 8.8 vs 21.8, new words/s 9.6 vs 17.6, largest word box 184 px vs 90 px, median 56 vs 32, keyword/body 3.3 vs 2.6, palette hue 35 sat 7 % vs hue 29 sat 21 % (SAMENESS of card-margins: LOOKS LIKE THE LAST REELS, nearest 77, threshold 70).
**Coverage card (STUDY RULES 6), ref 23:**
1. Motion density: MEASURED 3.74 picture actions/s, 10 gaps over 1 s (longest 1.9 s), 1.96 moving at once; the busiest seconds (20, 28-30, 40) hold 10-12 actions, the calm ones 0-2 (a deliberate rhythm: busy step, calm step).
2. Move timing and easing: MEASURED median 0.33 s, travel 17 %, overshoot share 27 % (overshoot and settle on cards, ease-in on exits); ours 0.47 s: the reference moves a third faster.
3. Camera language: MEASURED camera share 3 %, cuts 2.8 a minute; LOOKED sheets 0-43 s: flat cards, no camera move at all; change comes from the scene swap.
4. Transitions: LOOKED strip 20.0-20.8 s and sheet 12-16 s: blur-out plus slide of the old card, the new scene's ghost numeral fades in behind; at 38.0 s a blur dissolve into the payoff scene.
5. Captions and on-screen words: MEASURED text on 100 % of samples, top centre (title) plus a bottom line, 8.8 words on screen, 9.6 new words a second, words appear one by one; LOOKED: a title that stays for the whole step (not a transcript), a one-line spoken caption at the bottom with the last word in the accent colour.
6. Typography: MEASURED largest word box 184 px (the hook word "video." about 250 px), median 56 px at 1080 wide, keyword/body 3.3; LOOKED: a heavy grotesque for titles, a serif italic for accent words and the payoff, a mono for file names inside cards.
7. Layout: LOOKED: title in the top fifth, the card centred and large (about 60 % of the width), the spoken line in the lower third above the Instagram caption block, the top and bottom never empty for more than a step change.
8. Colour and light: MEASURED palette above (near-neutral, one terracotta accent); LOOKED: one ground for the whole reel, depth only from soft card shadows and a pale gradient at the bottom.
9. Sound: MEASURED 1.35 hits/s (mid 0.84), 25 % of actions with a hit within 80 ms, median -41 ms, bed -25 dBFS (est.), effects +4.9 dB against the voice (est.); no beat (strength 0.06). We keep the calm mixer; only the early lead (-41 ms) is worth taking.
10. Voice: MEASURED share only: 79 % voiced; pace not measured (N/A, no transcript in the lab).
11. Script and story: LOOKED: hook is the claim plus the effort ("how to ... stupidly easy ... only 7 steps"), a counted list the viewer can follow, a payoff line ("Videos -> income"), ends on a comment prompt with a keyword; seven steps in 43 s is about 4.5 s a step.
12. Performance: MEASURED likes 4 (a new post); views not shown.
- WE TAKE (all channels, in our own look): (a) the step scene anatomy and the counted-list fan on the hook; (b) title-stays-while-the-object-does-the-thing, with the spoken line separate at the bottom; (c) the fast blur-and-slide scene swap; (d) the count-up ring that runs while the picture is calm; (e) the strike-through-then-replace payoff line; (f) a ghost numeral behind each step.
- WE DO NOT TAKE: its cream-and-terracotta colour world as a whole, its serif and grotesque pair as a pair, its product (an AI assistant), its app card designs and screens, its copy, its comment keyword; every reel keeps its own channel palette and fonts.
- Kit piece (rule 2): KREF.stepScene in scripts/explainer/kitref.js (dated todo line, 30 Nov): one function that takes {n, of, title, key, card, line} and draws the tag, progress dots, ghost numeral, title with its key word underlined, the card slot and the bottom line, and swaps scenes with a 0.3 s blur-slide. Reviewer question: design/critic.md "Step scenes and top margin" item 1.

**Ref 24 (Turns Out screenshot, 720x1566, reel area 720x1280 = 1080x1920 at x1.5; owner: "We have lots of empty space on the top, and it feels like we are still overlapping the transcripts. This should be addressed tonight if possible").** A "do not write in capitals" design reel: the frame shows a dark panel with the headline "Why does it shout?" and a second line "It's hard to read.", under them a pill "HARD TO READ", then a cream sale card with its own tags ("ALL CAPS", "A WALL") on a wood ground.
- LOOKED (the preview, measured on the screenshot and scaled to 1080x1920): the headline top sits at y about 414 px, so the top 21 % of the frame (y 0-414, of which 0-250 is Instagram's own bar) is empty dark ground: about 160 px of it is usable space nobody uses. The second line ("It's hard to read.") has its bottom edge at about 660 px; the "HARD TO READ" pill starts at about 657 px and the card at about 755 px, so the spoken line and the pill TOUCH (no gap), and the line is the same lane as the stage's own labels: that is the "overlapping the transcripts" the owner sees (the transcript lines and the scene's tags share one band). Headline cap height about 60 px at 1080, line gap between the two lines about 170 px (looser than the line to the pill), the card is only 55 % of the frame width and ends at y 1710 with 200 px of wood below.
- Coverage (ref 24, a still): 1 N/A (still); 2, 3, 4, 9, 10 N/A (still); 5 LOOKED: two lines, key words coloured (gradient on "shout", amber on "hard"); 6 LOOKED: heavy wide grotesque, about 60 px caps, two sizes only; 7 LOOKED: see above (dead top 160 px, text touching the pill, card too small); 8 LOOKED: dark navy panel over warm wood, one accent per line; 11 LOOKED: hook is a question then a verdict line; 12 not shown.
- THE FIX, rule for the c3 builders (now rule P3 in design/rules-c3.md, owner request 30 Nov): (1) the text block (headline, then the spoken line) starts at the top of the safe zone: its first line's top edge at y 250-290 of 1920, NOT 414; the two lines sit 40-60 px apart (not 170). (2) the stage (card, ring tags, pills) starts at least 60 px under the bottom edge of the last text line, in every frame (measure it: the lowest text pixel to the highest tag or ring pixel; under 48 px = a defect). (3) No tag, pill or ring sits ABOVE the card inside the text lane: every label attaches to the card's own edge or inside it; a label that must sit above is part of the text block and counts as a line. (4) The space won at the top goes to the stage, not to padding: the card grows to 70-75 % of the width and its centre moves up about 100 px, so the bottom 200 px of wood shrinks to 100 px. (5) The text block and the stage are two separate zones that are never both animated into the same band: a spoken line that is on screen keeps its lane for the whole line; a pill that needs the lane waits until the line has finished. Kit piece: DT.lanes(top, text, gap) in scripts/channel3/design (dated todo line 30 Nov): returns the text rect and the stage rect so a scene cannot place a stage label inside the text lane; Output QA gets the overlap check already in design/todo.md (26 Nov, "chip-ba..."), now with the 48 px gap as its FAIL. Reviewer question: design/critic.md "Step scenes and top margin" items 2 and 3.
- LAB v3, web 30 Nov (showreel-54-accent, render 1, run 46329332885): picture actions 4.30 a second, longest gap 0.8 s, still share 0.17, camera 0 %; largest word box 216 px at 1080 against 102 px (formfixes): the keyword-jump gap is closed; sound within 80 ms 19 %, median -5 ms (not late); caption highlight not closed. Reviewer's per-gap verdict follows.
  - Reviewer 30 Nov, gap 1 keyword jump: closed (216 px, the colour word whole and bold on every strip; references 156-262 px).
  - Reviewer 30 Nov, gap 2 still share and things moving at once: partly (longest gap 0.8 s, none over 1 s: closed; still share 0.17 against the references' 0.06 and 1.62 moving at once against 2.0: not yet).
  - Reviewer 30 Nov, gap 3 sound timing and density: partly (median -5 ms, no longer late, density max 3 a second; only 19 % of actions within 80 ms against 25 % in ref 23, and the five high hook-word blips in the first 1.2 s are the busy, sharp spot).
  - Reviewer 30 Nov, RENDER 2 (lab run 46337757816), gap 1 keyword jump: closed (216 px, 302 px at 6.4 s; keyword-to-body 5.6).
  - Reviewer 30 Nov, RENDER 2, gap 2 still share and things moving at once: partly (1.64 at once against 2.0; still share 0.21 against 0.06; the counter's one 1.7 s gap at 3.7-5.4 s is small controls under the cell floor while the top half holds 2.0-5.9 s: next time give the top half a beat in the setup).
  - Reviewer 30 Nov, RENDER 2, gap 3 sound timing and density: partly (23 % of actions within 80 ms against 25 % in ref 23, median -5 ms; the hook-word blips are gone, so the first second is calm).
- LAB v3, tech 30 Nov (showreel-tech-wifi-rtt, render 1, lab run 46335185368): picture actions 2.58 a second, moving at once 2.64, still share 0.02, longest gap 1.6 s (8 over 1 s), moves median 0.43 s; largest word box 96 px against 70 px (hz1100); caption: word-by-word highlight read; sound 6 element sounds, median -17.2 dB under the voice, sync median -51 ms (early), 13 % within 80 ms; SAMENESS nearest 56 (new colour world). Reviewer 30 Nov: gap 1 keyword jump narrowed, not closed (96 px, references 156-262); gap 2 caption style closed (current word lifts and lights, no box); gap 3 partly (actions 2.58/s met, longest gap 1.6 s over the 1.2 s aim; timing early and calm: closed). CRITIC: READY.
- Turns Out 30 Nov (event-poster, render 2, run 46334246959): gap 1 keyword jump: NOT closed (62 px fix titles, about 1.2x the caption words, aim 4x+); gap 2 sound sparse and soft: sparse closed (1.03 hits/s, bed 13 dB under the voice), soft disputed (lab estimate effects +5.7 dB over the voice vs Output QA median -16.7 dB under it); gap 3 small actions in the held poster: closed on the count (picture 3.39/s, longest gap 1.4 s vs 1.2 aim); sameness nearest 64 vs 70 (hue 106 vs 22/328/22)
- Turns Out 30 Nov (line-spacing, render 2, run 46369562650): gap 1 keyword jump: NOT closed (62 px fix titles, aim 4x+); gap 2 sound sparse and soft: closed on the Output QA gate (median effect level about -16 dB under the voice, max 3 sounds a second, bed 13 dB under the voice; the lab BALANCE estimate is not trusted, see the event-poster note); gap 3 small actions in the held card: picture 3.01/s (aim 2.5 met), longest gap 1.4 s vs 1.2 aim; sameness nearest 62 vs 70 (hue 202 vs 22 / 328 / 22)
