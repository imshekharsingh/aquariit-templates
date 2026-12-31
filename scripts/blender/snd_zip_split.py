"""Sound for zip_split.py: the voice over real recordings (realsound.py): jacket and bag zips, a vice tightening, a latch.
    python3 snd_zip_split.py <narration.wav> <out.flac>
To change an effect: edit its row (db = loudness), push, and run "Blender finish" again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import realsound

CLIPS = {388477: 'dev', 388479: 'dev', 393457: 'dev', 408562: 'eval', 386195: 'dev', 395423: 'dev', 413566: 'dev', 51176: 'dev', 223000: 'eval', 159730: 'eval'}
c = lambda at, clip, t0, dur, db, **k: dict(at=at, clip=clip, t0=t0, dur=dur, db=db, **k)
CUES = [
    c(.0, 51176, .15, 1.0, -19, fout=.12), c(1.30, 393457, .12, .7, -17),                                # it zips up; it bursts
    c(4.48, 223000, 10.6, .55, -25, fout=.1), c(5.38, 159730, .10, .55, -28, fout=.1),                                         # one more try: down, up
    c(6.75, 395423, .38, .12, -26), c(7.7, 51176, .10, 1.6, -30, pitch=.72, fin=.3, fout=.6),              # the front plate comes off; the teeth run in slowly
    c(11.8, 388479, .15, 1.1, -28, fin=.2, fout=.3),                                             # the teeth slip through
    c(15.15, 386195, .05, .4, -22), c(17.80, 386195, .30, .4, -22, pitch=1.06),                            # two small squeezes
    c(19.38, 223000, 10.6, 1.2, -13, fout=.25), c(21.35, 395423, .05, .14, -26), c(22.02, 408562, .45, .4, -27, lp=2500), c(23.12, 408562, .95, .4, -25, lp=2500)]                             # it zips up and holds; the pull falls back; two tugs

if __name__ == '__main__':
    realsound.make(sys.argv[1], sys.argv[2], 24.5, CLIPS, CUES, room=413566, quiet=[(19.25, 19.44)])
