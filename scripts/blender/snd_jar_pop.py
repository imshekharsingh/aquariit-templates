"""Sound for jar_pop.py: the voice over real recordings (realsound.py): a vacuum bottle's own pop, a jar, a spoon, a kettle, drops in a glass, an iron thump.
    python3 snd_jar_pop.py <narration.wav> <out.flac>
To change an effect: edit its row (db = loudness), push, and run "Blender finish" again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import realsound

CLIPS = {353241: 'dev', 398077: 'dev', 389685: 'dev', 171248: 'dev', 211393: 'dev', 387949: 'dev', 400866: 'dev', 336487: 'dev', 406427: 'dev', 406429: 'dev', 406433: 'dev', 352066: 'dev', 235903: 'dev', 148972: 'dev', 413566: 'dev'}
c = lambda at, clip, t0, dur, db, **k: dict(at=at, clip=clip, t0=t0, dur=dur, db=db, **k)
CUES = [
    c(.40, 353241, .10, .38, -5), c(.44, 398077, 1.0, .5, -21, hp=900, fout=.4),                                          # the pop, and air going in
    c(1.95, 389685, .74, .62, -27), c(3.0, 171248, 2.0, 4.3, -33, hp=1200, fin=1.2, fout=1.6),                             # the jar opens; steam
    c(7.74, 211393, .31, .24, -21, pitch=.72), c(8.10, 387949, 3.87, .5, -27), c(8.42, 387949, 7.01, .5, -28), c(8.70, 387949, 9.86, .5, -29),      # the button is pulled down; three drops
    c(9.58, 400866, 1.70, .33, -9, pitch=.85, fout=.25), c(9.59, 336487, .0, .5, -9),                                      # the weight lands
    c(13.98, 389685, 1.05, .5, -30),                                                                                       # the jar closes
    c(16.88, 406427, .02, .3, -25), c(18.95, 406429, .04, .4, -33),                                                        # the spoon finds the edge, and leans on it
    c(20.45, 353241, .10, .38, -4, pitch=.94), c(20.49, 398077, 1.8, .55, -20, hp=900, fout=.45),                          # the second pop
    c(21.1, 352066, .02, .5, -29), c(22.95, 235903, .22, .75, -26, pitch=.62), c(23.2, 148972, .15, .5, -26, pitch=.8), c(24.05, 406433, .04, .5, -26)]      # lid off, lid down, a spoon of jam

if __name__ == '__main__':
    realsound.make(sys.argv[1], sys.argv[2], 25.0, CLIPS, CUES, room=413566, quiet=[(.0, .40), (20.1, 20.45)])
