"""Sound of Grandad breaks his phone every Sunday: real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_grandad.py <out.wav>   No voice. The kitchen clock ticks under everything; a soft live piano (client, 25 Dec) comes in for the three hours,
is silent while she reads his list, and comes back with her answer. Times are the film's own seconds (story_grandad/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 35.75


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .004, 'fout': min(.2, length * .4), **more})


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-50, lp=2200, fin=.05, fout=.8),
    dict(clip='birds', bed=True, at=0, len=28.6, db=-50, lp=5200, fin=.3, fout=1.2),
    dict(clip='night', bed=True, at=28.4, len=7.35, db=-50, lp=4200, fin=.6, fout=.8),
    dict(clip='clock_tick', bed=True, at=0, len=DUR, db=-42, lp=6000, fin=.1, fout=.8),
    # he slides it over; she picks it up
    at(.2, 'coin_slide', .5, -20, rate=.72, lp=4200, fin=.04), at(1.4, 'cloth1', .35, -30, .05, lp=3200, fin=.04, pan=.3), at(1.62, 'tap1', .2, -26, rate=.9, lp=5000, pan=.2),
    # big letters; the torch; plane mode: one finger each time
    at(4.72, 'tap2', .22, -17, lp=6500, pan=.1), at(5.0, 'cloth2', .3, -32, .04, lp=3000, fin=.04, pan=.3),
    at(5.75, 'key_touch', .12, -20, lp=7000, pan=-.2), at(6.75, 'cloth_push1', .4, -30, lp=3200, fin=.05, pan=.3), at(7.2, 'giggle', .44, -27, lp=6000, pan=.3),
    at(9.42, 'tap2', .22, -17, rate=1.05, lp=6500, pan=.1), at(9.7, 'cloth1', .3, -32, .1, rate=1.04, lp=3000, fin=.04, pan=.3),
    *[at(10.42 + .449 * k, ('tap1', 'tap2')[k % 2], .18, -23, rate=(1., .96, 1.05)[k % 3], lp=5500, pan=.2) for k in range(2)], at(11.4, 'phone_bell', .7, -27, lp=6000, pan=.2),
    # three hours: tea, cards, his story
    at(12.14, 'cup_down', .5, -19, lp=6500, pan=.35), at(12.6, 'spoon_stir', .6, -27, lp=6500, pan=-.3), at(13.22, 'paper_slide1', .4, -20, lp=6500, pan=-.1), at(13.62, 'paper_slide2', .4, -21, rate=1.1, lp=6500, pan=.15), at(14.45, 'giggle', .44, -23, rate=1.04, lp=6000, pan=.3),
    dict(clip='piano_soup2', bed=True, at=12.0, len=3.4, db=-37, lp=5000, hp=70, fin=.3, fout=1.0, **{'from': 0.}),
    # the plate moves, and there is a corner of paper
    at(15.9, 'coin_slide', .5, -22, .0, rate=.85, lp=5200, fin=.04, pan=-.1), at(16.45, 'paper_slide1', .5, -19, .02, rate=.94, lp=7000, fin=.02, pan=.1), at(17.92, 'paper_slide2', .4, -26, lp=6000, fin=.02),
    # the phone in Chinese: a finger that comes, and goes away again
    at(21.62, 'phone_bell', .7, -25, rate=.92, lp=6000), at(22.62, 'cloth1', .3, -30, .08, lp=3000, fin=.04, pan=.3),
    # she plays along: a tap, a shake of the head, and the phone goes back on the table
    at(.75 + 22.7, 'tap1', .2, -23, rate=.95, lp=5500, pan=.2), at(.75 + 23.35, 'tap2', .2, -24, lp=5500, pan=.2), at(.75 + 25.55, 'cup_down', .4, -26, rate=1.12, lp=4200, pan=.2), at(.75 + 26.1, 'cloth2', .4, -29, .08, rate=.95, lp=3200, fin=.05),
    dict(clip='piano_soup1', bed=True, at=25.45, len=10.3, db=-36, lp=5000, hp=70, fin=.4, fout=1.2, **{'from': 0.}),
    # one long line, and two new words
    at(.75 + 28.6, 'pencil_line', .95, -16, lp=7500, fin=.01), at(.75 + 30.1, 'pencil_write', 1.45, -17, lp=7500, fin=.01), at(.75 + 31.75, 'cup_down', .3, -29, rate=1.2, lp=4200, pan=.2), at(.75 + 32.75, 'paper_slide1', .4, -27, .05, rate=1.04, lp=6000, fin=.03, pan=-.1),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
