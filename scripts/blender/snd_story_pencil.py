"""Sound of the half pencil (wordless but for two lines): real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_pencil.py <out.wav>   No voice, no music. Times are seconds on the story's clock (story_pencil/story.py); after the snap the desk holds its breath, so all that follows comes REST later."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 30.15; REST = .65


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=t, len=length, db=db, **{'from': start}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def write(t, n, k, db=-21):              # a word in pencil: two short strokes of the hand
    return [at(t, 'pencil_write', n * .5, db, .25 + 1.05 * k, lp=6500, rate=.96 + .02 * (k % 4)), at(t + n * .52, 'pencil_write', n * .44, db - 2, .75 + 1.05 * k, lp=6500, rate=1.0 + .02 * (k % 3))]


def sheet(t, k, out=False):              # a sheet of paper slides over the desk
    return [at(t + .05, 'paper_slide1' if k % 2 else 'paper_slide2', .5, -23 if not out else -26, .02, rate=.82 + .05 * k, lp=5200, fin=.06, fout=.2, pan=-.35 if out else .35)]


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-49),
    dict(clip='birds2', bed=True, at=0, len=10.05, db=-45, lp=3400, fin=.3, fout=1., pan=-.5),
    dict(clip='rain_window', bed=True, at=9.3, len=4.6, db=-45, lp=2400, fin=.8, fout=.9, pan=-.5),
    dict(clip='cafe', bed=True, at=13.6, len=5.2, db=-41, lp=3200, fin=.7, fout=.9, pan=.2),
    dict(clip='night', bed=True, at=18.8, len=DUR - 18.8 - REST, db=-49, lp=2600, fin=1., fout=.6),
    # his pencil lifts, bends and breaks; his half knocks on his own page
    at(.04, 'pencil_line', .3, -28, .22, rate=.8, lp=3000, fin=.05), at(1.55, 'wood_snap', .10, -29, .0, rate=1.3, lp=6000), at(1.98, 'wood_snap', .34, -7, .37, rate=1.12, lp=9000, fin=.002, fout=.14),
    at(2.42, 'tap1', .15, -19, rate=.95, lp=3600, fin=.002), at(2.70, 'tap2', .12, -25, rate=1.05, lp=3600, fin=.002),
    # five words
    *[c for i in range(5) for c in write(3.15 + .60 * i, .44, i)], at(6.70, 'tap2', .14, -24, rate=.9, lp=3200, fin=.002),
    # the marks, in red
    at(6.80, 'pencil_line', .32, -20, 1.36, rate=1.05, lp=5000, pan=.3), at(7.65, 'pencil_line', .32, -20, .22, rate=.95, lp=5000, pan=-.3),
    # a letter from far away
    *sheet(9.1, 0, True), *sheet(9.6, 1), *write(11.1, .55, 5), *write(11.7, .5, 6), *sheet(13.3, 2, True),
    # a cafe, years later
    *sheet(13.8, 3), at(14.55, 'cup_down', .3, -26, .42, rate=1.1, lp=3400, fin=.004, pan=.6), *write(16.3, .8, 7, -20), *sheet(18.3, 4, True),
    # a box, and what is in it
    at(18.95, 'drawer', .7, -25, .15, rate=.86, lp=1700, fin=.12, pan=.4), at(19.7, 'cup_down', .3, -24, .42, rate=.8, lp=2400, fin=.004), *sheet(19.1, 5),
    at(20.32, 'pencil_case', .22, -17, 4.80, lp=5200, fin=.004, rate=.92), at(21.42, 'wood2', .3, -26, .02, rate=1.0, lp=2600),
    *write(23.1, .6, 2, -18), at(25.62, 'tap1', .15, -20, rate=1.1, lp=4200, fin=.002), at(25.74, 'keys1', .22, -27, .0, lp=7000, fin=.004, rate=1.2),
]
for c in CUES:
    if c['at'] > 2.05: c['at'] = round(c['at'] + REST, 3)
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -14.)
