"""Sound for oil_fire.py: the voice over real recordings of a fire catching, water in a hot pan, steam and a pan set down (recorded.py, recordings/SOURCES.md).
    python3 snd_oil_fire.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
import numpy as np
from scipy.io import wavfile
import recorded
import sound3d as S

SR, SECONDS = S.SR, 29.25
GAIN, CEILING = 7.5, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB

# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 27.0, 0)]
CUES = [dict(kind='rec', **c) for c in (
    dict(clip='fire_whoosh', at=.12, g=.085, hit=True), dict(clip='fire_roar', at=0., g=.045, len=3.7),                  # it goes up
    dict(clip='fire_roar', at=3.6, g=.022), dict(clip='fire_roar', at=7.4, g=.022, len=3.9), dict(clip='drip1', at=4.78, g=.035, hit=True),      # over the oil, and the drop goes in
    dict(clip='steam_burst', at=8.75, g=.012), dict(clip='steam_burst', at=9.58, g=.06, len=.45), dict(clip='pan_sizzle', at=8.9, g=.022, len=2.9),      # it flashes into steam
    dict(clip='fire_whoosh', at=11.8, g=.10, hit=True, len=1.2), dict(clip='fire_roar', at=11.6, g=.045, len=3.2), dict(clip='fire_whoosh', at=14.25, g=.05, hit=True, len=1.),
    dict(clip='fire_roar', at=14.7, g=.022, len=2.8), dict(clip='gas_burner', at=14.7, g=.014, len=4.9),
    dict(clip='pan_down', at=17.98, g=.12, hit=True),                                                                   # the lid goes over and settles
    dict(clip='metal_tap', at=19.8, g=.10, hit=True))]                                                                  # the gas is off; then quiet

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
