"""Sound for manhole.py: the voice, the iron, the water and the street, all made in code (scripts/showreel/sound3d.py).
    python3 snd_manhole.py <narration.wav> <out.flac>
To change a clang: edit its row in CUES (g = loudness, dec = how long it rings, deep = pitch), push, and run "Blender finish" again."""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'showreel'))
import sound3d as S

SR, SECONDS = S.SR, 25.2
GAIN, CEILING = 12.4, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB


def water(rng, cue):
    n, t = S._t(1.1)
    white = rng.standard_normal(n)
    y = S.lp(white, 2600) * np.exp(-t / .16) * np.minimum(t / .01, 1) * 1.6 + S.lp(white, 700) * np.exp(-t / .35) * 1.2
    for f, at in ((620, .2), (880, .33), (540, .47), (990, .62)):       # bubbles
        y += np.sin(2 * np.pi * f * (1 + 1.5 * np.clip(t - at, 0, 1)) * t) * np.exp(-np.clip(t - at, 0, 9) / .03) * (t > at) * .25
    return y


def splash(rng, cue):
    y, cut = water(rng, cue), int(cue.get('cut', 9) * SR)
    return (y * np.clip((cut - np.arange(len(y))) / (.2 * SR), 0, 1))[:cut]


def drip(rng, cue):
    n, t = S._t(.5)
    y = np.sin(2 * np.pi * cue.get('f', 900) * (1 + .9 * t / .05 * np.exp(-t / .05)) * t) * np.exp(-t / .035)
    out = y.copy()
    for delay, g in ((.09, .5), (.19, .32), (.31, .2)):
        k = int(delay * SR)
        out[k:] += S.lp(y[:n - k], 1800) * g
    return out


S.KIND.update(splash=splash, drip=drip)
VOICE = [(2.55, 4.80, 2.10), (4.85, 8.2, 4.35), (8.2, 25.7, 7.7)]       # narration from, to -> its place in the film
CUES = [
    # the square lid tips up, turns and drops down its own hole
    dict(kind='scrape', at=0.00, dur=.62, fc=1500, g=.16), dict(kind='drip', at=0.25, g=.12), dict(kind='scrape', at=0.62, dur=.2, fc=3200, g=.22),
    dict(kind='whoosh', at=0.85, dur=.66, lo=.02, hi=.16, g=.5), dict(kind='clang', at=1.51, deep=.62, dec=.42, len=.72, g=.66), dict(kind='splash', at=1.56, g=.34, cut=.62),
    # the car over the round lid
    dict(kind='pass', at=3.86, dur=.9, pk=.28, g=.06), dict(kind='clang', at=4.12, deep=.8, dec=.10, len=.25, g=.18),
    # the square one again, corner to corner
    dict(kind='clang', at=7.44, deep=.62, dec=.35, len=.7, g=.34), dict(kind='splash', at=7.50, g=.10), dict(kind='tick', at=8.30, g=.03),
    dict(kind='clang', at=11.12, deep=.62, dec=.3, len=.6, g=.30), dict(kind='splash', at=11.18, g=.10),
    # the round lid jams and settles
    dict(kind='whoosh', at=15.92, dur=.28, lo=.02, hi=.16, g=.35), dict(kind='clang', at=16.20, deep=.9, dec=.5, len=1.1, g=.55),
    dict(kind='clang', at=16.75, deep=.9, dec=.28, len=.5, g=.42), dict(kind='thud', at=17.67, g=.05),
    # the ending
    dict(kind='pass', at=20.85, dur=1.1, pk=.33, g=.18), dict(kind='clang', at=21.12, deep=.8, dec=.14, len=.4, g=.22), dict(kind='clang', at=21.26, deep=.8, dec=.14, len=.4, g=.16),
    dict(kind='pass', at=22.60, dur=1.1, pk=.33, g=.035), dict(kind='chime', at=24.50, fs=[659, 988, 1319], g=.05)]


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
    mix = S.mix({'cues': CUES, 'gap': [1.42, 1.51], 'bedFrom': 2.5}, voice, SECONDS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                    '-af', f'volume={GAIN}dB,alimiter=limit={CEILING}:attack=3:release=60:level=false', '-c:a', 'flac', '-sample_fmt', 's32', out],
                   input=mix.T.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    main(*sys.argv[1:3])
