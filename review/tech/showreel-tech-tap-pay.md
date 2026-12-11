# Review: showreel-tech-tap-pay (tech, postOn 2026-12-13 postAt 14:00 IST; weekend test, client 11 Dec)

The reel card (studio-handover skill; design/client-gate.md):
IDEA: Your card has no battery, yet one tap pays: the reader's radio field wakes the chip, the chip answers with a code made for this one payment, the bank checks it and says yes; a copied code fails because it never works twice. Hero: the card and the terminal, then the chip.
STEP: step 1 sent to the owner chat (idea, hero stills beside free-licence reference photos, script v2 timed on the real voice). Waiting for OK. Nothing built yet.
NEXT: on OK, build the scene (one continuous camera following the code's travel), ONE Draft into the app, stop for the owner chat's grade.
TRIED AND REJECTED: two overlapping orange discs as the card's network mark (reads as a real network's logo; now a plain hologram tile) | a "5412" card number prefix (a real network prefix; now "•••• •••• •••• 4821") | script v1 lines 3-4 "The chip makes a code for this payment only." / "Your bank checks the code and says yes." (3.52 / 3.54 w/s alone, about 4.4 in a draft) | "the card number turns into a one-time token" from the week plan (true for phone wallets, not for a tapped card; see Sources)
## CLIENT
CURRENT DRAFT: none
## LOCKED
- 1. Week plan row Sun 13 (lane 3 everyday tech), weekend test; budget $30 (owner chat brief).
- 2. Invented bank "Lumen", our own three-arc wave mark, no real network mark, fictional card number; terminal brand-free ("Corner Café" is the invented shop).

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
