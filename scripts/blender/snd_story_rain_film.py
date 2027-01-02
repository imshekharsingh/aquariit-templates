"""Sound of "Grandpa likes the rain", the street film: real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_rain_film.py <out.wav>   No voice. Heavy rain, a duller patter on the umbrella, steps in the wet, cloth; a soft live piano from the moment she takes the handle.
Times are those in story_rain_film.py."""
import math, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 18.667


def at(t, clip, length, db, start=0., **more): return dict(clip=clip, at=round(t, 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


# every foot that comes down while they walk (the same sum as in story_rain.py)
TAKES = [.07, .96, 2.34, 3.49, 4.61]
DOWN = sorted((((math.pi * k - o) / 7.2, p) for p, o in ((.2, 0.), (-.2, .6)) for k in range(45)))
STEPS = [at(t, 'step_wood', .24, -22, TAKES[i % 5], rate=.88 + .02 * (i % 4), lp=1500, fin=.005, pan=p) for i, (t, p) in enumerate([x for x in DOWN if 0 <= x[0] < 5.3 or 16.2 < x[0] < DUR - .3])]
CUES = [
    dict(clip='rain', bed=True, at=0, len=DUR, db=-25, fin=.05, fout=.8), dict(clip='rain_window', bed=True, at=0, len=DUR, db=-31, lp=3500, fin=.05, fout=.8),
    dict(clip='rain', bed=True, at=10.5, len=4.1, db=-27, fin=.5, fout=.5),      # closer, while she stands out in it
    dict(clip='train_clack', bed=True, at=0, len=3.3, db=-31, lp=1600, fin=.1, fout=1.2),      # the tram, far behind
    at(.72, 'pour', 1.0, -23, .5, hp=300),                                  # the umbrella lets its water go, onto his head
    dict(clip='train_clack', bed=True, at=16.2, len=2.4, db=-33, lp=1400, fin=.5, fout=.7, **{'from': 4.}),      # and the tram again, far off
    *STEPS,
    at(.4, 'cloth1', .35, -19), at(7.45, 'cloth2', .35, -18, .02), at(8.3, 'cloth1', .35, -18, .05), at(11.95, 'cloth2', .35, -17, .06), at(14.6, 'cloth1', .35, -18, .01), at(15.1, 'cloth2', .35, -18, 0.),
    dict(clip='piano_soup1', bed=True, at=7.4, len=11.2, db=-28, fin=.3, fout=1.2, hp=70, lp=5000),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -15., lift=3.)
    tmp = sys.argv[1] + '.t.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-af', 'aresample=192000,alimiter=limit=0.66:attack=4:release=90:level=false,aresample=48000', '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, sys.argv[1])
