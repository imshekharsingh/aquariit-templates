"""Sound of the spare key (wordless): real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py, scripts/sound/foley/SOURCE.md).
python3 scripts/blender/snd_story_key.py <out.wav>   No voice. A soft live piano (client, 25 Dec) from her first visit home until the hook stays empty, and again with the tag. The door shuts each time the key leaves; at the end it opens in the dark."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

CUT = [38 / 24, 64 / 24]          # the still second that story_key.captions.json leaves out of the picture; the times below are the master's
GONE = CUT[1] - CUT[0]
DUR = 31.5


def on(at, clip, peak, db, before=.12, after=.5, **more):
    "one take whose loudest moment, `peak` s into the recording, falls on `at`"
    r = more.get('rate', 1); a = max(0, peak - before * r)
    return dict(clip=clip, at=at - (peak - a) / r, **{'from': a}, len=(peak - a) / r + after, db=db, fin=.02, fout=min(.25, after * .5), **more)


CUES = [
    dict(clip='room', bed=True, at=0, len=DUR, db=-48, env=[[0, 0], [24, 0], [31, -3]]),
    dict(clip='birds', bed=True, at=0, len=8.6, db=-51, fout=1.5, lp=5000),
    # the bare key swings on its cord, then goes
    on(.38, 'key_touch', .33, -30, after=.2, lp=5000), on(1.21, 'key_touch', .33, -35, after=.2, lp=4200, rate=1.06),
    on(3.22, 'keys1', .22, -21, after=.2), on(3.45, 'key_touch', .33, -22, before=.2, after=.3), dict(clip='door_shut', at=3.35, len=1.55, db=-17, lp=3800, **{'from': .1}),
    # back with the dorm tag: light
    on(5.05, 'keys1', .22, -24, after=.2, rate=.94), on(5.55, 'key_touch', .33, -11, after=.35, rate=.8), on(5.60, 'keys2', .13, -14, after=.14), on(5.91, 'keys1', .22, -21, after=.2, rate=.88), on(6.12, 'keys1', .22, -29, after=.2, rate=.97),
    on(8.30, 'keys2', .72, -20, after=.3), dict(clip='door_shut', at=8.05, len=1.5, db=-18, lp=3600, rate=.97, **{'from': .1}),
    # back with the car key: heavier
    on(9.80, 'keys3', .91, -20, after=.25), on(10.13, 'keys2', .27, -7, after=.75, rate=.86), on(10.14, 'wood1', .02, -13, before=.01, after=.3), on(10.50, 'keys3', 2.45, -19, after=.4), on(10.75, 'keys1', .22, -29, after=.2, rate=.92),
    on(12.45, 'keys3', 4.10, -18, before=.25, after=.35), dict(clip='door_shut', at=12.05, len=1.55, db=-17, lp=3800, rate=1.03, **{'from': .1}),
    # back with the baby shoe: the fullest landing of all
    on(13.70, 'keys3', 6.05, -20, after=.3), on(14.05, 'keys3', 4.46, -3, before=.25, after=.9, rate=.88), on(14.04, 'wood2', .02, -9, before=.01, after=.35), on(14.12, 'cloth1', .1, -24, before=.08, after=.3),
    on(14.42, 'keys2', .41, -13, after=.6), on(14.75, 'keys1', .22, -27, after=.2, rate=.9), on(15.29, 'key_touch', .33, -31, after=.25, lp=5000, rate=.92),
    on(16.85, 'keys3', 1.22, -17, before=.35, after=.45), dict(clip='door_shut', at=16.55, len=1.6, db=-14, lp=3800, rate=.95, **{'from': .1}),
    # the hook stays empty: summer, autumn, winter, each quieter than the last
    dict(clip='birds2', bed=True, at=17.5, len=1.9, db=-41, fin=.6, fout=.8), dict(clip='leaves', at=18.5, len=1.3, db=-22, fin=.4, fout=.5, **{'from': .3}),
    dict(clip='wind', bed=True, at=18.6, len=2.8, db=-41, fin=.8, fout=.8, lp=420),
    # the wet night: rain and two drops
    dict(clip='rain_window', bed=True, at=20.45, len=5.75, db=-34, fin=.7, fout=.9, lp=5200), on(22.05, 'drip', .26, -24, before=.03, after=.3), on(24.5, 'drip', 6.06, -23, before=.03, after=.3, rate=.93),
    # morning: in the dark the door opens, and the shoe is back
    dict(clip='hinge', at=25.95, len=1.1, db=-31, lp=2600, fin=.1, fout=.3), on(26.55, 'keys1', .22, -26, after=.2, rate=.95),
    dict(clip='birds', bed=True, at=26.6, len=4.9, db=-44, fin=1, fout=1.2, **{'from': 1.0}), on(27.6, 'paper_fold', .3, -30, before=.2, after=.5),
    # the piano: silent while the hook is empty and through the rain; its last chord rings while the tag is read
    dict(clip='piano_key', bed=True, at=4.9, len=13.4, db=-41, rate=.9, fin=.08, fout=2.2, hp=70, env=[[4.9, -4], [7, 0], [13, 0], [17, -1], [18, -3]], **{'from': .6}),
    dict(clip='piano_key', bed=True, at=26.75, len=4.2, db=-41, rate=.9, fin=.08, fout=1.3, hp=70, env=[[26.7, -3], [28.8, 0], [31, 3]], **{'from': 2.5}),
]
for c in CUES:                    # everything after the cut moves up with the picture; a bed that plays through it gets shorter
    if c['at'] >= CUT[1]:
        c['at'] -= GONE
    elif c['at'] + c['len'] > CUT[1]:
        c['len'] -= GONE
    c.update({'env': [[t - GONE if t >= CUT[1] else t, db] for t, db in c['env']]} if 'env' in c else {})
DUR -= GONE

if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1])
    foley.master(sys.argv[1], sys.argv[1] if len(sys.argv) < 3 else sys.argv[2], -14.)
