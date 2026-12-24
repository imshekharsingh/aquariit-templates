"""Real recordings for a snd_*.py: a cue of kind 'rec' plays recordings/<clip>.wav (sources in recordings/SOURCES.md; web reels use the same files, scripts/showreel/realsound.py).
    dict(kind='rec', clip='wood_knock', at=20.5, g=.3)      optional: rate (1.1 = higher and shorter), hit=True puts the loudest moment, not the start, at `at`
mix() lays the recorded room 30 dB under the voice and lowers effects by 6 dB while words are spoken; there is no tone or chime anywhere."""
import sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.io import wavfile
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'showreel'))
import sound3d as S


@lru_cache(None)
def clip(name):
    rate, x = wavfile.read(HERE / 'recordings' / f'{name}.wav')
    assert rate == S.SR, f'{name} is {rate} Hz'
    return x.astype(float) / 32768


def take(name, rate=1.):
    x = clip(name)
    return x if rate == 1 else np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)


def rec(rng, cue):
    x = take(cue['clip'], cue.get('rate', 1.))
    return x[:int(cue['len'] * S.SR)] * np.clip((cue['len'] * S.SR - np.arange(min(len(x), int(cue['len'] * S.SR)))) / 480, 0, 1) if 'len' in cue else x


S.KIND['rec'] = rec


def mix(cues, voice, seconds, **more):
    out = []
    for c in cues:
        c = dict(c)
        if c.pop('hit', False): c['at'] = max(0, c['at'] - int(np.abs(take(c['clip'], c.get('rate', 1.))).argmax()) / S.SR)
        out.append(c)
    return S.mix({'cues': out, 'room': clip('quiet_room'), 'roomDb': 30, 'duck': .5, 'source': 'real CC0 recordings (scripts/blender/recordings)', **more}, voice, seconds)
