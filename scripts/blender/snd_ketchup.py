"""Sound for ketchup.py: the voice over real recordings of a wet splat, a tapped glass bottle and a bottle being shaken (recorded.py, recordings/SOURCES.md).
    python3 snd_ketchup.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 23.5
GAIN, CEILING = 7.5, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 18.6, 0), (18.6, 23.0, 19.0)]      # the last line waits until the bottle has left the words
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='splat', at=.55, g=.07, hit=True, rate=.8), dict(clip='squelch', at=1.0, g=.05, hit=True, rate=.7), dict(clip='squelch', at=2.3, g=.06, hit=True, rate=.6),      # it all lands on the chips
    dict(clip='glass_tap', at=3.85, g=.05, hit=True), dict(clip='glass_tap', at=5.0, g=.06, hit=True), dict(clip='glass_tap', at=6.35, g=.08, hit=True),      # three knocks, nothing
    dict(clip='squelch', at=8.35, g=.07, hit=True, rate=.6), dict(clip='tea_pour', at=9.0, g=.018, rate=.6, len=2.6),      # it gives way and runs
    dict(clip='lid', at=13.5, g=.045, hit=True),
    dict(clip='bottle_slosh', at=14.3, g=.09, rate=.8, len=1.6),      # the shake
    dict(clip='splat', at=16.55, g=.035, hit=True, rate=1.1), dict(clip='squelch', at=17.9, g=.035, hit=True, rate=.75))]      # a neat pour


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
