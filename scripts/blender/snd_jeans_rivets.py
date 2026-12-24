"""Sound for jeans_rivets.py: the voice over real recordings of metal, cloth and tearing (recorded.py, recordings/SOURCES.md).
    python3 snd_jeans_rivets.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 28.6
GAIN, CEILING = 6.1, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 26.62, 0)]
rivet = lambda at, g=1., rate=1.: [dict(clip='metal_tap', at=at, g=.34 * g, rate=rate), dict(clip='wood_knock', at=at, g=.30 * g, rate=.9 * rate)]
push = lambda at, g=1., n=1, rate=1.: [dict(clip=f'cloth_push{n}', at=at - .10, g=.22 * g, rate=rate), dict(clip='soft_thud', at=at, g=.16 * g, rate=1.2 * rate)]
HIT = [dict(kind='rec', hit=True, **c) for c in (
    *rivet(.16), *rivet(1.05, .20, 1.08),                                                      # the rivets go in
    *push(2.37, .22), *push(3.12, .12, 1, 1.1), dict(clip='cloth_push2', at=3.98, g=.05, rate=1.1),                      # the phone drops in, and out
    dict(clip='can_tap1', at=5.32, g=.05, rate=1.2), dict(clip='can_tap2', at=5.57, g=.05, rate=1.3),      # the rivets jump off
    *push(7.77, .25, 2), *push(10.70, .22, 1, .95), *push(12.35, .22, 2, .92),                 # pushed in, again, and once too hard
    *[dict(clip=f'snap{1 + i % 3}', at=13.16 + .30 * i, g=.05 + .008 * (i % 2), rate=1. + .06 * (i % 4)) for i in range(6)],      # stitches go one by one
    dict(clip='cloth_rip', at=15.28, g=.07),                                                   # the corner rips
    dict(clip='tap1', at=17.60, g=.05), *rivet(18.46, .16, .96),                               # the post comes through, the cap goes on
    *push(20.20, .16), *push(22.06, .25, 2, .95),                                              # pushed hard again: it holds
    dict(clip='can_tap2', at=23.56, g=.06, rate=1.5), *push(24.62, .2, 2, .9),                 # a coin, then the phone
    *push(25.80, .14), *push(26.60, .3, 2, 1.05), *push(27.40, .5, 1, .95))]                   # three tugs it shrugs off
CUES = HIT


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
