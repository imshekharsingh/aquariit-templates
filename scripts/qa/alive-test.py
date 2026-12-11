"""Self-test of the ALIVE judges (scripts/qa/alive.py) on synthetic clips, and, when the two calibration MP4s are present, on the real pair
(ALIVE_CAL_DIR, default reel-files/: showreel-65-lazy-v3.mp4 from node scripts/reel-fetch.mjs, and the popcorn draft #1 as popcorn-d1.mp4 from /reels/drafts/):
popcorn draft #1 must read HOLD LIFE over the limit (FAIL once hard), 65-lazy-v3 must pass all three."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alive

H, W, N = alive.H, alive.W, 150   # 10 s at 15 fps
rng = np.random.default_rng(3)


def clip(moving, strip=True):
    """A static dark frame with a blinking strip; the hero core carries moving blocks when `moving`."""
    F = np.full((N, H, W), 30, np.float32)
    for i in range(N):
        if strip: F[i, 96:100, ::6] = 200 if i % 2 else 30                       # a marquee strip: always changing, outside the core
        if moving:
            x = 90 + (i * 5) % 80; F[i, 200:260, x:x + 60] = 180                 # a block travelling through the core
    return F


still, live = clip(False), clip(True)
st, msg = alive.judge_hold(still, hard=True); assert st == 'FAIL' and 'still for' in msg, (st, msg)
st, msg = alive.judge_hold(live, hard=True); assert st == 'PASS', (st, msg)
assert alive.judge_hold(still, hard=False)[0] == 'WARN'                          # report-only: a WARN, never a FAIL
# REACT: the picture changes at the key word (a block flashes at 4.0 s) or it does not
act = clip(False); act[60:66, 150:210, 60:200] = 220
assert alive.judge_react(act, [4.0], hard=True)[0] == 'PASS'
assert alive.judge_react(still, [4.0], hard=True)[0] == 'FAIL'
assert alive.judge_react(still, [], hard=True)[0] == 'SKIP'
# ENTRANCE is an info line: a pop is listed, never a FAIL
pop = np.full((N, H, W), 30, np.float32); pop[60:, 150:300, 60:200] = 200
ev = alive.entrances(pop); assert ev and ev[0]['instant'], ev
assert alive.judge_entrances(ev, hard=True)[0] == 'INFO'
# key words: the Draft's word times matched to the config's qa words, else the spoken sentence starts
cfg = {'qa': {'sync': [{'word': 'lazy'}]}, 'voice': {'at': [0.4, 4.4]}}
assert alive.key_times(cfg, {'words': [{'word': 'Add', 'start': 7.4}, {'word': 'lazy.', 'start': 8.1}]}) == [8.1]
assert alive.key_times(cfg) == [0.4, 4.4]
print('ALIVE judges: synthetic clips ok')

# REGRESSION GUARD (studio daily 11 Dec 2026): fixed readings of the calibration pair, committed, so the guard runs on every npm run check
# (the MP4s are private and not in the repo). Re-made only when a measure changes on purpose: both verdicts below must still hold.
fx = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alive-fixtures.json')))
pc, lz = fx['popcorn-d1'], fx['showreel-65-lazy-v3']
bad = alive.judge_hold(None, hard=True, d=pc['core']); assert bad[0] == 'FAIL', ('popcorn d1 must FAIL HOLD LIFE', bad)
good = alive.judge_hold(None, hard=True, d=lz['core']); assert good[0] == 'PASS', ('65-lazy-v3 must PASS HOLD LIFE', good)
rc = alive.judge_react(None, lz['keys'], hard=True, d=lz['react']); assert rc[0] == 'PASS', ('65-lazy-v3 must PASS REACT', rc)
print('ALIVE regression (fixtures): popcorn d1 FAIL HOLD LIFE (' + bad[1] + '); 65-lazy-v3 PASS HOLD LIFE and REACT')

d = os.environ.get('ALIVE_CAL_DIR', 'reel-files')
pop_mp4, lazy_mp4 = os.path.join(d, 'popcorn-d1.mp4'), os.path.join(d, 'showreel-65-lazy-v3.mp4')
if os.path.exists(pop_mp4) and os.path.exists(lazy_mp4):
    bad = alive.judge_hold(alive.load(pop_mp4), hard=True); ok = [x[1] for x in alive.run(lazy_mp4, [0.4, 4.39, 7.48, 11.09, 15.08], hard=True)]
    assert bad[0] == 'FAIL', bad
    assert 'FAIL' not in ok and 'WARN' not in ok, ok
    print('ALIVE calibration: popcorn d1 fails HOLD LIFE (' + bad[1] + '), 65-lazy-v3 passes')
else: print('ALIVE calibration: skipped (no calibration MP4s in ' + d + ')')
