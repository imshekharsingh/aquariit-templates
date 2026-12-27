"""Sound of the green pen (wordless but for three lines): real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_pen.py <out.wav>   No voice, no music: the train is the rhythm. Times are the film's own seconds (story_pen/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 30.0


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def pen(a, b, k, db=-23, **more):        # ballpoint on paper for as long as the pen moves
    n = b - a; return at(a, 'pen_write', n, db, .20 + .37 * (k % 4), lp=5000, rate=.92 + .025 * (k % 5), fin=.02, fout=.05, **more)


def page(t, k):                          # another morning's paper on the seat
    return at(t - .04, 'paper_slide1' if k % 2 else 'paper_slide2', .45, -22, .02, rate=.85 + .06 * k, lp=5200, fin=.03, fout=.2)


NIGHTS = [(5.35, 6.55), (7.95, 9.15), (10.12, 11.25), (14.4, 15.8)]
quiet = [[0, 0]] + [p for a, b in NIGHTS for p in ([a, 0], [a + .3, -7], [b - .3, -7], [b, 0])] + [[20.2, 0], [20.9, -4], [22.9, -4], [23.4, -9], [25.0, -9], [27.0, -5], [DUR, -7]]
CUES = [
    dict(clip='train_in', bed=True, at=0, len=DUR, db=-46, lp=1600, fin=.05, fout=1.2, env=quiet),
    dict(clip='train_clack', bed=True, at=0, len=DUR, db=-42, lp=3000, fin=.05, fout=1.2, env=quiet, pan=-.15),
    # the green pen finishes the first one: C, then E
    pen(.02, 1.12, 0), pen(1.24, 2.33, 2), at(2.45, 'tap2', .12, -27, rate=1.15, lp=4200, fin=.002),
    # three more mornings: blue leaves off, green goes on
    page(4.4, 0), pen(4.45, 5.22, 1, -25, pan=-.25), pen(6.18, 7.03, 3, pan=.15),
    page(7.3, 1), pen(7.34, 7.84, 0, -25, pan=-.25), pen(8.68, 9.44, 2, pan=.15),
    page(9.7, 2), pen(9.73, 10.05, 3, -25, pan=-.25), pen(10.78, 11.44, 1, pan=.15),
    # his own puzzle, and the answer, letter by letter
    page(11.7, 3), pen(12.0, 12.97, 0, -24, pan=-.2), pen(13.05, 13.98, 2, -24, pan=-.1), at(14.06, 'tap1', .12, -25, rate=1.0, lp=3800, fin=.002),
    *[pen(15.70 + .55 * i, 15.70 + .55 * i + .46, i + 1, -22, pan=-.3 + .09 * i) for i in range(8)], at(20.16, 'tap2', .12, -23, rate=1.1, lp=4200, fin=.002),
    # it crosses the aisle and goes home, behind an ear
    at(20.7, 'cloth_push1', .9, -30, .0, rate=.8, lp=2600, fin=.3, fout=.4, pan=.4), at(23.02, 'tap1', .12, -26, rate=1.3, lp=5200, fin=.002, pan=.25), at(23.05, 'cloth1', .3, -30, .1, lp=3600, pan=.25),
    # the newspaper comes down
    at(23.85, 'newspaper', 1.45, -17, .15, lp=7500, fin=.06, fout=.4), at(25.3, 'paper_fold', .4, -26, .1, lp=5200, fin=.03, fout=.2),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
