"""Sound of "First night alone": real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_car.py <out.wav>   No voice. A quiet street, her breath, thumbs on glass; the pipes; a knock on the car door; tea. A soft live piano from the moment she is seen, and again on the last line.
Times are those in story_car/story.py; film() adds the slow moment at 18 s."""
import os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 37.2


def film(t): return t if t < 18.2 else t + .7        # as src() in story_car/story.py


def at(t, clip, length, db, start=0., **more): return dict(clip=clip, at=round(film(t), 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def tap(t, k=0, pan=0.): return at(t, 'tap1' if k % 2 else 'tap2', .09, -25, rate=1.12 + .05 * k, lp=5200, fin=.002, fout=.04, pan=pan)


def pipe(t, k): return at(t, 'spoon_mug', .4, -27 - 2 * k, rate=.55 + .04 * k, lp=3000, hp=200, fin=.01, fout=.25, pan=-.4)


CUES = [
    dict(clip='night', bed=True, at=0, len=DUR, db=-45, lp=2600, fin=.05, fout=.8, env=[[0, 0], [3.9, 0], [4.1, -9], [9.5, -9], [9.7, 0], [17.7, 0], [17.9, -9], [20.8, -9], [21.0, 0], [37.1, -2]]),
    # "in bed"
    at(.10, 'phone_type', .8, -28, 4.95, lp=9000, hp=900), tap(.95, 0), at(1.35, 'breath_out', .8, -27, lp=4600, fin=.08), at(2.5, 'cloth1', .4, -29, lp=3000),
    # the new flat: a clock, and the pipes
    dict(clip='clock_tick', bed=True, at=4.0, len=5.6, db=-37, lp=4600, fin=.1, fout=.1), pipe(7.28, 0), pipe(7.52, 1), pipe(7.86, 2), at(7.42, 'cloth2', .35, -28, .05, lp=3000), at(7.95, 'phone_type', .4, -29, 1.49, rate=1.05, lp=9000, hp=900), tap(8.35, 1),
    # Mum nearly runs
    at(9.95, 'phone_buzz', .45, -29, lp=3000), at(10.35, 'cloth_push1', .7, -20, lp=3400, fin=.03, pan=-.1), at(10.62, 'bolt_turn', .3, -26, rate=1.15, lp=3600, pan=-.3), at(11.15, 'breath_out', .9, -30, .03, rate=.94, lp=7000, hp=300, fin=.16), at(11.6, 'phone_type', .65, -29, 6.94, rate=.97, lp=9000, hp=900), tap(12.3, 2),
    # the car in the street
    at(14.25, 'wind', 3.4, -33, lp=1800, fin=.4, fout=.6),
    dict(clip='piano_lift', bed=True, at=15.2, len=8.4, db=-39, lp=4600, hp=70, fin=.4, fout=1.4, **{'from': 0.}),
    at(18.4, 'phone_type', .55, -30, 5.13, rate=1.02, lp=9000, hp=900), tap(19.0, 3), at(20.35, 'phone_buzz', .45, -30, .02, rate=1.03, lp=3000), at(21.3, 'phone_type', .65, -30, 10.26, rate=1.06, lp=9000, hp=900), tap(22.0, 4), at(22.35, 'cloth_push2', .8, -22, rate=.9, lp=3000, fin=.06),
    # caught
    at(23.85, 'tap1', .10, -13, rate=.72, lp=4200, fin=.002, fout=.05, pan=.5), at(24.02, 'tap2', .10, -14, rate=.74, lp=4200, fin=.002, fout=.05, pan=.5), at(24.2, 'cloth1', .4, -24, .05, rate=1.08, lp=3200), at(24.55, 'door_in', .6, -21, rate=1.1, lp=3400, pan=.5), at(25.55, 'cloth_push1', .7, -23, .05, rate=.92, lp=3000, fin=.05, pan=.4), at(26.05, 'door_shut', .5, -21, rate=1.12, lp=2600, pan=.5),
    at(27.6, 'giggle', .45, -28, lp=4600, fin=.04, fout=.2, pan=.3), at(28.55, 'mug_lift', .4, -27, lp=4600), at(29.0, 'cloth_push2', .9, -21, .04, rate=.86, lp=3000, fin=.06, pan=.2), 
    dict(clip='piano_door2', bed=True, at=30.1, len=7.0, db=-39, lp=4600, hp=70, fin=.7, fout=1.0, **{'from': 6.8}),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -14.4, lift=3.)
    tmp = sys.argv[1] + '.t.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-af', 'aresample=192000,alimiter=limit=0.66:attack=4:release=90:level=false,aresample=48000', '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, sys.argv[1])
