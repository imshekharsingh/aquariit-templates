"""Sound for wobble_table.py: the voice over real recordings (realsound.py): knuckles on wood for the feet, a cup on its saucer, a drawer sliding for the turn.
    python3 snd_wobble_table.py <narration.wav> <out.flac>
To change an effect: edit its row (db = loudness), push, and run "Blender finish" again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import realsound

CLIPS = {144946: 'dev', 406278: 'dev', 406717: 'dev', 406716: 'dev', 206143: 'eval', 413566: 'dev'}
c = lambda at, clip, t0, dur, db, **k: dict(at=at, clip=clip, t0=t0, dur=dur, db=db, **k)
CUES = [
    c(.33, 144946, .20, .19, -17), c(.36, 406717, .41, .8, -21), c(.91, 144946, .57, .4, -19), c(1.49, 144946, .37, .19, -16), c(1.53, 406716, .66, .8, -23), c(2.06, 144946, .20, .19, -21, pitch=.94), c(2.63, 144946, .57, .4, -23, pitch=.95),      # it rocks: foot, cup
    c(4.84, 144946, .20, .19, -16, pitch=.96),                                                            # the loose foot taps once
    c(7.86, 144946, .37, .19, -21), c(7.90, 406716, .66, .7, -27), c(8.96, 144946, .20, .19, -18),        # over to the other foot and back
    c(11.35, 206143, .1, 2.6, -27, pitch=.55, lp=2600, fin=.5, fout=.7),                                              # the table turns
    c(14.28, 144946, .57, .5, -11, pitch=.92), c(14.31, 406717, 1.26, .6, -25)] + [c(16.8 + .55 * i, (406278, 144946)[i % 2], (.0, .37, .0, .57, .0, .20)[i], .19, -24 + (2 if i == 5 else 0), pitch=1.5 + .06 * i, hp=500) for i in range(6)] + [c(22.50, 406278, .02, .2, -30, pitch=.7, lp=1400),      # all four feet down; six cubes of sugar; the napkin
    c(20.05, 406278, .0, .2, -19, pitch=.62, lp=1100), c(20.35, 144946, .20, .19, -26, pitch=.7, lp=1100), c(20.50, 206143, .6, 1.35, -31, pitch=.45, lp=900, fin=.15, fout=.9)]      # the orange: two soft bounces and its roll

if __name__ == '__main__':
    realsound.make(sys.argv[1], sys.argv[2], 24.5, CLIPS, CUES, room=413566, quiet=[(14.02, 14.27)])
