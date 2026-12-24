"""Sound for golf_dimples.py: the voice over real recordings of knocks, swishes and a fan (recorded.py, recordings/SOURCES.md).
    python3 snd_golf_dimples.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 30.6
GAIN, CEILING = 4.7, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 5.4, .30), (5.4, 8.2, 5.55), (8.2, 13.0, 8.20), (13.0, 18.2, 13.30), (18.2, 24.0, 18.0), (24.0, 27.595, 23.70)]
KNOCK = [dict(kind='rec', hit=True, **c) for c in (
    dict(clip='wood_knock', at=.36, g=.70, rate=1.35), dict(clip='metal_tap', at=.36, g=.16),                            # both clubs meet both balls
    dict(clip='soft_thud', at=1.70, g=.08, rate=1.1), dict(clip='soft_thud', at=2.70, g=.045),                            # the smooth ball lands, then the dimpled one
    dict(clip='tap1', at=19.60, g=.05), dict(clip='tap2', at=19.78, g=.05), dict(clip='tap1', at=19.96, g=.05, rate=1.12), dict(clip='tap2', at=20.16, g=.05, rate=1.1), dict(clip='tap1', at=20.36, g=.05, rate=.94),   # dimples press in
    dict(clip='wood_knock', at=25.31, g=.12, rate=1.3), dict(clip='soft_thud', at=27.65, g=.30))]
AIR = [dict(kind='rec', clip='swish1', at=.10, g=.20), dict(kind='rec', clip='swish2', at=25.05, g=.06), dict(kind='rec', clip='swish1', at=21.35, g=.045, rate=.85), dict(kind='rec', clip='fan', at=8.75, g=.035), dict(kind='rec', clip='fan', at=17.9, g=.035, len=6.7, rate=1.04)]
CUES = KNOCK + AIR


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
