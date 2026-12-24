"""Sound for can_dent.py: the voice over real recordings of a drink can and a fizzing bottle (recorded.py, recordings/SOURCES.md).
    python3 snd_can_dent.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 25.05
GAIN, CEILING = 3.5, .66        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 2.1, 0), (2.1, 3.9, 1.95), (5.8, 9.6, 5.45), (9.8, 14.6, 9.38), (15.5, 20.6, 14.13), (20.7, 25.5, 19.21)]
HIT = [dict(kind='rec', hit=True, **c) for c in (
    dict(clip='can_knock', at=.22, g=.42),                                                        # the bead drops into the dent
    dict(clip='can_squeeze2', at=3.52, g=.08, rate=.9), dict(clip='can_knock', at=4.60, g=.38, rate=.86), dict(clip='can_tap1', at=4.76, g=.10),   # the can flips and lands
    dict(clip='can_squeeze1', at=10.07, g=.06, rate=.9), dict(clip='can_squeeze2', at=11.25, g=.10, rate=.8),                                     # the bottom goes flat, then bulges
    *[dict(clip=('can_tap1', 'can_tap2')[i % 2], at=11.95 + .604 * i, g=.10 + .02 * (i % 3), rate=.84 + .03 * (i % 3)) for i in range(5)],         # it rocks
    dict(clip='can_squeeze1', at=15.31, g=.30, rate=.82), dict(clip='can_knock', at=15.47, g=.20, rate=.8),                                       # the dent pops back in
    *[dict(clip=('can_tap2', 'can_tap1')[i % 2], at=t_, g=.045, rate=.86 + .03 * (i % 2)) for i, t_ in enumerate((19.44, 20.12, 23.31, 23.99))],                        # the bulged can rocks on
    dict(clip='can_tap1', at=20.85, g=.06), dict(clip='can_knock', at=22.45, g=.26, rate=.92))]                                                    # shaken, then set down
LONG = [dict(kind='rec', clip='metal_roll', at=.34, g=.10, rate=.8), dict(kind='rec', clip='metal_roll', at=2.45, g=.05, rate=.72),
        dict(kind='rec', clip='fizz_open', at=5.45, g=.14), dict(kind='rec', clip='hiss', at=5.90, g=.05), dict(kind='rec', clip='hiss', at=15.43, g=.045, rate=1.06),
        *[dict(kind='rec', clip=('swish1', 'swish2')[i % 2], at=21.00 + .196 * i, g=.045, rate=1.1 + .05 * (i % 3)) for i in range(6)]]
CUES = HIT + LONG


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
