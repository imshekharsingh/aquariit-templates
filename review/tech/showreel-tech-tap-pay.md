# Review: showreel-tech-tap-pay (tech, postOn 2026-12-13 postAt 14:00 IST; weekend test, client 11 Dec)

The reel card (studio-handover skill; design/client-gate.md):
IDEA: Your card has no battery, yet one tap pays: the reader's radio field wakes the chip, the chip answers with a code made for this one payment, the bank checks it and says yes; a copied code fails because it never works twice. Hero: the card and the terminal, then the chip.
STEP: draft 2 FAIL (PACE 2.70 at the 2.7 line, one caption flicker), fixed and checked locally; draft 3 needs the owner chat's go (one retry used). Before: owner chat OK on step 1 (11 Dec, session_01AYvWRhykdyMDYDGccKVe5a, hand-over from session_01AYvWRk3RDU1x72TdjxFB4z) with 3 fixes; scene built (scripts/explainer/tech-tap-pay.html), local preview Output QA all PASS (LICENCE WARN), draft 1 dispatched.
NEXT: draft 1 result -> on PASS put it in the app (studio-draft-check), tell the owner chat, stop for the grade. TEXT CLEAR (render gate, not the draft gate) reads the card and terminal print as text over objects: a ruling is asked before the render.
TRIED AND REJECTED: draft 2 (CI run 48770216532, FAIL ed0bac97): PACE 2.70 w/s overall (47 words in 17.4 s; pauses 1.02 / 1.00 / 1.00 / 1.34; every line ok, line 4 4.02) and FLICKER A-B-A 12.73 s (a caption line ending on 'the' that left 0.1 s after the word rose; reproduced locally with 'approves' 0.15 s later); everything else PASS (HARMONY H6 0.20, POP, DEAD, ENDING 1.4 s, LOUD -14.0). Now: pauses +0.08 s (payoff +0.06), voice.at [0.3, 3.74, 7.13, 11.2, 14.94], dur 19.1 (2.66 w/s), a caption line never ends on a short function word, the flying tick grows out of the code's own tick, amber key #ecb874 and alert #cf6e63 (H2 p99 0.150 at 19.1 s), ground centre #29231d (H6); local 30 fps with draft-2 word times (two variants): FLICKER, HARMONY (H2 0.14, H6 0.18), POP, DEAD PASS | draft 1 (CI run 48766582477, FAIL 33af8cd8): PACE pause after line 1 1.30 s (measured: line 1 0.0-2.70, line 2 4.0, 3 7.3, 4 11.1 at 4.05 w/s, 5 14.7; pauses 1.30 / 0.98 / 0.84 / 1.32; now voice.at [0.3, 3.66, 6.97, 10.96, 14.64], dur 18.8, every pause about 1.0 and the payoff 1.3) and FLICKER (A-B-A 8.83 s: the code's overshoot scale grew 27 % in one frame; jumps 12.27-12.90 s: the ledger's dark edge sweeping over the bank's light steps, the code's digits shifting 14 px in one frame as its tick slot opened, a one-frame light onset; now eased entrances, the ledger revealed below the steps, eased light ramps; local 30 fps FLICKER PASS) | two overlapping orange discs as the card's network mark (reads as a real network's logo; now a plain hologram tile) | a "5412" card number prefix (a real network prefix; now "•••• •••• •••• 4821") | script v1 lines 3-4 "The chip makes a code for this payment only." / "Your bank checks the code and says yes." (3.52 / 3.54 w/s alone, about 4.4 in a draft) | "the card number turns into a one-time token" from the week plan (true for phone wallets, not for a tapped card; see Sources)
## CLIENT
CURRENT DRAFT: none
## LOCKED
- 1. Week plan row Sun 13 (lane 3 everyday tech), weekend test; budget $30 (owner chat brief).
- 2. Invented bank "Lumen", our own three-arc wave mark, no real network mark, fictional card number; terminal brand-free ("Corner Café" is the invented shop).
- 3. Owner chat 11 Dec: hero premium (card + terminal read as real); the "code" fix (not "token"); script v2 with no comma in line 4: "Your bank checks that code and approves the payment."
- 4. Owner chat fix 1: frame 0 the card never covers the amount; the tap lands over the wave mark below the screen; "$12.40 / TAP CARD" stays readable.
- 5. Owner chat fix 2: the chip is the hero from 0:04: a full-size close-up (67 % of the width at x6.4) with real contact-pad lines (two columns of three pads, top and bottom pads, a centre plate with cut corners, curved joins).
- 6. Owner chat fix 3: the antenna reads as ONE copper wire wound 4 times round the card into the chip; it glows each time a field ring reaches it (cause -> travel -> reaction), and current runs along it to the chip.
- 7. Colours: amber key #ecb874 (C 0.105), lead green #5ec79a (approve only), alert #cf6e63 (copy only; C 0.124; HARMONY H2 p99 0.14); card face lifted to #46a091 -> #22564f and terminal to #5c5954 -> #2a2826 (HARMONY H6 0.17 with the subject box).

## Sources (facts on screen and in the voice)
- One-time code per payment, cannot be reused, checked by the card issuer: EMVCo, "EMV Contactless Chip" (emvco.com/emv-technologies/emv-contactless-chip/) and "What is EMV Chip?" (emvco.com/knowledge-hub/what-is-emv-chip/): the chip "generates a one-time security code (cryptogram) for each transaction ... unique to each transaction and cannot be reused"; the terminal's unpredictable number goes into it; the online cryptogram is verified by the issuer. Read 11 Dec 2026 (search extract; emvco.com is blocked from this session).
- No battery, powered by the reader's field (13.56 MHz, about 10 cm): ISO/IEC 14443 (iso.org/standard/39695), proximity cards are passive and draw power from the reader's field.
- NOT said: "a token replaces the card number". EMV Payment Tokenisation (emvco.com/emv-technologies/payment-tokenisation/) swaps the card number for a token in phone wallets and stored cards; a plastic card tap sends the card's own data plus the one-time code. The week plan's "token" becomes "code" (owner chat to confirm).

## SCRIPT (scriptwriter stage)
SCRIPT v2: "Your card has no battery, yet one tap pays. The reader's radio field wakes the chip inside. The chip answers with a secret code for this payment only. Your bank checks that code, and approves the payment. A copied code is useless, because it never works twice."
TIMING (Voice check runs 48762295182, 48762699092; Kokoro af_heart speed 1.0; draft = sample x 0.93 for line 1, x 0.80 after, from the phone-tilt table):
| line | words | alone s | alone w/s | draft s (est) | draft w/s (est) | at | key word |
|---|---|---|---|---|---|---|---|
| 1 Your card has no battery, yet one tap pays. | 9 | 2.86 | 3.15 | 2.66 | 3.4 | 0.30 | battery, tap |
| 2 The reader's radio field wakes the chip inside. | 8 | 2.86 | 2.80 | 2.29 | 3.5 | 3.96 | wakes |
| 3 The chip answers with a secret code for this payment only. | 11 | 3.54 | 3.11 | 2.83 | 3.9 | 7.25 | code |
| 4 Your bank checks that code, and approves the payment. | 9 | 3.00 | 3.00 | 2.40 | 3.75 | 11.08 | approves |
| 5 A copied code is useless, because it never works twice. | 10 | 3.26 | 3.07 | 2.61 | 3.8 | 14.78 | copied, twice (last word) |
SCRIPT: TIMED 11 Dec 47 words, reel about 18.8 s, 2.50 w/s; pauses 1.0 / 1.0 / 1.0 / payoff 1.3 s; last word about 1.4 s before the end; "twice" heard whole 3 of 3 runs. Protected: battery, wakes, code, approves, copied, twice.
Cold-viewer one line (point 73): "A tapped card has no battery; the reader powers its chip, which makes a one-time code the bank checks, so a stolen copy is worthless."

## Hero object design (points 75-78), stills at full size beside free-licence reference photos
Sheet: review/tech/showreel-tech-tap-pay.hero.jpg (top: ours at 1080 x 1920; bottom: CC0 terminal by Syced, CC BY 4.0 card by Flankbed, CC BY 2.0 chip by kuhnmi, Wikimedia Commons; Media run 48762394596). Design page: review/tech/tap-pay-hero/hero.html.
- Card: a solid slab in true 85.6 x 54 mm proportion, deep teal brushed metal, visible edge thickness, 1 px top highlight, gold chip with contact pads, our wave mark, invented "Lumen" DEBIT, hologram tile, fictional number; the antenna coil shows as an x-ray in amber when the field reaches it.
- Terminal: graphite body with side thickness, glass screen ("Corner Café", $12.40, TAP CARD -> green tick), our wave mark as the tap zone, 4 status lights (light in turn), 12-key pad with red x and green tick keys, contact shadow.
- Frame 0: the card mid-tap (70 % of the width) over the terminal, amber field rings already rising.
- Stranger test, builder: card yes at one frame; terminal yes; frame 0 reads "paying by tap".
- Look: graphite with a warm amber key (#f2b866; last tech keys: blue #7fb0ff phone-tilt, green #72cf8e HDMI, 40+ deg away); lead green #5fd3a0 (approved), alert #e2685c (copy fails).

## ALIVE CHECKLIST (builder-brief; ticked before draft 1; the scene draws on one canvas, so each line is drawn in seek(t), premium-kit.md s8 "where a part cannot take the rim")
- [x] every object comes from something on screen: the card glides in from the front-right (frame 0 already moving, 8 % travel, overshoot back(1.15), settles on the tap); the code rises out of the chip (160 px, overshoot); the ledger slides out of the bank door; the tick flies out of the bank door into the terminal screen and becomes its tick; the copy is lifted out of the code's trail; the bank and the terminal are reached by the camera (no pop, no fade; POP PASS) (79)
- [x] each object reacts within 2 frames as the cause reaches it: the antenna pulses as each ring's radius crosses it (same frame, coilPulse); the status lights light in turn after the tap and the tick; the bank door lights on arrival; the terminal kicks when the tick lands (80)
- [x] each active object lights on its word within 0.3 s: card rim on "tap", antenna glow on "field", chip glow on "wakes", pads in turn on "answers", code on "code", bank pediment rim on "checks", code green + ledger PAID on "approves", red cross on "useless", USED row rim on "twice"; one rim at a time, none over text (80)
- [x] idle life in every hold: the card drifts 2 px on two periods, the key light and the chip's specular band move, the field rings always rise, the bank sways 1.5-2 px, the cross breathes 3 %, a 1.2 % camera creep (DEAD PASS: change in 99 % of 0.1 s steps) (81)
- [x] window.PK_PROBLEMS is empty (palette, motion, alive); alive.py HOLD LIFE / REACT to read on the draft MP4
- [ ] the draft's 3 fps sheet beside 65-lazy-v3 (anchor-strip.mjs) - on the draft
