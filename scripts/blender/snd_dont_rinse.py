"""Sound for dont_rinse.py: the voice over real recordings of water, foam in a basin, a glass and a wall clock (recorded.py, recordings/SOURCES.md).
    python3 snd_dont_rinse.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 17.4
GAIN, CEILING = 5.6, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 17.0, 0)]
TICKS = [12.55, 12.95, 13.35, 13.62, 13.82, 13.98, 14.12, 14.26, 14.42, 14.62, 14.90]      # the clock runs ahead, then slows down again
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='water_pour', at=.16, g=.19, len=5.6),      # the water tears the coat off
    dict(clip='foam_splat', at=6.33, g=.10, hit=True),      # spit
    dict(clip='glass_down', at=7.06, g=.075, hit=True, len=1.),      # the glass stays down
    dict(clip='glass_down', at=12.2, g=.045, hit=True, rate=.8, len=1.),      # the bottle lands
    *[dict(clip=('clock_tick', 'clock_tock')[i % 2], at=t, g=(.05, .042)[i % 2], hit=True, rate=1 + .03 * (i % 3)) for i, t in enumerate(TICKS)])]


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
