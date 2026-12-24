"""Sound for teapot.py: the voice over real recordings of pouring, dripping and a cup (recorded.py, recordings/SOURCES.md).
    python3 snd_teapot.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 22.0
GAIN, CEILING = 3.9, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 19.8, 0)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='tea_trickle', at=0., g=.17, len=3.3),                                   # the dribble falls on the table
    dict(clip='drip1', at=5.55, g=.10, hit=True),                                       # the drop swells under the lip
    dict(clip='tea_trickle', at=6.9, g=.12, len=2.7, rate=.8),                          # the tea follows it round the edge
    dict(clip='tea_trickle', at=9.6, g=.18, len=3.2, rate=.94),
    dict(clip='tea_pour', at=12.92, g=.17, rate=.94),                                   # the clean pour falls into the cup
    dict(clip='drip2', at=18.95, g=.12, hit=True), dict(clip='drip1', at=20.2, g=.20, hit=True, rate=.92))]      # the last drops in the full cup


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
