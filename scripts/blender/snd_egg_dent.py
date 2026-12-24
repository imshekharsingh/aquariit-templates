"""Sound for egg_dent.py: the voice over real recordings (realsound.py): a boiled egg cracked and peeled, egg shells, a pan of water, a spoon.
    python3 snd_egg_dent.py <narration.wav> <out.flac>
To change an effect: edit its row (db = loudness), push, and run "Blender finish" again."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import realsound

CLIPS = {244736: 'dev', 336625: 'dev', 336615: 'dev', 336619: 'dev', 395423: 'dev', 398764: 'dev', 248295: 'dev', 398077: 'dev', 389685: 'dev', 418527: 'dev', 398880: 'dev', 413566: 'dev'}
c = lambda at, clip, t0, dur, db, **k: dict(at=at, clip=clip, t0=t0, dur=dur, db=db, **k)
CUES = [
    c(.04, 244736, .12, .62, -8), c(.55, 336625, .26, .5, -18),                                              # the shell comes off
    c(2.02, 336619, .0, .62, -19), c(2.72, 389685, .74, .62, -28),                                            # it runs back; the egg opens
    c(6.75, 398077, 1.0, 3.2, -36, hp=1400, fin=.8, fout=1.2),                                               # air slips in
    c(10.45, 248295, 3.2, 2.5, -24, fin=.3, fout=.7),                                                        # it boils
    c(14.55, 389685, 1.05, .5, -31),                                                                         # the egg closes
    c(16.60, 395423, .05, .16, -7, fout=.05), c(17.00, 395423, .38, .12, -10, fout=.05),                     # two taps of the spoon
    c(17.55, 398764, .28, .45, -22), c(18.35, 336615, .03, .5, -21), c(19.05, 398764, .92, .5, -23), c(19.95, 244736, .35, .42, -17),      # the shell comes away
    c(21.25, 418527, 5.35, .7, -24), c(22.45, 398880, .02, .45, -30)]                                        # cut in two; pepper

if __name__ == '__main__':
    realsound.make(sys.argv[1], sys.argv[2], 24.5, CLIPS, CUES, room=413566, quiet=[(16.42, 16.6)])
