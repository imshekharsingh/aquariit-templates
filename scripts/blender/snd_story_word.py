"""Sound of The green pen, second version: real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_word.py <out.wav>   No voice. The train is under everything; a soft live piano (client, 25 Dec) comes in for the good mornings,
is silent while he rubs out the word, and comes back when he writes it. Times are the film's own seconds (story_word/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 39.6


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .01, 'fout': min(.2, length * .4), **more})


def letters(a, b, n, clip, db, **more):      # one stroke of sound for each letter
    d = (b - a) / n; return [at(a + d * i, clip, d * .84, db, .15 + .31 * (i % 4), rate=.94 + .03 * (i % 4), lp=6500, fout=.05, **more) for i in range(n)]


def morning(t, k):                           # the paper goes over the table, and she writes
    return [at(t + .12, 'paper_slide1' if k % 2 else 'paper_slide2', .5, -20, .02, rate=.92 + .06 * k, lp=6500, fin=.03, pan=-.1), at(t + .95, 'pen_write', .72, -23, .2 + .4 * k, rate=.95 + .03 * k, lp=6000, fin=.02, pan=.25)]


calm = [[0, 0], [7.0, 0], [7.5, -4], [11.4, -4], [11.8, 0], [14.3, 0], [14.7, -4], [16.8, -4], [17.2, 0], [20.1, 0], [20.6, -9], [24.0, -9], [24.6, -4], [31.0, 0], [31.5, -5], [35.2, -5], [36, -2], [DUR, -4]]
CUES = [
    dict(clip='train_in', bed=True, at=0, len=DUR, db=-45, lp=1800, fin=.05, fout=1.2, env=calm),
    dict(clip='train_clack', bed=True, at=0, len=DUR, db=-44, lp=4500, hp=180, fin=.05, fout=1.2, env=calm, pan=-.1),
    # she breathes out; he writes, and stops; her sleeve; then the paper turns and goes over to her
    at(.35, 'breath_out', .9, -25, lp=5200, fin=.08, pan=.2), at(1.75, 'cloth1', .4, -28, .05, lp=3400, fin=.05, pan=.25), at(2.0, 'pencil_write', .5, -26, .2, lp=5500, pan=-.3), at(2.85, 'cloth2', .35, -30, .05, lp=3200, fin=.05, pan=.25),
    at(3.78, 'tap1', .2, -25, rate=.95, lp=5000, pan=-.25), at(4.15, 'paper_slide1', .75, -18, .0, rate=.82, lp=6800, fin=.04), at(4.95, 'paper_slide2', .5, -22, .02, rate=.9, lp=6000, fin=.04, pan=.15), at(5.75, 'cloth_push1', .5, -31, lp=3000, fin=.08, pan=-.3),
    # BETTER, letter by letter
    at(8.2, 'cloth1', .35, -30, .1, rate=1.05, lp=3200, fin=.05, pan=.2), *letters(8.7, 11.0, 6, 'pen_write', -18, pan=.1), at(11.08, 'tap2', .14, -24, rate=1.1, lp=5000, pan=.2), at(12.3, 'breath_out', .7, -30, .05, rate=1.08, lp=4600, fin=.08, pan=.25),
    # every morning
    *morning(13.0, 0), at(14.55, 'cloth1', .35, -31, .1, rate=1.1, lp=3200, fin=.05, pan=.2), *letters(15.05, 16.45, 6, 'pen_write', -19, pan=.1), at(16.5, 'tap2', .14, -26, rate=1.05, lp=5000, pan=.2), *morning(17.0, 1), dict(clip='piano_soup2', bed=True, at=12.2, len=7.0, db=-37, lp=5000, hp=70, fin=.4, fout=1.2, **{'from': 0.}),
    # the rubber on the paper, back and forth; nothing else
    at(18.85, 'pencil_write', 1.2, -25, .3, lp=5500, pan=-.3), *[at(21.2 + .275 * i, 'pencil_line', .25, -19 - (i % 2), .12 + .09 * (i % 3), rate=(.62, .70)[i % 2], lp=2600, fin=.03, fout=.06, pan=(.06, -.06)[i % 2]) for i in range(8)], at(23.55, 'cloth2', .35, -29, .05, rate=.93, lp=3200, fin=.05),
    at(24.9, 'breath_out', .9, -27, lp=5000, fin=.08, pan=.15),
    # he has nothing; she turns hers round and slides it over
    at(26.6, 'breath_out', .9, -26, rate=.86, lp=4200, fin=.08, pan=-.25), at(29.3, 'cloth1', .35, -28, .05, rate=.95, lp=3300, fin=.05, pan=.25), at(29.55, 'paper_slide1', .75, -17, .0, rate=.85, lp=6800, fin=.04, pan=.1), at(30.3, 'paper_slide2', .45, -21, .02, rate=.88, lp=6000, fin=.04, pan=-.1),
    # the same word, in pencil
    at(32.0, 'cloth2', .35, -30, .05, rate=1.06, lp=3200, fin=.05), *letters(32.5, 34.8, 6, 'pencil_write', -17), at(34.9, 'tap1', .16, -24, rate=1.05, lp=5000),
    dict(clip='piano_soup1', bed=True, at=29.6, len=10.0, db=-36, lp=5000, hp=70, fin=.4, fout=1.2, **{'from': 0.}), at(36.3, 'breath_out', .7, -31, .05, rate=.95, lp=4500, fin=.08, pan=-.2),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
