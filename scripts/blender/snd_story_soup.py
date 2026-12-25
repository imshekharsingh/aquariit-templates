"""Sound of Mum's soup (wordless but for two lines): real CC0 recordings only, each on something the picture shows, and one thing it does not: the telephone (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_soup.py <out.wav>   No voice, no music. Times are seconds on screen (story_soup/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 26.5


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=t, len=length, db=db, **{'from': start}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def slide(t, k, out=False, pan=0.):      # the full bowl over the boards, and the small knock as it stops
    r = .72 + .04 * k + (.02 if out else 0)
    return [at(t + .08, 'drawer', .62, -27 if out else -25, .1 + .06 * k, rate=r, lp=1500, fin=.12, fout=.25, pan=.5 - .2 * k if not out else -.5)] + ([] if out else [at(t + .78, 'cup_down', .3, -21, .42, rate=.8 + .03 * k, lp=3200, fin=.004)])


def stir(t, n, k):
    return [at(t + .06, 'spoon_stir', n, -20, .55 + .9 * k, rate=.86 + .03 * k, lp=5200, fin=.05)]


def write(t, n, k):                      # his pencil, a word at a time
    return [at(t, 'pencil_write', n * .44, -22, .3 + 1.9 * k, lp=6500), at(t + n * .5, 'pencil_write', n * .46, -25, 1.1 + 2.1 * k, lp=6500), at(t - .7, 'cloth1' if k % 2 else 'cloth2', .3, -34, rate=.9 + .03 * k, lp=3600), at(t + n + .72, 'tap1', .15, -24, rate=.80 + .05 * k, lp=2600, fin=.002)]


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-50),
    dict(clip='birds2', bed=True, at=0, len=5.2, db=-49, lp=3000, fin=.4, fout=1.2, pan=-.5),
    dict(clip='rain_window', bed=True, at=4.4, len=3.6, db=-46, lp=2400, fin=.9, fout=1.0, pan=-.5),
    dict(clip='night', bed=True, at=10., len=10.2, db=-50, lp=2600, fin=1., fout=1.2, env=[[10., 0], [13.6, 0], [14.4, -8], [20.2, -8]]),
    # a morning: stir, taste, "more salt?"
    *stir(.1, 1.45, 0), *write(2.35, 1.0, 0), *slide(4.1, 0, True),
    # a grey day: "more butter?"
    *slide(4.55, 1), *stir(5.2, .55, 1), *write(5.95, .8, 1), *slide(7.1, 1, True),
    # a late one: "longer?"
    *slide(7.5, 2), *stir(8.15, .5, 2), *write(8.85, .65, 2), *slide(9.85, 2, True),
    # by the lamp: the spoon goes up, and falls
    *slide(10.25, 3), *stir(11.25, .5, 3), at(12.59, 'spoon_drop', .55, -13, .14, rate=1.05, lp=6500, fin=.002, fout=.3), at(12.62, 'drip', .35, -17, .23, fin=.004, rate=.8), at(12.87, 'drip', .3, -23, 6.03, fin=.004, rate=1.1), at(12.95, 'drip', .3, -26, .23, fin=.004, rate=1.3), at(13.25, 'pencil_line', .4, -31, .2, rate=.7, lp=1500, fin=.05),
    # nearly nothing; then the card is lifted and turned over
    at(14.4, 'paper_slide1', .4, -23, rate=.8), at(14.85, 'paper_open' if os.path.exists(os.path.join(foley.DIR, 'paper_open.flac')) else 'paper_fold', .6, -19, rate=.9, fin=.05), at(15.97, 'paper_slide2', .4, -20, rate=.75),
    # he rings her: two rings a long way off, and the door
    at(18.05, 'phone_bell', 1.25, -25, 0., lp=2300, pan=.35, fin=.01, fout=.35), at(19.3, 'phone_bell', .75, -27, .04, lp=2300, pan=.35, fin=.01, fout=.2),
    at(19.9, 'door_in', .75, -23, 4.2, lp=3400, pan=.55, fin=.03),
    # two bowls
    at(19.95, 'drawer', .8, -29, .2, rate=.72, lp=1300, fin=.15, pan=.2), at(20.6, 'drawer', .8, -25, .32, rate=.8, lp=1500, fin=.12, pan=-.5), at(21.5, 'cup_down', .3, -20, .42, rate=.9, lp=3200, fin=.004, pan=.3),
    dict(clip='birds', bed=True, at=20.55, len=DUR - 24.2, db=-46, lp=3200, fin=1.5, fout=.5, pan=-.5),
    at(23.45, 'spoon_mug', .5, -27, .7, lp=5000, pan=-.3), at(24.7, 'spoon_mug', .5, -28, 1.75, lp=5000, pan=.35, rate=.95),
    # a soft live piano, an old kitchen upright (client, 25 Dec): until the spoon falls, then nothing; again when he opens the door
    dict(clip='piano_soup1', bed=True, at=2.2, len=10.3, db=-42.5, fin=.08, fout=1.6, hp=70, env=[[2.2, -3], [5, 0], [12.5, -1]]),
    dict(clip='piano_soup2', bed=True, at=19.95, len=6.55, db=-42.5, fin=.08, fout=1.2, hp=70, env=[[19.9, -3], [23, 0], [26.5, 3]]),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -14.5)
