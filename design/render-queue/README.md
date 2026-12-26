# Render queue
One ordered list of reel renders that are ready. `.github/workflows/render-queue.yml` starts the next one when enough machines are free, so nobody starts a big render by hand.

**Join:** add `design/render-queue/<reel>.json` in the push that puts the scene on main, once the coordinator has passed the reel.

    {
      "workflow": "blender.yml",
      "posts": "2026-12-26T17:30",
      "since": "2026-12-24T17:00",
      "order": 20,
      "inputs": { "scene": "powerbank", "name": "tech-power-bank", "frames": "682", "samples": "26", "parts": "16", "at_once": "8", "preview": "false" },
      "finish": { "name": "tech-power-bank", "captions": "powerbank.captions.json", "sound": "private" }
    }

- `posts`: upload time, IST. The list runs by `order` first (optional, small = early), then by `posts`.
- `since`: IST. Only runs started after it count, so to render a reel again, set it to now.
- `again`: true renders a film again although its scene, everything it can read in scripts/blender and its settings are the same as in its last good render; without it the queue skips such a repeat. For a small fix, redo only that stretch (Blender render's `first` and `frames`).
- `ready`: false keeps its place in the list but does not start it.
- `finish`: optional; the exact inputs of Blender finish, started when the render is done. Leave it out until captions are on main and the sound is ready.
- `showreel.yml` works too: give its `inputs` plus `machines` and `minutes`.
- `minutes`: optional; otherwise 90 s a frame is assumed, 160 s for a name that starts with `tech-`. More than 60 frames a part is refused: slow machines need twice the time of fast ones.

**Limits** (settings.json): 16 of the 20 machines for all film work together (captions, sound and re.toggle films count as one each; the other 4 stay free for uploads, releases and checks), 10 from 20 minutes before an upload until 15 after. A render is only started if it will keep to that until its end. Nothing starts between the `no_start` times, or while an upload, an approval or a deploy waits for a machine. A small render may pass a bigger one only if it is over before the bigger one could start.
**Failures:** the failed parts run once more; after that an issue "Render queue: ... failed twice" is opened and it stops. A part that hits the time limit counts as failed. A run cancelled by hand is not started again.
**Look:** `node scripts/render-queue.mjs status` (changes nothing). **Stop:** `"on": false`, or disable the workflow in Actions.
