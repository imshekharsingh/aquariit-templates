"""Sound for can_dent.py: the voice over real recordings of a drink can and a fizzing bottle (recorded.py, recordings/SOURCES.md).
    python3 snd_can_dent.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 26.6
GAIN, CEILING = 4.0, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 4.5, 0), (4.5, 6.8, 4.5), (6.8, 10.7, 6.8), (10.7, 16.0, 10.7), (16.4, 21.5, 15.6), (21.5, 25.3, 20.6)]
HIT = [dict(kind='rec', hit=True, **c) for c in (
    dict(clip='can_knock', at=.22, g=.42),                                                        # the bead drops into the dent
    dict(clip='can_squeeze2', at=4.98, g=.08, rate=.9), dict(clip='can_knock', at=6.06, g=.38, rate=.86), dict(clip='can_tap1', at=6.22, g=.10),   # the can flips and lands
    dict(clip='can_squeeze1', at=11.62, g=.06, rate=.9), dict(clip='can_squeeze2', at=12.80, g=.16, rate=.8),                                     # the bottom goes flat, then bulges
    *[dict(clip=('can_tap1', 'can_tap2')[i % 2], at=13.50 + .604 * i, g=.10 + .02 * (i % 3), rate=.84 + .03 * (i % 3)) for i in range(5)],         # it rocks
    dict(clip='can_squeeze1', at=16.86, g=.30, rate=.82), dict(clip='can_knock', at=17.02, g=.20, rate=.8),                                       # the dent pops back in
    *[dict(clip=('can_tap2', 'can_tap1')[i % 2], at=t_, g=.045, rate=.86 + .03 * (i % 2)) for i, t_ in enumerate((20.99, 21.67, 24.86, 25.54))],                        # the bulged can rocks on
    dict(clip='can_tap1', at=22.40, g=.06), dict(clip='can_knock', at=24.0, g=.26, rate=.92))]                                                    # shaken, then set down
LONG = [dict(kind='rec', clip='metal_roll', at=.34, g=.10, rate=.8), dict(kind='rec', clip='metal_roll', at=2.45, g=.05, rate=.72),
        dict(kind='rec', clip='fizz_open', at=7.0, g=.14), dict(kind='rec', clip='hiss', at=7.45, g=.05), dict(kind='rec', clip='hiss', at=16.98, g=.045, rate=1.06),
        *[dict(kind='rec', clip=('swish1', 'swish2')[i % 2], at=22.55 + .196 * i, g=.045, rate=1.1 + .05 * (i % 3)) for i in range(6)]]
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
