"""Sound of Look up (wordless but for four lines): real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_lift.py <out.wav>   No voice. A soft live piano (client, 25 Dec) comes in when the doors open for him, and ends with his wave. Times are the film's own seconds (story_lift/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 30.5


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def opening(t, n, db=-21): return [at(t - .25, 'lift_bell', .55, -23, rate=1. - .01 * n, lp=5200, fin=.002, pan=.05), at(t, 'lift_open', 1.55, db, .15 + .1 * (n % 3), rate=1.45 + .04 * n, lp=5200, fin=.05, fout=.4)]
def closing(t, length, n, db=-22): return at(t, 'lift_close', length, db, (.30, .10, .45, .20)[n], rate=min(2.2, 3.1 / length + .03 * n), lp=4800, fin=.06, fout=.15)
def step(t, k, db): return at(t, 'step_wood', .22, db, .0, rate=.92 + .05 * (k % 3), lp=2400, fin=.005, pan=.2)


ride = [[0, -14], [3.2, -14], [3.6, 0], [5.8, 0], [6.1, -12], [7.9, -12], [8.2, 0], [8.8, 0], [9.1, -14], [12.5, -14], [12.7, -14], [14.9, -12], [15.3, 0], [18.6, 1], [20.4, -2], [22.0, -10], [22.6, -1], [23.1, -1], [23.5, -16], [DUR, -18]]
CUES = [
    dict(clip='lift_ride', bed=True, at=0, len=DUR, db=-41, lp=1500, fin=.05, fout=.8, env=ride),
    # floor four, evening one: the doors are opening as we arrive
    at(0., 'lift_open', 1.0, -21, .9, rate=1.4, lp=5200, fin=.02, fout=.4), closing(2.35, .9, 0),
    # evening two: his small hand on the button, out at two, and up to four
    at(3.8, 'cloth1', .4, -31, lp=3600, pan=.5), at(4.83, 'lift_button', .4, -13, lp=5600, fin=.002, pan=.15), at(5.5, 'cloth2', .3, -32, .05, lp=3400, pan=.4),
    *opening(5.95, 1), *[step(6.42 + .285 * i, i, -25 - 2.2 * i) for i in range(5)], closing(7.4, .75, 1), *opening(8.95, 2), closing(11.75, .95, 2),
    # evening three
    at(12.7, 'lift_open', 1.0, -22, .85, rate=1.5, lp=5200, fin=.02, fout=.4), closing(14.15, .9, 3),
    # the evening it goes past. The motor is all there is; then he presses four himself
    at(17.35, 'cloth2', .4, -31, lp=3200, pan=-.2), at(20.0, 'cloth_push1', .6, -32, lp=2600, fin=.1, pan=-.2), at(22.23, 'lift_button', .4, -15, rate=.93, lp=5200, fin=.002, pan=.4),
    *opening(23.3, 0, -20), at(24.6, 'cloth_push2', .6, -28, lp=3000, fin=.08, pan=.1),
    dict(clip='piano_lift', bed=True, at=23.45, len=7.05, db=-37, rate=.9, lp=4200, hp=70, fin=.35, fout=1.0, env=[[23.4, -6], [25.4, 0], [27.7, 0], [28.4, -1], [30.5, -2]], **{'from': 1.6}),
    # and they wave back
    at(25.95, 'giggle', .43, -23, lp=5200, fin=.01, pan=.2), step(26.47, 0, -29), step(27.0, 1, -30), at(26.4, 'cloth1', .5, -30, rate=.88, lp=3400, pan=-.1), at(27.6, 'cloth2', .5, -31, rate=.9, lp=3200),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
