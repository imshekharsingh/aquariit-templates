"""Real recorded objects for the web kit's reels (client, 24 Dec 2026: "Real objects"). A reel config with "sound": "real" gets this mix from sound.py:
no synth bed, score or chimes and no music; every effect plays a real CC0 recording from scripts/blender/recordings (SOURCES.md there); a quiet recorded
room lies ROOM_DB under the voice. Reels without the key keep the sound they had, so a re-render never changes an approved reel.
A scene names a fitting recording itself with "take": { t: 3.2, k: 'tap', take: 'shutter' }. A musical kind (chime, swell ...) plays only when it has a take."""
import os, wave
import numpy as np

SR = 48000
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blender', 'recordings')
ROOM_DB, FX_DUCK_DB = -30.0, 6.0
FX_DB, LPF_HZ = -8.5, 9000.0   # effects peak 8.5 dB under the voice where nobody speaks and 14.5 dB under it on words (the gate in detail.py fails a median over -8); the grain above 4.5 kHz is what makes a recording sound real
SLIDES = {'whoosh': -5, 'swish': -5, 'move': -5, 'rewind': -5}   # dB: a slide is long, so at a tap's peak it would sound much louder
# cue kind -> takes, used in turn so the same sound never comes twice in a row
TAKES = {
    **dict.fromkeys(('tick', 'click'), ['tap1', 'key1', 'tap2', 'key2']),
    **dict.fromkeys(('tap', 'touch'), ['tap2', 'paper_touch1', 'tap1', 'paper_touch2']),
    **dict.fromkeys(('snap', 'blip', 'pop'), ['paper_snap', 'paper_touch2', 'paper_touch1']),
    **dict.fromkeys(('thud', 'low', 'hit', 'boom', 'kick'), ['wood_knock2', 'soft_thud', 'wood_knock3']),
    **dict.fromkeys(('whoosh', 'swish', 'move', 'rewind'), ['paper_slide1', 'paper_slide2', 'paper_open']),
    'rustle': ['paper_open', 'paper_slide1'],
}
MUSICAL = {'swell', 'riser', 'shimmer', 'resolve', 'chime', 'bell', 'spark', 'zap'}   # the synth kit's music and glints: left out


def on(config):
    return bool(config) and config.get('sound') == 'real'


def prepare(C):
    """The cue file as a real-objects mix: takes filled in, musical cues left out, no bed. Returns (cues file, how many cues were left out)."""
    cues, turn, left = [], {}, 0
    for c in sorted(C['cues'], key=lambda c: float(c['t'])):
        c = dict(c); k = c['k']; c.pop('synth', None); c.pop('r', None)   # r: the synthetic hall
        if k != 'voice' and not c.get('take'):
            if k in MUSICAL: left += 1; continue
            fl = TAKES[k]; i = turn.get(fl[0], 0); turn[fl[0]] = i + 1; c['take'] = fl[i % len(fl)]
        if k in ('low', 'kick'): c['k'] = 'thud'   # these two have no synthesized shape to take the timing from
        if k in MUSICAL: c['k'] = 'tap'   # a hand-picked recording on a musical cue: placed and levelled like any other touch
        cues.append(c)
    mix = {'fx_db': FX_DB, **(C.get('mix') or {}), 'tone': ROOM_DB}
    return {**C, 'cues': cues, 'bed': None, 'mix': mix}, left


def big(cues, ref, fx_db, small):
    """The peak of each cue that is not one of the small detail kinds (knocks, thuds, slides): the same scale as the taps, so nothing jumps out or vanishes."""
    import detail
    kinds = set(TAKES) - set(small); peak = detail.level(cues, ref, kinds, fx_db)
    return lambda k, g: peak(g) * 10 ** (SLIDES.get(k, 0) / 20)


def read(name):
    with wave.open(os.path.join(DIR, name + '.wav')) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1, f'{name}: needs 48 kHz mono'
        return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32767


def room(n, name='quiet_room'):
    """The recorded room looped with 0.5 s crossfades, RMS 1, the right side a different stretch so it has width."""
    x = read(name); f = SR // 2; step = len(x) - f; w = np.ones(len(x)); up = np.sin(np.linspace(0, np.pi / 2, f)); w[:f] = up; w[-f:] = up[::-1]
    def loop(off):
        y = np.zeros(n + 2 * len(x))
        for a in range(0, n + len(x), step): y[a:a + len(x)] += x * w
        return y[f + off:f + off + n]
    y = np.stack([loop(0), .6 * loop(0) + .6 * loop(step // 2)])
    return y / (np.sqrt(np.mean(y ** 2)) + 1e-12)
