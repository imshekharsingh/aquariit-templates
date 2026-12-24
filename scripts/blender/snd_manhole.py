"""Sound for manhole.py: the voice over real recordings of iron, water and a car on steel plates (recorded.py, recordings/SOURCES.md).
    python3 snd_manhole.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 25.2
GAIN, CEILING = 4.9, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 2.5, 0), (2.5, 6.9, 2.2), (6.9, 10.7, 6.35), (10.7, 16.0, 9.98), (16.0, 20.7, 15.4), (20.7, 23.9, 20.05)]
# a heavy iron lid: a steel plate and a big lid, both played slower so they sound larger
iron = lambda at, g=1., rate=1., ring=1.: [dict(clip='iron_plate', at=at, g=.42 * g, rate=.52 * rate, len=.9), dict(clip='iron_ring', at=at, g=.20 * g * ring, rate=.46 * rate, len=1.3), dict(clip='soft_thud', at=at, g=.22 * g, rate=.9)]
splash = lambda at, g=1.: [dict(clip='rock_splash', at=at, g=.22 * g, rate=.8)]
WOBBLE = [.02, .26, .73, 1.15, 1.51, 1.80]                                                    # the round lid knocks round its rim, faster and faster, under the question
HIT = [dict(kind='rec', hit=True, **c) for c in (
    *[dict(clip='iron_plate', at=t, g=.036, rate=.60 + .03 * i, len=.25) for i, t in enumerate(WOBBLE)], *iron(1.98, .55, 1.1, .7),      # and drops into its seat
    dict(clip='road_plates', at=2.72, g=.055, rate=.8), dict(clip='iron_plate', at=3.66, g=.09, rate=.62, len=.3),      # a tyre rolls off the square one and flips it
    *iron(4.86, .09, 1.1, .6), *splash(6.33, .8),                                              # it slips through its own hole; water far below
    *iron(9.46, .07, 1.1, .6), *splash(9.84, .7),                                              # and again, corner to corner
    dict(clip='swish2', at=11.6, g=.02, rate=.8),                                              # the round one turns
    *iron(15.03, .9, .95), *iron(15.58, .45, 1.05, .6), *iron(16.50, .07, .9, .4),             # it bangs on the rim twice, and lies down
    dict(clip='road_plates', at=20.00, g=.24, rate=.8), dict(clip='road_plates', at=23.46, g=.16, rate=.85))]      # two cars over it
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
