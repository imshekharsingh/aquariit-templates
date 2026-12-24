"""Sound for escalator.py: the voice, the bristles, the lace and the machine, all made in code (scripts/showreel/sound3d.py).
    python3 snd_escalator.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'showreel'))
import sound3d as S
import recorded

SR, SECONDS = S.SR, 26.0
GAIN, CEILING = 4.8, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB


def brush(rng, cue):
    "stiff bristles rubbed: dry hiss with a grain, swelling once per stroke"
    n, t = S._t(cue['dur'])
    w = rng.standard_normal(n) + (rng.random(n) < 900 / SR) * rng.standard_normal(n) * 5
    return (S.lp(w, 5200) - S.lp(w, 900)) * np.sin(np.pi * np.clip(t / cue['dur'], 0, 1)) ** 1.2


def creak(rng, cue):
    "a cord pulled tight"
    n, t = S._t(cue['dur'])
    f = 210 + 260 * (t / cue['dur']) ** 2
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.5 + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(24 + 30 * t / cue['dur']) / SR)))
    return S.lp(y, 1800) * np.sin(np.pi * np.clip(t / cue['dur'], 0, 1)) ** .8


def pluck(rng, cue):
    "the lace springing free"
    n, t = S._t(.35)
    return np.sin(2 * np.pi * (190 + 420 * np.exp(-t / .03)) * t) * np.exp(-t / .07) + S.lp(rng.standard_normal(n), 3000) * np.exp(-t / .02) * .8


def motor(rng, cue):
    "the escalator running: a low hum and the soft click of each step"
    n, t = S._t(cue['dur'])
    y = .5 * np.sin(2 * np.pi * 50 * t) + .35 * np.sin(2 * np.pi * 100 * t + .4) + .18 * np.sin(2 * np.pi * 151 * t) + S.lp(rng.standard_normal(n), 420) * .9
    beat = (t % .62)
    y += np.sin(2 * np.pi * 320 * beat) * np.exp(-beat / .012) * .8
    return y * np.clip(t / .15, 0, 1) * np.clip((cue['dur'] - t) / .5, 0, 1)


S.KIND.update(brush=brush, creak=creak, pluck=pluck, motor=motor)
VOICE = [(0, 3.0, 0), (3.0, 5.05, 2.85), (5.05, 9.28, 4.70), (9.28, 11.85, 8.99), (11.85, 17.85, 11.38), (17.85, 22.2, 17.16), (22.2, 26.3, 21.03)]
CUES = [
    dict(kind='motor', at=0, dur=26.0, g=.04),
    *[dict(kind='brush', at=.425 * i, dur=.40, g=.02) for i in range(12)],
    dict(kind='whoosh', at=4.75, dur=1.9, lo=.02, hi=.10, g=.10),
    dict(kind='creak', at=9.46, dur=1.25, g=.06), dict(kind='pluck', at=10.91, g=.40),
    dict(kind='whoosh', at=11.43, dur=2.0, lo=.02, hi=.10, g=.10), dict(kind='brush', at=13.18, dur=1.0, g=.022), dict(kind='brush', at=15.38, dur=.45, g=.022), dict(kind='thud', at=16.21, g=.10),
    dict(kind='whoosh', at=17.61, dur=.5, lo=.03, hi=.16, g=.13), dict(kind='tick', at=18.37, f=1500, g=.08),
    dict(kind='thud', at=20.66, g=.16), dict(kind='thud', at=21.26, g=.16), dict(kind="brush", at=23.03, dur=.4, g=.022), dict(kind="brush", at=23.48, dur=.4, g=.022), dict(kind="brush", at=23.93, dur=.4, g=.022), dict(kind="thud", at=24.73, g=.10)]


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
    mix = recorded.mix(CUES, voice, SECONDS, duck=.75, source='made for this reel, over a recorded room')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                    '-af', f'volume={GAIN}dB,alimiter=limit={CEILING}:attack=3:release=60:level=false', '-c:a', 'flac', '-sample_fmt', 's32', out],
                   input=mix.T.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    main(*sys.argv[1:3])
