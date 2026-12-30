"""Sound for ketchup.py: the voice over real recordings of a wet splat, a tapped glass bottle and a bottle being shaken (recorded.py, recordings/SOURCES.md).
    python3 snd_ketchup.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 19.7
GAIN, CEILING = 7.4, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 19.7, 0)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='splat', at=.55, g=.07, hit=True, rate=.8), dict(clip='squelch', at=1.0, g=.05, hit=True, rate=.7), dict(clip='squelch', at=2.3, g=.06, hit=True, rate=.6),      # it all lands on the chips
    dict(clip='glass_tap', at=3.92, g=.055, hit=True), dict(clip='squelch', at=3.98, g=.03, hit=True, rate=1.1),      # two jolts only make it wobble, the third does it
    dict(clip='glass_tap', at=5.02, g=.065, hit=True), dict(clip='squelch', at=5.08, g=.035, hit=True, rate=1.), dict(clip='glass_tap', at=6.6, g=.09, hit=True),
    dict(clip='squelch', at=6.85, g=.07, hit=True, rate=.6), dict(clip='tea_pour', at=7.4, g=.018, rate=.6, len=2.3),      # it gives way and runs
    dict(clip='lid', at=11.5, g=.045, hit=True),
    dict(clip='bottle_slosh', at=12.4, g=.09, rate=.8, len=1.6),      # the shake
    dict(clip='splat', at=14.65, g=.035, hit=True, rate=1.1), dict(clip='squelch', at=16.0, g=.035, hit=True, rate=.75))]      # a neat pour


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
