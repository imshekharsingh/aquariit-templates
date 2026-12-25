"""Sound for tape_split.py: the voice over real recordings of tape being peeled, slowly and fast, and of card (recorded.py, recordings/SOURCES.md).
    python3 snd_tape_split.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 24.0
GAIN, CEILING = 5.3, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 16.6, 0), (17.2, 21.2, 18.0)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='peel_rip', at=0., g=.10, len=1.85), dict(clip='peel_snap', at=1.88, g=.10, hit=True),        # the tears run, the point snaps free
    dict(clip='peel_slow', at=3.7, g=.07, len=2.2), dict(clip='peel_rip', at=7.0, g=.07, rate=.9),       # the fold, then the tears run inward
    dict(clip='peel_rip', at=11.4, g=.06, len=.9, rate=1.3), dict(clip='peel_snap', at=12.3, g=.06, hit=True),      # too fast
    dict(clip='peel_slow', at=13.05, g=.045, len=3.1, rate=.9),                                            # slowly
    dict(clip='paper_open', at=16.95, g=.14),                                                            # the flaps give a little
    dict(clip='peel_rip', at=19.5, g=.10, len=.85, rate=1.3), dict(clip='peel_snap', at=20.42, g=.12, hit=True))]      # and the friend rips it


def main(narration, out):
    rate, v = wavfile.read(narration)
    assert rate == SR, f'narration is {rate} Hz, not {SR}'
    v = v.astype(float) / 32768
    v = v if v.ndim > 1 else np.stack([v, v], 1)
    voice = np.zeros((2, int(SECONDS * SR)))
    for a, b, to in VOICE:
        part = v[int(a * SR):int(b * SR)].T
        i = int(to * SR)
        part = part[:, :voice.shape[1] - i]
        voice[:, i:i + part.shape[1]] += part
    mix = recorded.mix(CUES, voice, SECONDS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                    '-af', f'volume={GAIN}dB,alimiter=limit={CEILING}:attack=3:release=60:level=false', '-c:a', 'flac', '-sample_fmt', 's32', out],
                   input=mix.T.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    main(*sys.argv[1:3])
