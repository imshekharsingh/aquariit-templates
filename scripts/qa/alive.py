"""ALIVE checks (client, 11 Dec 2026: "the detailing is an initial miss; objects moving, changing, edges glowing and things coming alive should be
default in all cases", and on the popcorn draft that passed POP, DEAD and ELEMENTS: "Not yet: object is not flowing in, I see the motion missing").
POP, DEAD and ELEMENTS are too lenient: an object that fades in with no travel passes POP (a fade is allowed), and a hero that sits still while a
marquee strip blinks passes DEAD. These three checks read only the rendered frames (270 x 480 grey, 15 fps), so they run on a draft and a final:

 ENTRANCE  (INFO line) solid objects that appear (2-30 % of the frame, quiet there before) and the ones that arrive instantly (90 %+ of the area 2
           frames after the start: a pop, no travel, no grow). Pixels cannot separate a fade in place from a flow-in on this pair of reels (headline
           swaps, counters and camera moves read as appearances in both: lazy-v3 shows more instant ones than popcorn), so the strict rule, travel or grow from something on screen, is checked in the SCENE:
           PA.problems() (scripts/kit/alive.js) lists every object registered with no source or under 4 % of the frame width of travel.
 HOLD LIFE the hero (the centre of the frame: x 28-72 %, y 32-64 %, where the premium standard centres the main object) changes: its fraction of
           pixels changed by 20+ grey levels stays under 2.0 % in one stretch for at most 1.5 s. (Slow camera drift and a blinking strip elsewhere in
           the frame do not count: the core is read, not the whole frame.)
 REACT     the active object changes within 0.3 s of each key word: from 0.2 s before to 0.3 s after it, the changed share of the frame (outside the
           top 12 % and the caption band) is 1 %+ and either twice the 0.6 s before or 3 %+. A third or more of the key words with no reaction is a miss. Key words: --keys t1,t2 or words.json (the Draft's word times) matched to the config's "qa" words, else
           the spoken sentence starts (voice.at), which is only a floor.

Calibration (11 Dec 2026): the popcorn draft #1 (review/c3/showreel-c3-popcorn-decoy, CI run 48748237829, client "not flowing in") must FAIL;
the 65-lazy-v3 final (render run 48672511773, the premium floor) must PASS. scripts/qa/alive-test.py runs the judges on synthetic clips and,
when the two MP4s are in reel-files/ (node scripts/reel-fetch.mjs), on both. REPORT-ONLY for the first 3 reels (WARN lines, never FAIL);
HARD (FAIL) once HARD is True, after open-items.md "ALIVE checks" is reviewed (Wed 16 Dec).
  python3 scripts/qa/alive.py <video.mp4> [--keys 1.2,4.4] [--words words.json --config cfg.json] [--hard]
"""
import json
import subprocess
import sys

import numpy as np

W, H, FPS = 270, 480, 15
HARD = False                  # REPORT-ONLY (WARN) for the first 3 reels; flip to True after the open-items review on Wed 16 Dec 2026 (design/open-items.md "ALIVE checks")
HARD_FROM = '2026-12-16'      # the review date
THR = 20                      # grey levels: a pixel that changed
CORE = (.28, .72, .32, .64)   # hero core: x0, x1, y0, y1 as shares of the frame
STILL_PCT = 2.0               # % of core pixels changed per step under which the hero is still
STILL_MAX = 1.5               # seconds of a still hero allowed
REACT_WIN = .3                # seconds after the key word in which the object must change
REACT_RATIO = 2.0             # changed share after the word / before it
REACT_MIN = 1.0               # % of the frame that must change around the word
REACT_ABS = 3.0               # or this much, whatever happened before (a busy beat still reacts)


def load(path, fps=FPS):
    """The video as (frames, 480, 270) float32 grey."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={fps},scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)


def _label(mask):
    """4-connected components of a boolean mask: [(area, y0, y1, x0, x1)] (iterative flood fill on a small image)."""
    seen = np.zeros_like(mask, bool); out = []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        st = [(y, x)]; seen[y, x] = True; a = 0; y0 = y1 = y; x0 = x1 = x
        while st:
            cy, cx = st.pop(); a += 1
            y0, y1, x0, x1 = min(y0, cy), max(y1, cy), min(x0, cx), max(x1, cx)
            for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                if 0 <= ny < mask.shape[0] and 0 <= nx < mask.shape[1] and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; st.append((ny, nx))
        out.append((a, y0, y1 + 1, x0, x1 + 1))
    return out


def entrances(F, fps=FPS):
    """Objects that APPEAR (a solid new area of 2-30 % of the frame, quiet there before): [{t, area, fill, at2, instant}].
    instant = 90 %+ of the area is there 2 frames after it starts (a pop or a hard cut-in with no travel and no grow)."""
    n = len(F); K = max(4, round(.4 * fps)); out = []; busy = []; area_f = H * W
    for f in range(4, n - K - 1):
        D = np.abs(F[f + K] - F[f - 1]) > THR
        if D.mean() > .30: continue                       # a cut or a whole-frame change is not an element
        quiet = np.abs(F[f - 1] - F[f - 4]) <= 8          # nothing was moving there before
        D &= quiet
        for a, y0, y1, x0, x1 in _label(D):
            if a < .02 * area_f or a > .30 * area_f: continue
            fill = a / ((y1 - y0) * (x1 - x0))
            if fill < .45: continue                       # text and thin lines are not objects (a headline swap is sparse)
            if any(f < u and not (x1 < bx0 or x0 > bx1 or y1 < by0 or y0 > by1) for u, (by0, by1, bx0, bx1) in busy): continue
            if not (np.abs(F[f] - F[f - 1])[y0:y1, x0:x1] > THR).any() and not (np.abs(F[f + 1] - F[f - 1])[y0:y1, x0:x1] > THR).any(): continue   # starts later: reported there
            at2 = ((np.abs(F[f + 2] - F[f - 1]) > THR) & quiet)[y0:y1, x0:x1].sum() / max(1, a)
            out.append({'t': round(f / fps, 2), 'area': round(a / area_f * 100, 1), 'fill': round(float(fill), 2), 'at2': round(float(at2), 2), 'instant': bool(at2 >= .9)})
            busy.append((f + K + 2, (y0 - 4, y1 + 4, x0 - 4, x1 + 4)))
    return out


def judge_entrances(ev, hard=False):
    """Pixels cannot tell a fade in place from a flow-in or a grow reliably (the calibration pair is not separable on entrances alone: both reels
    have headline swaps and counters that read as appearances), so this line is INFO only (never WARN or FAIL): it lists the solid objects that arrive instantly, for the owner chat's strip.
    The strict test (travel or grow, from something on screen) is in the scene: PA.problems() in scripts/kit/alive.js, read from window.PA_PROBLEMS."""
    inst = [e for e in ev if e['instant']]
    msg = f'{len(ev)} solid objects appear, {len(inst)} arrive instantly (no travel, no grow)' + (': ' + ', '.join(f"{e['t']} s ({e['area']} %)" for e in inst[:6]) if inst else '')
    return 'INFO', msg


def core_series(F):
    """% of hero-core pixels changed per frame step (the HOLD LIFE reading; stored as a fixture by alive-test.py)."""
    x0, x1, y0, y1 = CORE; c = F[:, int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
    return (np.abs(np.diff(c, axis=0)) > THR).mean(axis=(1, 2)) * 100


def react_series(F):
    """% of the frame (outside the top 12 % and the caption band) changed per frame step (the REACT reading)."""
    top, bot = int(.12 * H), int(.75 * H)
    return (np.abs(np.diff(F[:, top:bot], axis=0)) > THR).mean(axis=(1, 2)) * 100


def hold_life(F, fps=FPS, d=None):
    """Longest stretch (s) the hero core stays still, and when it starts. d: a stored core_series (fixtures)."""
    d = core_series(F) if d is None else np.asarray(d)
    best = run = at = 0
    for i, v in enumerate(d):
        run = run + 1 if v < STILL_PCT else 0
        if run > best: best, at = run, i + 1 - run
    return best / fps, at / fps


def judge_hold(F, hard=False, fps=FPS, d=None):
    s, at = hold_life(F, fps, d)
    bad = s > STILL_MAX
    return ('FAIL' if hard else 'WARN') if bad else 'PASS', f'the hero core is still for {s:.2f} s at most (from {at:.1f} s; limit {STILL_MAX} s)'


def react(F, keys, fps=FPS, d=None):
    """For each key time: (t, before %, after %, reacted). The picture may lead the word by 0.2 s (the scenes' built-in lead). d: a stored react_series."""
    d = react_series(F) if d is None else np.asarray(d)
    out = []
    for t in keys:
        i = int(round(t * fps)); lo = max(0, i - round(.2 * fps)); a = d[lo:i + max(2, round(REACT_WIN * fps))]; b = d[max(0, lo - round(.6 * fps)):lo]
        if len(a) == 0: continue
        after, before = float(a.max()), float(b.mean()) if len(b) else 0.0
        out.append((t, round(before, 2), round(after, 2), after >= REACT_MIN and (after >= REACT_RATIO * before or after >= REACT_ABS)))
    return out


def judge_react(F, keys, hard=False, fps=FPS, d=None):
    r = react(F, keys, fps, d)
    if not r: return 'SKIP', 'no key words given'
    miss = [x for x in r if not x[3]]
    bad = len(miss) * 3 >= len(r)
    return ('FAIL' if bad and hard else 'WARN' if bad else 'PASS'), f'{len(r) - len(miss)} of {len(r)} key words change the picture within {REACT_WIN} s' + (' (no change at ' + ', '.join(f'{x[0]:.1f} s' for x in miss) + ')' if miss else '')


def key_times(cfg, words=None):
    """Key-word times: the Draft's words.json matched to the config's qa words, else the spoken sentence starts."""
    qa = (cfg or {}).get('qa', {}); want = []
    for s in qa.get('sync', []) or []:
        w = s.get('word') or s.get('say') if isinstance(s, dict) else s
        if w: want.append(str(w).lower())
    for v in (qa.get('mute') or {}).values():
        if isinstance(v, dict) and v.get('say'): want.append(str(v['say']).lower())
    ws = (words or {}).get('words') if isinstance(words, dict) else words
    if ws and want:
        t = [w.get('start', w.get('t')) for w in ws if str(w.get('word', w.get('text', ''))).lower().strip('.,?!') in want]
        if t: return sorted(float(x) for x in t)
    return [float(x) for x in ((cfg or {}).get('voice', {}).get('at') or [])]


def run(path, keys=None, hard=HARD):
    F = load(path); lines = []
    lines.append(('ALIVE ENTRANCE',) + judge_entrances(entrances(F), hard))
    lines.append(('ALIVE HOLD LIFE',) + judge_hold(F, hard))
    lines.append(('ALIVE REACT',) + judge_react(F, keys or [], hard))
    return lines



def alive_check(mp4, cfg, line, words=None):
    """The three ALIVE lines for Output QA: line(check, status, msg)."""
    try:
        for name, st, msg in run(mp4, key_times(cfg, words), HARD): line(name, st, msg)
    except Exception as e:   # never block a draft on the checker itself
        line('ALIVE', 'SKIP', f'could not read the video: {e}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0].startswith('--'): print(__doc__); sys.exit(2)
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    cfg = json.load(open(opt('--config'))) if opt('--config') else None
    words = json.load(open(opt('--words'))) if opt('--words') else None
    keys = [float(x) for x in opt('--keys').split(',')] if opt('--keys') else key_times(cfg, words)
    fails = 0
    for name, st, msg in run(a[0], keys, '--hard' in a):
        print(f'{name}: {st}: {msg}'); fails += st == 'FAIL'
    sys.exit(1 if fails else 0)
