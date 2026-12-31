"""Sound for truck_blind.py: the voice over real recordings of an idling truck, a moped and a bicycle (recorded.py, recordings/SOURCES.md).
    python3 snd_truck_blind.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 18.25
GAIN, CEILING = 2.7, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 18.0, 0)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='truck_idle', at=0, g=.17, len=5.6), dict(clip='truck_idle', at=5.85, g=.17, len=4.2),      # the truck waits at the light
    dict(clip='truck_idle', at=10.2, g=.09, len=3.7, rate=.94),      # close to the door: lower and softer
    dict(clip='moped_pass', at=0, g=.12, len=1.5),      # the scooter rolls up beside it
    dict(clip='freewheel', at=14.2, g=.16, len=1.6),      # dropping back
    dict(clip='truck_idle', at=16.0, g=.15, len=2.2), dict(clip='freewheel', at=16.3, g=.08, len=1.4))]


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
