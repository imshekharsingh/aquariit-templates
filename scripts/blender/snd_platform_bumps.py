"""Sound for platform_bumps.py: the voice over real recordings of steps, taps and a passing train (recorded.py, recordings/SOURCES.md).
    python3 snd_platform_bumps.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 16.0
GAIN, CEILING = 5.6, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 16.0, 0)]
TICKS = [5.2]      # when the cane's tip meets a bump (platform_bumps.py, shot 1)
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='sneaker1', at=.36, g=.09, hit=True), dict(clip='sneaker2', at=1.42, g=.08, hit=True),      # two steps onto the yellow
    *[dict(clip=('tap1', 'tape_knock1', 'tape_knock2')[i % 3], at=t, g=(.05, .042, .046)[i % 3], hit=True, rate=1. + .04 * (i % 4)) for i, t in enumerate(TICKS)],
    dict(clip='sneaker3', at=6.82, g=.035, hit=True),      # the sole comes down on them
    dict(clip='sneaker1', at=12.75, g=.05, hit=True, rate=.95), dict(clip='sneaker2', at=13.45, g=.05, hit=True, rate=.95),      # back behind the line
    dict(clip='train_pass', at=12.3, g=.05))]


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
