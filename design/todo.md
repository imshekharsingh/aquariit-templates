# Improvement to-do (owner, 1 Nov 2026)

Priority order for overall growth (more reach, followers and saves for less Claude time). The spare-usage night (CLAUDE.md, "Spare usage
night") works this list top-down, one item per push, and updates it: done items move to "Done" with the date. P1 = now, P2 = next, P3 = later.
Sources: design/webin20sec.md "Automation roadmap", design/channel3.md, the Results log (design/experiments.md) and the owner's brief of 1 Nov 2026.

## P1
- [ ] 17 Dec 2026 (open-items 63, client monotony note; daily audit): **PB.codeAct(line, token, target, fx)** kit piece: a typed code line lights, a token (tag, value, property) leaves the line on an arc, lands on its target and runs fx (draw grid, tether, resize, recolour); the line dims after; one sound per act. Lift it from scripts/explainer/80-anchor-flip.html once that reel posts; test scene + stills, no render; ask the client first (~$4-6). Until then storyboard-first.md rule 7b applies per scene.
- [ ] 11 Dec 2026 (owner chat ruling B on tech hdmi-price, option C): **TEXT CLEAR false positives on fine rib texture** (tooling job, after the 11 Dec post; ask the client for the spend first). preflight-all TEXT CLEAR is flaky on an unchanged, deterministic scene: on showreel-tech-hdmi-price it passed 5 of 14 runs; the hits move between runs (0.25-6.0 s) and sit on the coils' 0.9/1.7 dash rib texture and the light price tags, with no text box near (label "text"). Not fixed by a rAF wait before picture A, a --disable-gpu dumper (worse), a softer texture or a faster tag settle. Evidence: review/tech/showreel-tech-hdmi-price.textclear-hits.jpg, the review file. Find why A and B differ there (scripts/showreel/textclear.mjs / textclear.py ink mask) and make the check stable; then remove the hdmi-price qa.textclear_ok waiver from any later reel copied from it.
- [ ] 5 Dec 2026 (ref 29, design/references.md "R-ref 5 Dec 2026"; study rule 2 kit piece; owner's tech look target, rules-tech L2): **W3D.uiPanel(opts)** in the 3D kit (techkit lib3d.js): a dark OS-style panel drawn in code (title, 4-6 rows, toggles, a blue selection) that slides over the top 45 % of the frame in 0.3-0.5 s while the product stays visible; a cursor that moves on an ease-out path and clicks (ring 0.2 s), and a toggle or button that changes state on the click frame. Plus **W3D.linkArc(a, b)**: a thin green curve with a bright head dot that draws from one device to another in 0.3-0.5 s and stays as the link. Test scene and one stills sheet, no render.
- [ ] 5 Dec 2026 (ref 30, design/references.md "R-ref 5 Dec 2026"; web kit piece): **KM.glassControl(el, states)** in scripts/explainer/kitmotion.js: one pill control that runs idle -> press (scale 0.96, 0.12 s) -> fill sweep or count -> confirm word with a drawn tick and a 6-10 dot burst (0.3 s), and lights one line of the code card on each state change. Builds on KM.lit (4 Dec line).
- [ ] 5 Dec 2026 (Turns Out look study, design/archive/refs-report-c3-2026-12-05.md; study rule 2 kit piece; rules-c3 L2 C3): **DT.pencil(board, opts)** in scripts/channel3/design/core.js: a vermilion #D93A22 10 px round-cap stroke with a slight hand wobble that (a) draws a circle, strike or zigzag on a target in 0.35 s, (b) stands up and wipes the board left to right in 0.45 s out-expo, revealing the AFTER clone behind it, (c) parks at x 50 % for the half-and-half proof, (d) wipes back for the loop; one pencil-scratch sound (DT.S) per stroke. Build it in the 6 Dec Turns Out reel first, then move it into core.js.
- [ ] 4 Dec 2026 (R-premium card, design/references.md; study rule 2 kit piece): **KM.lit(el, opts)** in scripts/explainer/kitmotion.js: one key light from the top-left for a scene: top-edge highlight, a darker side slab (thickness), long soft contact shadow, embossed empty / filled controls, one specular sheen pass at a given time; shadows and gradients only (rules-web rule 12). App and kit work goes to the other account's queue when the owner says go; until then scenes write it inline (showreel-59-label rebuild brief). Also: the owner adds 2-3 clips of the R-premium creators to the app's references so the lab can measure them.
- [ ] **CRITICAL** 2 Dec 2026 (owner: "add it to to-do"): **Owner bar + input tracker.** 600+ rules sit across owner-feedback.md (104),
  critic.md (66), references.md (187), playbook, direction, improvements and mandatory; builders and critics cannot hold them, so only
  what is an automatic check sticks (wet-phone passed nearly every QA check and still missed every taste rule). (1) One page
  design/archive/owner-bar.md: the owner's top 15-20 rules in the owner's words, read first by every builder, stills check and critic; the rest
  becomes reference. (2) A status for every owner input: where it is enforced (QA check / critic / nowhere); every "nowhere" gets a
  check or goes to the owner to drop. (3) Weekly: score new reels against the bar; a rule failed twice becomes a QA check. Sonnet, ~$4.
- [ ] 27 Nov 2026 (owner chat, first thing 28 Nov): the 09:11 "Turns Out daily reel" scheduled task fired as a session with no repo, built the reel and could not push (about $9 lost). Make every firing start a child session with source_url, and make the builder stop at once and message the owner chat if it has no push access.
- [ ] **CRITICAL** 27 Nov 2026 (owner: "note it, we fix it all soon"; queued as handoff tasks 12-15 GO, 27 Nov):
  **The app does not show the owner what they need.** Four gaps:
  (1) **"study" folder is invisible.** Test and preview renders (e.g. the tech 2.5D test) go to R2 under reels/study/ and are only reachable by link;
  the app has no place that lists them, and messages say "study folder" as if the owner knows it. Show them in the app (a "Tests" list with a
  player), or stop naming the folder in messages.
  (2) **"Needs you" is hard to find.** The owner is told "answer in Needs you" but cannot tell where it is or what it asks. Each message that
  asks something should point to one obvious place (badge on the tab, the question at the top of the home screen) with the reel/preview it is about.
  (3) **Fix button at the exact stage.** When a reel (e.g. Turns Out) fails or stalls at a stage of its journey, the Fix button must sit on that
  stage's row (build, stills, render, QA, critic, post), not only on a generic red row; a stalled stage (no progress past its expected time)
  counts as failed.
  (4) **References: no thumbnails, no traceability, no cleanup.** The Inbox References list shows no thumbnail or GIF, so the owner cannot tell
  references apart; nothing shows what was taken from which reference (design/references.md R-ref ids -> reels); and there is no clear
  cleanup (what is done, what can go). Needs: a thumbnail/short loop per reference, its state (new/studied/used in <reel>) with the lesson taken,
  and a remove/archive action.
- [x] DROPPED 27 Nov 2026 (owner): settled by the scope rule (the other account does app and kit work only). **CRITICAL** 26 Nov 2026 (owner: "don't act on it right away, mark it critical"; owner chat picks it up, not the spare night):
  **Handoff account works read-only.** The owner's three questions, to answer with a plan and cost before any change:
  (1) Can the other account's session only READ the repo and never commit? Possible: it works in its own checkout and hands back a patch
  file plus notes; the main account reviews, commits and merges. Cost: no push means it cannot dispatch renders or GitHub jobs itself.
  (2) Its work should not show up as reel work: no entries on the app's board, no reel pipeline runs, no reel-style commits from it.
  Read as: keep its changes out of the studio app and the reel pipeline. Its work is NOT disguised from anyone; commits made by the
  main account say plainly what changed.
  (3) Can it still do heavy lifting read-only? Yes for code, scenes, research and reviews done in its own checkout; no for renders, QA
  runs or merges (those need repo write); the main account runs them from its patch.
- [x] 21 Nov 2026 (done 26 Nov 2026): **Journey you can drive**. Now only **Fix** (a red board row sends its failure line, reel + step + why, as a top-priority Feedback item: /api/feedback `priority`, shown "Sent to the studio", read first by `asks.mjs feedback`, the daily run and the owner chat). Dropped by the owner's rules: Approve plan, Approve to post (24 Nov: the critic decides, no taste gates) and Build next (Turns Out posts daily now).
- [ ] 18 Nov 2026 (owner: "new ones don't get much visibility"): **run design/archive/c3-strategy.md for Turns Out** from Mon 23 Nov: 20-26 s reels, frame 0 = the wrong-looking icon, a send line, series "NOT HOW YOU PICTURE IT"; add targets.md rows for E27 (week 1) and E28 (week 2); check the Echoes config can be 5 lines, else use the story engine. Size S per reel.
- [x] 16 Nov 2026 (done 21 Nov, second account: Inbox "References", /api/refs, Owner answers `refs` / `refs-done`): **"Add reference" in the app's Inbox tab**: paste a link (Instagram reel, site), upload a
  screenshot or a short clip (private R2 under refs/, size cap per file, never in the repo), optional note and channel. The daily run reads new
  references with Feedback, studies each into design/references.md (techniques only, never a piece) and replies on the item; status per
  reference: new -> studied -> used in <reel>. Size M.
- [x] DROPPED 27 Nov 2026 (owner): long past. 15 Nov 2026 (night): showreel-tech-screen-120hz (posts Tue 17 Nov 13:00) needs ONE re-render on Mon 16 evening before its post: the glass sheen was removed from techkit/scenes/screen-120hz.js and techkit/base.html changed (subject box, holds), so its R2 video no longer matches its source. Check its Output QA SHEEN and HERO lines (HERO may need a bigger, busier phone and no box around the hero, rules-tech.md K1: the 5 ATM rebuild is the pattern) and update review/tech/showreel-tech-screen-120hz.md item 13.
- [ ] HANDED OVER 27 Nov 2026 (design/handoff.md task 18). 14 Nov 2026: the whole-frame tabs reel took 33 GitHub minutes (frames 29.2, was 19.5 before the rebuild; rule 12 caps 30): find the frame cost (the blurred line glow `.inkg` filter, the bigger cards) and bring a 20 s whole-frame reel back under 25.
- [ ] HANDED OVER 27 Nov 2026 (design/handoff.md task 17). 14 Nov 2026 (owner: "squeezing most of it in one place of the screen"): move the two web starters (starterweb.html, starterdetails.html,
  newweb.mjs) to the whole-frame layout of showreel-36-tabs (rules-web.md rule 16: KM.ZONES, subtitles under the top zone, hero to y 780,
  card edges locked with KM.worldY), so tomorrow's reel starts from it; Output QA SPREAD already fails a squeezed reel.
- [ ] HANDED OVER 27 Nov 2026 (design/handoff.md task 16). 12 Nov 2026 (owner, E23): web kit "split" piece: the broken and fixed versions of the same component running side by side in sync (labels BEFORE / AFTER, the broken one visibly misbehaving), one call in kitmotion.js and an option in newweb.mjs, so every web reel can show its fix as motion; must pass SAFE ZONE, OVERLAP and FLOW on the starter. Needed by Fri 13 Nov 06:47 IST.
- [ ] 11 Nov 2026, from the first research pass (design/references.md, R-trend 11 Nov), before the experiments that need them:
  - caption question line: newweb.mjs and the techreel starter write caption line 1 as a one-word-answer question and the last line as the
    comment ask (E20 web from Sun 15; E21 tech uses it only if E20 wins);
  - a series tag in kit25d.js (`Kt.seriesTag(name, n)`: small, above the hook in frame 0 and on the cover; the guess starter calls it) (E22, Mon 16);
  - Trial Reels: one "Needs you" yes/no for the owner on the daily run (is "Trial" offered when posting on each account?); if yes, post one
    hook variant of a reel as a trial (non-followers only) to read hooks without risking the grid.
- [ ] Reel tooling that raises the hit rate: the stills review prints a rulebook score block (design/rules-*.md) next to the sheet.
      (The 2-3 day buffer item was dropped on 5 Nov 2026: owner, learn-then-build.)

- [ ] 11 Nov 2026, from design/references.md (MISSING kit pieces; one per push, web kit first):
  - a pivot-word beat: one word alone, its own world response (R2);
  - a travelling object that becomes the transition (one shape through the reel, declared to FLOW) (R2, R3);
  - an organic wipe (a liquid wave or brush-smear reveal), cheap (rule 12: no full-frame mask) (R2);
  - icons inside sentences (a small drawn icon in the line of type, sized to the text) (R3);
  - letters spread on guide lines that snap into a word (R3);
  - a hand-drawn ring that circles a final number (R4).

- [ ] 13 Nov 2026: support.google.com (Android help pages) is refused by the session's network (proxy 403), so tech reels cannot re-read Android setting paths the morning they are built (rules-tech.md rule 3): read them on GitHub instead (a small workflow step that fetches the topic's support.google.com sources and prints the matching lines), or ask the owner to allow the host.

- 14 Nov 2026 (real media, not done today): short real VIDEO clips (Wikimedia webm / NASA) in the Media workflow and both engines; DVIDS (needs a key) and NOAA as sources; a depth map (MiDaS) for true photo parallax instead of overlay layers; a real photo at tech frame 0 (the hook is still the drawn ANC glyph); Wikimedia throttles GitHub runners on originals: fetch.py asks for a cached rendition width ("width" per entry), keep it.

## P2
- [ ] 21 Nov 2026 (owner: the optical centre reel "looks centered"): rebuild only if the illusion can be made obvious at phone size: two tall posters side by side, the same heavy title at the maths centre (left) and nudged up ~5% (right), "which one is centred?", then the measure reveals the left one is exact; test the stills on 3 people first. Otherwise drop the topic. Size M.
- [ ] @techin20sec topic shortlist from primary sources each morning on GitHub (roadmap 4): 3 candidates with sources and a viewer-stake hook.
- [x] DROPPED 27 Nov 2026 (owner): replaced by today's flow. One daily routine per channel that writes the script, renders stills to a private review page and stops (roadmap 3).

## P3
- [x] DROPPED 27 Nov 2026 (owner): Future channel (owner, 13 Nov 2026; reference R-puzzle in design/references.md): a visual-puzzle channel ("find the odd one": the circle spinning in reverse, the shape a shade off, the dot out of phase), procedural and voice-free, built to loop and pull comments/saves. Before starting: a name and handle, a puzzle generator kit, 10 puzzle types, difficulty ramp, and when to reveal the answer; needs a new Instagram account from the owner. Pick up when the three current channels are stable.
- [ ] Posting through Instagram's content publishing API (roadmap 6; needs Meta's review, owner's call). Owner 27 Nov 2026: keep on this account, not now.

## Done
- 26 Nov 2026 (owner: "yes, build the check"): **Full check before render 1**, `node scripts/preflight-all.mjs <reel> --write` (web, Turns Out, tech kit and older tech engine): 360x640 10 fps preview, Output QA on it (sound checks wait for the render), TEXT CLEAR every 0.25 s (the frame with and without its text: text on or within 6 px of any element, a chip or tag whose outline touches another element, text over text), review lint (PREMIUM three scores 7+, CRITIC line form, direction card), one PREFLIGHT-ALL line; scripts/review-gate.mjs refuses render 1 without a matching PASS for reels posting from 27 Nov. Tested on today's render 1s (both FAIL) and final versions (small real issues only). Run time: web 21 s, Turns Out about 1 min, tech 3D 2-3 min. Not calibrated: the older tech picture engine (its path runs, 74 s). design/runbook-reels.md "Preflight".
- 24 Nov 2026 (spare night): feedback 7 and 8 answered, two answered previews removed, weekly research pass written (design/references.md "R-trend 24 Nov": ranking signals unchanged; next test: a closing line made to be sent to one person, read against sends per reach). Topics, rulebooks and tooling not touched tonight: no new numbers to act on, and the P1 items need the owner or a long build.
- 15 Nov 2026: the reel journey in the app and the mobile-app layout (owner, Owner chat 15 Nov; Feedback 2 of 14 Nov): bottom tab bar
  Journey | Reels | Growth | Inbox, a side menu with Claude's Feedback replies one at a time (Mark read / Next), and the Journey section
  (seven stages per reel, live render step from GitHub through GH_READ_TOKEN, failed steps red with the reason). design/runbook-reels.md "The app".
- 13 Nov 2026: Output QA SYNC (scripts/qa/output-qa.py): OCR of the final frames (subtitle band ignored, it always shows the spoken word)
  fails when an item the voice names ("qa": {"sync"}, tech topics default to their cards) is not readable within 1.0 s of being said; EDGES
  also fails very large type (glyphs over 8% of the frame tall, in a row, read by tesseract) touching the outer 3% for 0.3 s+. Small chips
  (Turns Out guess options, ~22 px) do not OCR reliably: no sync list on them.
- 11 Nov 2026: first research pass (design/references.md, "R-trend: first weekly research pass"): 7 trends kept with sources, 2 kit pieces
  and 1 owner item to todo; next experiments queued after E17-E19: E20 web (caption asks a question and a comment), E21 tech ("ships with
  this ON" default hook), E22 Turns Out (a named series); topics in design/topics.md. Weekly from now on the spare-usage night.
- 11 Nov 2026: web colour variety: 5 palettes in look C (kitmotion.js KM.PALETTES: aurora, ember, lagoon, orchid, glacier), rotated by newweb.mjs
  (scripts/explainer/palette.mjs, the config's "palette"), CONTRAST line in preflight (scripts/showreel/contrast.mjs, 4.5:1 on rendered frames),
  scripts/explainer/palettesheet.mjs for a sheet of a scene in every palette. Citrus tried and dropped (muddy at phone size).
- 4 Nov 2026: reel media live in the private R2 bucket aquarii-reels (only the signed-in app serves it; Range/seek and Save video kept).
  Renders, tech reels, previews, reel study and the minutes meter write to R2; the "Showreel ready" issue names the reel only; an R2
  lifecycle rule deletes v/ (MP4 + contact sheet) 15 days after upload; the release clean-up moved to attic/. The old release files
  were copied ("R2 -> move") and the releases emptied.
- 3 Nov 2026: Turns Out starter, map and globe: kit25d.js has Kt.globe (a matte cut-paper globe that turns a place to the front), Kt.map
  (the same coastlines flat, so the camera dives from the globe onto the map with no cut), Kt.route/Kt.bow and Kt.place (pin tags that stay
  in the frame); starter25d.html goes hook -> globe -> dive -> route from A to B -> payoff. qa clean, stills: no empty frames, text fits.
- 1 Nov 2026: Posted list per channel with numbers; MP4s removed 15 days after upload; audit cards in the app; spare-usage night card,
  push reminder and "Spare check" workflow; Growth step 1 (followers and reach-per-reel charts per channel, light and dark); "Needs you" list for the owner's answers; Posted rows open (video, then cover after 15 days).
- 3 Nov 2026: spare-usage night is opt-out (owner: "my remaining usage goes to waste"): the Tuesday card says Claude uses it tonight with one
  "Skip tonight" button; the push says "Tap to skip"; each reminder send is logged and the card shows "Last reminder: <time>, sent to N phones".
- 3 Nov 2026: Turns Out posts daily (cost test passed on 2 Nov); next week's topics planned per channel and day in design/topics.md
  (every Tuesday night from now on); spare night built the Turns Out reel for Wed 4 Nov ahead ("Why are there 60 minutes in an hour?").
  Next spare night: start with "Reusable Turns Out story layouts in kit25d.js" (the 60-minutes scene adds two reusable pieces: a
  fly-through from one circle into the next era, and an exact deep zoom drawn in screen space past the kit's 5 cm limit).
- 3 Nov 2026: stills.mjs scans every 0.5 s of a reel and fails on a nearly flat frame ("EMPTY FRAMES"); the render workflows' ffmpeg
  fallback (used when the apt mirror is slow) works again.
- 3 Nov 2026: Growth step 2: "What each reel did" in the Growth view (typical saves and shares per 1,000 reached and % watched, and
  every reel with its rates and the follower change on its day, the best in each column starred).
- 3 Nov 2026: stills.mjs also prints TEXT FIT (any DOM text past its clipping box or the frame's side margins, every 0.5 s; fails the
  check). Covers the web showreels; techreel scenes keep their own --stills check.
- 3 Nov 2026: Turns Out starter: node scripts/channel3/new25d.mjs makes a new 2.5D reel from scripts/channel3/starter25d.html (core, kit,
  two stations with a fly-through, hook, captions, kinetic type, credit, payoff, sound), qa clean and stills without empty frames.
- 3 Nov 2026: the audit's numbers are computed on GitHub after each nightly collect (scripts/audit-numbers.mjs prints AUDIT_CHANNELS,
  ready as the card's "channels"): the daily run reads one line instead of the raw data.
- 3 Nov 2026: Growth step 3: the nightly audit numbers also print AUDIT_SIGNALS (30 days per channel: best posting hour, best format,
  the reels with the biggest follower gains); CLAUDE.md tells the daily run to plan from it.
- 3 Nov 2026: Growth step 4: "What works" card in the Growth view (best time to post, best format, reels that brought followers; 30 days).
- 3 Nov 2026 (spare night, second session): reels ahead: tech "Apple Pay card number" (4 Nov) and "Wi-Fi fake address" (5 Nov), web Nº 14
  sticky header (5 Nov) and Nº 15 anchor under header (6 Nov), Turns Out "Was the Sahara always a desert?" (5 Nov) and "Tea or chai?" (6 Nov);
  CLAUDE.md buffer rule (a run builds for the first day without a reel).
- 3 Nov 2026: scripts/reel-status.mjs: one command after a render for its result, voice check, issue and contact sheet (was done by hand).
- 14 Nov 2026 (tech, anc-budget remake): DONE the same day: tesseract run in the session on the stills showed why SYNC missed "bus": the sign's gold outline read as underscores ("__Bus", confidence 12-21) and a bus pole crossed the chip's last letter ("oninabu"); the outline and the back poles are gone and every cabin name reads at 93-96. Lesson: a label for a named item needs clean space round it (no outline hugging the word, nothing crossing it); test with scripts/qa ocr() locally (apt-get install tesseract-ocr works in sessions).
- 18 Nov 2026 (web): a frame-0 loop for details reels (the recap's last 0.4 s returns to the hook frame: design/improvements.md "Seamless loop"); build it in starterdetails.html before the next details reel.

- (owner, 23 Nov 2026) NEXT ROUND: AI-generated photo imagery for web/Turns Out/tech (the reference reel's quality gap). Parked by the owner; bring back with a side-by-side preview plan and cost.
- (owner, 26 Nov 2026, Turns Out text overlap) Tooling: a QA check on the final MP4 that finds overlaps between chips, tags, rings and text lines and the subtitle pill's bottom edge (OCR boxes plus the scene's element boxes per 0.25 s), and a chip-band rule in core.js (DT.chip currently forces y 374 for any y in 380-420, which lands chips on a board top edge at y 396). Not built; needs the owner chat's go.
- (27 Nov 2026, Output QA FLICKER) Calibrate FLICKER for web and Turns Out (today a WARN there: web reels step on purpose, e.g. the scroll bar reel's lagging bar, typing, flicks) and make it a FAIL with their declared waivers ("qa": {"flicker_ok"}). For the other account.
- 2026-11-29 (dated, Inputs 28 Nov): NUMBERS check still reads a padlock icon on an animating card as a counter (6/8/6/4/6 at 56x72 px, tech tag-relay). Teach it to compare only the icon's own pixels or to need the digit in a text line; prove on that render's MP4. Today it is covered by the critic's NUMBERS WAIVER, which the app now honours.
- 2026-11-29: the journey's 'built' lookups (one commits call per reel) still hit the Worker's 50-subrequest limit at times (App probe JOURNEY warn, 28 Nov); cache them longer or read them only for today's reels.
- 2026-11-29 (dated, refs 20 and 22): kit piece KREF.caption "phrase" in scripts/explainer/kitref.js: the whole phrase visible, the current word lifts 6 px and takes the accent colour, an underline draws under the keyword, kept out of the Instagram safe zone, no selection box, no grey fade; replaces the v7 subtitle (design/references.md "R-ref 29 Nov 2026").

- 29 Nov (web reviewer of showreel-51-fieldsize, READY, next web reel): HIGH end within 1.2 s of the last word or keep the proof frame acting every 0.7 s (delete and retype, count ticking, send and a new empty box); HIGH a bigger hero before the fix (ghost lines readable at phone size, less empty pool); MED overlap on purpose (count ticks while the line slides, code card starts while the rule leaves, no blink of an empty top zone); MED effects +4 to +6 dB or duck the voice 3 dB under hits (gap 3 open two days running).

- 29 Nov (web reviewer of showreel-53-formfixes, READY, next web reel): HIGH give the final card (report) 1.5-2.4 s so the CTA line lands; HIGH move sound cues about 120 ms earlier (sync +102 ms late, references lead by 20 ms) and duck the voice 2-3 dB under each fix pop (gap 3 closed by level, not by timing); MED between beats more than one thing should move at once (gap 2 partly closed); LOW ease the two stage cross-fades (9.5 and 12.3 s) so two stages never blur together for 3 frames.
- 2026-11-29 lab v3 follow-up (lab itself): (a) words-on-screen and new-words readings in scripts/qa/lab-v3.py: add a floor (ignore word boxes under 20 px at 1080 wide) and count a word as new only after it has been read in two samples; (b) beat: measure the music bed alone (the voice and effects share the track), or report only strengths of 0.15 and up; (c) a "most text" cell for reels where the text map is blank in the run log.
- 2026-11-30 (dated, ref 23): kit piece KREF.stepScene in scripts/explainer/kitref.js: draws one step scene from {n, of, title, key, card, line} (STEP n/OF tag, progress dots, ghost numeral, title with the key word underlined, card slot, bottom line with an accent last word) and swaps scenes with a 0.3 s blur-slide; the count-up ring and the strike-through-then-replace payoff line as two small helpers beside it. Takes the channel's own palette and fonts (never the reference's cream and terracotta). Reviewer question: design/archive/critic.md "Step scenes and top margin" item 1.
- 2026-11-30 (dated, ref 24, Turns Out): kit piece DT.lanes(top, textRect, gap) in scripts/channel3/design: returns the text rect (first line at y 250-290) and the stage rect (60 px under the last text line), so a scene cannot put a stage label in the text lane; the c3 starter (scripts/channel3/design/contrast2.js) and the next c3 reels use it. Output QA: make the 26 Nov text-overlap check (above) FAIL at under 48 px between text and stage, and add a top-margin line (first text row under 300 px). Rule P3 in design/archive/rules-c3.md; reviewer question: design/archive/critic.md "Step scenes and top margin" items 2 and 3.
- Tooling, later (4 Dec): the Draft's N14 sound reading jumps about 90 ms between near-identical builds (same scene, cue shift only: +27, -49, -65 ms), so it measures its own jitter; the draft-to-final offset is unreliable too. Output QA on the real MP4 is the truth. Look at lab-lines N14 (median over speech syllables and hits) when tooling time exists.

- 12 Dec 2026 (builder web 68-enterkey): kit bug in scripts/kit/look.js line 187: `PL.travel` ignores a `{ x, y }` `from` because `else if (src && src.x != null) { ... }` sits at the end of a `//` comment on the same line, so it never runs and the part reports "no source on screen". Workaround in 68-enterkey: `from` an invisible element. Fix needs the kit and its inlined copies (kit-inline.mjs); not a tooling job today (owner chat).

- 2026-12-19 (dated, Ref 48 study, review/refs/ref-48/motion-read.md), MISSING for the kit (morning audit kit-of-the-day candidate, under ~$5):
  #1 counter piece `PL.count(el, at, { from, to, d, steps, format: 'en-IN' | 'en-US' })`: a number climbs in eased steps (Ref 48: 4,509 -> 1,84,000 in ~2.5 s), text set from t, optional rising line beside it; a soft tick per step (RS-48-3).

- 2026-12-18 (dated, Ref 47 study, review/refs/ref-47/motion-read.md), MISSING for the kit thread (ask the client first if over ~$5):
  #1 draft loop check: compare the last frame with frame 0 (mean difference on a 1/4-size grey frame, report LOOP n %) when the storyboard has a `Loop:` line (RS-47-6).

- 2026-12-17 (dated, Ref 45 study, review/refs/ref-45/motion-read.md), MISSING kit pieces for the kit thread (ask the client first if over ~$5):
  #1 `SC.split(heroA, heroB, at, o)`: one hero shown as two states side by side, divided by a bright 2-3 px vertical light line (glow), tags per half; the line can sweep to reveal the fixed state; usable at frame 0 (RS-45-1).
  #2 `PA.follow(parts, at, o)`: after the parent stops at `at`, each attached part keeps its motion and settles on a damped spring over 1.5-2 s, 1-2 f stagger, amplitude ~3-6 % of the part size (RS-45-3).
  #3 `PB.spine(steps, o)`: a small persistent step tracker (3-4 labelled tracks or dots) in a free band, the current step brightens on its beat, can grow to full frame as the summary (RS-45-6).

- 2026-12-16 (dated, Ref 44 study, review/refs/ref-44/motion-read.md), MISSING kit pieces for the next kit session (ask the client first if over ~$5):
  #1 PA.react option `tilt`: a rotate kick (~4 deg) that settles in 0.5 s on a spring, for a part that just became solid (RS-44-1).
  #2 PB.plan kind `undeal`: parts leave in REVERSE reading order, 2 f apart, each sinking ~12 px and fading in 6 f (RS-44-2; Ref 44 5.17-5.40 s).
  #3 PB.plan kind `bend` (or a PK.morph path mode): a straight pill bends at a point into a tick (or any 2-segment shape) over 0.6-0.7 s ease-in-out, its inner parts ride the arms and are swallowed at the joint; then PK.drawOn fills from the joint outward (RS-44-3).
- 2026-12-20 (dated, Ref 49 study, review/refs/ref-49/motion-read.md), DONE 20 Dec ~13:00 IST as K13 scripts/kit/restyle.js (PR.restyle, PR.mark, PR.stack; client: "do it right away"):
  #1 `PU.restyle(el, at, { to: { size, weight, color, opacity, x, y }, d: 0.4, ease: 'out' })`: change a K12 hero piece's type/colour/position in place on a spoken word, one at a time; the in-place fix (RS-49-1, posting-plan 7).
  #2 `PU.mark(target, at, { label, side, d: 0.35 })`: a thin dashed curve draws from a small italic label to a hero part (stroke-dashoffset), several 0.3-0.4 s apart, for the held ending (RS-49-4).
