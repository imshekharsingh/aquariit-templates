# The story-channel limits (One Last Thing, 24 Dec 2026)

Set by the coordinator on 24 Dec 2026 (the client did not name these limits; they asked on 23 Dec that tests do not decide what is uploaded, and approve every reel in the app). They apply only to a reel whose captions.json entry has `"channel": "story"`; web, Tech and Turns Out are unchanged.

| Check | Story channel | Why |
|---|---|---|
| LENGTH | at most 60 s (others 19.5 to 40 s) | a story needs room for its ending |
| BULK, on the preview and at render size | printed as `DROPPED`, does not block | it fails large near-white areas; a light page or chat bubble is the look |
| SPREAD (empty lower third), on the preview and at render size | printed as `DROPPED`, does not block | a chat screen is open there, and the space keeps words clear of Instagram's caption |
| Chat messages scrolling under a chat header | allowed | normal chat behaviour; mark the chat `data-subject data-ui` (it is the picture), and any word that must be read there `data-key` |

Still blocking: sound, flicker, safe area, readable text (size, overlap, frame edges), fonts loaded, the review record. LOOK, HARMONY and GRADE were already report-only (lean mode).

`data-ui` text is left out of TEXT CLEAR, so also run TEXT CLEAR on a copy of the scene without the marks and check that every hit sits on the header's edge; write the result in the review file (item 4).

Code: scripts/preflight-all.mjs (STORY, STORY_DROPPED).
