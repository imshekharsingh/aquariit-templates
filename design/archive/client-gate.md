# Client gate (owner chat, 11 Dec 2026)

The reviewer and the client must agree before the ONE render. The client's reaction to the DRAFT video in the app (design/archive/draft-check.md) is written into the reel's review file;
`scripts/review-gate.mjs` (through `scripts/client-gate.mjs`) refuses the render until it says Good and the reviewer has scored every client note.

## Which reels
Reels whose first draft is made after the merge: `postOn` on or after the cut-off in **design/client-gate.json** (12 Dec 2026), unless the reel is in its `exempt` list or its
captions.json entry has `"clientGate": false`; `"clientGate": true` forces the gate on for an earlier reel. **Exempt (in draft or render on 11 Dec; never blocked):**
showreel-tech-hdmi-price, showreel-65-lazy-v3, showreel-c3-last-step. The owner chat exempts any other reel that already has a draft with `"clientGate": false` in captions.json.

## Lines in review/<ch>/<name>.md (section CLIENT; format in scripts/client-gate.mjs)
- `CURRENT DRAFT: #<n>`: the builder, right after the draft is in the app.
- `- DRAFT #<n> (<date time>): Good` / `- DRAFT #<n> (<date time>): Not yet: <the client's words>`: whoever reads the Feedback, verbatim.
- `- OWNER CHAT CALL <date>: <reason>`: the cut-off passed with no reply.
- `- CLIENT D<n>: <the note as a rule>` in LOCKED: one per Not yet note.
- `CLIENT NOTES: <a> of <b> hold (draft #<n>)`: the reviewer; a = b = the number of Not yet notes so far.

## The three rules (enforced before any render of a covered reel)
1. The latest client line after `CURRENT DRAFT` is Good for the current draft, or an OWNER CHAT CALL with a reason.
2. The reviewer wrote `CLIENT NOTES: n of n hold` on the current draft (every client note scored PASS), and every Not yet note is a locked line.
3. A client Not yet on the current draft blocks the render even if the critic wrote CRITIC: READY.

Reel card (`npm run check`): a covered reel with a draft in progress carries IDEA, STEP, NEXT, TRIED AND REJECTED, a CLIENT section and a LOCKED section in the first 80 lines of its review file (skill studio-handover).
Tests: scripts/qa/client-gate-test.mjs. Weekly: design/studio/scorecard.md "Client vs reviewer".
