"""Sound for tape_measure.py: the voice over real recordings of a tape measure and a wooden block (recorded.py, recordings/SOURCES.md).
    python3 snd_tape_measure.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 26.4
GAIN, CEILING = 3.1, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 2.7, .28), (2.7, 6.3, 3.05), (6.3, 11.0, 6.60), (11.0, 14.3, 10.95), (14.3, 15.51, 14.08), (15.51, 20.95, 15.51), (20.95, 24.107, 21.22)]
# hit=True: the knock itself lands on `at`. No take plays twice in a row.
CUES = [dict(kind='rec', hit=True, **c) for c in (
    dict(clip='tape_knock1', at=.24, g=.55), dict(clip='tape_knock4', at=.80, g=.10),                                        # the big slide in, and back
    dict(clip='tape_knock3', at=1.37, g=.10), dict(clip='tape_knock5', at=1.62, g=.08), dict(clip='tape_knock2', at=1.97, g=.10), dict(clip='tape_knock4', at=2.22, g=.08),
    dict(clip='tape_knock1', at=3.17, g=.30), dict(clip='tape_knock3', at=4.27, g=.06), dict(clip='tape_knock5', at=5.22, g=.06),      # still loose, under the question
    dict(clip='tape_knock2', at=7.62, g=.24), dict(clip='tap1', at=10.20, g=.10),                                          # the wall, the pin on 8
    dict(clip='tape_knock5', at=12.74, g=.24), dict(clip='tap2', at=14.02, g=.10),                                         # the board, the pin on 8
    dict(clip='tape_knock3', at=16.42, g=.10), dict(clip='tape_knock4', at=17.48, g=.08), dict(clip='tape_knock1', at=18.24, g=.10),  # out, in, out
    dict(clip='wood_knock', at=20.50, g=.80), dict(clip='soft_thud', at=20.51, g=.40),                                     # the block drops into the gap
    dict(clip='tape_back1', at=24.70, g=.75))]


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
