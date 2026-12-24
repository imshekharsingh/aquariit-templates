"""Sound for toast.py: the voice over real recordings (realsound.py): bread, a wet splat, a knife, a swung hanger for the air, a soft thud.
    python3 snd_toast.py <narration.wav> <out.flac>
To change an effect: edit its row (db = loudness), push, and run "Blender finish" again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import realsound

CLIPS = {411034: 'dev', 336487: 'dev', 406336: 'dev', 393955: 'dev', 413720: 'dev', 398396: 'dev', 148972: 'dev', 336615: 'dev', 413566: 'dev'}
c = lambda at, clip, t0, dur, db, **k: dict(at=at, clip=clip, t0=t0, dur=dur, db=db, **k)
CUES = [
    c(.33, 411034, .09, .6, -7, fout=.3), c(.34, 336487, .0, .4, -10, fout=.2), c(.40, 336615, .03, .5, -22),        # it lands: splat, thud, crumbs
    c(1.95, 393955, .50, .7, -28, hp=300, fin=.1, fout=.4),                                                          # it flies back up
    c(3.45, 413720, .02, .36, -29, pitch=.6, fin=.05, fout=.15), c(4.70, 406336, .50, .14, -32, pitch=.8, fout=.05),      # it slides on the wood
    c(6.70, 406336, .04, .3, -26, fout=.15),                                                                         # the crust leaves the edge
    c(8.90, 393955, .04, .6, -30, hp=250, pitch=.7, fin=.15, fout=.3),                                               # through the air, slowly
    c(10.30, 148972, .15, .5, -8, fout=.25), c(10.31, 336487, .0, .4, -11, pitch=1.1, fout=.2), c(10.40, 336615, .22, .4, -24),    # the butter hits the floor
    c(13.10, 393955, .50, .7, -31, hp=300, pitch=.9, fin=.1, fout=.4),
    c(15.55, 398396, .45, .35, -25, fin=.05), c(15.98, 406336, .79, .3, -16, fout=.12), c(16.05, 393955, .20, .7, -21, hp=250, fout=.4),       # the knife, the push, the flight
    c(19.30, 336487, .0, .4, -17, pitch=1.25, fout=.2), c(19.32, 406336, 1.46, .35, -21, fout=.15), c(19.55, 413720, .02, .36, -28, pitch=.7, fout=.2),    # it lands flat and slides
    c(22.15, 148972, .15, .5, -19, pitch=.94, fout=.25), c(22.16, 406336, .04, .3, -22, pitch=.8, fout=.15), c(22.24, 336615, .03, .4, -29)]    # the second slice, butter side down

if __name__ == '__main__':
    realsound.make(sys.argv[1], sys.argv[2], 24.0, CLIPS, CUES, room=413566, quiet=[(.0, .32), (9.95, 10.29)])
