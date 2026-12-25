"""Sound of the wrong button (wordless but for two lines): real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_button.py <out.wav>   No voice, no music. Times are the story's own (story_button/story.py); film() turns them into seconds on screen."""
import os, sys
import numpy as np
from scipy.interpolate import PchipInterpolator
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 33.
_s = np.linspace(0, DUR, 6601)
_w = PchipInterpolator([0, 2.75, 5.5, 6.95, 11.2, 14.85, 15.45, 20.25, 25.20, 29.30, 31.1, DUR], [0, 2.75, 5.5, 7.20, 11.45, 15.10, 16.30, 21.25, 26.20, 28.20, 30.1, 32.])(_s)     # WARP in story.py
film = lambda t: float(np.interp(t, _w, _s))


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=film(t), len=length, db=db, **{'from': start}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def tap(t, clip, db, rate=1., **more):
    return at(t, clip, .22, db, rate=rate, fin=.002, **more)


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-55, env=[[0, 0], [26, 0], [32, -3]]),
    dict(clip='cloth_push1', at=.1, len=.4, db=-31, rate=.8, lp=3500),
    # the tailor's card slides in over the wool, lies still, is slid away again
    at(4.45, 'paper_slide1', .42, -17, rate=.8), at(4.85, 'paper_wrap', .5, -24), tap(5.28, 'paper_fold', -25), at(7.45, 'paper_slide2', .42, -18, rate=.85),
    # snow: the wind outside, two drips as it melts
    dict(clip='wind', bed=True, at=film(8.2), len=3.0, db=-46, fin=.9, fout=1.2, lp=360), at(10.45, 'drip', .35, -24, 0.23, fin=.004), at(10.85, 'drip', .35, -26, 6.03, fin=.004, rate=1.08),
    # the rose is laid on the lapel
    at(10.98, 'leaves', .7, -24, .15, fin=.15), tap(11.62, 'cloth1', -25, .9),
    # the wool wears, the patch is sewn on
    at(13.2, 'cloth_push2', .4, -29, rate=.7, lp=3600), at(13.68, 'cloth_push1', .4, -31, rate=.64, lp=3200),
    *[tap(14.55 + .075 * k, 'tap2' if k % 2 else 'tap1', -27 - (k % 3), 1.35 + .05 * (k % 4), hp=900) for k in range(8)],
    # everything runs back: cloth and paper backwards under one breath of wind
    dict(clip='wind', bed=True, at=film(16.4), len=film(18.7) - film(16.4), db=-42, fin=1.1, fout=.35, lp=480, rate=.9),
    at(17.0, 'cloth_push2', .4, -32, rev=True), at(17.6, 'leaves', .6, -26, .25, rev=True), at(18.1, 'cloth_push1', .4, -32, rev=True, rate=.9),
    # the old thread is drawn out, the button is lifted off and set down
    at(18.95, 'cloth2', .4, -28, rate=.8), at(19.3, 'paper_slide1', .3, -28, rate=1.3, hp=1200), tap(20.24, 'tap1', -9, .82), tap(20.25, 'wood1', -24, 1.3),
    # the sewing tin, the thimble
    at(19.85, 'sewing_box', .8, -20, 1.0, fin=.1, lp=6000), at(20.72, 'tin_drop', .5, -24, .95, rate=.8, lp=5000, fin=.003), tap(20.93, 'metal_tap', -21, 1.15),
    tap(21.43, 'tap1', -8, .9), tap(21.44, 'wood2', -24, 1.25),
    *[tap(21.5 + .062 * k, 'tap2' if k % 2 else 'cloth1', -25 - (k % 3), 1.3 + .06 * (k % 5), hp=700) for k in range(9)],
    # the needle: up through the wool, over, down through the hole; the thread is pulled tight
    tap(22.08, 'cloth2', -18, 1.25), at(22.15, 'paper_slide2', .4, -27, rate=.7, hp=1000), tap(23.12, 'cloth1', -18, 1.4), at(23.42, 'cloth_push2', .4, -24, rate=1.1), tap(23.85, 'tap1', -20, .75),
    # the child's note
    at(24.1, 'paper_slide1', .42, -18, rate=.9), tap(24.8, 'paper_fold', -22, 1.05),
    # tin, thimble and note leave; the coat grows old; the same note, years later
    at(26.45, 'sewing_box', .7, -25, 2.2, fin=.15, lp=5000), at(26.6, 'cloth_push1', .5, -32, rate=.6, lp=2600), at(27.0, 'cloth_push2', .5, -34, rate=.58, lp=2400),
    at(27.45, 'paper_slide2', .42, -22, rate=.62), at(27.8, 'paper_wrap', .6, -23, .4, rate=.85), tap(28.18, 'paper_fold', -21, .85),
    # a soft live piano (client, 25 Dec): from the card to the last patch, silent while the years run back and he sews; again with the note
    dict(clip='piano_button1', bed=True, at=4.3, len=12.4, db=-43.5, fin=.1, fout=2.4, hp=70, env=[[4.3, 0], [10, 0], [11, -3], [15, -3], [16.7, -4]]),
    dict(clip='piano_button2', bed=True, at=24.15, len=8.85, db=-43, fin=.4, fout=1.2, hp=70, env=[[24.1, -4], [27.5, -2], [28.6, 0], [30.6, 0], [31, -4], [33, 0]]),
]

if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1])
    foley.master(sys.argv[1], sys.argv[1] if len(sys.argv) < 3 else sys.argv[2], -15.)
