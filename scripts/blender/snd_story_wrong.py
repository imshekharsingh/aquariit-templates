"""Sound of Wrong number, every night: real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_wrong.py <out.wav>   No voice. His messages buzz, hers tap; her empty flat is quiet, then a spoon, then nothing while she waits for his answer.
A soft live piano (client, 25 Dec) comes in when he tells her why he kept asking, and stays to the end. Times are the film's own seconds (story_wrong/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 39.84
F = lambda t: t if t < 8.6 else 8.6 + (t - 10.9) / 1.13          # as in story.py: from Tuesday on its numbers pass 1.13 times as fast as the film


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(F(t), 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .004, 'fout': min(.2, length * .4), **more})


HE = [.4, 7.6, 11.2, 13.8, 15.8, 18.5, 29.7, 31.5, 34.1, 37.3, 41.7]
SHE = [6.5, 12.6, 17.1, 19.9, 23.7, 25.6, 39.6]
WRITE = [(6.0, 6.45, 4), (12.0, 12.55, 3), (16.4, 17.05, 4), (19.3, 19.85, 3), (22.6, 23.65, 7), (24.7, 25.55, 5), (38.6, 39.55, 4)]
TC = [.1, .9, 1.76, 3.15, 3.8, 4.6, 5.5, 6.5, 7.6]
KEYS = [(a + (b - a) * j / n) for a, b, n in WRITE for j in range(n)]
CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-50, lp=2200, fin=.05, fout=.8),
    dict(clip='night', bed=True, at=0, len=24.7, db=-47, lp=3800, fin=.1, fout=.5),
    dict(clip='night', bed=True, at=31.6, len=8.24, db=-47, lp=3800, fin=.4, fout=.8),
    dict(clip='clock_tick', bed=True, at=24.4, len=7.5, db=-40, lp=5000, fin=.3, fout=.4),
    *[at(t, 'phone_buzz', .34, -20, (0, 1.98, 4.05)[i % 3], rate=.97 + .02 * (i % 4), lp=3200, fin=.02, fout=.12, pan=-.15) for i, t in enumerate(HE)],
    *[at(t, 'tap1', .2, -18, rate=1 + .03 * (i % 4), lp=5500, pan=.15) for i, t in enumerate(SHE)],
    *[at(t, 'phone_type', .11, -23 - i % 2, TC[i % 9], lp=5000, pan=.1) for i, t in enumerate(KEYS)],
    # she turns to look at the door; the soup; her chair
    at(2.95, 'cloth1', .4, -30, .03, lp=3200, fin=.05, pan=.2), at(3.8, 'cloth_push2', .45, -27, lp=3200, fin=.05), at(4.72, 'bolt_turn', .9, -13, lp=9000, fout=.2, pan=.1), at(14.15, 'cloth2', .35, -31, .05, lp=3200, fin=.05), at(15.6, 'spoon_stir', 1.5, -24, .2, lp=5500, pan=-.4, fin=.1, fout=.4), at(19.05, 'cloth1', .35, -31, .1, rate=1.05, lp=3200, fin=.05, pan=.2),
    # his room: a slow finger, a cup, Anna leaning in, a small laugh
    *[at(t, 'phone_type', .11, -23, TC[i % 9], rate=.92, lp=4600, pan=-.25) for i, t in enumerate((29.3, 30.8, 31.15, 33.3, 33.6, 33.95, 36.2, 36.7))],
    at(31.75, 'cloth_push1', .45, -28, lp=3200, fin=.05, pan=.3), at(32.35, 'giggle', .44, -25, lp=6000, pan=.35), at(33.55, 'cup_down', .3, -30, rate=1.15, lp=4000, pan=.35),
    at(42.15, 'giggle', .44, -26, .0, rate=1.06, lp=6000), at(42.95, 'cloth2', .4, -29, .08, rate=.96, lp=3200, fin=.05, pan=.2),
    # the answer without words
    at(43.85, 'bolt_turn', .9, -12, rate=.97, lp=9000, fout=.2, pan=.1),
    dict(clip='piano_button1', bed=True, at=27.35, len=12.49, db=-37, lp=5000, hp=70, fin=.5, fout=1.3, **{'from': 0.}),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': sorted(CUES, key=lambda c: c['at'])}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
