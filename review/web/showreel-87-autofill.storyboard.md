# showreel-87-autofill: STORYBOARD v1 (21 Dec 2026, web TRIAL experiment 3, post Tue 22 Dec as an Instagram Trial by the client, after the main reels at 20:00 IST)

New scene (storyboard-first rule 2): K12 clean-UI form + K13 in-place fix (Ref 49) + K14 real parts (status bar, keyboard). Read first: CLAUDE.md, design/core.md, design/posting-plan.md, design/trial-plan.json "experiments" 3.
Experiment 3 changes ONE thing from the web mould: the LOOK is a plain real-phone screen filling the frame (status bar, browser bar, page, keyboard), no designed
world, no floating card, no stage light, no device frame. Everything else stays: question hook in the viewer's words, house look web-ink-vermilion (as the page's
dark mode), a fault you met on your own phone, one hero, continuous motion, ~18 s, a send line. Cap ~$10, at most 2 draft rounds (coordinator, 21 Dec).

## Idea in one line
At checkout you type your address letter by letter although your phone has it saved, because the boxes never say what they hold (name="f1", "f2", "f3").
Give each box autocomplete (name, address-line1, postal-code) and one tap on the keyboard's suggestion fills the whole form.

## Topic test (core 1)
A chore everyone does on their own phone (every new shop's checkout). Felt loss: typing what the phone already knows. Searchable: "address autofill not working",
"autocomplete attribute". Not a reel before (formfixes covered one-time-code only; otp, keyboard, email covered other attributes).

## Facts (primary source, MDN content repo, read 21 Dec 2026)
- autocomplete "lets web developers specify what if any permission the user agent has to provide automated assistance in filling out form field values, as well as
  guidance to the browser as to the type of information expected in the field."
- Tokens: name; address-line1 ("each individual line of the street address", used when street-address is not); postal-code. "A browser might let the user save
  their name, address, phone number, and email addresses for autocomplete purposes."
- DO NOT SAY: that browsers never guess without it (they use heuristics on names and labels; our form's boxes are f1/f2/f3, so nothing to guess from), or that it
  works on every site the same way. Voice says "this form never says which box is which".

## Script (5 lines, 44 words; real timing from the voice pack)
1. "Why do you type your address every time?" (8) hook, mirrors the on-screen hook
2. "Your phone knows it, but the form never says which box is which." (13)
3. "Give each box autocomplete: name, address line one, postal code." (10)
4. "Now one tap fills the whole form." (7)
5. "Tell every box what it holds." (6) SEND LINE (formula)
Send line: "Tell every box what it holds." (on screen after the last word, over the held fixed form)

## Shots (one screen, still camera)
0.0-1.0: keys light, "14 Ro" -> "14 Rose Lane"; return moves focus to Postal code; fault ring "Typed by hand" on the address box.
"knows": the keyboard's suggestion bar swaps its word guesses for "Saved on this phone: Asha Rao, 14 Rose Lane". "which": a vermilion ring on it (no box matches);
"box": each box shows its tag name="f1" / "f2" / "f3" (dashed vermilion). "Give": the keyboard drops, the code card rises in its place, the boxes empty (a new checkout).
"name" / "line" / "postal": each value flies from its line into its box's tag, which turns mint and solid. "Now": the code steps aside, the keyboard rises, the bar
shows the address chip; "tap": the thumb taps it; "fills": the three boxes fill 0.14 s apart with a mint flash; "form": the keyboard drops, the code comes back.
"Tell": formula line, marks "each box says its job" (to the postal tag) and "one tap, all three" (to the boxes' left edge).

## Roles (side pieces, 4 max)
keyboard = the viewer's work (then the one tap), tags = the cause made visible, code card = the fix, address chip = the saved data.

## Board score (builder; the independent critic grades the DRAFT)
STORY 8 (one told story, felt chore, formula ending), CLARITY 8 (f1/f2/f3 tags make the cause visible; the values land on the boxes they name). Projected only.
