# Sound for the c3-3d lane (Turns Out 3D episodes, design/c3-3d-lane.md): physical, code-made effects (iron, snow, a passing truck) that the kit's
# cue kinds (scripts/showreel/sound.py) do not have. A scene opts in with window.CUES.fx3d = { gap: [t0, t1], bedFrom: t, cues: [{ kind, at, g, ... }] };
# sound.py then hands the whole mix to mix() below. Everything is seeded, so a page always makes the same sound. The mix ends with VOICE CLEAR: in every
# 0.1 s the voice speaks, effects and bed stay 12 dB+ under it, also through a phone speaker (300 Hz high-pass); under that the render stops.
import sys
import numpy as np
SR = 48000


def _pole(x, a):   # one-pole low-pass
    try:
        from scipy.signal import lfilter
        return lfilter([a], [1, a - 1], x)
    except ImportError:
        y = np.zeros_like(x); p = 0.0
        for i in range(len(x)): p += a * (x[i] - p); y[i] = p
        return y


def lp(x, fc): return _pole(x, 1 - np.exp(-2 * np.pi * fc / SR))
def hp(x, fc=300): return x - lp(x, fc)
def _t(d): n = int(d * SR); return n, np.arange(n) / SR


def tick(r, c):
    n, t = _t(.12); return np.sin(2 * np.pi * c.get('f', 2400) * t) * np.exp(-t / .02) + r.standard_normal(n) * np.exp(-t / .003) * .2


def whoosh(r, c):
    n, t = _t(c['dur']); w = r.standard_normal(n); a = np.linspace(c.get('lo', .02), c.get('hi', .12), n); y = np.zeros(n); s = 0.0
    for i in range(n): s += a[i] * (w[i] - s); y[i] = s
    return y * np.sin(np.pi * np.arange(n) / n) ** 2


def chime(r, c):
    n, t = _t(1.5); return sum(np.sin(2 * np.pi * f * t) * np.minimum(t / .005, 1) * np.exp(-t / .5) * .7 ** k for k, f in enumerate(c['fs']))


def scrape(r, c):   # iron dragged on iron
    n, t = _t(c['dur']); w = r.standard_normal(n) + (r.random(n) < 300 / SR) * r.standard_normal(n) * 6
    return (lp(w, c.get('fc', 1800)) - lp(w, 250)) * (.6 + .4 * np.sin(2 * np.pi * 23 * t + 3 * np.sin(2 * np.pi * 3 * t))) * np.sin(np.pi * np.arange(n) / n) ** .6 * 3


def clang(r, c):   # a heavy iron lid, with the shaft's dark echoes
    deep, dec = c.get('deep', 1), c.get('dec', 1.6); n, t = _t(min(dec * 2.2, c.get('len', 9))); y = np.zeros(n)
    for f, a, d in [(196, 1, 1), (311, .7, .8), (467, .55, .6), (702, .4, .45), (1043, .3, .3), (1517, .2, .2)]: y += a * np.sin(2 * np.pi * f * deep * t + r.random() * 6) * np.exp(-t / (dec * d))
    y = lp(y + r.standard_normal(n) * np.exp(-t / .01) * 1.5, 2600 * deep); out = y.copy()
    for dl, g in [(.11, .45), (.23, .3), (.37, .2), (.52, .12)]:
        k = int(dl * SR)
        if k < n: out[k:] += lp(y[:n - k], 1200) * g
    return out * .6 * np.clip((n - np.arange(n)) / (.25 * SR), 0, 1)


def thud(r, c):
    n, t = _t(.24); return np.sin(2 * np.pi * (70 - 25 * t) * t) * np.exp(-t / .12) * 1.4 + lp(r.standard_normal(n), 900) * np.exp(-t / .03) * 1.2 + np.sin(2 * np.pi * 240 * t) * np.exp(-t / .04) * .35


def rumble(r, c):
    n, t = _t(c['dur']); return lp(r.standard_normal(n), 120) * np.sin(np.pi * np.arange(n) / n) * 6


def passing(r, c):   # a truck going by on wet snow: tyres, engine, the air it pushes; pk = seconds to the closest point
    n, t = _t(c['dur']); pk = c['pk']; e = np.exp(-((t - pk) / np.where(t < pk, .42, .34)) ** 2)
    return (lp(r.standard_normal(n), 900) * 1.6 + lp(r.standard_normal(n), 140) * 6 + .5 * np.sin(2 * np.pi * np.cumsum(np.where(t < pk, 62, 55)) / SR)) * e


def snow(r, c):   # a heavy lump of snow landing: a soft body, a crunch, powder settling
    n, t = _t(.55); w = r.standard_normal(n)
    return np.sin(2 * np.pi * (88 - 40 * t) * t) * np.exp(-t / .07) * 1.3 * c.get('sz', 1) + lp(w, 1500) * np.exp(-t / .05) * 1.6 + (lp(w, 6000) - lp(w, 1800)) * np.exp(-t / .16) * .35


def crack(r, c):
    n, t = _t(.16); return lp((r.random(n) < 900 / SR * np.exp(-t / .06)) * r.standard_normal(n) * 5, 4200) * 1.4


def crunch(r, c):   # tyres on packed snow
    n, t = _t(c['dur']); return (lp((r.random(n) < 1500 / SR) * r.standard_normal(n) * 3, 2600) + lp(r.standard_normal(n), 300) * 1.2) * np.sin(np.pi * np.clip(t / c['dur'], 0, 1)) ** .7


KIND = {'tick': tick, 'whoosh': whoosh, 'chime': chime, 'scrape': scrape, 'clang': clang, 'thud': thud, 'rumble': rumble, 'pass': passing, 'snow': snow, 'crack': crack, 'crunch': crunch}


def mix(F, vox, dur):   # F = CUES.fx3d, vox = the voice (2 x n); returns the whole mix (2 x n) and prints VOICE CLEAR
    N = vox.shape[1]; voice = vox.mean(0); t = np.arange(N) / SR; fx = np.zeros(N)
    for i, c in enumerate(F['cues']):
        s = KIND[c['kind']](np.random.default_rng(700 + i), c); a = int(c['at'] * SR); n = max(0, min(len(s), N - a)); fx[a:a + n] += s[:n] * c['g']
    r = np.random.default_rng(7); f0 = F.get('bedFrom', 0)
    bed = sum(g * np.sin(2 * np.pi * f * t) for f, g in [(110, .5), (164.8, .35), (220, .3), (277.2, .25)])
    bed *= (.75 + .25 * np.sin(2 * np.pi * t * 1.6)) * np.clip((t - f0) / .5, 0, 1) * np.clip((dur - t) / .6, 0, 1)
    ve = np.convolve(np.abs(voice), np.ones(4800) / 4800, 'same'); act = np.clip(np.convolve(np.clip(ve / (ve.max() * .25 + 1e-9), 0, 1), np.ones(9600) / 9600, 'same') * 1.6, 0, 1)
    h = SR // 100; a = act[:N // h * h].reshape(-1, h).max(1); a = np.array([a[max(0, i - 40):i + 8].max() for i in range(len(a))]); act = np.interp(np.arange(N), np.arange(len(a)) * h, a)   # duck 0.08 s before a word, hold 0.4 s after
    w = lp(r.standard_normal(N), 5000); amb = (w - lp(w, 1500)) * .5 + lp(r.standard_normal(N), 160) * 1.5   # the street's own air
    level = lambda x: np.sqrt((x ** 2).mean())
    if F.get('room') is not None:   # a recorded room in place of the tone and the made-up air, F['roomDb'] (30) under the voice
        said = voice[np.abs(voice) > np.abs(voice).max() * .1]; m = np.resize(F['room'], N); bed = np.zeros(N); amb = m / level(m) * level(said) * 10 ** (-F.get('roomDb', 30) / 20) / .012
    g = np.ones(N)
    if F.get('gap'): g = 1 - np.clip((t - F['gap'][0]) / .05, 0, 1) * np.clip((F['gap'][1] - t) / .02, 0, 1)   # a beat of silence before a hit
    under = bed * .03 * (1 - .85 * act) * g + amb * .012 * (1 - .6 * act) * g * np.clip(t / .3, 0, 1) * np.clip((dur - t) / .6, 0, 1); fx *= 1 - F.get('duck', .75) * act   # effects drop 12 dB while words are spoken (duck .5 = 6 dB)
    W = SR // 10; k = N // W; rms = lambda x: np.sqrt((x[:k * W].reshape(k, W) ** 2).mean(1)); v = rms(voice); talk = v > v.max() * .1; res = []
    for name, V, O in [('full', voice, fx + under), ('phone', hp(voice), hp(fx + under))]:
        m = np.where(talk, 20 * np.log10(rms(V) / np.maximum(rms(O), 1e-9) + 1e-12), 99); res.append((name, float(m.min()), int(m.argmin()) / 10))
    ok = v.max() < 1e-4 or all(x[1] >= 12 for x in res)
    print('VOICE CLEAR: ' + ('PASS' if ok else 'FAIL') + ' ' + '; '.join(f'{n}: worst {d:.1f} dB under the voice at {s:.1f} s' for n, d, s in res) + ' (needs 12 dB+ in every 0.1 s the voice speaks)')
    print(f"SOUND SOURCE: {F.get('source', '3D-lane effects made for this reel')} (sound3d.py, {len(F['cues'])} cues: {', '.join(sorted({c['kind'] for c in F['cues']}))})")
    out = vox + fx + under; out = out * min(1, .8 / (np.abs(out).max() + 1e-9))
    if not ok: sys.exit('::error::VOICE CLEAR: an effect covers the voice')
    return out
