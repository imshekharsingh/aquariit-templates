"""Sound of "Who turned the heating down?": real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_heat.py <out.wav>   No voice. A quiet room and a clock; a soft live piano comes in where he has moved over, and again at the end.
Times are the story's own seconds, as in story_heat/story.py; film() turns them into the film's."""
import os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

CUTS = [(0, 5.9), (6.2, 9.0), (9.5, 12.0), (12.8, 16.7), (18.0, 25.6), (26.1, 29.1), (29.7, 38.4)]       # the same list as in story_heat/story.py: what the film keeps
DUR = round(sum(b - a for a, b in CUTS), 2)


def film(t):                                # the story's own second -> the film's; a second that was cut lands on the cut
    f = 0
    for a, b in CUTS:
        if t < b: return f + max(0, t - a)
        f += b - a
    return DUR




def at(t, clip, length, db, start=0., **more):
    return dict(clip=clip, at=round(film(t), 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


def steps(t0, n, db, k=0, pan=.4, up=1.2): return [at(t0 + .40 * i, 'step_wood', .24, db + up * i, .0, rate=.88 + .05 * ((i + k) % 4), lp=2200, fin=.005, pan=pan) for i in range(n)]


def dial(a, b, n, pan, k=0): return [at(a + (b - a) * i / n, 'tap1' if (i + k) % 2 else 'tap2', .07, -25 - (i % 2), rate=1.25 + .06 * ((i + k) % 3), lp=5200, fin=.002, fout=.03, pan=pan) for i in range(n)]


def bed(t, db, k=0, pan=.2): return [at(t, 'cloth_push1' if k % 2 else 'cloth_push2', .75, db, rate=.86 + .05 * k, lp=3200, fin=.06, pan=pan), at(t + .5, 'cloth1' if k % 2 else 'cloth2', .4, db - 4, .05, rate=.92 + .03 * k, lp=3000, fin=.05, pan=pan)]


CUES = [
    dict(clip='room_clean', bed=True, at=0, len=DUR, db=-56, lp=2600, fin=.05, fout=.8),
    dict(clip='clock_tick', bed=True, at=0, len=DUR, db=-38, lp=5000, fin=.02, fout=.8, env=[[film(a), b] for a, b in ((0, -3), (9.6, -3), (12.9, 0), (18.2, 1), (20.9, 0), (22.4, -7), (26.2, -5), (30, -2), (31.5, -7), (38.3, -12))]),
    # up, and down again; and the blanket, right up to her chin
    *dial(.08, .92, 7, .05), at(1.0, 'cloth1', .35, -31, lp=3000, pan=.2), *dial(1.8, 2.42, 6, -.05, 1), at(2.55, 'cloth2', .35, -31, .05, lp=3000, pan=-.2), *bed(3.6, -21, 1), at(4.75, 'breath_out', .8, -28, lp=4600, fin=.08, pan=.3),
    # into a warm bed; the hat goes
    *bed(6.25, -23, 2), at(7.35, 'breath_out', .9, -26, rate=.94, lp=4800, fin=.1, pan=.2), at(7.7, 'cloth_push1', .45, -26, .1, rate=1.12, lp=3600, fin=.04, pan=.45),
    # nobody to turn it down
    at(9.85, 'cloth1', .35, -31, .05, rate=1.05, lp=3000, pan=.2), *dial(10.42, 11.45, 9, .05, 1), at(11.75, 'cloth2', .4, -30, rate=.96, lp=3000, pan=.2),
    # and still cold: she pulls at the blanket, breathes, looks over
    *bed(12.85, -25, 3), at(13.9, 'breath_out', .7, -27, .05, rate=1.1, lp=5000, fin=.06, pan=.15), at(15.0, 'cloth1', .45, -30, .05, rate=.9, lp=2900, fin=.05), at(16.0, 'breath_out', .9, -29, rate=.92, lp=4400, fin=.1),
    # he rubs his feet warm; her steps, the door; he moves over
    *[at(18.1 + .55 * i, 'cloth1' if i % 2 else 'cloth2', .4, -31, .04 + .03 * (i % 3), rate=.98 + .04 * (i % 3), lp=2800, fin=.05, pan=.25) for i in range(4)],
    *steps(20.0, 3, -30, 0, .5), at(20.8, 'door_in', .6, -26, lp=3000, pan=.5), *bed(21.5, -20, 5, .0), *steps(22.75, 2, -26, 3, .45, 0), *bed(23.2, -23, 4), at(24.6, 'breath_out', .9, -27, rate=.97, lp=4700, fin=.1, pan=.2),
    dict(clip='piano_door1', bed=True, at=film(22.3), len=4.6, db=-38, lp=4400, hp=70, fin=.4, fout=1.2, **{'from': 0.}),
    # she turns it down herself, and goes over
    *dial(26.62, 27.35, 6, .05), *bed(28.0, -22, 1, -.1),
    # the same again, the other way round
    *steps(29.75, 2, -29, 1, .5), at(30.1, 'door_in', .6, -25, rate=.95, lp=3000, pan=.5), *bed(30.7, -20, 0, .0), *steps(31.5, 2, -27, 0, -.3, 0), *bed(32.2, -23, 3, -.25), at(35.2, 'breath_out', 1.0, -27, rate=.84, lp=4200, fin=.1, pan=-.15),
    dict(clip='piano_door1', bed=True, at=film(34.0), len=4.3, db=-36, lp=4400, hp=70, fin=.3, fout=1.0, **{'from': 10.2}),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -14.4, lift=3.)
    tmp = sys.argv[1] + '.t.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-af', 'aresample=192000,alimiter=limit=0.66:attack=4:release=90:level=false,aresample=48000', '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, sys.argv[1])      # the ticks of the dial a little lower still
