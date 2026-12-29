"""Sound of Papa never waits up: real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_papa.py <out.wav>   No voice. The clock is the waiting: it ticks under everything and stops being heard when somebody is home.
A soft live piano (client, 25 Dec) comes in with her kiss, and again when the paper comes down. Times are the film's own seconds (story_papa/story.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 31.5


def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def steps(t0, t1, db, k=0, pan=.4): return [at(t0 + .37 * i, 'step_wood', .24, db - .6 * i, .0, rate=.90 + .05 * ((i + k) % 4), lp=2200, fin=.005, pan=pan) for i in range(int((t1 - t0) / .37) + 1)]


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-54, lp=1800, fin=.05, fout=.8),
    dict(clip='clock_tick', bed=True, at=0, len=DUR, db=-38, lp=5200, fin=.02, fout=.8, env=[[0, 0], [8.0, 1], [8.3, -4], [13.5, -5], [16.5, -10], [20.4, -10], [20.7, -5], [23.6, -3], [23.8, 1], [24.9, 1], [25.2, -4], [27, -9], [DUR, -12]]),
    # 11:05. He shifts in the chair
    at(1.15, 'cloth1', .4, -31, lp=3000), at(2.4, 'cloth2', .3, -33, .05, lp=3000),
    # 12:10 at the window: the curtain, and a car that goes by
    at(3.55, 'cloth_push1', .55, -29, lp=3400, fin=.06, pan=-.3), dict(clip='bus_leave', at=3.7, len=2.2, db=-37, lp=620, fin=.8, fout=1.0, **{'from': 1.0}, env=[[3.7, -10], [4.6, 0], [5.9, -14]]),
    # 1:20: a third cup, and he nods off
    at(6.15, 'cup_down', .5, -26, lp=4600, pan=-.4), at(6.6, 'snore', 1.0, -27, .2, lp=2600, fin=.15, fout=.25),
    # her key. The paper, quick; she must not see him waiting
    at(8.1, 'keys2', .75, -18, .1, lp=6500, pan=.45), at(8.42, 'cloth_push2', .35, -26, lp=3400), at(8.92, 'newspaper', .75, -17, .2, lp=7000, fin=.01), at(9.5, 'key_touch', .35, -23, lp=6000, pan=.45),
    at(9.9, 'hinge', .7, -27, .1, lp=3600, pan=.45), *steps(10.45, 11.3, -27), at(12.88, 'door_shut', .5, -24, lp=3000, pan=.4), *steps(12.6, 13.8, -27, 3),
    # she turns it the right way up, and kisses his head
    at(15.5, 'newspaper', .8, -20, 1.2, rate=.95, lp=6500, fin=.02), at(16.65, 'cloth1', .4, -31, rate=.88, lp=3000, pan=.2), *steps(17.8, 18.9, -29, 1),
    dict(clip='piano_door1', bed=True, at=16.6, len=4.3, db=-41, lp=4200, hp=70, fin=.4, fout=1.2, **{'from': 0.}),
    at(18.35, 'paper_slide1', .4, -28, lp=5000), at(19.12, 'tap1', .12, -21, lp=5000, fin=.002, pan=-.4),
    # the other way round: he goes, she waves
    *steps(22.15, 22.9, -28, 0), at(23.3, 'door_shut', .35, -22, lp=3400, rate=1.05, pan=.4),
    # 1:20 again
    at(24.45, 'keys2', .55, -20, .1, rate=1.06, lp=6500, pan=.45), at(25.0, 'hinge', .7, -28, .1, rate=.93, lp=3600, pan=.45), *steps(25.55, 26.3, -27, 1), at(26.62, 'newspaper', .55, -21, .3, rate=1.05, lp=6500, fin=.02),
    at(28.2, 'door_shut', .45, -26, lp=2800, rate=.96, pan=.4), at(28.72, 'newspaper', .85, -21, 1.15, lp=6500, fin=.02),
    dict(clip='piano_door1', bed=True, at=27.35, len=4.15, db=-39, lp=4200, hp=70, fin=.3, fout=1.0, **{'from': 10.2}),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
