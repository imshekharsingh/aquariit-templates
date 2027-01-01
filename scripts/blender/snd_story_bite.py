"""Sound of "My sister steals my first bite": real CC0 recordings only, each on something the picture shows (scripts/showreel/foley.py).
python3 scripts/blender/snd_story_bite.py <out.wav>   No voice. Spoon and bowl, cloth, his fists on the table, steam, his giggle, her breath; a soft live piano from the moment she starts to blow.
Times are story times of story_bite.py (shot list); film() turns them into film times the way warp() does there."""
import os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'showreel'))
import foley

DUR = 18.167


def film(b): return b if b < 7.2 else 7.2 + (b - 7.2) / 1.5 if b < 9.3 else b - .7 if b < 13.4 else b + .6


def at(t, clip, length, db, start=0., raw=False, **more): return dict(clip=clip, at=round(t if raw else film(t), 3), len=length, db=db, **{'from': round(start, 3)}, **{'fin': .02, 'fout': min(.25, length * .4), **more})


CUES = [
    dict(clip='room_clean', bed=True, at=0, len=DUR, db=-54, lp=2600, fin=.1, fout=.8),
    at(.95, 'spoon_mug', .5, -17), at(1.2, 'spoon_stir', .5, -21), at(1.95, 'cloth1', .4, -17), at(2.8, 'cloth2', .4, -16), at(3.66, 'thud', .4, -17), at(3.69, 'spoon_mug', .3, -22, .05),
    at(5.2, 'cloth1', .35, -20, .05), at(6.68, 'wind', 1.7, -15, 1., hp=900, fin=.08, fout=.6),
    *[c for i, t in enumerate((6.95, 7.32, 7.68, 8.05)) for c in (at(t + .1, 'thud', .25, -24, .04 * (1 - i % 2)), at(t, 'cloth2' if i % 2 else 'cloth1', .3, -21, .03 * i))],
    at(7.7, 'giggle', 1.5, -17), at(9.4, 'spoon_mug', .35, -21, .03),
    *[at(t, 'wind', .75, -16 + i, 2.3 + 1.2 * i, hp=1500, lp=9000, fin=.1, fout=.35) for i, t in enumerate((9.95, 10.9, 11.85))],
    at(12.8, 'cloth1', .35, -21, .08, raw=True), at(13.13, 'spoon_mug', .4, -18, .02), at(13.6, 'cloth1', .45, -24, .03, lp=3500), at(15.75, 'spoon_drop', .4, -28),
    dict(clip='piano_soup1', bed=True, at=8.6, len=DUR - 8.6, db=-26, fin=.4, fout=1.3, hp=70, lp=5000),
]
if __name__ == '__main__':
    foley.main({'dur': DUR, 'foley': CUES}, sys.argv[1]); foley.master(sys.argv[1], sys.argv[1], -16., lift=3.)
    tmp = sys.argv[1] + '.t.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-af', 'aresample=192000,alimiter=limit=0.66:attack=4:release=90:level=false,aresample=48000', '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, sys.argv[1])
