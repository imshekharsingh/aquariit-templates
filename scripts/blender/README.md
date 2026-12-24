# Blender from Python: setup for the animation clips

## Install (about 1 minute, all free, from PyPI; download.blender.org is blocked here and isn't needed)
    python3.13 -m venv v && v/bin/pip install bpy==5.3.1 scipy pillow
bpy 5.3.1 is the whole of Blender as a Python module. It only runs on Python 3.13. No GPU and no display needed.

## Files
- lib.py: render settings, materials, lathe / slab / tube / ring builders, camera, lights, frame runner
- pen.py + hello.py: click pen (Turns Out example). tech.py + cat.py: flight through a phone lens to the sensor (paused, usable: opening, lens and sensor all work)
- cafe.py: the morning-desk set with the phone and its app layers; web.py (the example clip) and paytap.py (web trial for Mon 28 Dec) both build on it. UI pictures: edit ui.html, then `UI_OUT=$PWD/ui node ui.cjs`
- paytap.py + snd_paytap.py + paytap.captions.json + paytap.reel.json (voice text, caption, sources): a full 17 s reel, all timed from one block at the top of paytap.py
- sheet.py, cs.py: contact sheets for looking at frames

## Run
    v/bin/python pen.py still 0,2.5,5 50 8      # times in s, % size, samples -> /tmp/w/still_pen (BL_OUT changes the folder)
    v/bin/python pen.py anim 0 140 8            # first frame, end, samples -> fr_pen; skips frames already there, so it resumes
    v/bin/python pen.py anim 0 140 8 3 20       # machine 3 of 20 (every 20th frame)
    BL_W=1080 BL_H=1920 ...                     # size
Scale a test down with the % argument: 25-35 % at 4-6 samples gives a 40-frame contact sheet of the whole camera move in 2 minutes. Do that before any long render.

## Settings that worked
Cycles, CPU, 8 samples a pixel + OpenImageDenoise (colour + albedo + normal), animated seed, adaptive sampling OFF, light tree OFF, 7 bounces (diffuse 2, glossy 3, transmission 7), caustics off, blur_glossy 0.6, indirect clamp 6, AgX Medium High Contrast, 24 fps, motion blur 0.5, persistent data on.

## Measured on the session machine (4 slow cores, 2.1 GHz)
| Scene | 720x1280 | 1080x1920 |
|---|---|---|
| pen, 8 samples | 16-21 s a frame | 36-50 s a frame |
| phone lens, 8 samples | about 26-42 s (another render was running, so this is too high) | not measured |

## What saved time
1. 28 samples -> 8 with the denoiser: 3-4x, no visible loss on stills.
2. 1080 -> 720: 2.25x.
3. Light tree off: about 18 %. Fewer octaves in procedural noise (8 -> 3): about 15 %.
4. Little or nothing: adaptive sampling (slower at low samples), motion blur off, depth of field off, fewer bounces (about 7 %).
Cost is simply pixels x samples.

## What broke, and rules of thumb
- Depth of field: the aperture is lens/1000/fstop in SCENE units. With 1 unit = 1 cm use fstop about 0.5; with 1 unit = 1 mm set fstop = lens/1000/D, D = opening in units (8-14 for a phone on a table).
- Shiny metal inside a small cavity looks melted; line it with a matt surface.
- Emission above about 2 washes to white in AgX. For a warm lantern use 0.8 and a deep orange.
- See-through objects at alpha 0 still count as layers and can come out black where they stack: set hide_render, and transparent_max_bounces 24.
- Overlapping coplanar walls flicker; leave a gap.
- Two renders at once share 4 cores: each takes twice as long.
- bpy.types.CyclesRenderSettings isn't available as a type; set scene.cycles.* directly.
- Glass you look THROUGH: use the see-through mix in tech.py glass(), not real refraction. It's cheaper and doesn't bend the picture.

## Rendering on GitHub (parallel)
Actions -> Blender render (.github/workflows/blender.yml): `gh api -X POST repos/imshekharsingh/aquariit-templates/actions/workflows/blender.yml/dispatches -f ref=main -f 'inputs[scene]=pen' -f 'inputs[name]=pen' -f 'inputs[frames]=140'`.
The default is 8 jobs; use 16 only when no web render or draft is due. The scene script must be on main first (the pipeline merges a pushed branch).
Frames are dealt out in turn (part 3 of 16 takes frames 3, 19, 35 ...), so slow shots don't land on one machine. The joined silent MP4 goes to the private bucket as v/ver/showreel-<name>-blender.mp4; `node scripts/blender/fetch.mjs <run id> <folder>` gets a small preview from the log if you dispatched with `inputs[preview]=true`. The log is public, so use that for examples and tests only, never for an unposted reel.
- Cost: nothing. Standard runners are free on public repositories (docs.github.com/en/actions/concepts/billing-and-usage), and this repository is public. It would stop being free if the repository went private.
- Limit: 20 jobs at once for the whole account on the Free plan, so 8 parts leaves 12 for drafts, renders and posting, and 16 leaves only 4.
- The repository is public, so signed-in GitHub users can open the logs and the one-day frame artifacts. Don't put anything secret in a scene.
- Measured 23 Dec (pen, 1080x1920, 8 samples, 140 frames, 16 parts): 24-28 s a frame on the newer machines, 43-49 s on the older ones; each part 5-8.5 min including the install. So a 27 s reel (650 frames) is about 35-40 min on 16 parts and 70-75 min on 8. Use 8 when web renders or drafts are due.

## Sound and captions
The sound of every new reel is real recordings and no music (design/BRIEF.md "Sound"): start the snd_*.py from snd_golf_dimples.py, which uses recorded.py. The older snd_web, snd_pen and snd_paytap generate their sounds; don't copy them.

Actions -> Blender finish (.github/workflows/blender-finish.yml) takes the silent master from the private bucket, adds captions (<scene>.captions.json) and sound (finish.py) and stores the video and cover the app plays as showreel-<name>. finish.py runs the same way on a session machine. Sound can also be a snd_*.py taking <narration.wav> <out.flac> (snd_manhole.py): give voice_run, the Draft run whose log holds the voice take, and the mix is made in the job, so no sound file enters this public repository and an effect changes with one edit and a re-run. Bright scenes: `"ink": true` on a cue gives dark words. Web reels: `"pill"` cues draw the series tag and the follow line.
A session has no private way to hand a file to a GitHub job, so the sound file has to be committed: do it only after the client has approved the reel (he can watch the session's own file before that).

## Paper look (web's new-look trials)
App screens as soft sheets on a dark ink desk (paper.py; scenes timetable.py and scoop.py). The client's bar for finish, and dark to match the web channel (his note on the timetable, 24 Dec 2026).
1. Draw every sheet as a `.b` block in ui-<name>.html (100 css px = 1 scene unit), then `NODE_PATH=$(npm root -g) node scripts/blender/ui-sheets.cjs <name>`.
2. `sheet(name, w, h, corner, thickness, front, side, back, fn, frames)` moves one: `fn(X, Y, t)` returns where every point of the sheet is at time t. Roll, bend and overshoot live in that function, so motion blur follows them. `slab()` is for thick parts that stay stiff.
3. `start()` sets 24 fps, a short shutter and the Khronos PBR Neutral view, which keeps brand colours clean. Finals need 32 samples: at 8, small moving text breaks into stripes.
4. Camera: shot() with a list of keys. Open close and tilted so the one paper action fills the frame, ease back to the whole page when there is something to read. One slow move, no returns.
5. Nothing crosses the page unless that is the action. One prop (or one kind) beside the page, softly blurred, in the reel's own world, and nothing under the captions (client, 24 Dec: calmer, less clutter). One thing moves at a time, then a short rest.
6. Keep the code and the faulty part between y 240 and 1390 of 1920: the tag sits above, the captions below. Code about as large as the page's headings.
7. Colours: `dark()` for the light, C['night'] for the desk, C['slate'] edges. In the pictures: page #2b2e44 (lighter than the desk, or its lower half disappears), sheets #363a56 to #454a6d, words #f4f2ee, small grey #d0d1e0, code dark on a #f4f2ee card with #c8401f. A sheet that bends or rolls has a C['butter'] back: an all-dark roll can't be seen. One vermilion part. Matt pictures (`pic(name,.6,.04)`) where the lamp's reflection would wash out words. Captions without `"ink": true`. Props and the picture in the reel give it its own colour; `light()` is the older daylight.
8. Sound: snd_paper.py cuts real recordings (sounds/, all CC0) into pulls, thuds, slaps and taps; snd_<name>.py puts one on each visible action and calls mix(). No synth, no music. Speech stays at least 5 dB over the effects at every word.
9. Cover: `python cover_paper.py <scene> <seconds> <out.jpg> "First line" "Second line"`.
Rough cut first: `BL_W=540 BL_H=960 python scripts/blender/<scene>.py anim 0 <frames> 6` (about 5 s a frame here), then finish.py.

## Objects and rooms to reuse
Saved scenes: /mnt/project-files/animation-examples/library/{pen,web,tech}.blend (or make one: `v/bin/python web.py save web.blend`). In a new scene:
    from lib import *
    S = reset(1080, 1920)
    lamp = load('.../library/pen.blend', 'shade', 'lpole', 'lbase')     # objects come with children, materials and any old keyframes (o.animation_data_clear() removes them)
Not packed in git. On GitHub a scene must build its objects in code (copy the lines from the scene script), because the .blend files aren't there.
| File (scale) | Worth reusing |
|---|---|
| pen.blend (1 unit = 1 cm) | PEN (the whole cutaway pen, moving parts under BTN, CAM, REF), desk, page, bk (books), bottle + binc + bcap (ink bottle), shade + bulb + lpole + lbase (lamp), mug, wall; warm lamp light: key, fill, rim, strip, lampl |
| web.blend (1 unit = 1 mm) | PH (phone + app layers), CUP (cup and saucer), COO (cookie), JUI (juice), mug + mugc, pot + leaf (plant), book + pages, desk; morning sun through leaves: sun, GO, soft, back |
| tech.blend (1 unit = 1 mm) | rail + back + island + ring + cover (phone back), lantern, table, bk (books), the string lights (Sphere), barrel + el + px (inside of the lens and the sensor), win (cat at the window) |
To put another app on the web phone, change ui.html, run `node ui.cjs` (writes /tmp/w/ui) and point BL_UI at that folder.
