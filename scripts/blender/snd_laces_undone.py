"""Sound for laces_undone.py: the voice over real recordings of a sneaker on a floor, a swung rope and cloth rubbing (recorded.py, recordings/SOURCES.md).
    python3 snd_laces_undone.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 27.25
GAIN, CEILING = 6.4, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 16.4, 0), (16.4, 20.0, 16.9), (20.0, 24.0, 20.75)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='cloth_push1', at=0., g=.05), dict(clip='cloth_push2', at=1.72, g=.045),                       # the bow slips, the ends drop
    dict(clip='sneaker1', at=4.95, g=.13, hit=True), dict(clip='sneaker2', at=7.48, g=.13, hit=True), dict(clip='sneaker3', at=8.98, g=.11, hit=True),      # three steps
    dict(clip='rope_swing2', at=10.55, g=.05, hit=True, rate=.8), dict(clip='rope_swing1', at=11.7, g=.05, hit=True, rate=.75), dict(clip='cloth_push1', at=12.6, g=.07, rate=1.1),      # the leg swings, the bow slides open
    dict(clip='sneaker2', at=16.38, g=.05, hit=True, rate=1.1),
    dict(clip='cloth_push2', at=17.35, g=.06, rate=.85), dict(clip='cloth_push1', at=19.95, g=.12, rate=.95),      # round the loop, then pulled tight
    dict(clip='sneaker1', at=22.68, g=.10, hit=True, rate=1.03), dict(clip='sneaker3', at=24.03, g=.055, hit=True, rate=.97), dict(clip='sneaker2', at=26.18, g=.13, hit=True))]      # and it holds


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
