# Owner bar (owner, 2 Dec 2026)

One page. The owner's own rules, merged, newest wins. Every builder, stills check and reviewer reads THIS first; the long lists
(owner-feedback.md 104 lines, critic.md, references.md, playbook.md) become reference for detail only. A rule here that conflicts with an
older line elsewhere overrides it. Every rule is scored PASS or MISS on every reel (the gap sheet format: review/web/showreel-56-viewport.gap.md).
A rule missed twice becomes an automatic check in scripts/qa/ (design/archive/owner-inputs-web.md says which rules have one today).

OWNER IS NOT A DESIGNER (owner, 4 Dec 2026; primary rule). Claude makes every design choice and must get better at it on a regular basis. The owner's comments are reactions to the result ("this doesn't feel premium"), not design specs: never turn a passing remark into a fixed rule or a reference to match. Judge design by premium craft and by the post numbers. Owner decisions stay only for money, accounts and posting.

Sections: Web (below), Turns Out (to do), Tech (to do).

## How the bar is set
The bar is two reels, never our average:
1. **Our best web reel: showreel-46-tabwiggle** (design/archive/gold.md; PREMIUM 7.5 / 8 / 7.5). A new web reel is put next to it, frame by frame.
2. **The owner's system-map reference, R-ref 27 Nov** (design/references.md; the owner: "amazingly designed ... where I want to get our reels to").
   It moves LESS than our reels yet reads far more designed: one subject lit and the rest dimmed to about 20 %, a fixed frame to hold on to
   (title, step pill, numbered steps), a reason for every move.
Frames named below: "good" and "bad" are real frames. tabwiggle = reel-files/showreel-46-tabwiggle.mp4; viewport = showreel-56-viewport.mp4
(2 Dec). Older bad frames come from the owner's own description of that reel (named with the date); those files were not re-opened for this page.

## Web: the owner's rules (newest first inside each group)

### A. Before anything is built (2 Dec)
1. **The owner sees topic and story first.** "Show the owner the topic and storyline before any build starts; the owner gives the go."
   (owner, 2 Dec). The topic, the full voice script, the shot list and Lab line 10 go to the owner chat; no build until the go.
2. **Lab line 10 on every card.** "make a rule to correctly refer labs learnings starting now" (owner, 2 Dec): (a) key word 180+ px, 4-10x the body
   text; (b) nothing still for over 1.5 s; (c) a high tick on every small change; (d) sound on the frame or up to ~20 ms before (final window -60..+45 ms), at most ~6 dB over
   the bed; (e) ground hue 40+ degrees from the channel's last reel.
   Good: tabwiggle, no gap over 1 s, ticks 0.27 a second (high band). Bad: viewport, 3.7-5.1 s and 11.4-13.3 s with nothing new in the picture, 0.07 high ticks a second, sound 45 ms late.

### B. Words and voice
3. **Full plain sentences, no shorthand openers.** "No shorthand openers ... every voice line is a complete, plain sentence a person would say. Full
   sentences matter more than length: up to 20 s is fine." (owner, 2 Dec; replaces the 15-18 s cap of 1 Dec).
   Good: tabwiggle voice "Why do your tabs wiggle? The one you tap turns bold, and bold letters are wider." Bad: any "Wet iPhone?" style opener (the 2 Dec tech wet-phone reel).
4. **Natural speed, never cut.** "audio is super slowed and unnecessarily makes the video longer" (12 Nov); "Web post is cut off in the end" (29 Nov).
   Voice at 1.0, the last sentence heard to its last word and the picture held after it. Bad: showreel-53-formfixes, 18.6 s reel, 19.1 s voice, "Save this list." cut (29 Nov).
5. **Every spoken word is right.** A tech word read wrong ("Wi-Fi", "photos" read "foh-doze"; 5 and 11 Nov): listen to every technical word and plural on the final audio.
6. **What is said is what is shown.** Numbers, names and counts on screen equal the voice at that moment, and a named item is already on screen when it is said (13 Nov).

### C. The first second and the idea
7. **The problem is already happening by 1 s.** "For the first moment I cannot tell what we're talking about" (27 Nov). A stranger with the sound off must see what is wrong; one giant number or word (130 px+ at 1080).
   Good: tabwiggle 0.5 s, the tap has shoved the tabs and WIGGLES reads 1. Bad: viewport 0.5-1 s, hook plus two panes plus tags plus "tiny!" (16 words at 1 s, reviewer F5).
8. **One fix, no lists, 15-20 s.** One idea the viewer can use today (1 Dec rules A1-A6; 2 Dec length).
9. **Focus, structure, reason** (R-ref 27 Nov; direction.md): one subject lit per beat and the rest dimmed to ~20 %; a fixed frame to hold on to (a title that stays, a step label); a reason for every move.
   Good: tabwiggle 4 s, "Following" regular to bold with the +33 PX measure, nothing else competing. Bad: viewport 6.0 s, an empty code card sits in the top zone while the voice says "One line fixes it".
10. **Before and after must read in one still.** "doesn't show the effect better; one cannot tell if something is really happening" (15 Nov); a 4 % press dip nobody could see (12 Nov).
    Good: tabwiggle 13.5 s, WIGGLES 0 in mint under AFTER THE FIX against red 5 earlier. Bad: showreel-34-press from 6.9 s (12 Nov: the same static card before and after).

### D. The look
11. **Props look real.** "Props must look real (rice like rice, a hand like a hand, moving air visible)" (owner, 2 Dec); "real artifacts: code and JSON cards, login dialog, dated page" (25 Nov).
    On web a page, tab bar, card or code block must look like something a real site has (type, spacing, content), never a grey block.
    Good: tabwiggle 13.5 s, the real `.tab::after` code, real tab bar. Bad: viewport 2 s, the "shop page" in both panes is a small indigo card with 6 px type; at phone size it reads as a blob, not a page.
12. **The whole frame is used and the thing being fixed is the biggest thing.** "it seems we are squeezing most of it in one place of the screen" (14 Nov); "the whole screen is our territory" (27 Nov).
    Good: tabwiggle 4 s, the hero word fills the middle band. Bad: viewport 2 s and 4 s, both panes sit in the lower 55 % at about 45 % of frame width each and the page text is tiny.
13. **Colour: one deliberate accent, vivid, a different hue from the last reel.** "the colour combination doesn't give a feeling that any thought was put into it" (20 Nov); plain black reels beat the framed coloured ones (23 Nov);
    "main elements colouring can be made a bit more vibrant" (14 Nov); "color grading seems like the previous reel" (28 Nov). Near-black ground, one accent for the fix, red only for the bug.
    Good: tabwiggle, mint for fixed and red for the bug at every frame. Bad: viewport 4 s, the indigo page is a third hue competing with the coral bug and the aqua fix (lab palette: indigo 26 %, violet-blue 16 %, green 8 %).
14. **Keyword jump.** One key word or number per shot at 180+ px on 1080 wide, 4-10x the body (lab, 2 Dec). No giant separate keyword bar and no selection box with handles (25 and 29 Nov).
    Good: tabwiggle 0.5-1 s, hook at about 108 px with one mint word (still under 180: even gold misses this). Bad: viewport 8 s, the "VIEWPORT" headline is under 100 px and the code lines are smaller still; no word on screen reaches 180 px.

### E. Motion and sound
15. **Nothing moves that is not the story; every move is short and crisp; zero glitches.** "too wiggly" (15 Nov); "the transition feels slowed ... a wait that seems unnecessary" (28 Nov);
    "cards glitched at many moments ... Zero tolerance" (27 Nov). Moves 0.3-0.4 s with a crisp ease-out, no idle hold over 0.5 s, nothing flickering at 60 fps.
    Good: tabwiggle, median move 0.37 s. Bad: viewport median move 0.63 s, 47 % overshoot-and-settle, 2.0 s move at 8.43 s.
16. **Nothing idle.** "one changes and the other sits next to it with nothing changing, feels useless" (21 Nov): every visible element takes part; no stretch over 1.5 s with nothing moving inside an object.
17. **Sound is soft, real and sparse.** "too many tick sounds ... more soothing" (29 Nov); "sound elements feel cheap, as if from kids' toys" (12 Nov); loudness -14 LUFS; one sound per story beat, ticks small and high.
    Newest wins on ticks: lab line (c) of 2 Dec asks for a high tick on every small change, kept soft, at most 4 onsets in any second.
18. **No overlap, nothing cut, everything aligned.** "text over text, labels over UI, subtitles slicing the subject" (7 Nov); "the content is slightly overlapped ... align" (26 Nov); "Doesn't look aligned" (21 Nov).

### F. Premium and ending
19. **Premium means a deliberate look, not a template.** One bold choice, light and depth, a payoff frame worth sending; "1,000 safe choices, one boring video" (24 Nov); a clean but safe reel is NOT READY (STOP and REWATCH 7+).
20. **The ending lands on the payoff and loops.** The last 3 s hold the fixed state big (a number the viewer keeps), never a list or empty space; no drift into filler (7 Nov, 12 Nov).
    Good: tabwiggle 10-15 s, "WIDTH HELD · 0 PX", WIGGLES 0 in mint. Bad: showreel-34-press (12 Nov), "ended drifting into a list".

## Turns Out
To do (owner, 2 Dec: web first, then Turns Out, then tech). Source lines already known: design/archive/rules-c3.md A1-A6 and critic D1-D4.

## Tech
To do. Source lines already known: design/archive/rules-tech.md, owner-feedback 22-28 Nov, the 2 Dec "Not even 10% of the AI Memory reel" line.
