"""Sound for foil_box.py: the voice over real recordings of kitchen foil and a cardboard box (recorded.py, recordings/SOURCES.md).
    python3 snd_foil_box.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 17.9
GAIN, CEILING = 5.6, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 17.9, 0)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='foil_fly', at=.0, g=.085), dict(clip='soft_thud', at=.95, g=.10, hit=True), dict(clip='foil_settle', at=1.5, g=.05),      # it jumps out, lands and unrolls
    dict(clip='card_pop', at=4.74, g=.03, hit=True, rate=1.25),      # a small press, it springs back
    dict(clip='card_pop', at=5.9, g=.09, hit=True),      # the tab goes in
    dict(clip='wood_knock2', at=7.3, g=.035, hit=True), dict(clip='wood_knock2', at=8.0, g=.03, hit=True, rate=1.06),      # the roll jumps and is held
    dict(clip='card_pop', at=10.6, g=.065, hit=True, rate=1.05),      # the other tab
    dict(clip='foil_pull', at=11.9, g=.045), dict(clip='box_drop', at=14.45, g=.06, hit=True), dict(clip='foil_snap', at=14.72, g=.10, hit=True))]      # one smooth pull, the lid comes down, a clean cut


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
