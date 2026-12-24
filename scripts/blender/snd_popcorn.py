"""Sound for popcorn.py: the voice over real recordings (realsound.py): balloons and bubble wrap for the pops, butter in a pan, a soda bottle's hiss.
    python3 snd_popcorn.py <narration.wav> <out.flac>
To change an effect: edit its row (db = loudness), push, and run "Blender finish" again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import realsound

CLIPS = {82113: 'dev', 324536: 'dev', 164469: 'dev', 382709: 'dev', 398077: 'dev', 336619: 'dev', 389685: 'dev', 168861: 'dev', 413566: 'dev'}
c = lambda at, clip, t0, dur, db, **k: dict(at=at, clip=clip, t0=t0, dur=dur, db=db, **k)
CUES = [
    c(.29, 82113, .07, .35, -6, pitch=1.25, fout=.2),                                                        # the first pop
    c(.70, 164469, .78, 1.3, -21, fout=.3), c(2.10, 336619, .25, .5, -26),                                   # the rest of the pan; it runs back
    c(2.80, 389685, .74, .62, -30),                                                                          # the kernel is cut open
    c(7.10, 382709, 2.0, 6.2, -33, hp=900, fin=1.6, fout=.15),                                               # the pan gets hot, and goes quiet just before
    c(9.55, 168861, 1.30, .5, -30), c(10.45, 168861, 2.48, .5, -29),                                         # steam bubbles
    c(13.74, 324536, .42, .5, -4, pitch=1.15, fout=.3), c(13.80, 398077, 1.0, .9, -22, hp=900, fout=.6),     # the shell gives way, and the steam gets out
    c(15.10, 164469, 2.18, 1.9, -23, fin=.2, fout=.3), c(16.62, 82113, .07, .3, -20, pitch=1.5, fout=.2),    # the others follow
    c(17.60, 398077, 1.6, 2.6, -31, hp=1600, fin=.3, fout=1.0), c(20.30, 382709, 3.0, 3.2, -35, hp=1800, fin=.6, fout=1.2),     # the leak
    c(18.10, 164469, .78, 1.2, -27, fout=.3), c(19.75, 82113, .07, .3, -24, pitch=1.35, fout=.2), c(21.00, 164469, 2.18, 1.7, -27, fout=.4)]                                              # the leak

if __name__ == '__main__':
    realsound.make(sys.argv[1], sys.argv[2], 24.0, CLIPS, CUES, room=413566, quiet=[(13.42, 13.74)])
