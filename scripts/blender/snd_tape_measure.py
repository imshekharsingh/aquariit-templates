"""Sound for tape_measure.py: the voice, the loose tip, the wood and the spring, all made in code (scripts/showreel/sound3d.py).
    python3 snd_tape_measure.py <narration.wav> <out.flac>
To change an effect: edit its row in CUES (g = loudness), push, and run "Blender finish" again."""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'showreel'))
import sound3d as S

SR, SECONDS = S.SR, 26.4
GAIN, CEILING = 3.6, .70        # dB of lift into the limiter: about -14 LUFS, peaks under -2 dB


def rattle(rng, cue):
    "the loose steel tip knocking on its two rivets, each knock softer than the last"
    n, t = S._t(.75)
    y = np.zeros(n)
    for k in range(10):
        a = int((k / 15) * SR)
        if a >= n: break
        u = t[:n - a]
        y[a:] += np.exp(-k * .33) * (sum(g * np.sin(2 * np.pi * f * (1 + .012 * (k % 2)) * u) * np.exp(-u / d) for f, g, d in ((2150, 1, .022), (3480, .6, .016), (5230, .35, .010))) + rng.standard_normal(n - a) * np.exp(-u / .003) * .5)
    return y


def clink(rng, cue):
    "the steel tip meeting wood, or sliding home against its rivets"
    n, t = S._t(.3)
    y = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, g, d in ((1720, .6, .035), (2890, .4, .025)))
    return y + np.sin(2 * np.pi * 330 * t) * np.exp(-t / .035) * 1.1 + rng.standard_normal(n) * np.exp(-t / .004) * .5


def tock(rng, cue):
    "a wooden block dropping snugly into place"
    n, t = S._t(.4)
    return np.sin(2 * np.pi * 410 * t) * np.exp(-t / .05) * 1.2 + np.sin(2 * np.pi * 905 * t) * np.exp(-t / .022) * .7 + np.sin(2 * np.pi * 120 * t) * np.exp(-t / .07) * .9 + S.lp(rng.standard_normal(n), 2500) * np.exp(-t / .012)


def reel(rng, cue):
    "the blade running back into its case: a zip that speeds up"
    n, t = S._t(cue['dur'])
    q = t / cue['dur']
    ph = np.cumsum(14 + 95 * q ** 2) / SR
    w = rng.standard_normal(n)
    return (S.lp(w, 5200) - S.lp(w, 1100)) * (.35 + .65 * np.exp(-((ph % 1) / .22))) * q ** 1.4 * np.clip((cue['dur'] - t) / .02, 0, 1)


S.KIND.update(rattle=rattle, clink=clink, tock=tock, reel=reel)
# (from, to, starts at): each line of the voice, moved to its action
VOICE = [(0, 2.7, .28), (2.7, 6.3, 3.05), (6.3, 11.0, 6.60), (11.0, 14.3, 10.95), (14.3, 15.51, 14.08), (15.51, 20.95, 15.51), (20.95, 24.107, 21.22)]
CUES = [
    dict(kind='clink', at=.12, g=.24), dict(kind='rattle', at=.80, g=.035), dict(kind='rattle', at=1.33, g=.035), dict(kind='rattle', at=1.93, g=.035), dict(kind='rattle', at=3.12, g=.12), dict(kind='rattle', at=4.22, g=.03), dict(kind='rattle', at=5.17, g=.03),
    dict(kind='whoosh', at=5.75, dur=1.8, lo=.02, hi=.10, g=.07), dict(kind='clink', at=7.60, g=.07), dict(kind='tick', at=8.72, f=1300, g=.04), dict(kind='tick', at=10.75, f=1500, g=.10),
    dict(kind='whoosh', at=10.75, dur=.9, lo=.02, hi=.10, g=.07), dict(kind='clink', at=12.72, g=.07), dict(kind='tick', at=13.98, f=1500, g=.10),
    dict(kind='clink', at=16.40, g=.05), dict(kind='clink', at=17.48, g=.05), dict(kind='clink', at=18.24, g=.06),
    dict(kind='whoosh', at=19.6, dur=.9, lo=.02, hi=.10, g=.04), dict(kind='tock', at=20.50, g=.24),
    dict(kind='reel', at=23.3, dur=1.4, g=.09), dict(kind='clink', at=24.70, g=.30), dict(kind='rattle', at=24.76, g=.10),
    dict(kind='chime', at=25.2, fs=[659, 988, 1319], g=.04)]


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
    mix = S.mix({'cues': CUES, 'bedFrom': 3.0}, voice, SECONDS)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                    '-af', f'volume={GAIN}dB,alimiter=limit={CEILING}:attack=3:release=60:level=false', '-c:a', 'flac', '-sample_fmt', 's32', out],
                   input=mix.T.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    main(*sys.argv[1:3])
