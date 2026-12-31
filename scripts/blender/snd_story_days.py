"""Sound of "Four hundred days": real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_days.py <out.wav>   No voice. Two quiet rooms; a tap for each picture that is sent; a clock while he waits; silence when the number falls; a knock. A soft live piano under the silent year, and again on the last picture.
Times are those in story_days/story.py."""
import os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 37.0


def at(t, clip, length, db, start=0., **more): return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def sent(flash, land, i, pan): return [at(flash - .38, 'cloth1' if i % 2 else 'cloth2', .3, -32, .03 * (i % 3), rate=.96 + .03 * i, lp=3000, pan=pan), at(flash, 'lift_button', .16, -25, rate=1.30 + .05 * (i % 4), lp=6000, fin=.002, fout=.06, pan=pan), at(land - .30, 'paper_slide1' if i % 2 else 'paper_slide2', .34, -28, .04 * (i % 3), rate=1.02 + .04 * (i % 3), lp=5200, fin=.05, pan=0)]


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-50, lp=1800, fin=.05, fout=.8),
    # typing at each other, and both turn away
    at(.25, 'tap2', .09, -24, rate=1.05, lp=5200, fin=.002, fout=.04, pan=-.1), at(.7, 'phone_type', .45, -24, lp=6000, pan=.1), at(1.2, 'tap1', .09, -25, rate=1.2, lp=5200, fin=.002, fout=.04, pan=.1), at(1.35, 'phone_type', .5, -26, 1.2, rate=1.05, lp=6000, pan=-.1), at(1.95, 'tap2', .09, -25, rate=1.15, lp=5200, fin=.002, fout=.04, pan=-.1), at(2.3, 'cloth_push1', .6, -27, lp=3200, fin=.05, pan=.1), at(2.5, 'breath_out', .7, -28, lp=4600, fin=.07, pan=-.1),
    *[c for i, (f, l, p) in enumerate([(4.35, 5.35, .12), (5.75, 6.75, -.12), (9.5, 10.15, .12), (10.55, 11.1, -.12), (11.6, 12.45, .12), (12.75, 13.6, -.12)]) for c in sent(f, l, i, p)],
    dict(clip='piano_gate1', bed=True, at=6.9, len=9.4, db=-40, lp=5200, hp=70, fin=.4, fout=1.8, **{'from': 0.}),
    # she looks at it, and puts it down; the lamp
    at(16.1, 'breath_out', .9, -26, .03, rate=.92, lp=4400, fin=.1, pan=-.1), at(17.35, 'cloth_push2', .5, -25, rate=.95, lp=3000, fin=.05, pan=-.1), at(17.62, 'wood1', .2, -27, rate=.9, lp=2600, fin=.003, pan=-.1), at(18.36, 'lift_button', .14, -22, rate=.92, lp=4200, fin=.002, fout=.05, pan=-.3),
    # he waits
    dict(clip='clock_tick', bed=True, at=18.9, len=2.3, db=-27, lp=5200, fin=.1, fout=.02),
    at(21.95, 'cloth_push1', .6, -23, .05, rate=1.08, lp=3200, fin=.04, pan=.1), *[at(22.2 + .27 * i, 'step_wood', .24, -23 - 2.5 * i, rate=.96 + .05 * i, lp=2400, fin=.005, pan=.3 + .15 * i) for i in range(3)],
    # a knock; the lamp again; he is out of breath
    at(23.0, 'door_knock', .95, -17, lp=5200, fin=.005, pan=.4), at(24.02, 'lift_button', .14, -23, rate=.96, lp=4200, fin=.002, fout=.05, pan=-.3), at(24.25, 'door_in', .6, -24, lp=3400, pan=.5), *[at(24.55 + .33 * i, 'step_wood', .24, -25 + i, rate=.90 + .06 * i, lp=2300, fin=.005, pan=.4 - .1 * i) for i in range(3)],
    at(25.7, 'breath_out', .75, -23, rate=1.10, lp=5200, fin=.05, pan=.2), at(26.75, 'breath_out', .85, -25, .04, rate=1.0, lp=4800, fin=.06, pan=.2),
    at(28.0, 'paper_fold', .5, -28, lp=4600, fin=.03, pan=.05), at(28.9, 'cloth_push2', .8, -22, rate=.86, lp=3000, fin=.05, pan=.2), at(30.4, 'giggle', .8, -30, lp=4600, fin=.05, fout=.3, pan=-.1),
    at(32.0, 'cloth1', .4, -30, .05, rate=.94, lp=3000, pan=-.2), at(33.0, 'lift_button', .16, -23, rate=1.33, lp=6000, fin=.002, fout=.06, pan=-.1),
    dict(clip='piano_gate1', bed=True, at=28.3, len=4.1, db=-39, lp=5200, hp=70, fin=.5, fout=.5, **{'from': 9.2}), dict(clip='piano_gate2', bed=True, at=32.3, len=4.65, db=-38, lp=5200, hp=70, fin=.2, fout=.8, **{'from': 0.}),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -14.4, lift=3.)
    tmp = sys.argv[1] + '.t.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-af', 'aresample=192000,alimiter=limit=0.66:attack=4:release=90:level=false,aresample=48000', '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, sys.argv[1])
