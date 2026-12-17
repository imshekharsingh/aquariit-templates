# showreel-tech-azure-outage (tech; built in the "Make the Monday outages tech reel" project thread, 16 Dec 2026; posts Fri 18 Dec after the client's Good)

The reel card (studio-handover skill):
IDEA: on Monday 14 Dec Instagram went down and IndiGo cancelled 287 flights. IndiGo's side has a known cause: part of Microsoft's Azure storage failed when the Host Agent (the software that runs the storage servers) stopped; the servers and databases on top froze. One hidden layer, a whole airline.
CLIENT'S WORDS: 16 Dec 17:54 IST "tech news or something that's latest in market"; 18:06 "make sure numbers are right ... not a slideshow or workflow ... liveliness from web ... work with colours"; 18:24 "transcript descriptive, not half statements or squeezed ... play with elements in the world ... proceed with the draft".
STEP: draft build (scene from sample v2, /mnt/project-files/outage-reel/).
NEXT: draft -> critic grade (40+ to the client) -> client Good -> "DRAFT #n (date): Good" -> review-gate -> render on main -> item 13 + keywords -> unhide.
TRIED AND REJECTED: the USB cable reel (topic too trivial for the client); sample v1 graphite tower (read as a workflow).

## SCOUT
FACTS: CONFIRMED Microsoft Azure status history via TechRepublic (incident YG6T-SK8): storage disruption ~17:20 UTC 13 Dec to ~04:30 UTC 14 Dec; the Host Agent, "the software that manages servers behind Azure Storage", "unexpectedly stopped running or failed to start"; some storage clusters; spread to virtual machines and databases; no sign of a cyberattack. India's Ministry of Civil Aviation (via Reuters/AeroTime/TNW): 287 of 2,253 flights cancelled on 14 Dec, 51,264 passengers affected; backup check-in from ~00:30, normal by ~06:30. Meta (Andy Stone via TechRepublic): "an internal system issue disrupted some services", not a cyberattack, 14 Dec.
DO NOT SAY: that the Meta and Azure outages are linked; any cause for Meta beyond its own words; real flight numbers on the board.
SCOUT: DONE 16 Dec

## SCRIPT
SCRIPT: Monday broke Instagram and IndiGo. / IndiGo's check-in runs on Microsoft's Azure cloud, on shared storage servers. / Deep inside, the small program that keeps those servers running stopped. / With storage gone, the servers and databases built on it froze. / Check-in moved to backup, and two hundred eighty seven flights were cancelled. / One hidden layer failed, and a whole airline stopped.
TIMING (Voice check run 49801553265, speed 0.9, every word heard): line | words | alone s
1 | 5 | 2.44
2 | 12 | 5.34
3 | 11 | 4.60
4 | 11 | 4.20
5 | 14 | 4.84
6 | 9 | 3.38
SCRIPT: TIMED 16 Dec 2026 59 words, 24.2 s, 2.4 w/s overall (2.7 w/s while speaking), speed 1.0, voice.at 0.2 / 2.75 / 7.85 / 12.3 / 16.4 / 21.25, dur 25 s (Voice check 49801553265).

## CLIENT
CURRENT DRAFT: none yet

## DRAFTS (builder, 16 Dec)
Draft runs 49809301247 (no SCRIPT TIMED line), 49810323515, 49817312745, 49828486853, 49832591211 failed FLICKER only; 49836874116 PASS 51208159 = draft #1 in the app (critic 38/50: STORY 8, LOOK 7, MOTION 8, SOUND 7 unheard, CLARITY 8).
Client on draft #1 (16 Dec 2026 21:37 IST, project thread): "Render it with any fixes worth addressing and if any minor improvements". Fixes for draft #2: payoff board arrives small (no longer covers the icons), board leaves before the pass lands, gear rises only after 287 has moved up, payoff jolt removed, clock tile 10 px further out. Draft #2 goes to the client for Good before the render.
Draft #2: run 49843256198 PASS 88e87392, in the app. Client 16 Dec 22:09 IST on #2: "I like this video"; asked for polish and a radiant edge glow if it suits. Draft #3: soft glow in each hero object's own hue (board, rack, pass, drive, cloud, gear), rack and gear glow turn coral at the stop, frozen tile rings glow coral. Draft #3 goes to the client for Good before the render.
Draft #3: run 49850303244 PASS bdeacad8, in the app.
CURRENT DRAFT: #3 (16 Dec 2026, run 49850303244, PASS bdeacad8, in the app)
DRAFT #3 (16 Dec 2026 23:38 IST): Good (client in the project thread: "anyway this is good now, render it")
CLIENT NOTES: 0 of 0 hold (draft #3)


## LOCKED
- numbers only from Microsoft / the ministry / Meta's own words (client 16 Dec 18:06).
- one hero spot, objects arrive and turn into the next; no cuts or fades; lively world around it (client 16 Dec 18:06, 18:24).
- frame 0 finished and mid-fault; hook by 0.3 s.
- text measured as drawn stays 36 px+ at 1080; one outline per card (client 14 Dec).

1. Topic: PASS: this week's tech news, felt by our own viewers (Instagram) and India (IndiGo); primary sources
2. Frame 0: PASS: board already flipping to CANCELLED, feed phone can't refresh, hook from 0.0 s
3. Safe zone: PASS: AUTO SAFE ZONE: ok
4. No overlap: PASS: AUTO OVERLAP: none
5. Motion: PASS: one hero spot; board -> pass -> cloud -> rack -> drive -> gear; step-backs; tiles drift, jolt, freeze
6. Subtitles: PASS: kit word captions with key words; two-line end pill
7. Voice: PASS: AUTO PREFLIGHT voice: 6 timed sentences, 59 words, voice ends about 24.4 s, 2.7 words/s while speaking: fits (Voice check 49801553265, speed 1.0)
8. Sound: PASS: one cue per event, score tense -> resolve
9. Payoff: PASS: 287 of 2,253, 51,264 passengers; the cracked gear tied to the board
10. Facts: PASS: Microsoft Azure status (YG6T-SK8), Ministry of Civil Aviation, Meta statement (read 16 Dec 2026)
11. Post data: PASS: captions.json showreel-tech-azure-outage, channel tech, postOn 2026-12-18, hidden true until the client's Good and the render
12. Review file: PASS: this file, reel card at the top
13. After the render: PASS: render #1 (run 49868676039, 25.0 s, 1080x1920, draft #3 PASS bdeacad8): SOUND GATE: ok -14.0 LUFS, true peak -2.9 dBTP; SOUND DETAIL 13 element sounds, density ok; pacing 2.55 words/s, 0 of 6 sentences flagged; OUTPUT QA: PASS
14. Cuts: PASS: AUTO FLOW: cuts 0
15. Dead runs: PASS: AUTO FLOW: dead runs none
16. Continuity: PASS: AUTO FLOW: continuity 92% (median step 1.1, 6 declared transitions)
17. Strobes: PASS: AUTO FLOW: strobes 0
18. Element sound: PASS: AUTO ELEMENT SOUND
PREMIUM: animation 8/10 (t 8.6 gear pops out of the drive), cleanliness 8/10 (t 12.8 tiles freeze, one outline each), premium 8/10 (t 18.6 287 lands) (builder, local stills; the critic grades the draft)
PREFLIGHT-ALL: PASS bdeacad8 (showreel-tech-azure-outage, 76 s)

RENDER: v1 run 49868676039 (16 Dec 2026), checks passed; unhidden 17 Dec 2026 ~00:55 IST on the client's word ("make it available in app"); slot Thu 17 Dec 14:00 IST (client 09:28 IST: posts today, daily plan); posting stays a manual Post now tap in the app.
POSTED: 17 Dec 2026 09:42 IST by the client (Post now in the app).
