"""Sound for jeans_rivets.py: the voice over real recordings of metal, cloth and tearing (recorded.py, recordings/SOURCES.md).
    python3 snd_jeans_rivets.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 27.2
GAIN, CEILING = 4.6, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 5.4, 0), (6.4, 9.9, 6.2), (10.0, 15.0, 10.03), (15.3, 21.4, 15.48), (21.8, 25.6, 21.95)]
rivet = lambda at, g=1., rate=1.: [dict(clip='metal_tap', at=at, g=.34 * g, rate=rate), dict(clip='wood_knock', at=at, g=.30 * g, rate=.9 * rate)]
push = lambda at, g=1., n=1, rate=1.: [dict(clip=f'cloth_push{n}', at=at - .10, g=.22 * g, rate=rate), dict(clip='soft_thud', at=at, g=.16 * g, rate=1.2 * rate)]
HIT = [dict(kind='rec', hit=True, **c) for c in (
    *push(.77, .5), dict(clip='snap1', at=.88, g=.05), dict(clip='snap2', at=.99, g=.05, rate=1.1), dict(clip='cloth_rip', at=1.08, g=.07),                      # your phone drops in and the corner rips
    dict(clip='can_tap1', at=4.90, g=.05, rate=1.2), dict(clip='can_tap2', at=5.02, g=.05, rate=1.3),      # the rivets jump off
    *push(6.37, .25, 2), *push(9.30, .22, 1, .95), *push(10.95, .22, 2, .92),                 # pushed in, again, and once too hard
    *[dict(clip=f'snap{1 + i % 3}', at=11.76 + .30 * i, g=.05 + .008 * (i % 2), rate=1. + .06 * (i % 4)) for i in range(6)],      # stitches go one by one
    dict(clip='cloth_rip', at=13.88, g=.07),                                                   # the corner rips
    dict(clip='tap1', at=16.20, g=.05), *rivet(17.06, .16, .96),                               # the post comes through, the cap goes on
    *push(18.80, .16), *push(20.66, .25, 2, .95),                                              # pushed hard again: it holds
    *push(22.07, .2, 2, .9),                                                                   # the phone
    *push(24.40, .14), *push(25.20, .3, 2, 1.05), *push(26.10, .16))]                   # two tugs it shrugs off, and a last small one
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
