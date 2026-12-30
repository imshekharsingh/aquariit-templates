"""Sound of The baker can't count: real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_baker.py <out.wav>   No voice. Every coin is heard, so the ear counts along: three, three, three, and at the end five.
The shop bell starts each new day. A soft live piano (client, 25 Dec) comes in when she only looks at the bun, and again with the bun. Times are the film's own seconds (story_baker/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 31.0


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .004, 'fout': min(.2, length * .4), **more})


def coin(t, k, db=-13): return at(t - .012, ('coin_down1', 'coin_down2')[k % 2], (.62, .70)[k % 2], db - (0, 1.5)[k % 2], rate=(1.0, .97, 1.05, 1.02, .94)[k % 5], lp=8500, hp=140, pan=-.1 + .06 * (k % 5))


def day(turn, push, off, k, db=0): return [at(turn, 'cloth1', .4, -31 + db, .02 * k, lp=3000, fin=.04, pan=-.3), at(push, 'coin_slide', .5, -19 + db, .0, rate=1.0 + .06 * k, lp=7500, fin=.03, pan=.1), at(off, 'cloth2', .3, -33 + db, .02 * k, lp=3000, fin=.03, pan=.3)]


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-52, lp=2200, fin=.05, fout=.8),
    dict(clip='birds', bed=True, at=0, len=DUR, db=-50, lp=5200, fin=.3, fout=.8),
    # Monday: one, two ... and three
    coin(.45, 0), coin(1.15, 1), coin(4.75, 2), at(4.1, 'cloth2', .3, -32, .06, lp=3000, fin=.04, pan=-.3),
    *day(6.6, 8.15, 9.0, 0),
    # the bell, and the same again
    at(9.55, 'shop_bell', 1.3, -26, lp=7000, pan=.4), *day(9.92, 10.6, 11.1, 1),
    *[c for k, d in enumerate((11.5, 12.7, 13.85)) for c in (at(d - .02, 'shop_bell', .9, -28, rate=(.96, 1.03, .98)[k], lp=7000, pan=.4), *day(d + .1, d + .65, d + 1.05, 2 + k, -1))],
    # she looks at the bun; he sees it
    at(15.35, 'cloth_push1', .4, -30, lp=3200, fin=.05, pan=.3), at(16.65, 'cloth1', .4, -31, .1, rate=.9, lp=3000, fin=.04, pan=-.3),
    dict(clip='piano_gate1', bed=True, at=15.5, len=3.6, db=-40, lp=5000, hp=70, fin=.3, fout=1.1, **{'from': 0.}),
    # Saturday: five coins, one after the other
    at(18.62, 'shop_bell', 1.3, -26, rate=1.0, lp=7000, pan=.4), *[coin(20.0 + .62 * i, i + 3, -12) for i in range(5)],
    # the glass comes off, and the bun crosses the counter
    at(24.2, 'glass_lift', .28, -20, lp=7000, pan=-.05), at(25.62, 'glass_down', .55, -23, lp=6000, pan=-.1), at(26.45, 'cloth2', .3, -30, .1, rate=1.08, lp=3000, fin=.04, pan=.3), at(27.15, 'giggle', .44, -25, lp=6000, pan=.3),
    dict(clip='piano_gate1', bed=True, at=24.9, len=6.1, db=-38, lp=5000, hp=70, fin=.3, fout=1.2, **{'from': 6.4}),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
